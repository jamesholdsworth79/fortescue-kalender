import os, json, unicodedata, string, numpy as np, cv2, potrace, ufoLib2
from fontTools import agl
from fontTools.pens.recordingPen import RecordingPen
os.chdir('/home/claude/work/trace')
for f in ['kit','design','marks','design2','design3']: exec(open(f'font/{f}.py').read())
REPO_URL="https://github.com/jamesholdsworth79/fortescue-kalender"     # <- set to the real repository
FAMILY="Fortescue Kalender"; DESIGNER="James Holdsworth"
SBu=SB
XHu=round(XH*U); CAPu=round(CAP*U); ASCu=CAPu
# ---------------- collect drawn glyph canvases
SRC={}
DIG=dict(zip('0123456789',['zero','one','two','three','four','five','six','seven','eight','nine']))
for ch in string.ascii_letters+string.digits:
    SRC[DIG.get(ch,ch)]=NEW[ch] if ch in NEW else cv(ch)
for k in ['period','comma','colon','semicolon','exclam','question','quotesingle','quotedbl','parenleft','parenright','slash','plus','equal','endash',
          'quoteleft','quoteright','quotesinglbase','quotedblleft','quotedblright','quotedblbase','germandbls']:
    SRC[k]=NEW[k]
SRC['hyphen']=cv('hyphen')
SRC.update(X2); SRC.update(S3)
def clean(c,keep_small=False):
    c=c.copy(); inv=(c==0).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(inv,4)
    for k in range(1,n):
        x,y,w,h,a=st[k]
        if a<450 and x>0 and y>0 and x+w<c.shape[1] and y+h<c.shape[0]: c[l==k]=255
    if not keep_small:
        n,l,st,_=cv2.connectedComponentsWithStats((c>0).astype(np.uint8),8)
        for k in range(1,n):
            if st[k,4]<160: c[l==k]=0
    return c
SMALL={'period','comma','colon','semicolon','quotesingle','quotedbl','quoteleft','quoteright','quotesinglbase','quotedblleft','quotedblright','quotedblbase','periodcentered','ellipsis','bullet'}
for k in list(SRC):
    if SRC[k] is not None: SRC[k]=clean(SRC[k],k in SMALL)
NAME2UNI={}
def uni_of(name):
    if name in NAME2UNI: return NAME2UNI[name]
    if len(name)==1: return ord(name)
    u=agl.AGL2UV.get(name); return u
EXTRA_UNI={'idotless':0x131,'jdotless':0x237,'Germandbls':0x1E9E,'Dcroat':0x110,'dcroat':0x111,'Euro':0x20AC,'minus':0x2212,'periodcentered':0xB7,
           'guillemetleft':0xAB,'guillemetright':0xBB,'nbspace':0xA0,'endash':0x2013,'emdash':0x2014,'bullet':0x2022,'ellipsis':0x2026,'trademark':0x2122}
NAME2UNI.update(EXTRA_UNI)
# ---------------- tracing
def trace_canvas(c,xref,sb):
    img=np.where(c>127,0,255).astype(np.uint8); img=cv2.copyMakeBorder(img,4,4,4,4,cv2.BORDER_CONSTANT,value=255)
    pl=potrace.Bitmap(img).trace(turdsize=20,alphamax=1.0,opticurve=True,opttolerance=0.2)
    F=lambda p:(round((p.x-4-xref)*U+sb),round((TOP-(p.y-4))*U))
    conts=[]
    for cu in pl:
        segs=[('M',[F(cu.start_point)])]
        for s_ in cu.segments:
            if s_.is_corner: segs.append(('L',[F(s_.c)])); segs.append(('L',[F(s_.end_point)]))
            else: segs.append(('C',[F(s_.c1),F(s_.c2),F(s_.end_point)]))
        conts.append(segs)
    return conts
def poly_pts(segs):
    pts=[]
    for t,ps in segs: pts+=ps
    return np.array(pts,float)
def area(pts): x,y=pts[:,0],pts[:,1]; return 0.5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
def inside(pt,poly):
    x,y=pt; n=len(poly); c=False
    for i in range(n):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
        if (y1>y)!=(y2>y) and x < (x2-x1)*(y-y1)/(y2-y1+1e-12)+x1: c=not c
    return c
