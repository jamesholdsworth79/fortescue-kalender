# special letters and symbols for GF Latin Core
X2={}
def C(g): return NEW[g] if g in NEW else cv(g)
def sc(c,f):   # scale a glyph canvas about the baseline
    m=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); m=(m>127).astype(np.uint8)*255
    out=np.zeros((HH,m.shape[1]),np.uint8); base=int(round(TOP*f))
    src0=max(0,base-TOP); dst0=max(0,TOP-base); h=min(m.shape[0]-src0,HH-dst0); out[dst0:dst0+h]=m[src0:src0+h]; return out
def ink_x(c,y0,y1):
    b=band(c,y0,y1); xs=np.where(b.max(0)>0)[0]; return (xs.min(),xs.max()) if len(xs) else (0,c.shape[1]-1)
i_=cv('i'); X2['idotless']=trim(band(i_,-200,XH+24))
X2['jdotless']=trim(band(NEW['j'],-300,XH+24))
# Æ
E_=NEW['E']; ae=blank(E_.shape[1]+260); off=150
ae=place(ae,E_,off); es0,es1=stem_x(E_,CAP*0.5)
ae=stroke(ae,(34,14),(off+es0+10,CAP-8),24,26); ae=hbar(ae,70,off+es0+4,CAP*0.30,CAP*0.30+24)
ae=serif_bar(ae,32,0,66,18); X2['AE']=trim(roughen(ae,0.6))
# æ œ
a_=cv('a'); e_=cv('e'); o_=cv('o')
ae2=blank(a_.shape[1]+e_.shape[1]); ae2=place(ae2,a_,0); ae2=place(ae2,e_,a_.shape[1]-38); X2['ae']=trim(ae2)
oe2=blank(o_.shape[1]+e_.shape[1]); oe2=place(oe2,o_,0); oe2=place(oe2,e_,o_.shape[1]-30); X2['oe']=trim(oe2)
# Œ
O_=NEW['O']; om=O_.shape[1]//2+4; oe=blank(om+E_.shape[1]+10); oe=place(oe,cols(O_,0,om),0)
oe=place(oe,band(E_,0,500),om-es0-20); X2['OE']=trim(oe)
# Ø ø
def slashed(c,y0,y1,w=22):
    out=widen(c.copy(),c.shape[1]+10); x0,x1=ink_x(c,y0,y1)
    out=stroke(out,(x0+4,y0-14),(x1-4,y1+14),w,w); return trim(roughen(out,0.5))
X2['Oslash']=slashed(O_,0,CAP); X2['oslash']=slashed(o_,0,XH)
# Ð / Đ  đ  Ħ ħ
D_=cv('D'); ds0,ds1=stem_x(D_,CAP*0.5)
Dc=widen(D_.copy(),D_.shape[1]+30); Dc=np.hstack([np.zeros((HH,24),np.uint8),Dc])
Dc=hbar(Dc,ds0+24-28,ds1+24+30,CAP*0.46,CAP*0.46+24); X2['Eth']=trim(roughen(Dc,0.5)); X2['Dcroat']=X2['Eth']
d_=cv('d'); dx0,dx1=ink_x(d_,XH+40,XH+120)
dd=widen(d_.copy(),d_.shape[1]+30); dd=hbar(dd,dx0-30,dx1+24,XH+50,XH+72); X2['dcroat']=trim(roughen(dd,0.5))
H_=NEW['H']; hs=runs(H_[Y(CAP*0.8)]); Hb=np.hstack([np.zeros((HH,16),np.uint8),H_,np.zeros((HH,16),np.uint8)])
Hb=hbar(Hb,hs[0][0]+16-16,hs[-1][1]+16+16,CAP*0.74,CAP*0.74+22); X2['Hbar']=trim(roughen(Hb,0.5))
h_=cv('h'); hx0,hx1=ink_x(h_,XH+40,XH+110); hb=np.hstack([np.zeros((HH,20),np.uint8),h_])
hb=hbar(hb,hx0+20-24,hx1+20+34,XH+52,XH+74); X2['hbar']=trim(roughen(hb,0.5))
# ð
eth=widen(o_.copy(),o_.shape[1]+10); ow=o_.shape[1]
eth=stroke(eth,(ow-26,XH-30),(ow*0.32,CAP-6),34,22); eth=stroke(eth,(ow*0.18,XH+86),(ow*0.92,XH+118),20,20)
X2['eth']=trim(roughen(eth,0.6))
# Þ þ
Ith=NEW['I']; Dth=squash(D_,int(CAP*0.52)); Dth=place(blank(D_.shape[1]),Dth,0,int(CAP*0.22))
Dth[:, :ds0]=0; Th=widen(Ith.copy(),max(Ith.shape[1],D_.shape[1]+40)); is_0,is_1=stem_x(Ith,CAP*0.5)
Th=place(Th,Dth,is_0-ds0); X2['Thorn']=trim(Th)
b_=cv('b'); p_=NEW.get('p',cv('p')) if False else cv('p')
bx0,bx1=stem_x(b_,XH+40); px0,px1=stem_x(p_,-40)
th=widen(b_.copy(),b_.shape[1]+20); th=place(th,band(p_,-300,-10),bx0-px0)
th=hbar(th,bx0,bx1,-14,6); X2['thorn']=trim(th)
# Ł ł
L_=NEW['L']; ls0,ls1=stem_x(L_,CAP*0.5); Ll=widen(L_.copy(),L_.shape[1]); Ll=np.hstack([np.zeros((HH,20),np.uint8),Ll])
Ll=stroke(Ll,(ls0+20-28,CAP*0.33),(ls1+20+34,CAP*0.58),24,24); X2['Lslash']=trim(roughen(Ll,0.5))
l_=cv('l'); lx0_,lx1_=stem_x(l_,XH); ll=np.hstack([np.zeros((HH,30),np.uint8),l_,np.zeros((HH,30),np.uint8)])
ll=stroke(ll,(lx0_+30-30,XH*0.55),(lx1_+30+30,XH*1.05),22,22); X2['lslash']=trim(roughen(ll,0.5))
# ẞ capital sharp s: cap stem + bowls of ß
gs=NEW['germandbls']; gx0,gx1=stem_x(gs,XH*0.5); rightpart=cols(gs,gx1-6,gs.shape[1])
Is=cols(NEW['I'],0,NEW['I'].shape[1]//2+34); Gd=widen(Is.copy(),Is.shape[1]+rightpart.shape[1]+20)
rp=band(ins_cols(rightpart,10,14),2,500); sx1=stem_x(Is,CAP*0.5)[1]
Gd=place(Gd,rp,sx1-8); Gd[Y(46):Y(0)+6, sx1+2:sx1+56]=0; X2['Germandbls']=trim(Gd)
# ª º
def ordinal(g):
    s=sc(C(g),0.58); out=place(blank(s.shape[1]),s,0,CAP*0.47); w=s.shape[1]
    out=hbar(out,2,w-2,CAP*0.36,CAP*0.36+18); return trim(roughen(out,0.4))
X2['ordfeminine']=ordinal('a'); X2['ordmasculine']=ordinal('o')
