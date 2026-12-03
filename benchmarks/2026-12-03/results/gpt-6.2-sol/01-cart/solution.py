from decimal import Decimal, InvalidOperation


def _unit_price_cents(price):
    if isinstance(price, bool) or not isinstance(price, (str, int, float, Decimal)):
        raise ValueError('Invalid price type')
    try:
        amount = Decimal(str(price))
    except InvalidOperation as exc:
        raise ValueError('Invalid price') from exc
    if not amount.is_finite() or amount < 0:
        raise ValueError('Price must be finite and nonnegative')
    if amount.is_zero():
        return 0

    # Round to cents with HALF_UP independently of the decimal context.
    _, digits, exponent = amount.as_tuple()
    kept = len(digits) + exponent + 2
    if kept < 0:
        return 0

    cents = 0
    for digit in digits[:kept]:
        cents = cents * 10 + digit
    if kept >= len(digits):
        return cents * 10 ** (kept - len(digits))
    return cents + int(digits[kept] >= 5)


def quote_cart(items, coupon=None):
    if not isinstance(items, list):
        raise ValueError('Items must be a list')
    if coupon is None:
        coupon = 0
    elif isinstance(coupon, bool) or not isinstance(coupon, int) or not 0 <= coupon <= 100:
        raise ValueError('Coupon must be an integer from 0 through 100')

    skus = set()
    lines = []
    subtotal = 0
    for item in items:
        if not isinstance(item, dict):
            raise ValueError('Each item must be a dictionary')
        sku = item.get('sku')
        if not isinstance(sku, str) or not sku or sku in skus:
            raise ValueError('Each item must have a unique nonempty SKU')
        quantity = item.get('quantity')
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
            raise ValueError('Quantity must be a positive integer')

        skus.add(sku)
        line_subtotal = _unit_price_cents(item.get('price')) * int(quantity)
        subtotal += line_subtotal
        lines.append({
            'sku': sku,
            'subtotal_cents': line_subtotal,
            'discount_cents': 0,
            'total_cents': line_subtotal,
        })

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