def reverse(segs):
    # rebuild as list of on/off points then reverse
    start=segs[0][1][0]; cur=start; parts=[]
    for t,ps in segs[1:]:
        parts.append((t,cur,ps)); cur=ps[-1]
    out=[('M',[cur])]
    for t,a,ps in reversed(parts):
        if t=='L': out.append(('L',[a]))
        else: out.append(('C',[ps[1],ps[0],a]))
    return out
def orient(conts):
    polys=[poly_pts(s) for s in conts]; res=[]
    for i,s in enumerate(conts):
        depth=sum(1 for j,p in enumerate(polys) if j!=i and len(p)>2 and inside(polys[i][0],p))
        a=area(polys[i]); want_ccw=(depth%2==0)
        if (a>0)!=want_ccw: s=reverse(s)
        res.append(s)
    return res
def draw(glyph,conts):
    pen=glyph.getPen()
    for segs in conts:
        pen.moveTo(segs[0][1][0])
        for t,ps in segs[1:]:
            if t=='L':
                if ps[0]!=segs[0][1][0] or True: pen.lineTo(ps[0])
            else: pen.curveTo(*ps)
        pen.closePath()
ufo=ufoLib2.Font()
INFO={}     # name -> dict(canvas,xref,sb,width)
def ink_cols(c,y0,y1):
    b=band(c,y0,y1); xs=np.where(b.max(0)>0)[0]; return xs
def add_glyph(name,c,ladj=0,radj=0):
    xs=np.where(c.max(0)>0)[0]; x0,x1=xs.min(),xs.max()+1
    conts=orient(trace_canvas(c,x0,SBu+ladj))
    g=ufo.newGlyph(name); draw(g,conts)
    g.width=round((x1-x0)*U+2*SBu+ladj+radj)
    u=uni_of(name)
    if u: g.unicodes=[u]
    INFO[name]=dict(c=c,x0=x0,sb=SBu+ladj)
    return g
ADJ={'f':(0,-55),'j':(-55,0),'jdotless':(-55,0),'y':(0,-10)}
for name,c in SRC.items():
    if c is None: continue
    add_glyph(name,c,*ADJ.get(name,(0,0)))
# space
for n,u in [('space',32),('nbspace',0xA0)]:
    g=ufo.newGlyph(n); g.width=260; g.unicodes=[u]
g=ufo.newGlyph('.notdef'); g.width=500; p=g.getPen()
for pts in [[(50,0),(450,0),(450,700),(50,700)],[(100,50),(100,650),(400,650),(400,50)]]:
    p.moveTo(pts[0]); [p.lineTo(q) for q in pts[1:]]; p.closePath()
# ---------------- anchors on base glyphs
def px2fu_x(name,px): i=INFO[name]; return round((px-i['x0'])*U+i['sb'])
def set_anchors(name):
    i=INFO[name]; c=i['c']; g=ufo[name]
    rows=np.where(c.max(1)>0)[0]; top_px=TOP-rows.min()
    isupper=name[:1].isupper() and name not in ('ordfeminine',)
    if isupper: ytop=CAPu; band_=(CAP*0.55,CAP)
    elif top_px>XH+40: ytop=ASCu; band_=(XH*0.4,XH)
    else: ytop=XHu; band_=(XH*0.4,XH)
    xs=ink_cols(c,*band_)
    if name in ('l','d','b','h','k','idotless','jdotless','i','j','t'):
        rr=runs(c[Y(XH*0.5)]); stem=rr[-1] if name in ('d',) else rr[0]
        if name in ('jdotless','j'): stem=rr[-1]
        cx=(stem[0]+stem[1])/2
    else: cx=(xs.min()+xs.max())/2
    g.appendAnchor({'name':'top','x':px2fu_x(name,cx),'y':ytop})
    xb=ink_cols(c,0,XH*0.3 if not isupper else CAP*0.3); bx=(xb.min()+xb.max())/2
    g.appendAnchor({'name':'bottom','x':px2fu_x(name,bx),'y':0})
    g.appendAnchor({'name':'ogonek','x':px2fu_x(name,xb.max()-14),'y':0})
    # right-of-stem apostrophe caron
    rows_top=band(c,top_px-40,top_px+5); xt=np.where(rows_top.max(0)>0)[0]
    g.appendAnchor({'name':'topright','x':px2fu_x(name,xt.max()+6),'y':round(top_px*U)})
