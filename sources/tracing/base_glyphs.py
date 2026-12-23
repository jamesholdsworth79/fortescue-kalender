import cv2, numpy as np, json, potrace
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.boundsPen import BoundsPen
PP=80.0
strip=cv2.imread('font/strip.png',0); lab=np.load('font/lab.npy'); recs=json.load(open('font/recs.json'))
words=["Freitag","Sonnabend","Sonntag","Montag","Dienstag","Mittwoch","Donnerstag"]
W={}
for w in words:
    R=[r for r in recs if r['word']==w]
    base=np.median([r['y1'] for r in R if r['ch'] in 'acenorsw'])
    xh=base-np.median([r['y0'] for r in R if r['ch'] in 'acenorsw'])
    W[w]=dict(base=base,xh=xh)
XH=np.median([v['xh'] for v in W.values()])
for w in W: W[w]['s']=XH/W[w]['xh']
caps=[(W[r['word']]['base']-r['y0'])*W[r['word']]['s'] for r in recs if r['ch'].isupper()]
CAP=np.median(caps); U=700.0/CAP           # font units per normalised px
# spacing from real gaps inside words
gaps=[]
for w in words:
    R=[r for r in recs if r['word']==w]
    for a,b in zip(R,R[1:]): gaps.append((b['x0']-a['x1'])*W[w]['s'])
SB=max(np.median(gaps)/2*U,24)
print('XH units',round(XH*U),'CAP',700,'SB',round(SB),'U',round(U,3))
glyphs={}   # name -> (bitmap uint8 ink=255, baseline_row, scale_units_per_px)
def pick(ch):
    C=[r for r in recs if r['ch']==ch]
    if len(C)>2:
        dims=np.array([[(r['x1']-r['x0'])*W[r['word']]['s'],(r['y1']-r['y0'])*W[r['word']]['s']] for r in C])
        med=np.median(dims,0); C=[C[int(np.argmin(((dims-med)**2).sum(1)))]]
    return C[0]
def crop(r):
    m=np.isin(lab[r['y0']:r['y1']+1, r['x0']:r['x1']+1], r['ids']).astype(np.uint8)*255
    s=W[r['word']]['s']
    if abs(s-1)>1e-3:
        m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR); m=(m>127).astype(np.uint8)*255
    base_row=(W[r['word']]['base']-r['y0'])*s
    return m,base_row
for ch in sorted(set(''.join(words))):
    m,b=crop(pick(ch)); glyphs[ch]=(m,b,U)
# --- digits (lining, height = cap height)
du=np.load('font/digits.npy',allow_pickle=True)   # order 9,0,1..8
dmap={'9':du[0],'0':du[1]}; dmap.update({str(i):du[i+1] for i in range(1,9)})
DH=np.median([c.shape[0] for c in dmap.values()]); UD=700.0/DH
for k,c in dmap.items():
    c=(c>127).astype(np.uint8)*255
    # fill pinholes
    inv=255-c; n,l,st,_=cv2.connectedComponentsWithStats(inv,4)
    for i in range(1,n):
        if st[i,4]<60: c[l==i]=255
    glyphs[k]=(c,c.shape[0],UD)
# --- derived glyphs
def rot180(name,newname,shift_to=None):
    m,b,u=glyphs[name]; r=m[::-1,::-1].copy()
    # original y (units, up) = (b-row)*u ; after flip row' = H-1-row
    H=m.shape[0]
    if shift_to is None: nb=H-1-b+ (2*b-H+1)  # keep same vertical span => baseline row maps symmetric
    glyphs[newname]=(r,None,u,name)
def put(newname,m,base_row,u): glyphs[newname]=(m,base_row,u)
# u: n rotated about its own box, baseline kept so box spans same rows
m,b,u=glyphs['n']; put('u',m[::-1,::-1].copy(),m.shape[0]-1-(m.shape[0]-1-b),u) if False else None
H=m.shape[0]; r=m[::-1,::-1].copy()
# original bottom row = H-1 at y=(b-(H-1)); keep bottom at same y: new baseline row b' with b'-(H-1)= b-(H-1) => b'=b
put('u',r,b,u)
# p from d, q from b: rotated, bowl (x-height zone) moved onto baseline
for src,dst in [('d','p'),('b','q')]:
    m,b,u=glyphs[src]; H=m.shape[0]; r=m[::-1,::-1].copy()
    # in rotated bitmap, original row y0 -> H-1-y0. original x-height line row = b-XH ; want it at baseline
    put(dst,r,H-1-(b-XH),u)
# l from h: keep columns of the ascender stem
m,b,u=glyphs['h']; asc_rows=m[:int(b-XH*1.08)]
cols=np.where(asc_rows.max(0)>0)[0]; c0,c1=cols.min(),cols.max()
put('l',m[:,c0:c1+2].copy(),b,u)
# m from two n's overlapped at the shared stem
m,b,u=glyphs['n']; row=m[int(b-XH*0.45)]
runs=np.flatnonzero(np.diff(np.r_[0,(row>0).astype(int),0]))
starts=runs[0::2]; d=starts[-1]-starts[0]
mm=np.zeros((m.shape[0],m.shape[1]+d),np.uint8); mm[:,:m.shape[1]]=m; mm[:,d:]|=m
put('m',mm,b,u)
# punctuation from the i-dot
r=pick('i'); full=np.isin(lab[r['y0']:r['y1']+1,r['x0']:r['x1']+1],r['ids']).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(full,8); top=min(range(1,n),key=lambda i:st[i,1])
x,y,w,h=st[top,:4]; dot=(l[y:y+h,x:x+w]==top).astype(np.uint8)*255
dot=cv2.resize(dot,None,fx=W[r['word']]['s'],fy=W[r['word']]['s']); dot=(dot>127).astype(np.uint8)*255
put('period',dot,dot.shape[0],U)
dh=dot.shape[0]; col=np.zeros((int(XH),dot.shape[1]),np.uint8); col[-dh:]=dot; col[:dh]=dot
put('colon',col,col.shape[0],U)
stem=int(np.diff(runs[:2])[0]) if len(runs)>=2 else 20
hy=np.zeros((int(stem*0.75),int(XH*0.42)),np.uint8)+255
put('hyphen',hy,int(XH*0.52)+hy.shape[0],U)
