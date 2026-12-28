import json,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from luat import parse_return_table,parse_itembases
D=sys.argv[1]; OUT=sys.argv[2]
mods=parse_return_table(open(D+'/ModItem.lua',encoding='utf-8').read())
CL={'bow':'Bogen','quiver':'Köcher','crossbow':'Armbrust','amulet':'Amulett','ring':'Ring','belt':'Gürtel','body':'Brustteil','helmet':'Helm','gloves':'Handschuhe','boots':'Stiefel','shield':'Schild','focus':'Fokus','jewel':'Juwel','wand':'Zauberstab','staff':'Stab','sceptre':'Zepter','spear':'Speer','sword':'Schwert','axe':'Axt','mace':'Streitkolben','dagger':'Dolch','claw':'Klaue','flail':'Flegel','talisman':'Talisman','flask':'Flask/Charm'}
SLOT={'bow':'bow','quiver':'quiver','amulet':'amulet','ring':'ring','belt':'belt','body':'body','helmet':'helmet','gloves':'gloves','boots':'boots','jewel':'jewel'}
# Seit PoB 0.28.0 liegen Schilde und Kampfstäbe in eigenen Dateien. Die App führt sie weiter als eine Klasse.
FILES={'shield':['shield','towershield','crestshield','targe','buckler'],'staff':['staff','quarterstaff']}
SUB={'Quarterstaff':'Warstaff'}  # Untergruppe in der App
ETYPE={'Tower Shield':'TowerShield','Crest Shield':'CrestShield','Quarterstaff':'Warstaff'}  # Typnamen in Essence.lua
def bases(f):
    ib={}
    for x in FILES.get(f,[f]):
        p=f'{D}/Bases/{x}.lua'
        if f in FILES and not os.path.exists(p): continue
        ib.update(parse_itembases(open(p,encoding='utf-8').read()))
    assert ib,f
    return ib
ML=[]
for k,m in mods.items():
    if k=='__arr' or not isinstance(m,dict): continue
    if m.get('type') not in ('Prefix','Suffix'): continue
    wk=m.get('weightKey',{}).get('__arr',[]); wv=m.get('weightVal',{}).get('__arr',[])
    if not any(wv): continue
    ML.append({'id':k,'t':m['type'][0].lower(),'aff':m.get('affix',''),'lvl':m.get('level',1),'g':m.get('group',''),'lines':m['__arr'],'wk':wk,'wv':wv,'tags':m.get('modTags',{}).get('__arr',[]),'th':[k for k in m.get('tradeHashes',{}) if k!='__arr']})
def weight(m,tags):
    for k,v in zip(m['wk'],m['wv']):
        if k in tags: return v
    return 0
def tmpl(lines): return ' / '.join(re.sub(r'(?<![\w#])\d+(\.\d+)?','#',re.sub(r'\(-?[\d.]+--?[\d.]+\)','#',l)) for l in lines)
groups={};pools={};out=[]
for f,de in CL.items():
    ib=bases(f)
    ob=[]
    for k,b in ib.items():
        if b.get('hidden'): continue
        tags={t for t,v in b.get('tags',{}).items() if v is True}
        ms=[m for m in ML if weight(m,tags)>0]
        sig=tuple(sorted(m['id'] for m in ms))
        if sig not in pools:
            G={}
            for m in ms: G.setdefault((m['g'],m['t'],tmpl(m['lines'])),[]).append(m)
            pg=[]
            for key,tl in G.items():
                gk='|'.join(key)
                if gk not in groups:
                    tl=sorted(tl,key=lambda m:m['lvl'])
                    groups[gk]={'t':key[1],'l':key[2],'tags':tl[0]['tags'],'th':tl[-1]['th'],'tiers':[[m['aff'],m['lvl'],' / '.join(m['lines'])] for m in tl]}
                pg.append(gk)
            pools[sig]=(len(pools),pg)
        w=b.get('weapon');a=b.get('armour');info=''
        if w: info='Phys %s–%s, Krit %s %%, %s Angriffe/s'%(w.get('PhysicalMin'),w.get('PhysicalMax'),w.get('CritChanceBase'),w.get('AttackRateBase'))
        elif a:
            nm={'ArmourBaseMin':'Rüstung','EvasionBaseMin':'Ausweichen','EnergyShieldBaseMin':'ES','BlockChance':'Block %','MovementPenalty':None,'WardBaseMin':'Ward'}
            info=', '.join('%s %s'%(nm[kk],vv) for kk,vv in a.items() if nm.get(kk) and vv)
        req=b.get('req',{})
        ob.append([b['name'],b.get('subType','') or SUB.get(b.get('type',''),''),req.get('level',0) if isinstance(req,dict) else 0,b.get('implicit',''),pools[sig][0],info])
    ob.sort(key=lambda x:(x[2],x[0]))
    out.append({'id':f,'de':de,'slot':SLOT.get(f,'other'),'b':ob})