for n in list(INFO):
    if n[:1] in string.ascii_letters and (len(n)==1 or n in ('idotless','jdotless','AE','ae','Oslash','oslash')): set_anchors(n)
# ---------------- marks (zero width, centred on MX)
MARKUNI={'gravecomb':0x300,'acutecomb':0x301,'circumflexcomb':0x302,'tildecomb':0x303,'macroncomb':0x304,'brevecomb':0x306,'dotaccentcomb':0x307,
 'dieresiscomb':0x308,'ringcomb':0x30A,'hungarumlautcomb':0x30B,'caroncomb':0x30C,'commaaccentcomb':0x326,'cedillacomb':0x327,'ogonekcomb':0x328}
for name,(c,an,yref) in MARKS.items():
    conts=orient(trace_canvas(c,MX,0))
    g=ufo.newGlyph(name); draw(g,conts); g.width=0
    if name in MARKUNI: g.unicodes=[MARKUNI[name]]
    aname={'top':'_top','bottom':'_bottom','topright':'_topright'}[an]
    if name=='ogonekcomb': aname='_ogonek'
    g.appendAnchor({'name':aname,'x':0,'y':round(yref*U)})
    # stacking anchor so marks can carry marks
    if an=='top':
        rows=np.where(c.max(1)>0)[0]; g.appendAnchor({'name':'top','x':0,'y':round((TOP-rows.min())*U)+20})
# ---------------- composites
def anchor(gname,aname):
    for a in ufo[gname].anchors:
        if a.name==aname: return a.x,a.y
    return None
def composite(name,base,mark,uni):
    g=ufo.newGlyph(name); pen=g.getPen(); pen.addComponent(base,(1,0,0,1,0,0))
    ma=[a for a in ufo[mark].anchors if a.name.startswith('_')][0]; bname=ma.name[1:]
    bx,by=anchor(base,bname); dx,dy=bx-ma.x,by-ma.y
    pen.addComponent(mark,(1,0,0,1,dx,dy)); g.width=ufo[base].width
    if uni: g.unicodes=[uni]
COMB={0x300:'gravecomb',0x301:'acutecomb',0x302:'circumflexcomb',0x303:'tildecomb',0x304:'macroncomb',0x306:'brevecomb',0x307:'dotaccentcomb',
      0x308:'dieresiscomb',0x30A:'ringcomb',0x30B:'hungarumlautcomb',0x30C:'caroncomb',0x326:'commaaccentcomb',0x327:'cedillacomb',0x328:'ogonekcomb'}
LC=json.load(open('font/latin_core.json'))
targets=set(LC['unis'])|{ord(c) for c in 'äöüÄÖÜĔĕĬĭŎŏŌōŬŭ'}
made=[]
for u in sorted(targets):
    if u in [g.unicodes[0] for g in ufo if g.unicodes]: continue
    d=unicodedata.decomposition(chr(u))
    if not d or d.startswith('<'): continue
    parts=[int(x,16) for x in d.split()]
    if len(parts)!=2 or parts[1] not in COMB: continue
    bch=chr(parts[0]); m=COMB[parts[1]]
    base={'i':'idotless','j':'jdotless'}.get(bch,bch) if m not in ('cedillacomb','ogonekcomb','commaaccentcomb') else bch
    if m=='cedillacomb' and bch in 'GKLNkln': m='commaaccentcomb'
    if m=='cedillacomb' and bch=='g': m='commaturnedabovecomb'
    if m=='caroncomb' and bch in 'dlLt': m='caroncomb.alt'
    elif m not in ('cedillacomb','ogonekcomb','commaaccentcomb','commaturnedabovecomb') and (bch.isupper() or bch=='l'): m=m+'.case'
    if base not in ufo: print('missing base',base); continue
    nm=agl.UV2AGL.get(u,'uni%04X'%u)
    if nm in ufo: del ufo[nm]
    composite(nm,base,m,u); made.append(nm)
