# requires kit.py loaded
NEW={}
SW=50; SWC=64; HL=28            # lowercase stem, cap stem, hairline
def stem_x(c,y):                # first run at font y
    r=runs(c[Y(y)]); return r[0] if r else None
def serif_bar(c,xc,y,w,h=16,up=True):   # small slab serif centred at xc, sitting on y (bottom) or hanging (top)
    return hbar(c,xc-w/2,xc+w/2,y,y+h) if up else hbar(c,xc-w/2,xc+w/2,y-h,y)
n=cv('n'); i_=cv('i'); t=cv('t'); r_=cv('r'); g=cv('g'); l=cv('l'); w_=cv('w'); h_=cv('h')
ASC=np.median([CAP*0+v for v in [ (TOP-np.where(cv(ch).max(1)>0)[0].min()) for ch in 'bdhl']])
# ---- f: l stem (top serif removed) + smooth shoulder + r's hook + crossbar
lx0,lx1=stem_x(l,XH*0.5)
rx0,rx1=stem_x(r_,XH*0.5)
f=widen(band(l,-200,ASC-70),400)
ear=band(cols(r_,rx1+22,r_.shape[1]),XH*0.55,XH+40)
f=place(f,ear,lx1+22,ASC-XH-4)
sc_=(lx0+lx1)/2; P0=np.array([sc_,ASC-110]); P1=np.array([sc_+6,ASC-12]); P2=np.array([lx1+28,ASC-24])
pts=[(1-t)**2*P0+2*(1-t)*t*P1+t**2*P2 for t in np.linspace(0,1,30)]
ws=np.linspace(lx1-lx0,22,30)
for k in range(29): f=stroke(f,tuple(pts[k]),tuple(pts[k+1]),ws[k],ws[k+1])
f=roughen(f,0.6)
fb=blank(400); fb=hbar(fb,lx0-36,lx1+44,XH-30,XH-2); fb=roughen(fb)
f|=fb
NEW['f']=trim(f)
# ---- j: i top (dot+stem, no foot) + stem down + g's hook
ix0,ix1=stem_x(i_,XH*0.5)
up=band(i_,30,400)
gx=runs(g[Y(-8)]); gx0,gx1=gx[-1]
hook=band(g,-200,-4)
j=blank(400)
shift=160
j=place(j,up,shift)
j=hbar(j,shift+ix0,shift+ix1,-12,34)
j=place(j,hook,shift+ix0-gx0)
NEW['j']=trim(j)
# ---- v: right half of w
v=cols(w_,108,w_.shape[1])
nl,lab_,st_,_=cv2.connectedComponentsWithStats(v,8)
keep=np.argmax(st_[1:,4])+1; v=np.where(lab_==keep,255,0).astype(np.uint8)
NEW['v']=trim(v)
# ---- k: l stem + drawn arms
k=widen(l.copy(),l.shape[1]+140)
sx0,sx1=lx0,lx1
k=stroke(k,(sx1-6,XH*0.36),(sx1+80,XH-8),20,24)          # thin upper arm
k=serif_bar(k,sx1+86,XH-16,52,16,up=True)
k=stroke(k,(sx1+12,XH*0.52),(sx1+96,14),SW*0.95,SW)        # thick leg
k=serif_bar(k,sx1+104,0,64,17,up=True)
NEW['k']=trim(roughen(k))
# ---- x
x=blank(300); a0,a1=20,190
x=stroke(x,(a0+20,XH-10),(a1-22,10),SW,SW)
x=stroke(x,(a1-18,XH-10),(a0+18,10),20,22)
for xc,y,u in [(a0+22,XH-16,True),(a1-20,XH-16,True),(a0+18,0,True),(a1-20,0,True)]: x=serif_bar(x,xc,y,54,16,up=u)
NEW['x']=trim(roughen(x))
# ---- y: v with a descender tail
y_=blank(400); vv=NEW['v']; y_=place(y_,vv,40)
vb=runs(vv[Y(6)]); bx=40+(vb[0][0]+vb[-1][1])//2
y_=stroke(y_,(bx+6,16),(bx-30,-52),34,26)
y_=disk(y_,bx-40,-58,21)
NEW['y']=trim(roughen(y_,0.7))
# ---- z
z=blank(260); z0,z1=20,170
z=hbar(z,z0,z1,XH-30,XH); z=hbar(z,z0,z0+22,XH-60,XH)
z=stroke(z,(z1-24,XH-26),(z0+24,26),SW+6,SW+6)
z=hbar(z,z0,z1,0,30); z=hbar(z,z1-22,z1,0,62)
NEW['z']=trim(roughen(z))
# ================= CAPITALS =================
F=cv('F'); D=cv('D'); M=cv('M'); o=cv('o'); c_=cv('c')
fs0,fs1=stem_x(F,CAP*0.5); fc=(fs0+fs1)//2
left=cols(F,0,fc); I=np.hstack([left,flipH(left)]); NEW['I']=I
Iw=I.shape[1]; is0,is1=stem_x(I,CAP*0.5)
topband=band(F,CAP-50,500); arm=cols(topband,fs1-6,F.shape[1])      # top arm with dropped serif
mid_y=(CAP+0)/2
botarm=flipV(arm,(CAP+8)/2)
# E
E=widen(F.copy(),F.shape[1]+20); E=place(E,botarm,fs1-6); NEW['E']=trim(E)
# L
L=widen(I.copy(),Iw+140); L=place(L,botarm,is1-6); NEW['L']=trim(L)
# T
rh=np.zeros((HH,F.shape[1]-fc),np.uint8)
rh|=cols(band(F,CAP-50,500),fc,F.shape[1])
rI=cols(band(I,0,CAP-45),Iw//2,Iw); rh[:,:rI.shape[1]]|=rI
T=np.hstack([flipH(rh),rh]); NEW['T']=trim(T)
# H
H=blank(Iw*2+90); H=place(H,I,0); H=place(H,I,Iw+90); H=hbar(H,is1-4,Iw+90+is0+4,CAP*0.47,CAP*0.47+26)
NEW['H']=trim(roughen(H,0.6))
# N  (M's thin left stem, thick diagonal, rotated thin stem on the right)
ms0,ms1=stem_x(M,CAP*0.45); Ml=cols(M,0,ms1+2)
N=blank(320); N=place(N,Ml,0)
Mr=flipH(flipV(Ml,CAP/2+4)); N=place(N,Mr,200)
N=stroke(N,(ms0+30,CAP-14),(200+Ml.shape[1]-ms1+4,16),58,58)
NEW['N']=trim(roughen(N,0.6))
# A
A=blank(320); W_=240; mx=W_/2
A=stroke(A,(30,14),(mx-4,CAP-6),24,26); A=stroke(A,(mx+2,CAP-4),(W_-34,14),62,62)
A=hbar(A,mx-16,mx+14,CAP-18,CAP)
A=hbar(A,62,W_-64,CAP*0.30,CAP*0.30+24)
A=serif_bar(A,30,0,66,18); A=serif_bar(A,W_-32,0,84,18)
NEW['A']=trim(roughen(A))
# V
V=blank(320); V=stroke(V,(40,CAP-10),(mx,10),62,58); V=stroke(V,(W_-38,CAP-10),(mx+4,12),24,24)
V=serif_bar(V,40,CAP,86,18,up=False); V=serif_bar(V,W_-38,CAP,66,18,up=False)
NEW['V']=trim(roughen(V))
# W
Wd=blank(420); w0=360
for (a,b,wt) in [(40,110,60),(160,110,24),(175,250,60),(w0-30,250,24)]:
    Wd=stroke(Wd,(a,CAP-10),(b,10),wt,wt*0.95)
Wd=serif_bar(Wd,40,CAP,84,18,up=False); Wd=serif_bar(Wd,168,CAP,70,18,up=False); Wd=serif_bar(Wd,w0-30,CAP,62,18,up=False)
NEW['W']=trim(roughen(Wd))
# X
X=blank(320); X=stroke(X,(42,CAP-12),(W_-42,12),62,62); X=stroke(X,(W_-40,CAP-12),(40,12),24,24)
for xc,yv,u in [(40,CAP,False),(W_-40,CAP,False),(38,0,True),(W_-40,0,True)]: X=serif_bar(X,xc,yv,80,18,up=u)
NEW['X']=trim(roughen(X))
# Y
Yg=blank(320); jy=CAP*0.44
Yg=stroke(Yg,(40,CAP-10),(mx+4,jy),62,60); Yg=stroke(Yg,(W_-40,CAP-10),(mx,jy),24,26)
Yg=serif_bar(Yg,40,CAP,86,18,up=False); Yg=serif_bar(Yg,W_-40,CAP,66,18,up=False)
Yg=roughen(Yg); stemlow=band(I,0,jy+20); Yg=place(Yg,stemlow,int(mx+2-Iw/2))
NEW['Y']=trim(Yg)
# K
K=widen(I.copy(),Iw+200)
K=stroke(K,(is1-4,CAP*0.36),(is1+118,CAP-14),24,26); K=serif_bar(K,is1+124,CAP,70,18,up=False)
K=stroke(K,(is1+14,CAP*0.56),(is1+130,14),62,62); K=serif_bar(K,is1+138,0,84,18)
NEW['K']=trim(roughen(K,0.7))
# Z
Z=blank(300); z0,z1=22,206
Z=hbar(Z,z0,z1,CAP-30,CAP); Z=hbar(Z,z0,z0+24,CAP-74,CAP)
Z=stroke(Z,(z1-28,CAP-26),(z0+28,26),66,66)
Z=hbar(Z,z0,z1,0,32); Z=hbar(Z,z1-24,z1,0,78)
NEW['Z']=trim(roughen(Z))
# O, C (lowercase curves stretched through their straight middles: stroke weights preserved)
def capify(c,ymid,extra_w,xcol=None):
    s=ins_rows(c,ymid,int(round(CAP-XH)))
    xc=s.shape[1]//2 if xcol is None else xcol
    return ins_cols(s,xc,extra_w)
O=capify(o,XH*0.5,24); NEW['O']=trim(O)
C=capify(c_,XH*0.5,12,xcol=None); NEW['C']=trim(C)
cw=NEW['C'].shape[1]
G=widen(NEW['C'].copy(),cw+10); G=hbar(G,cw-48,cw+2,4,CAP*0.47); G=hbar(G,cw-76,cw+8,CAP*0.47-16,CAP*0.47+4)
NEW['G']=trim(roughen(G,0.6))
Q=widen(NEW['O'].copy(),NEW['O'].shape[1]+40); qm=NEW['O'].shape[1]//2
Q=stroke(Q,(qm+4,26),(qm+64,-46),44,20); NEW['Q']=trim(roughen(Q,0.6))
u_=cv('u'); Ug=capify(u_,XH*0.6,18); NEW['U']=trim(Ug)
# J from U
J=NEW['U'].copy(); jc=J.shape[1]//2; ux0,ux1=stem_x(J,CAP*0.6)
J[:Y(CAP*0.30),:jc]=0; J=disk(J,(ux0+ux1)/2,CAP*0.30,31); NEW['J']=trim(roughen(J,0.5))
# P, B, R from D
ds0,ds1=stem_x(D,CAP*0.5)
def squash(img,h,ycut=None):
    d=int(CAP-h); ycut=int(CAP/2-d/2) if ycut is None else ycut
    return del_rows(img,ycut,ycut+d)
Hup=int(CAP*0.58); Pup=place(blank(D.shape[1]),squash(D,Hup),0,CAP-Hup)
Pup[Y(CAP-Hup+36):Y(CAP-Hup-30), :ds0]=0       # drop the old foot flare
Plow=band(cols(I,0,Iw),0,CAP-Hup+30); P=place(Pup.copy(),Plow,int(ds0-is0))
NEW['P']=trim(P)
Rg=widen(P.copy(),P.shape[1]+160); pw=P.shape[1]
Rg=stroke(Rg,(ds1+58,CAP-Hup+12),(pw-2,16),58,60); Rg=serif_bar(Rg,pw+8,0,80,18)
NEW['R']=trim(roughen(Rg,0.6))
Hu=int(CAP*0.48); Hl=int(CAP*0.55)
Bu=place(blank(D.shape[1]),squash(D,Hu),0,CAP-Hu)
Bl=squash(D,Hl); Bl=ins_cols(Bl,ds1+20,12); Bu=widen(Bu,Bl.shape[1])
B=Bu|Bl
B[Y(Hl+30):Y(CAP-Hu-40), :ds0]=0
NEW['B']=trim(B)
# ================= GERMAN & PUNCTUATION =================
DOT=place(blank(dot.shape[1]),dot,0,0) if False else None
dotc=blank(dot.shape[1]); dh=dot.shape[0]; dotc[TOP-dh:TOP]=dot      # dot sitting on baseline
dw=dot.shape[1]
def add_dots(c,ybase,gap=None):
    w=c.shape[1]; gap=gap or max(18,int(w*0.16)); out=c.copy()
    xm=w//2; out=place(out,dotc,xm-gap//2-dw,ybase); out=place(out,dotc,xm+gap//2,ybase); return out
for src,dst in [('a','adieresis'),('o','odieresis'),('u','udieresis')]:
    NEW[dst]=add_dots(cv(src),XH+34)
for src,dst in [('A','Adieresis'),('O','Odieresis'),('U','Udieresis')]:
    NEW[dst]=add_dots(NEW[src],CAP+14)
# ß: lowercase l stem + the bowls of B
Bc=NEW['B']; bs0,bs1=stem_x(Bc,CAP*0.5); right=cols(Bc,bs1-8,Bc.shape[1])
right=cv2.resize(right,(int(right.shape[1]*0.86),HH)); right=(right>127).astype(np.uint8)*255
ss=widen(l.copy(),l.shape[1]+right.shape[1]+10); ss=place(ss,right,lx1-8)
ss[Y(44):Y(0)+4, lx1+2:lx1+52]=0      # open the bottom so it doesn't read as B
NEW['germandbls']=trim(ss)
# punctuation
NEW['period']=dotc.copy()
cm=blank(dw+30); cm=place(cm,dotc,4); cm=stroke(cm,(4+dw*0.62,dh*0.35),(4+dw*0.12,-52),dw*0.62,7); NEW['comma']=trim(roughen(cm,0.5))
NEW['colon']=trim(place(dotc.copy(),dotc,0,XH-dh))
NEW['semicolon']=trim(place(NEW['comma'].copy(),dotc,int(4-0) if False else 0,XH-dh)) if False else None
sc=widen(NEW['comma'].copy(),NEW['comma'].shape[1]); sc=place(sc,dotc,0,XH-dh); NEW['semicolon']=trim(sc)
ex=blank(dw+20); cx=10+dw/2
ex=poly(ex,[(cx-24,CAP),(cx+24,CAP),(cx+9,CAP*0.27),(cx-9,CAP*0.27)]); ex=roughen(ex,0.7); ex=place(ex,dotc,10)
NEW['exclam']=trim(ex)
# question mark: modulated arc + short stem + dot
q=blank(240); qx,qy=95,CAP*0.70; R1=78
ring=blank(240); cv2.ellipse(ring,(qx,Y(qy)),(R1,int(R1*1.05)),0,0,360,255,-1)
cv2.ellipse(ring,(qx-12,Y(qy-4)),(R1-46,int(R1*1.05)-26),0,0,360,0,-1)
ring[Y(qy-8):,:qx]=0                      # open the lower-left
q|=ring; q=disk(q,qx-R1+20,qy-6,22)
q=hbar(q,qx-14,qx+14,CAP*0.27,qy-R1*0.9); q=roughen(q,0.7)
q=place(q,dotc,int(qx-dw/2))
NEW['question']=trim(q)
# quotes
qs=blank(dw+30); qs=place(qs,NEW['comma'],0,CAP-dh+4); NEW['quoteright']=trim(qs)
NEW['quotesingle']=trim(NEW['quoteright'])
ql=rot180(NEW['comma'],0); ql=place(blank(ql.shape[1]),ql,0,CAP-dh+4-0) if False else None
cm_=NEW['comma']; ql=flipH(flipV(cm_,(dh)/2)); qsl=blank(cm_.shape[1]); qsl=place(qsl,ql,0,CAP-dh-2); NEW['quoteleft']=trim(qsl)
def pair(g,gap=8):
    a=NEW[g]; out=blank(a.shape[1]*2+gap); out=place(out,a,0); out=place(out,a,a.shape[1]+gap); return trim(out)
NEW['quotedblright']=pair('quoteright'); NEW['quotedblleft']=pair('quoteleft'); NEW['quotedbl']=pair('quotesingle')
NEW['quotesinglbase']=trim(NEW['comma'].copy()); NEW['quotedblbase']=pair('comma')
# parentheses from the halves of o, stretched
pl=blank(200); pc=(150,CAP*0.40)
cv2.ellipse(pl,(int(pc[0]),Y(pc[1])),(120,250),0,0,360,255,-1)
cv2.ellipse(pl,(int(pc[0])+30,Y(pc[1])),(108,268),0,0,360,0,-1)
pl[:,int(pc[0]):]=0; pl[:Y(CAP+46)]=0; pl[Y(-86):]=0
pl=roughen(pl,0.7)
NEW['parenleft']=trim(pl); NEW['parenright']=trim(flipH(pl))
sl=blank(200); sl=stroke(sl,(30,-50),(150,CAP+12),26,26); NEW['slash']=trim(roughen(sl,0.6))
pls=blank(200); pls=hbar(pls,20,170,XH*0.5-13,XH*0.5+13); pls=hbar(pls,82,108,XH*0.5-75,XH*0.5+75); NEW['plus']=trim(roughen(pls,0.6))
eq=blank(200); eq=hbar(eq,20,170,XH*0.5+16,XH*0.5+40); eq=hbar(eq,20,170,XH*0.5-40,XH*0.5-16); NEW['equal']=trim(roughen(eq,0.6))
en=blank(200); en=hbar(en,10,170,XH*0.5-14,XH*0.5+12); NEW['endash']=trim(roughen(en,0.6))
show([NEW[k] for k in ['R','adieresis','odieresis','udieresis','Adieresis','Odieresis','Udieresis','germandbls']],'font/de.png')
show([NEW[k] for k in ['period','comma','colon','semicolon','exclam','question','quoteright','quoteleft','quotedblbase','quotedblleft','parenleft','parenright','slash','plus','equal','endash']],'font/punct.png')
