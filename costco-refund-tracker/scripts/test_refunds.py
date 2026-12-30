"""Run: python3 test_refunds.py. Prices are real offers, the purchases are made up."""
import json
from datetime import date
from pathlib import Path
from find_refunds import find
from parse_receipts import parse
book=json.loads((Path(__file__).parent.parent/'assets/sale-2026-12-21.json').read_text());T=date(2026,12,30)
liv=dict(n='2049359',found=True,warehouse_price=20.99,off=8,**{'from':'2026-12-21','to':'2027-01-10'},limit=4)
def R(n,p,d='2026-12-15',**k): return [dict(date=d,items=[dict(n=n,name='X',price=p,qty=1,saved=0)|k])]
def one(r,site=(),books=(book,),today=T): return find(r,site,books,today)
# On Costco's website but missing from the savings book: this was missed once.
assert not any(i['n']=='2049359' for i in book['items'])
x=one(R('2049359',28.99),[liv])['refunds'][0];assert (x['refund'],x['claim_by'],x['state'])==(8,'2027-01-10','claim now')
# Without the website lookup it must be reported as unchecked, never as "no sale".
x=one(R('2049359',28.99));assert len(x['could_not_check'])==1 and not x['no_sale_found']
x=one(R('2048748',29.99))['refunds'][0];assert (x['refund'],x['claim_by'])==(6,'2027-01-14')
assert one(R('2048748',29.99,qty=5))['refunds'][0]['refund']==12
assert not one(R('2049359',20.99,saved=8),[liv])['refunds']
assert one(R('2048748',29.99,'2026-11-30'))['refunds'] and not one(R('2048748',29.99,'2026-11-29'))['refunds']
assert one(R('2048748',29.99,'2026-12-23'))['refunds'][0]['state']=='check receipt'
assert one(R('2048748',29.99),today=date(2026,12,18))['refunds'][0]['state']=='wait'
assert not one(R('2049359',28.99,'2027-01-05'),[liv],today=date(2027,1,11))['refunds']
x=one(R('27003',6.99),[dict(n='27003',found=True,warehouse_price=6.59)]);assert x['lower_price_no_dated_sale'] and not x['refunds']
p=parse("E\t111111\tTEA\t10.00 3\n\t400000\t/ 111111\t2.00-\n2 @ 5.00\n\t222222\tSOAP\t10.00 Y\n\t333333\tFAN\t30.00 Y\n\t400001\t/FAN BRAND\t5.00-\n\tSUBTOTAL\t43.00",'2026-12-15')
assert p['adds_up'] and [(i['price'],i['qty'],i['saved']) for i in p['items']]==[(8,1,2),(5,2,0),(25,1,5)]
print('all tests pass')