# spacing accents
SPACING={'grave':('gravecomb',0x60),'dieresis':('dieresiscomb',0xA8),'macron':('macroncomb',0xAF),'acute':('acutecomb',0xB4),'cedilla':('cedillacomb',0xB8),
 'circumflex':('circumflexcomb',0x2C6),'caron':('caroncomb',0x2C7),'breve':('brevecomb',0x2D8),'dotaccent':('dotaccentcomb',0x2D9),'ring':('ringcomb',0x2DA),
 'ogonek':('ogonekcomb',0x2DB),'tilde':('tildecomb',0x2DC),'hungarumlaut':('hungarumlautcomb',0x2DD)}
from fontTools.pens.boundsPen import BoundsPen
for n,(m,u) in SPACING.items():
    bp=BoundsPen(ufo); ufo[m].draw(bp); x0,y0,x1,y1=bp.bounds
    yshift=0
    if m in ('cedillacomb','ogonekcomb'): yshift=0
    g=ufo.newGlyph(n); pen=g.getPen(); pen.addComponent(m,(1,0,0,1,round(-x0+SBu),0)); g.width=round(x1-x0+2*SBu); g.unicodes=[u]
# Idotaccent
if 'Idotaccent' not in ufo: composite('Idotaccent','I','dotaccentcomb.case',0x130)
from fontTools.pens.boundsPen import BoundsPen as _BP
def bounds(n): bp=_BP(ufo); ufo[n].draw(bp); return bp.bounds
pcx0,pcy0,pcx1,pcy1=bounds('periodcentered'); pcw=pcx1-pcx0
for base,nm,u in [('L','Ldot',0x13F),('l','ldot',0x140)]:
    b=bounds(base); g=ufo.newGlyph(nm); pen=g.getPen(); pen.addComponent(base,(1,0,0,1,0,0))
    if base=='L':
        st=runs(INFO['L']['c'][Y(CAP*0.6)])[0]; sx=px2fu_x('L',st[1])
        pen.addComponent('periodcentered',(1,0,0,1,round(sx+40-pcx0),round(CAPu*0.42-XHu*0.5))); g.width=ufo['L'].width
    else:
        pen.addComponent('periodcentered',(1,0,0,1,round(b[2]+30-pcx0),round(XHu*0.0))); g.width=round(b[2]+30+pcw+SBu)
    g.unicodes=[u]
# dotted circle
dc=blank(300); cx,cy,r=150,XH*0.5,92
for k in range(12):
    t=2*np.pi*k/12; dc=disk(dc,cx+r*np.cos(t),cy+r*np.sin(t),11)
add_glyph('uni25CC',dc); ufo['uni25CC'].unicodes=[0x25CC]
w=ufo['uni25CC'].width
ufo['uni25CC'].appendAnchor({'name':'top','x':w//2,'y':XHu}); ufo['uni25CC'].appendAnchor({'name':'bottom','x':w//2,'y':0}); ufo['uni25CC'].appendAnchor({'name':'ogonek','x':w//2+60,'y':0})
# dotless i-ogonek for Lithuanian accented forms
composite('iogonek.dotless','idotless','ogonekcomb',None)
# equal-width maths signs
from fontTools.pens.transformPen import TransformPen
MATH=['plus','minus','multiply','divide','equal','less','greater']
W=max(ufo[m].width for m in MATH)
for m in MATH:
    g=ufo[m]; x0,y0,x1,y1=bounds(m); dx=round((W-(x1-x0))/2-x0)
    for c_ in g.contours:
        for pt in c_.points: pt.x+=dx
    g.width=W
# glyph categories for GDEF
cats={n:'mark' for n in MARKS}; 
for n in ufo.keys():
    if n not in cats and n not in ('.notdef','space','nbspace'): cats[n]='base'
ufo.lib['public.openTypeCategories']=cats
json.dump(sorted(made),open('font/composites.json','w'))
# save canvases needed for kerning
import pickle; pickle.dump({n:(INFO[n]['c'],INFO[n]['x0'],INFO[n]['sb']) for n in INFO},open('font/canvases.pkl','wb'))
print('glyphs',len(ufo),'composites',len(made))
ufo.save('font/FortescueKalender-Regular.ufo',overwrite=True)
