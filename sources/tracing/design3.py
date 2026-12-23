# symbols
S3={}
cap=CAP; mid=XH*0.5
def ring_stroke(c,cx,cy,rx,ry,t,t_side=None):
    cv2.ellipse(c,(int(cx),Y(cy)),(int(rx),int(ry)),0,0,360,255,-1)
    ts=t if t_side is None else t_side
    cv2.ellipse(c,(int(cx),Y(cy)),(int(rx-ts),int(ry-t)),0,0,360,0,-1); return c
S3['dollar']=trim(roughen(stroke(widen(C('S').copy(),C('S').shape[1]),(C('S').shape[1]//2,-34),(C('S').shape[1]//2,CAP+30),18,18),0.5)|widen(C('S'),C('S').shape[1]))
o_s=sc(cv('o'),0.5); pc=blank(300); pc=place(pc,o_s,0,CAP*0.55); pc=place(pc,o_s,150,0); pc=stroke(pc,(40,0),(200,CAP),20,20)
S3['percent']=trim(roughen(pc,0.4))
# ampersand: small loop on top, bigger bowl, diagonal leg
am=blank(320)
am=ring_stroke(am,108,CAP*0.76,54,72,24,30)
am=ring_stroke(am,100,CAP*0.27,86,94,26,42)
am[Y(CAP*0.42):Y(CAP*0.08),150:]=0
am=stroke(am,(70,CAP*0.62),(210,10),56,60); am=serif_bar(am,214,0,60,18)
am=stroke(am,(150,CAP*0.40),(230,CAP*0.40),20,20)
S3['ampersand']=trim(roughen(am,0.6))
lt=blank(220); lt=stroke(lt,(170,mid+80),(30,mid),24,24); lt=stroke(lt,(30,mid),(170,mid-80),24,24); S3['less']=trim(roughen(lt,0.4)); S3['greater']=flipH(S3['less'])
at=blank(420); at=ring_stroke(at,200,CAP*0.42,185,200,22); at=place(at,sc(cv('a'),0.62),130,CAP*0.16); S3['at']=trim(roughen(at,0.4))
ac=blank(220); ac=stroke(ac,(30,CAP*0.55),(105,CAP-6),20,30); ac=stroke(ac,(105,CAP-6),(180,CAP*0.55),30,20); S3['asciicircum']=trim(roughen(ac,0.4))
br=blank(80); br=hbar(br,30,54,-110,CAP+60); S3['bar']=trim(roughen(br,0.4))
tl=blank(260); xs=np.linspace(-90,90,50); pts=[(130+x,mid-26*np.sin(x/90*np.pi)) for x in xs]
for p,q in zip(pts,pts[1:]): tl=stroke(tl,p,q,26,26)
S3['asciitilde']=trim(roughen(tl,0.4))
c_=cv('c'); cw=c_.shape[1]; ce=widen(c_.copy(),cw); ce=stroke(ce,(cw*0.55,-40),(cw*0.55,XH+40),18,18); S3['cent']=trim(roughen(ce,0.4)|widen(c_,cw))
f_=NEW['f']; lb=place(blank(f_.shape[1]+120),f_,20)
fx0,fx1=stem_x(lb,XH*0.5); lb=hbar(lb,8,fx1+120,0,30); lb=hbar(lb,fx0-34,fx1+44,CAP*0.40,CAP*0.40+24)
lb=hbar(lb,8,30,0,70)
S3['sterling']=trim(roughen(lb,0.5))
Yy=NEW['Y']; yw=Yy.shape[1]; yy=widen(Yy.copy(),yw); yy=hbar(yy,yw*0.22,yw*0.78,CAP*0.30,CAP*0.30+20); yy=hbar(yy,yw*0.22,yw*0.78,CAP*0.44,CAP*0.44+20)
S3['yen']=trim(roughen(yy,0.4))
Ss=sc(C('S'),0.62); sw=Ss.shape[1]; se=blank(sw+10); se=place(se,Ss,0,CAP*0.40); se=place(se,Ss,0,-CAP*0.06); S3['section']=trim(se)
def circled(g,f=0.52):
    c=blank(420); c=ring_stroke(c,200,CAP*0.5,190,200,20); s=sc(NEW[g] if g in NEW else cv(g),f); h=np.where(s.max(1)>0)[0]
    c=place(c,s,200-s.shape[1]//2,CAP*0.5-(TOP-h.max()+TOP-h.min())/2+ (TOP-h.max())*0 ); return trim(roughen(c,0.4))
cc=circled('C'); S3['copyright']=cc; S3['registered']=circled('R')
dg=blank(160); dg=ring_stroke(dg,80,CAP-46,46,46,18); S3['degree']=trim(roughen(dg,0.4))
pi=blank(260); pi=hbar(pi,110,132,-60,CAP); pi=hbar(pi,170,192,-60,CAP); pi=hbar(pi,70,200,CAP-24,CAP)
cv2.ellipse(pi,(110,Y(CAP*0.70)),(78,int(CAP*0.30)),0,90,270,255,-1); S3['paragraph']=trim(roughen(pi,0.5))
mu=blank(220); mu=stroke(mu,(50,mid+70),(170,mid-70),22,22); mu=stroke(mu,(170,mid+70),(50,mid-70),22,22); S3['multiply']=trim(roughen(mu,0.4))
dv=blank(220); dv=hbar(dv,30,190,mid-12,mid+12); dv=disk(dv,110,mid+58,20); dv=disk(dv,110,mid-58,20); S3['divide']=trim(roughen(dv,0.4))
Cc=NEW['C']; ew=Cc.shape[1]; eu=np.hstack([np.zeros((HH,30),np.uint8),Cc]); eu=hbar(eu,0,ew*0.86,CAP*0.56,CAP*0.56+22); eu=hbar(eu,0,ew*0.8,CAP*0.38,CAP*0.38+22)
S3['Euro']=trim(roughen(eu,0.4))
tm=blank(420); tm=place(tm,sc(NEW['T'],0.42),0,CAP*0.58); tm=place(tm,sc(cv('M'),0.42),int(NEW['T'].shape[1]*0.42)+10,CAP*0.58); S3['trademark']=trim(tm)
mn=blank(220); mn=hbar(mn,20,200,mid-13,mid+13); S3['minus']=trim(roughen(mn,0.4))
nb=blank(320); nb=stroke(nb,(110,-10),(150,CAP-10),22,22); nb=stroke(nb,(190,-10),(230,CAP-10),22,22)
nb=hbar(nb,70,280,CAP*0.62,CAP*0.62+22); nb=hbar(nb,50,260,CAP*0.30,CAP*0.30+22); S3['numbersign']=trim(roughen(nb,0.4))
ast=blank(220)
for ang in [90,90+72,90+144,90+216,90+288]:
    t=np.radians(ang); ast=stroke(ast,(110,CAP*0.74),(110+62*np.cos(t),CAP*0.74+62*np.sin(t)),10,30)
S3['asterisk']=trim(roughen(ast,0.5))
bl=blank(160); bl=hbar(bl,40,66,-90,CAP+40); bl=hbar(bl,40,120,CAP+16,CAP+40); bl=hbar(bl,40,120,-90,-66); S3['bracketleft']=trim(roughen(bl,0.4)); S3['bracketright']=flipH(S3['bracketleft'])
bs=blank(200); bs=stroke(bs,(30,CAP+12),(150,-50),26,26); S3['backslash']=trim(roughen(bs,0.5))
us=blank(260); us=hbar(us,10,240,-80,-56); S3['underscore']=trim(roughen(us,0.4))
pl_=NEW['parenleft']; S3['braceleft']=None
bc=blank(200); my=CAP*0.40
cv2.ellipse(bc,(110,Y(my+120)),(40,120),0,180,270,255,-1) if False else None
bc=stroke(bc,(130,CAP+40),(100,CAP+10),16,22); bc=stroke(bc,(100,CAP+10),(96,my+40),24,24); bc=stroke(bc,(96,my+40),(66,my),24,14)
bc=stroke(bc,(66,my),(96,my-40),14,24); bc=stroke(bc,(96,my-40),(100,-60),24,24); bc=stroke(bc,(100,-60),(130,-90),22,16)
S3['braceleft']=trim(roughen(bc,0.5)); S3['braceright']=flipH(S3['braceleft'])
ex=NEW['exclam']; S3['exclamdown']=trim(flipH(flipV(ex,(XH+8)/2)))
qu=NEW['question']; S3['questiondown']=trim(flipH(flipV(qu,(XH+8)/2)))
def chev(n,flip=False):
    c=blank(260); xo=0
    for k in range(n):
        x=40+k*62; c=stroke(c,(x+58,mid+52),(x,mid),12,26); c=stroke(c,(x,mid),(x+58,mid-52),26,12)
    c=trim(roughen(c,0.4)); return flipH(c) if flip else c
S3['guilsinglleft']=chev(1); S3['guilsinglright']=chev(1,True); S3['guillemetleft']=chev(2); S3['guillemetright']=chev(2,True)
pd=blank(dot.shape[1]); pd=place(pd,dotc,0,mid-dh/2); S3['periodcentered']=trim(pd)
em=blank(520); em=hbar(em,10,500,mid-14,mid+12); S3['emdash']=trim(roughen(em,0.4))
bu=blank(140); bu=disk(bu,70,mid,36); S3['bullet']=trim(roughen(bu,0.4))
el=blank(dot.shape[1]*3+60); 
for k in range(3): el=place(el,dotc,k*(dot.shape[1]+24))
S3['ellipsis']=trim(el)
