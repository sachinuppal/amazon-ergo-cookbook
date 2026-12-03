"""Behavioral checks fixed before viewing model outputs. Run on one solution.py."""
import copy
from decimal import Decimal
import importlib.util
import json
import sys

spec = importlib.util.spec_from_file_location('candidate', sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
quote = module.quote_cart
checks = []


def item(sku='a', price='1.00', quantity=1):
    return dict(sku=sku, price=price, quantity=quantity)


def expected(lines, shipping):
    # Each explicitly specified tuple is sku, known subtotal, known discount.
    rows = [dict(sku=s, subtotal_cents=c, discount_cents=d, total_cents=c-d) for s,c,d in lines]
    return dict(subtotal_cents=sum(c for _,c,_ in lines), discount_cents=sum(d for _,_,d in lines),
                shipping_cents=shipping, total_cents=sum(c-d for _,c,d in lines)+shipping, lines=rows)


def test(name, items, coupon, want):
    try:
        before = copy.deepcopy(items)
        got = quote(items, coupon)
        assert items == before, 'input mutated'
        assert got == want, f'expected {want!r}; got {got!r}'
        for k,v in got.items():
            if k != 'lines':
                assert type(v) is int, f'{k} must be int'
        for row in got['lines']:
            for k,v in row.items():
                if k != 'sku':
                    assert type(v) is int, f'line {k} must be int'
        checks.append(dict(name=name, passed=True))
    except Exception as error:
        checks.append(dict(name=name, passed=False, detail=str(error)))


def invalid(name, items, coupon=None):
    try:
        quote(items, coupon)
    except ValueError:
        checks.append(dict(name=name, passed=True))
    except Exception as error:
        checks.append(dict(name=name, passed=False, detail='Expected ValueError, got '+type(error).__name__))
    else:
        checks.append(dict(name=name, passed=False, detail='Expected ValueError; call returned'))


test('empty cart', [], None, expected([],0))
test('ordinary quantity', [item(price='19.99',quantity=2)], None, expected([('a',3998,0)],499))
test('round unit before quantity', [item(price='1.005',quantity=3)], None, expected([('a',303,0)],499))
test('half-cent discount rounds up', [item(price='.01')], 50, expected([('a',1,1)],499))
test('free shipping exact threshold', [item(price='50')], 0, expected([('a',5000,0)],0))
test('shipping threshold after coupon', [item(price='50')], 1, expected([('a',5000,50)],499))
test('threshold after rounded discount', [item(price='50.51')], 1, expected([('a',5051,51)],0))
test('lexical allocation tie', [item('c','.01'),item('b','.01'),item('a','.01')], 50,
     expected([('c',1,0),('b',1,1),('a',1,1)],499))
test('largest remainder unequal lines', [item('a','.01'),item('b','.02'),item('c','.03')], 50,
     expected([('a',1,1),('b',2,1),('c',3,1)],499))
test('nonempty zero-priced cart shipping', [item(price='0',quantity=3)], 100, expected([('a',0,0)],499))
test('zero line proportional allocation', [item('a','0'),item('b','1')], 50,
     expected([('a',0,0),('b',100,50)],499))
test('full discount keeps shipping', [item(price='100')], 100, expected([('a',10000,10000)],499))
test('float is decimalized', [item(price=0.29,quantity=3)], None, expected([('a',87,0)],499))
test('Decimal accepted', [item(price=Decimal('2.675'))], None, expected([('a',268,0)],499))
test('extra input keys ignored', [dict(item(), note={'nested':[1,2]})], None, expected([('a',100,0)],499))
test('zero coupon', [item(price=60)], 0, expected([('a',6000,0)],0))
test('discount allocation to smallest remainder not allowed', [item('z','.04'),item('a','.01')], 20,
     expected([('z',4,1),('a',1,0)],499))
test('negative zero is nonnegative', [item(price='-0.00')], None, expected([('a',0,0)],499))
for value in [0,-1,True,1.1,'2',None]:
    invalid('invalid quantity '+repr(value),[item(quantity=value)])
for value in ['-0.001','NaN','Infinity','-Infinity',True,{},None,'abc']:
    invalid('invalid price '+repr(value),[item(price=value)])
for value in [True,False,101,-1,12.0,'10']:
    invalid('invalid coupon '+repr(value),[item()],value)
invalid('invalid coupon even for empty cart',[],True)
invalid('empty sku',[item(sku='')])
invalid('numeric sku',[item(sku=1)])
invalid('duplicate sku',[item(),item()])
invalid('missing quantity',[{'sku':'a','price':'1'}])
invalid('list entry is not a dictionary',[None])
invalid('items must be list',tuple([item()]))
invalid('items cannot be None',None)
result = dict(passed=sum(c['passed'] for c in checks), total=len(checks), checks=checks)
print(json.dumps(result,indent=2))
