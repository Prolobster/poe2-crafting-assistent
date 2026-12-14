import re
TOK=re.compile(r'\s+|--[^\n]*|"(?:\\.|[^"\\])*"|\[|\]|\{|\}|=|,|;|-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?|[A-Za-z_][A-Za-z0-9_]*|.',re.S)
def toks(s):
    for m in TOK.finditer(s):
        t=m.group(0)
        if t.isspace() or t.startswith('--'): continue
        yield t
class P:
    def __init__(s,text): s.t=list(toks(text)); s.i=0
    def peek(s,o=0): return s.t[s.i+o] if s.i+o<len(s.t) else None
    def nx(s): v=s.t[s.i]; s.i+=1; return v
    def val(s):
        t=s.nx()
        if t=='{': return s.table()
        if t.startswith('"'): return t[1:-1].replace('\\"','"').replace('\\n','\n').replace('\\\\','\\')
        if t=='true': return True
        if t=='false': return False
        if t=='nil': return None
        if t=='-': return -float(s.nx())
        try: return int(t)
        except ValueError: return float(t)
    def table(s):
        arr=[];d={}
        while s.peek()!='}':
            if s.peek()=='[':
                s.nx(); k=s.val(); assert s.nx()==']'; assert s.nx()=='='; d[k]=s.val()
            elif re.match(r'[A-Za-z_]',s.peek() or '') and s.peek(1)=='=' and s.peek() not in('true','false','nil'):
                k=s.nx(); s.nx(); d[k]=s.val()
            else: arr.append(s.val())
            if s.peek() in (',',';'): s.nx()
        s.nx(); d['__arr']=arr
        return d
def parse_return_table(text):
    i=text.index('return'); p=P(text[i+6:]); assert p.nx()=='{'; return p.table()
def parse_itembases(text):
    out={}; ms=list(re.finditer(r'itemBases\["([^"]+)"\]\s*=\s*\{',text))
    for j,m in enumerate(ms):
        end=ms[j+1].start() if j+1<len(ms) else len(text)
        out[m.group(1)]=P(text[m.end():end]).table()
    return out
