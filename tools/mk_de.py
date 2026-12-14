# Baut app/de.json aus den deutschen Stat- und Item-Daten von Exiled-Exchange-2 (MIT, github.com/Kvan7/Exiled-Exchange-2).
# Aufruf: python3 mk_de.py <ordner mit stats.ndjson und items.ndjson aus renderer/public/data/de> app/de.json
import json,sys,re
src=sys.argv[1]; out=sys.argv[2]
KEEP={'explicit','implicit','desecrated','fractured','rune','enchant','crafted'}
st=[];seen=set()
def n(s): return re.sub(r'\s+',' ',s.replace('+#','#')).strip()
def allst():
    for l in open(src+'/stats.ndjson',encoding='utf-8'):
        o=json.loads(l)
        if 'stats' in o:
            yield from o['stats']
        else: yield o
for o in allst():
    ids=((o.get('trade') or {}).get('ids') or {})
    if not (set(ids)&KEEP): continue
    ref=n(o['ref'])
    for m in o['matchers']:
        if 'value' in m: continue
        d=n(m['string'])
        if '#' not in d and '#' in ref: continue
        k=(d,ref,bool(m.get('negate')))
        if k in seen: continue
        seen.add(k)
        st.append([d,ref,1] if m.get('negate') else [d,ref])
CAT={'Body Armour':'Body Armours','Helmet':'Helmets','Gloves':'Gloves','Boots':'Boots','Shield':'Shields','Buckler':'Bucklers','Targe':'Shields','Focus':'Foci','One Hand Mace':'One Hand Maces','Two Hand Mace':'Two Hand Maces','Bow':'Bows','Crossbow':'Crossbows','Quiver':'Quivers','Ring':'Rings','Amulet':'Amulets','Belt':'Belts','Jewel':'Jewels','Wand':'Wands','Staff':'Staves','Warstaff':'Quarterstaves','Spear':'Spears','Sceptre':'Sceptres','Talisman':'Talismans','Dagger':'Daggers','Flail':'Flails','One Hand Sword':'One Hand Swords','Two Hand Sword':'Two Hand Swords','One Hand Axe':'One Hand Axes','Two Hand Axe':'Two Hand Axes','Claw':'Claws','Charm':'Charms','Flask':'Flasks','TrapTool':'Traps'}
bases={};uniq={}
for l in open(src+'/items.ndjson',encoding='utf-8'):
    o=json.loads(l)
    if 'name' not in o: continue
    if o.get('namespace')=='UNIQUE':
        if o['name']!=o['refName']: uniq[o['name']]=o['refName']
        continue
    cat=(o.get('craftable') or {}).get('category')
    if o.get('namespace')=='ITEM' and cat in CAT:
        bases[o['name']]=[o['refName'],CAT[cat]]
json.dump({'src':'Exiled-Exchange-2 (MIT), Spieldaten-Export','stats':st,'bases':bases,'uniques':uniq},open(out,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(st),len(bases),len(uniq))
