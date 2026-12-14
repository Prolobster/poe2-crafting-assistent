# Baut app/trade.json: englische Mod-Vorlage -> Trade-Stat-ID (global, waffen- und ruestungslokal).
# Quelle: renderer/public/data/en/stats.ndjson von Exiled-Exchange-2 (MIT, github.com/Kvan7/Exiled-Exchange-2).
# Aufruf: python3 mk_trade.py <en/stats.ndjson> <app/mods.json> app/trade.json
# Es bleiben nur Vorlagen, die auch in mods.json als Mod-Gruppe vorkommen.
import json,sys,re
src,mods,out=sys.argv[1],sys.argv[2],sys.argv[3]
def k(s): return re.sub(r'\s+',' ',s.replace('+#','#')).strip().lower()
def eid(o):
    ids=((o.get('trade') or {}).get('ids') or {})
    for t in ('explicit','implicit','desecrated','fractured'):
        if ids.get(t):
            x=ids[t][0].split('.',1)[1]
            return int(x[5:]) if re.fullmatch(r'stat_\d+',x) else None
    return None
M={}
def put(key,slot,v):
    if v is None: return
    M.setdefault(key,{}).setdefault(slot,v)
for l in open(src,encoding='utf-8'):
    o=json.loads(l)
    if 'resolve' in o:
        r=o['resolve'];tests=r.get('test') or []
        for i,st in enumerate(o['stats']):
            t=tests[i] if i<len(tests) else None
            if r.get('strat')=='select' and isinstance(t,str) and t not in('WEAPON','ARMOUR'): continue
            slot={'WEAPON':'w','ARMOUR':'a'}.get(t,'g') if isinstance(t,str) else 'g'
            put(k(st['ref']),slot,eid(st))
    else: put(k(o['ref']),'g',eid(o))
md=json.load(open(mods,encoding='utf-8'))
def kk(s): return re.sub(r'\s+',' ',re.sub(r'[+-]?\(?-?\d+(?:\.\d+)?(?:-\d+(?:\.\d+)?\))?','#',s).replace('+#','#')).strip().lower()
keys=set()
for g in md['groups']:
    for p in g['l'].split(' / '):
        x=kk(p);keys.add(x)
        for a,b in (('increased','reduced'),('more','less')):
            if b in x: keys.add(x.replace(b,a,1))
json.dump({'src':'Exiled-Exchange-2 (MIT), Trade-Stat-IDs','s':{x:M[x] for x in keys if x in M}},open(out,'w'),separators=(',',':'))
