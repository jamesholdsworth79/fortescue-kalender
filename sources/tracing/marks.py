# accent marks drawn centred at canvas column MX; lowercase sit above XH, ".case" sit above CAP
MX=150
MARKS={}      # name -> (canvas, anchor_name, anchor_y_px)
def mcanvas(): return blank(300)
GAP_LC,MH_LC=26,64; GAP_UC,MH_UC=20,48
def acute(b,mh,flip=False):
    c=mcanvas(); w=mh*0.78
    c=stroke(c,(MX-w/2,b+4),(MX+w/2-8,b+mh-10),9,30); c=disk(c,MX+w/2-10,b+mh-14,15)
    c=roughen(c,0.5); return flipH_about(c) if flip else c
def flipH_about(c): return c[:,::-1].copy()        # canvas symmetric about MX
def circ(b,mh,inv=False):
    c=mcanvas(); w=mh*0.72
    if not inv:
        c=stroke(c,(MX-w,b+4),(MX-2,b+mh-6),12,24); c=stroke(c,(MX-4,b+mh-6),(MX+w,b+4),30,14)
        c=hbar(c,MX-14,MX+12,b+mh-18,b+mh)
    else:
        c=stroke(c,(MX-w,b+mh-4),(MX-2,b+6),12,24); c=stroke(c,(MX-4,b+6),(MX+w,b+mh-4),30,14)
        c=hbar(c,MX-14,MX+12,b,b+18)
    return roughen(c,0.5)
def dots(b,n,scale=1.0):
    c=mcanvas(); d=cv2.resize(dot,None,fx=scale,fy=scale); d=(d>127).astype(np.uint8)*255; h,w=d.shape
    dc=blank(w); dc[TOP-h:TOP]=d
    if n==1: return place(c,dc,MX-w//2,b)
    gap=int(16*scale)+6
    c=place(c,dc,MX-gap//2-w,b); return place(c,dc,MX+gap//2,b)
def ring(b,mh):
    c=mcanvas(); r=int(mh*0.5); cv2.circle(c,(MX,Y(b+r)),r,255,-1); cv2.ellipse(c,(MX,Y(b+r)),(int(r*0.48),int(r*0.55)),0,0,360,0,-1); return roughen(c,0.4)
def tilde(b,mh):
    c=mcanvas(); W2=mh*0.95; xs=np.linspace(-W2,W2,60); amp=mh*0.34
    pts=[(MX+x,b+mh*0.5-amp*np.sin(x/W2*np.pi)) for x in xs]
    for p,q in zip(pts,pts[1:]): c=stroke(c,p,q,20,20)
    return roughen(c,0.5)
def macron(b,mh):
    c=mcanvas(); c=hbar(c,MX-mh*0.72,MX+mh*0.72,b+mh*0.30,b+mh*0.30+24); return roughen(c,0.5)
def breve(b,mh):
    c=mcanvas(); r=int(mh*0.62)
    cv2.ellipse(c,(MX,Y(b+mh*0.95)),(r,int(mh*0.85)),0,0,180,255,-1)
    cv2.ellipse(c,(MX,Y(b+mh*0.95)),(r-15,int(mh*0.85)-24),0,0,180,0,-1)
    c[:Y(b+mh)]=0; return roughen(c,0.5)
def hung(b,mh):
    a1=acute(b,mh*0.95); out=mcanvas(); out=place(out,a1,-18); out=place(out,a1,20); return out
def turnedcomma_above(b,mh):
    q=NEW['quoteleft']; cq=mcanvas(); qh=np.where(q.max(1)>0)[0]; top=TOP-qh.min(); bot=TOP-qh.max()
    return place(cq,q,MX-q.shape[1]//2,b-bot)
for suf,gap,mh,yref in [('',GAP_LC,MH_LC,XH),('.case',GAP_UC,MH_UC,CAP)]:
    b=yref+gap
    MARKS['acutecomb'+suf]=(acute(b,mh),'top',yref)
    MARKS['gravecomb'+suf]=(acute(b,mh,True),'top',yref)
    MARKS['circumflexcomb'+suf]=(circ(b,mh),'top',yref)
    MARKS['caroncomb'+suf]=(circ(b,mh,True),'top',yref)
    MARKS['dieresiscomb'+suf]=(dots(b,2,0.92 if suf else 1.0),'top',yref)
    MARKS['dotaccentcomb'+suf]=(dots(b,1,0.92 if suf else 1.0),'top',yref)
    MARKS['ringcomb'+suf]=(ring(b-(6 if suf else 0),mh),'top',yref)
    MARKS['tildecomb'+suf]=(tilde(b,mh),'top',yref)
    MARKS['macroncomb'+suf]=(macron(b,mh),'top',yref)
    MARKS['brevecomb'+suf]=(breve(b,mh),'top',yref)
    MARKS['hungarumlautcomb'+suf]=(hung(b,mh),'top',yref)
# below marks
c=mcanvas(); c=stroke(c,(MX+2,10),(MX+2,-18),16,16)
cv2.ellipse(c,(MX-6,Y(-40)),(28,24),0,-110,150,255,-1); cv2.ellipse(c,(MX-10,Y(-40)),(14,10),0,0,360,0,-1)
c[Y(-34):Y(-70),:MX-22]=0
MARKS['cedillacomb']=(roughen(c,0.5),'bottom',0)
c=mcanvas(); cv2.ellipse(c,(MX+18,Y(-30)),(34,36),0,90,270,255,-1); cv2.ellipse(c,(MX+28,Y(-26)),(22,30),0,0,360,0,-1)
c[:Y(4)]=0; c=stroke(c,(MX+14,-62),(MX+40,-56),14,6)
MARKS['ogonekcomb']=(roughen(c,0.5),'bottom',0)
cm=NEW['comma']; cc=mcanvas(); cmh=np.where(cm.max(1)>0)[0]
cmr=cv2.resize(cm,None,fx=0.8,fy=0.8); cmr=(cmr>127).astype(np.uint8)*255
small=blank(cmr.shape[1]); hh=cmr.shape[0]; small[TOP-int(TOP*0.8):TOP-int(TOP*0.8)+hh]=cmr
rows=np.where(small.max(1)>0)[0]; topy=TOP-rows.min()
MARKS['commaaccentcomb']=(place(cc,small,MX-small.shape[1]//2,-18-topy),'bottom',0)
# caron as apostrophe (for d, l, L, t) - anchored at its left/top
qr=NEW['quoteright']; qrr=cv2.resize(qr,None,fx=0.82,fy=0.82); qrr=(qrr>127).astype(np.uint8)*255
s2=blank(qrr.shape[1]); s2[TOP-int(TOP*0.82):TOP-int(TOP*0.82)+qrr.shape[0]]=qrr
rows=np.where(s2.max(1)>0)[0]; t2=TOP-rows.min()
ca=mcanvas(); ca=place(ca,s2,MX,0-t2)       # top of apostrophe at y=0, left edge at MX
MARKS['caroncomb.alt']=(ca,'topright',0)
MARKS['commaturnedabovecomb']=(turnedcomma_above(XH+GAP_LC,MH_LC),'top',XH)