gid={k:i for i,k in enumerate(groups)}
P=[None]*len(pools)
for sig,(i,pg) in pools.items(): P[i]=sorted([gid[g] for g in pg],key=lambda x:(groups[list(groups)[x]]['t'],groups[list(groups)[x]]['l']))
charms=[];flasks=[]
fb=parse_itembases(open(f'{D}/Bases/flask.lua',encoding='utf-8').read())
for k,b in fb.items():
    if b.get('hidden'): continue
    if b.get('charm'):
        c=b['charm'];charms.append([b['name'],b.get('implicit',''),' / '.join(c.get('buff',{}).get('__arr',[])),c.get('duration'),c.get('chargesUsed'),c.get('chargesMax'),b.get('req',{}).get('level',0) if isinstance(b.get('req'),dict) else 0])
    elif b.get('flask'):
        f=b['flask'];flasks.append([b['name'],b.get('subType',''),f.get('life') or f.get('mana') or 0,f.get('duration'),f.get('chargesUsed'),f.get('chargesMax'),b.get('req',{}).get('level',0) if isinstance(b.get('req'),dict) else 0])

# --- Sonder-Mods: entweiht (Abyss/Knochen, ModVeiled.lua) und Essenz-exklusiv (Essence.lua) ---
VL=[]
for k,m in parse_return_table(open(D+'/ModVeiled.lua',encoding='utf-8').read()).items():
    if k=='__arr' or not isinstance(m,dict) or m.get('type') not in ('Prefix','Suffix'): continue
    wk=m.get('weightKey',{}).get('__arr',[]); wv=m.get('weightVal',{}).get('__arr',[])
    if not any(wv): continue
    aff=m.get('affix','')
    src='Breach' if 'breach_desecration' in wk else next((L for L in ('Ulaman','Kurgal','Amanamu') if L in aff),'Abyss')
    VL.append({'id':k,'t':m['type'][0].lower(),'aff':aff,'lvl':m.get('level',1),'g':m.get('group',''),'lines':m['__arr'],'wk':wk,'wv':wv,'tags':m.get('modTags',{}).get('__arr',[]),'src':src})
MI=parse_return_table(open(D+'/ModItem.lua',encoding='utf-8').read())
ESS={}
for k,e in parse_return_table(open(D+'/Essence.lua',encoding='utf-8').read()).items():
    if k=='__arr' or not isinstance(e,dict): continue
    for itype,mid in e.get('mods',{}).items():
        if itype=='__arr': continue
        m=MI.get(mid)
        if not isinstance(m,dict) or m.get('type') not in ('Prefix','Suffix'): continue
        if any(m.get('weightVal',{}).get('__arr',[])): continue  # normaler Mod, steht schon im Pool
        ESS.setdefault(itype,[]).append((e['name'],mid,m))
xgroups={};xpools={};xlist=[]
def xg(key,mk):
    if key not in xgroups: xgroups[key]=len(groups)+len(xlist); xlist.append(mk())
    return xgroups[key]
