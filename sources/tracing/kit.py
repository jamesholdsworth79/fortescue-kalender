import cv2,numpy as np
exec(open('font/base_glyphs.py').read())
TOP=440; BOT=160; HH=TOP+BOT
CAPP=int(round(CAP)); XHP=int(round(XH))
def cv(g):
    m,b,u=glyphs[g][:3]
    if u!=U: m=cv2.resize(m,None,fx=u/U,fy=u/U); m=(m>127).astype(np.uint8)*255; b=b*u/U
    c=np.zeros((HH,m.shape[1]),np.uint8); y0=int(round(TOP-b))
    c[y0:y0+m.shape[0]]=m
    return c
def Y(y): return int(round(TOP-y))          # font-up px -> canvas row
def blank(w): return np.zeros((HH,int(w)),np.uint8)
def trim(c):
    cols=np.where(c.max(0)>0)[0]; return c[:,cols.min():cols.max()+1] if len(cols) else c
def place(dst,src,dx,dy=0):
    """paste src onto dst at column dx, shifted up by dy (font px)"""
    sh=-int(round(dy)); h,w=src.shape
    s=np.roll(src,sh,axis=0)
    if sh>0: s[:sh]=0
    elif sh<0: s[sh:]=0
    x0=max(0,dx); x1=min(dst.shape[1],dx+w)
    if x1>x0: dst[:,x0:x1]|=s[:,x0-dx:x1-dx]
    return dst
def widen(c,w):
    out=np.zeros((HH,max(c.shape[1],w)),np.uint8); out[:,:c.shape[1]]=c; return out
def ins_rows(c,y,n):   # y font-up px; insert n copies of that row (stretch)
    r=Y(y); n=int(n)
    if n>=0: out=np.vstack([c[:r+1],np.repeat(c[r:r+1],n,0),c[r+1:]]); return out[n:] # keep baseline: grow upward
    else: out=np.vstack([c[:r+n],c[r:]]); return np.vstack([np.zeros((-n,c.shape[1]),np.uint8),out])
def ins_rows_down(c,y,n):  # grow downward (for descenders)
    r=Y(y); out=np.vstack([c[:r],np.repeat(c[r:r+1],int(n),0),c[r:]]); return out[:HH]
def del_rows(c,y0,y1): # remove font-px band [y0,y1), close gap downward-anchored (stuff above moves down)
    r0,r1=Y(y1),Y(y0); out=np.vstack([np.zeros((r1-r0,c.shape[1]),np.uint8),c[:r0],c[r1:]]); return out
def ins_cols(c,x,n):
    n=int(n); return np.hstack([c[:,:x+1],np.repeat(c[:,x:x+1],n,1),c[:,x+1:]]) if n>0 else np.hstack([c[:,:x+n],c[:,x:]])
def flipH(c): return c[:,::-1].copy()
def flipV(c,about):   # mirror around font-y 'about'
    r=Y(about); out=np.zeros_like(c)
    for i in range(HH):
        j=2*r-i
        if 0<=j<HH: out[i]=c[j]
    return out
def rot180(c,about): return flipH(flipV(c,about))
def band(c,y0,y1): # keep only rows with font y in [y0,y1)
    r0=max(0,min(HH,Y(y1))); r1=max(0,min(HH,Y(y0)))
    out=np.zeros_like(c); out[r0:r1]=c[r0:r1]; return out
def cols(c,x0,x1): return c[:,max(0,x0):x1].copy()
def poly(c,pts):
    p=np.array([[x,Y(y)] for x,y in pts],np.int32); cv2.fillPoly(c,[p],255,cv2.LINE_8); return c
def stroke(c,p0,p1,w0,w1=None):
    if w1 is None: w1=w0
    (x0,y0),(x1,y1)=p0,p1; dx,dy=x1-x0,y1-y0; L=np.hypot(dx,dy); nx,ny=-dy/L,dx/L
    return poly(c,[(x0+nx*w0/2,y0+ny*w0/2),(x1+nx*w1/2,y1+ny*w1/2),(x1-nx*w1/2,y1-ny*w1/2),(x0-nx*w0/2,y0-ny*w0/2)])
def hbar(c,x0,x1,y0,y1): return poly(c,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def disk(c,x,y,r): cv2.circle(c,(int(x),Y(y)),int(r),255,-1); return c
rng=np.random.default_rng(7)
def roughen(c,amp=0.9):
    h,w=c.shape
    fx=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),6); fy=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),6)
    fx*=amp/ (fx.std()+1e-6); fy*=amp/(fy.std()+1e-6)
    gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    r=cv2.remap(c.astype(np.float32),gx+fx,gy+fy,cv2.INTER_LINEAR)
    r=cv2.GaussianBlur(r,(0,0),1.2); return (r>127).astype(np.uint8)*255
def runs(row):
    d=np.flatnonzero(np.diff(np.r_[0,(row>0).astype(int),0])); return list(zip(d[0::2],d[1::2]))
def show(items,path,lines=True):
    tiles=[]
    for c in items:
        t=cv2.cvtColor(255-c,cv2.COLOR_GRAY2BGR)
        if lines:
            for y,col in [(0,(0,0,255)),(XH,(0,160,0)),(CAP,(255,0,0))]: cv2.line(t,(0,Y(y)),(t.shape[1],Y(y)),col,1)
        tiles.append(cv2.copyMakeBorder(t,0,0,10,10,cv2.BORDER_CONSTANT,value=(255,255,255)))
    cv2.imwrite(path,np.hstack(tiles))
def grid(c,path,step=20):
    t=cv2.cvtColor(255-c,cv2.COLOR_GRAY2BGR); t=cv2.resize(t,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST)
    for x in range(0,c.shape[1],step): cv2.line(t,(2*x,0),(2*x,t.shape[0]),(255,200,150) if x%100 else (255,0,0),1); cv2.putText(t,str(x),(2*x+2,12),0,0.35,(255,0,0),1) if x%100==0 else None
    for y in range(-140,420,step): cv2.line(t,(0,2*Y(y)),(t.shape[1],2*Y(y)),(150,220,150) if y%100 else (0,150,0),1); cv2.putText(t,str(y),(2,2*Y(y)-2),0,0.35,(0,120,0),1) if y%100==0 else None
    cv2.imwrite(path,t)
