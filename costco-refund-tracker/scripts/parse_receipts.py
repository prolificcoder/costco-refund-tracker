"""Turn copied Costco receipt text into receipts.json.
Usage: parse_receipts.py out.json 2026-12-20=receipt1.txt [2026-12-13=receipt2.txt ...]"""
import json,re,sys
def parse(text,date):
    items=[];q=1;sub=None
    for l in text.splitlines():
        if 'SUBTOTAL' in l: sub=float(re.search(r'[\d.]+\s*$',l)[0]);break
        m=re.match(r'\s*(\d+) @ [\d.]+',l)
        if m: q=int(m[1]);continue
        m=re.match(r'\s*(?:E\s+)?(\d{2,7})\s+(.+?)\s+([\d.]+)(-?)(?:\s+\w)?\s*$',l)
        if not m: continue
        n,name,p,neg=m[1],m[2].strip('* '),float(m[3]),m[4]
        if neg:  # discount line: "/ 1234567" names the item, otherwise it belongs to the line above
            r=re.match(r'/\s*(\d+)$',name)
            it=next((i for i in reversed(items) if r and i['n']==r[1]),items[-1] if items else None)
            if it: it['saved']=round(it['saved']+p/it['qty'],2);it['price']=round(it['price']-p/it['qty'],2)
        else: items.append(dict(n=n,name=name,price=round(p/q,2),qty=q,saved=0));q=1
    total=round(sum(i['price']*i['qty'] for i in items),2)
    return dict(date=date,subtotal=sub,adds_up=sub is not None and abs(total-sub)<.02,items=items)
if __name__=='__main__':
    out=[]
    for a in sys.argv[2:]:
        d,f=a.split('=',1);r=parse(open(f).read(),d);out.append(r)
        print(d,len(r['items']),'lines,', 'adds up to the subtotal' if r['adds_up'] else 'DOES NOT ADD UP: check for missed or voided lines')
    json.dump(out,open(sys.argv[1],'w'),indent=1)