for f in CL:
    ib=bases(f)
    c=next(x for x in out if x['id']==f); names={b[0]:b for b in c['b']}
    for k,b in ib.items():
        if b.get('hidden') or b['name'] not in names: continue
        tags={t for t,v in b.get('tags',{}).items() if v is True}
        ids=set()
        G={}
        for m in VL:
            if weight(m,tags)>0: G.setdefault((m['src'],m['g'],m['t'],tmpl(m['lines'])),[]).append(m)
        for key,tl in G.items():
            tl=sorted(tl,key=lambda m:m['lvl'])
            ids.add(xg(('des',)+key,lambda:{'t':key[2],'l':key[3],'tags':tl[0]['tags'],'th':'','x':'des','xs':key[0],'tiers':[[m['aff'],m['lvl'],' / '.join(m['lines'])] for m in tl]}))
        E={}
        for en,mid,m in ESS.get(ETYPE.get(b.get('type',''),b.get('type','')),[]):
            E.setdefault((m['type'][0].lower(),tmpl(m['__arr'])),[]).append((en,mid,m))
        for key,el in E.items():
            def mk(key=key,el=el):
                seen={};T=[]
                for en,mid,m in el:
                    if mid in seen: continue
                    seen[mid]=1;T.append([en,1,' / '.join(m['__arr'])])
                return {'t':key[0],'l':key[1],'tags':el[0][2].get('modTags',{}).get('__arr',[]),'th':'','x':'ess','xs':' / '.join(sorted({e for e,_,_ in el})),'tiers':T}
            ids.add(xg(('ess',b.get('type',''))+key,mk))
        sig=tuple(sorted(ids))
        if sig not in xpools: xpools[sig]=len(xpools)
        names[b['name']].append(xpools[sig])
# --- Normale Essenz-Mods: welche Essenz garantiert welche Mod-Gruppe (und Stufe) je Klasse ---
gkey={}
SHIELD={'Armour':'TowerShield','Armour/Energy Shield':'CrestShield','Armour/Evasion':'Targe','Evasion':'Buckler'}  # Schild-Aufteilung 1.0
for m in ML: gkey[m['id']]=(m['g'],m['t'],tmpl(m['lines']))
EL=[(e['name'],e.get('mods',{})) for k,e in parse_return_table(open(D+'/Essence.lua',encoding='utf-8').read()).items() if k!='__arr' and isinstance(e,dict)]
for f in CL:
    ib=bases(f)
    c=next(x for x in out if x['id']==f)
    keys=set()
    for b in ib.values():
        if b.get('hidden'): continue
        st=b.get('subType','') or ''
        keys|={b.get('type',''),ETYPE.get(b.get('type',''),''),st,SHIELD.get(st,'') if b.get('type')=='Shield' else ''}
    E={}
    for en,ms in EL:
        for it,mid in ms.items():
            if it=='__arr' or it not in keys or mid not in gkey: continue
            gk='|'.join(gkey[mid])
            if gk not in gid: continue
            tl=[t for t in groups[gk]['tiers']]
            lv=next((m['lvl'] for m in ML if m['id']==mid),0)
            idx=next((i for i,t in enumerate(tl) if t[1]==lv),None)
            if idx is None: continue
            row=[en,len(tl)-idx]
            L=E.setdefault(gid[gk],[])
            if row not in L: L.append(row)
    if E: c['e']={str(k):sorted(v,key=lambda r:r[1],reverse=True) for k,v in E.items()}
XP=[None]*len(xpools)
for sig,i in xpools.items(): XP[i]=list(sig)
res={'charms':charms,'flasks':flasks,'src':'Path of Building PoE2 Spieldaten (Release 0.28.0, 24.12.2026, Spielversion 1.0.1)','groups':list(groups.values())+xlist,'pools':P,'xpools':XP,'classes':out}
json.dump(res,open(OUT,'w'),ensure_ascii=False,separators=(',',':'))
print(len(ML),'mods',len(groups),'groups',len(pools),'pools',os.path.getsize(OUT),'bytes')
for c in out: print(c['id'],len(c['b']),end='; ')
