from decimal import Decimal, DecimalException


def _unit_cents(price):
    if isinstance(price, bool) or not isinstance(price, (str, int, float, Decimal)):
        raise ValueError('invalid price type')
    try:
        amount = Decimal(str(price))
    except (DecimalException, ValueError, OverflowError) as exc:
        raise ValueError('invalid decimal price') from exc
    if not amount.is_finite() or amount < 0:
        raise ValueError('price must be finite and nonnegative')
    if amount.is_zero():
        return 0

    # Shift the decimal point exactly, independent of the active decimal context.
    _, digits, exponent = amount.as_tuple()
    shift = exponent + 2
    if shift >= 0:
        return int(Decimal((0, digits, 0))) * 10 ** shift
    split = len(digits) + shift
    if split < 0:
        return 0
    whole = int(Decimal((0, digits[:split], 0))) if split else 0
    return whole + int(digits[split] >= 5)


def quote_cart(items, coupon=None):
    if not isinstance(items, list):
        raise ValueError('items must be a list')
    if coupon is None:
        coupon = 0
    elif isinstance(coupon, bool) or not isinstance(coupon, int) or not 0 <= coupon <= 100:
        raise ValueError('coupon must be an integer from 0 through 100')

    seen = set()
    lines = []
    subtotal = 0
    for item in items:
        if not isinstance(item, dict):
            raise ValueError('each item must be a dictionary')
        sku = item.get('sku')
        if not isinstance(sku, str) or not sku or sku in seen:
            raise ValueError('each sku must be a unique nonempty string')
        seen.add(sku)
        quantity = item.get('quantity')
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
            raise ValueError('quantity must be a positive integer')
        line_subtotal = _unit_cents(item.get('price')) * int(quantity)
        subtotal += line_subtotal
        lines.append({'sku': sku, 'subtotal_cents': line_subtotal,
                      'discount_cents': 0, 'total_cents': line_subtotal})

    discount = (subtotal * int(coupon) + 50) // 100
    if discount:
        ranking = []
        remaining = discount
        for index, line in enumerate(lines):
            share, remainder = divmod(discount * line['subtotal_cents'], subtotal)
            line['discount_cents'] = share
            remaining -= share
            ranking.append((-remainder, line['sku'], index))
        if remaining:
            ranking.sort()
            for _, _, index in ranking[:remaining]:
                lines[index]['discount_cents'] += 1
        for line in lines:
            line['total_cents'] -= line['discount_cents']

    discounted_subtotal = subtotal - discount
    shipping = 499 if lines and discounted_subtotal < 5000 else 0
    return {
        'subtotal_cents': subtotal,
        'discount_cents': discount,
        'shipping_cents': shipping,
        'total_cents': discounted_subtotal + shipping,
        'lines': lines,
    }
