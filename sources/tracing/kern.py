import pickle, numpy as np, ufoLib2, string, unicodedata, json
from fontTools import agl
TOP=440
P=pickle.load(open('font/canvases.pkl','rb'))
ufo=ufoLib2.Font.open('font/FortescueKalender-Regular.ufo')
U=2.07; XHp=215.5; CAPp=338.2
ROWS=np.arange(-150,430,4)
prof={}
for n,(c,x0,sb) in P.items():
    if n not in ufo: continue
    w=ufo[n].width; L=np.full(len(ROWS),np.nan); R=np.full(len(ROWS),np.nan)
    for i,y in enumerate(ROWS):
        r=TOP-int(y)
        if 0<=r<c.shape[0]:
            xs=np.where(c[r]>0)[0]
            if len(xs): L[i]=(xs.min()-x0)*U+sb; R[i]=w-((xs.max()+1-x0)*U+sb)
    prof[n]=(L,R)
LEFTS=list(string.ascii_uppercase)+list(string.ascii_lowercase)+['period','comma','quoteright','quotedblright','quoteleft','quotedblleft','quotesingle','quotedbl','hyphen','parenleft']
RIGHTS=list(string.ascii_uppercase)+list(string.ascii_lowercase)+['period','comma','quoteright','quotedblright','quoteleft','quotedblleft','quotesingle','quotedbl','hyphen','parenright']
def zone(a,b):
    up=lambda g: g[:1].isupper()
    if up(a) and up(b): return (0,CAPp)
    if a in ('period','comma') or b in ('period','comma'): return (-80,CAPp)
    if 'quote' in a or 'quote' in b: return (0,CAPp+40)
    return (0,XHp) if not(up(a) and up(b)) else (0,CAPp)
DMAX=200
def gap(a,b):
    La,Ra=prof[a]; Lb,Rb=prof[b]; z0,z1=zone(a,b); m=(ROWS>=z0)&(ROWS<=z1)
    d=Ra[m]+Lb[m]
    ok=~np.isnan(d)
    if ok.sum()<3:
        # no shared rows: use horizontal clearance between nearest ink (punctuation vs letter)
        return None,None
    dd=np.minimum(d[ok],DMAX); return dd.mean(), d[ok].min()
def fullmin(a,b):
    La,Ra=prof[a]; Lb,Rb=prof[b]; d=Ra+Lb; return np.nanmin(d) if np.any(~np.isnan(d)) else 999
ref_uu=gap('H','H')[0]; ref_ll=gap('n','n')[0]; ref_ul=gap('H','n')[0]; ref_lu=gap('n','H')[0]
print('refs',ref_uu,ref_ll,ref_ul,ref_lu)
def ref(a,b):
    up=lambda g: g[:1].isupper() and len(g)==1
    if up(a) and up(b): return ref_uu
    if up(a): return ref_ul
    if up(b): return ref_lu
    return ref_ll
kern={}
for a in LEFTS:
    for b in RIGHTS:
        if a not in prof or b not in prof: continue
        if not (a[:1].isalpha() and len(a)==1) and not (b[:1].isalpha() and len(b)==1): continue
        g,mn=gap(a,b)
        if g is None:
            # punctuation hanging next to open letter, e.g. "T." or "L’": use clearance in the punctuation's rows
            mn=fullmin(a,b); k=-(mn-ref(a,b)*0.9) if mn<900 else 0
            k=min(0,k)*0.8
        else:
            k=(ref(a,b)-g)*0.75
        k=max(-130,min(30,k))
        # never let shapes get closer than 14 units anywhere
        fm=fullmin(a,b)
        if fm<900: k=max(k,14-fm)
        k=int(round(k/5)*5)
        if abs(k)>=15: kern[(a,b)]=k
print('pairs',len(kern))
for p in [('T','o'),('A','V'),('L','T'),('V','a'),('P','period'),('L','quoteright'),('f','o'),('r','period'),('n','n'),('o','o'),('H','O'),('Y','o'),('W','e'),('o','v')]:
    print(p,kern.get(p,0))
# groups: accented letters follow their base
groups={}
def base_of(name):
    g=ufo[name]
    if g.components:
        b=g.components[0].baseGlyph; return {'idotless':'i','jdotless':'j'}.get(b,b)
    return None
members={}
for g in ufo:
    b=base_of(g.name)
    if b and len(b)==1 and b.isalpha(): members.setdefault(b,[]).append(g.name)
for ch in set([k[0] for k in kern]+[k[1] for k in kern]):
    if len(ch)==1 and ch.isalpha():
        extra=members.get(ch,[])+(['idotless'] if ch=='i' else [])+(['jdotless'] if ch=='j' else [])
        groups['public.kern1.'+ch]=[ch]+extra; groups['public.kern2.'+ch]=[ch]+extra
for k in ['AE','Oslash','ae','oslash']:
    pass
ufo.groups.clear(); ufo.groups.update(groups)
ufo.kerning.clear()
for (a,b),v in kern.items():
    ka='public.kern1.'+a if 'public.kern1.'+a in groups else a
    kb='public.kern2.'+b if 'public.kern2.'+b in groups else b
    ufo.kerning[(ka,kb)]=v
ufo.save()
