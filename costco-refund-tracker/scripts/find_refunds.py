"""Usage: find_refunds.py receipts.json site.json [book.json ...] [--today YYYY-MM-DD]
site.json: [{"n","found":true|false,"warehouse_price","off","from","to","limit"}] from Costco's website.
book.json: {"from","to","items":[{"n","off","cost","limit","online"}]} from a savings book."""
import json,sys
from datetime import date,timedelta
D=date.fromisoformat
def find(receipts,site,books,today):
    refunds=[];ask=[];none=[];unchecked=[];S={str(x['n']):x for x in site}
    for r in receipts:
        bought=D(r['date']);last=bought+timedelta(30)
        if not bought<=today<=last: continue
        for it in r['items']:
            n=str(it['n']);saved=it.get('saved') or 0;row=dict(item=n,name=it['name'],bought=r['date'],paid=it['price']);offers=[]
            s=S.get(n) or {};known=bool(s.get('found') and (s.get('warehouse_price') or s.get('off')))
            wp=s.get('warehouse_price') if s.get('found') else None
            if s.get('found') and s.get('off') and s.get('to'):
                offers.append((it['price']-wp if wp else s['off']-saved,s.get('from') or r['date'],s['to'],s.get('limit'),'costco.com'))
            for b in books:
                for d in b['items']:
                    if str(d['n'])==n and not d.get('online'):
                        known=True;offers.append((d['off']-saved if d.get('off') else it['price']-(d.get('cost') or it['price']),b['from'],b['to'],d.get('limit'),'savings book'))
            live=[o for o in offers if o[0]>=.01 and D(o[2])>=max(today,bought) and D(o[1])<=last]
            if live:
                each,f,t,lim,src=max(live,key=lambda o:(D(o[1])<=today,o[0]));q=min(it.get('qty') or 1,lim or 99)
                state='wait' if D(f)>today else 'check receipt' if bought>=D(f) and not saved else 'claim now'
                refunds.append(row|dict(refund=round(each*q,2),state=state,starts=f,claim_by=min(t,str(last)),source=src))
            elif wp and it['price']-wp>=.01: ask.append(row|dict(price_now=wp,lower_by=round(it['price']-wp,2)))
            elif known: none.append(row)
            else: unchecked.append(row)
    refunds.sort(key=lambda x:x['claim_by'])
    return dict(today=str(today),claim_now_total=round(sum(x['refund'] for x in refunds if x['state']=='claim now'),2),refunds=refunds,lower_price_no_dated_sale=ask,no_sale_found=none,could_not_check=unchecked)
if __name__=='__main__':
    a=sys.argv[1:];today=date.today()
    if '--today' in a: i=a.index('--today');today=D(a[i+1]);del a[i:i+2]
    L=[json.load(open(f)) for f in a];print(json.dumps(find(L[0],L[1],L[2:],today),indent=1))
