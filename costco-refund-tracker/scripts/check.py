import json,sys
from datetime import date,timedelta
from zoneinfo import ZoneInfo
from datetime import datetime
def load(f):
    t=open(f).read().strip()
    try: v=json.loads(t)
    except ValueError: v=[json.loads(l) for l in t.splitlines() if l.strip().startswith('{')]
    if isinstance(v,dict): v=v.get('documents') or v.get('docs') or [v]
    return [{**x['data'],'id':x['id']} for x in v if isinstance(x,dict) and 'data' in x and 'id' in x]
today=date.fromisoformat(sys.argv[4]) if len(sys.argv)>4 else datetime.now(ZoneInfo('America/New_York')).date()
D=date.fromisoformat
receipts,books,alerts=map(load,sys.argv[1:4]); done={a['id'] for a in alerts}
new=[];record=[]
for r in receipts:
    bought=D(r['date']); last=bought+timedelta(30)
    if last<today: continue
    for i,it in enumerate(r.get('items',[])):
        if it.get('st'): continue
        best=None
        for b in books:
            f,t=D(b['from']),D(b['to'])
            if t<today or f>last or t<bought: continue
            for d in b['items']:
                if d.get('online') or str(d['n'])!=str(it['n']): continue
                saved=it.get('saved') or 0
                each=round(d['off']-saved if d.get('off',0)>0 else it['price']-(d.get('cost') or it['price']),2)
                if each<0.01: continue
                q=it.get('qty') or 1; q=min(q,d['limit']) if d.get('limit') else q
                state='soon' if f>today else ('check' if bought>=f and not saved else 'now')
                by=min(t,last); rank={'now':3,'check':2,'soon':1}[state]
                m=dict(item=it['n'],name=it.get('name') or d['d'],refund=round(each*q,2),state=state,starts=b['from'],claim_by=str(by),days_left=(by-today).days,_k=f"{r['id']}-{i}-{b['from']}")
                if best is None or (rank,m['refund'])>best[0]: best=((rank,m['refund']),m)
        if not best: continue
        m=best[1]; k=m.pop('_k'); kinds=[m['state']]+(['last'] if m['state']=='now' and m['days_left']<=4 else [])
        fresh=[f'{k}-{x}' for x in kinds if f'{k}-{x}' not in done]
        if fresh: new.append(m); record+=fresh
end=max((b['to'] for b in books),default=None)
print(json.dumps({'today':str(today),'new':new,'record_alert_ids':record,'latest_sale_ends':end,'need_next_book':end is None or (D(end)-today).days<=10,'book_warning_due':(end is None or (D(end)-today).days<=3) and f'book-{end}' not in done,'book_warning_id':f'book-{end}'},indent=1))
