"""
Nightfall Noxaris's ball, the game's own design. Closed: the winged knight folded into a sphere, its helmet and chest
stones in front, the shield on one side and the gear with the staff's crescent on the other, its wings laid round the
back under the halo. Open: the same ball on four legs, helmet up, halo raised behind it, wings spread, staff in hand and
the two discs pushed out on their pistons. Its pieces move as the ball opens.

python3 tools/balls/nightfall.py out.glb [picture size] [closed|open|both]
"""
import sys
import numpy as np
from kit import STONE, Part, box, box2, build, chain, curve, ellipsoid, melt, mix, poly, slab, sphere, step, turn, write
from plates import body, feather
STONE[0] = .30

PUR, DEEP, BLK = np.array([108, 48, 142.]), np.array([72, 32, 98.]), np.array([27, 26, 34.])
SIL, GUN = np.array([203, 205, 217.]), np.array([60, 60, 74.])
MAG, CYN = np.array([226, 50, 178.]), np.array([54, 214, 226.])
R0 = .90


def plates(S, x, y, z, opened):
    n = len(x); N = np.c_[x, y, z]; ax = np.abs(x)
    lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6)
    a = rho * z / q; b = rho * y / q     # the side seen flat, out from the disc's middle: a towards the front, b up
    # belly and back plates, so no part of the shell is bare
    for i,(p0,p1) in enumerate(((-1.57,-1.18),(-1.16,-.80),(-.78,-.40),(-.38,.04))):
        S.put(np.maximum(np.abs(lat-(p0+p1)/2)-(p1-p0)/2+.006,.30-np.abs(np.arctan2(x,-z))*np.cos(lat)*0-np.pi),.046+.003*i,BLK*(1.25 if i%2 else 1.0),bev=.02,low=.012)
    S.line(np.arctan2(x,-z)*np.cos(lat),mask=z<0)
    # the haunch behind the disc: a hind leg folded up, thigh, silver guard and hoof
    S.put(poly(a,b,[(-.36,-.18),(-.62,-.02),(-1.02,-.08),(-1.26,-.34),(-1.18,-.66),(-.84,-.74),(-.44,-.56)]),.066,PUR,bev=.05,low=.045)
    S.line(turn(a+.8,b+.35,.5)[1],mask=(b<-.05)&(b>-.72)&(a<-.4)&(a>-1.2)); S.line(np.hypot(a+.80,b+.36)-.20,mask=(b<-.05)&(b>-.7))
    S.put(poly(a,b,[(-.38,-.62),(-.84,-.80),(-1.16,-.72),(-1.14,-.86),(-.82,-.96),(-.30,-.76)]),.080,SIL,bev=.025)
    S.put(poly(a,b,[(-.28,-.80),(-.82,-1.0),(-1.10,-.90),(-.98,-1.18),(-.62,-1.36),(-.12,-1.16)]),.064,DEEP,bev=.04); S.line(turn(a+.55,b+1.1,-.35)[0],mask=(b<-.85)&(a<-.2))
    # the flank armour in front of the disc: thigh, knee guard, shin and hoof of a foreleg folded in
    S.put(poly(a,b,[(.42,.36),(1.08,.30),(1.16,-.02),(1.02,-.30),(.50,-.34),(.36,.0)]),.066,PUR)
    S.line(turn(a-.75,b,.15)[1],mask=(a>.4)&(b<.36)&(b>-.34)); S.line(a-.78-.25*b,mask=(b<.36)&(b>-.02)&(a>.4))
    S.put(poly(a,b,[(.62,.27),(.90,.26),(.94,.05),(.66,.04)]),.080,BLK); S.line(b-.155,mask=(a>.62)&(a<.93)&(b>.04)&(b<.27))
    S.put(poly(a,b,[(.40,-.22),(.70,-.16),(1.10,-.13),(1.20,-.30),(1.06,-.44),(.70,-.47),(.46,-.42)]),.092,SIL)
    S.line(a-.86,mask=(b>-.47)&(b<-.13)&(a>.4)); S.put(np.hypot(a-.62,b+.31)-.036,.100,GUN,bev=.012,low=.01)
    S.put(poly(a,b,[(.44,-.50),(.72,-.54),(1.04,-.51),(.98,-.82),(.66,-.92),(.36,-.78)]),.068,PUR)
    S.line(turn(a-.7,b+.7,.25)[0],mask=(b<-.5)&(b>-.92)); S.put(poly(a,b,[(.36,-.80),(.66,-.94),(.98,-.84),(.96,-.93),(.66,-1.04),(.30,-.88)]),.076,SIL,bev=.014)
    S.put(poly(a,b,[(.26,-.92),(.66,-1.08),(.98,-.96),(.90,-1.24),(.58,-1.42),(.16,-1.20)]),.066,BLK*1.25)
    # shoulder: a broad plate from the chest back to the wing root, its lower edge stepped and banded black and silver
    b0=.47+.13*step(.10,.24,np.abs(a-.42)); tb=b-b0
    pd=np.maximum.reduce([-tb,poly(a,b,[(1.16,.30),(1.06,.66),(.86,.94),(.46,1.12),(.0,1.10),(-.30,.86),(-.36,.40),(.4,.30)])]); S.put(pd,.088,PUR,bev=.075,low=.075)
    P_=pd<0; S.dye(P_&(tb<.150),BLK); S.dye(P_&(tb<.036),SIL); S.dye(P_&(tb>.128)&(tb<.156),SIL)
    S.line(tb-.040,mask=P_); S.line(tb-.124,mask=P_); S.line(tb-.160,mask=P_); S.line(a-.42,mask=P_&(tb>.156))
    S.line(tb-.36-.25*np.abs(a-.42),mask=P_&(tb>.2)); S.put(np.maximum(np.abs(turn(a-.42,b-.86,0)[0])-.05,np.abs(b-.80)-.10),.112,DEEP,bev=.03,low=.03,mask=P_)
    # the upper arm between shoulder and thigh, with its vent slots, and the forearm band
    S.put(poly(a,b,[(.50,.335),(1.12,.325),(1.10,.445),(.62,.46)]),.070,DEEP,bev=.02,low=.03,mask=~P_)
    for k in range(5): S.put(box2(a-.70-.075*k,b-.385,.022,.034,.008),.064,BLK,bev=.008,low=.01,mask=~P_)
    # the keel under the disc: a black band edged with silver, a violet plate below it
    kd=np.abs(np.arctan2(a+.02,-b))*rho; kr=rho
    S.put(np.maximum(np.abs(kr-.92)-.150,kd-.60),.070,PUR,bev=.04,low=.04); S.line(a+.02,mask=(np.abs(kr-.92)<.15)&(kd<.6)&(b<0))
    bd=np.maximum(np.abs(kr-.635)-.125,kd-.66); S.put(bd,.092,BLK*1.15,bev=.03,low=.04); kb=bd<-.004
    S.dye(kb&(np.abs(kr-.540)<.015),SIL); S.dye(kb&(np.abs(kr-.722)<.018),SIL); S.line(kr-.560,mask=kb); S.line(kr-.698,mask=kb); S.line(a+.02,mask=kb&(b<0))
    if not opened:
        # the folded wing: long blades from the root gem, laid one over the other round the back
        ra,rb=-.40,.52; ang=[4.02,3.68,3.34,3.00,2.66,2.30]; Ls=[1.08,1.26,1.34,1.30,1.18,1.0]; ws=[.17,.19,.20,.20,.20,.19]
        for i,(t,L,w) in enumerate(zip(ang,Ls,ws)):
            u,v=turn(a-ra,b-rb,t); d,s_,c_=feather(u,v,L,w,.16)
            top=.066+.011*i; col=np.tile(PUR if i%2==0 else DEEP*1.12,(n,1))
            col[c_<-.12]=BLK; chev=np.mod(s_*3.1+np.abs(c_+.12)*.32+.13*i,1.)
            col[(np.abs(c_+.12)<.075)]=SIL; col[(chev<.085)&(c_>-.12)]=SIL; col[(chev>.55)&(chev<.60)&(c_<-.12)]=GUN
            S.put(d,top,col,bev=.03,low=.034,extra=.022*np.clip(s_,0,1),mask=(x*0+1>0))
            S.line(np.where((s_>.05)&(s_<1),(np.mod(s_*3.1+np.abs(c_+.12)*.32+.13*i,1.)-.0)*L/3.1,1.),w=.006,mask=d<-.004)
        # wing root
        rr=np.hypot(a-ra,b-rb); S.put(rr-.185,.132,PUR,bev=.05,low=.05); S.line(rr-.150)
        S.gem(a-ra,b-rb,.088,.132,CYN,rim=GUN,rimw=.026,power=.95)
    if not opened:
        # the discs: the shield on +x, a gear with the staff's crescent on -x
        R=x>0; ph=np.arctan2(b,a)
        S.put(rho-.47,.098,BLK*1.15,bev=.03,low=.04)
        S.put(rho-.405,.112,PUR,bev=.02,mask=R); S.put(rho-.315,.122,MAG*.86,bev=.012,low=.016,glow=MAG*.38,mask=R)
        S.put(rho-.265,.118,PUR*.92,bev=.014,low=.016,mask=R); S.put(rho-.165,.13,BLK,bev=.014,mask=R)
        S.put(np.abs(rho-.118)-.016,.136,MAG*.9,bev=.008,low=.01,glow=MAG*.45,mask=R)
        cres=np.maximum(np.hypot(a,b)-.074,.070-np.hypot(a-.034,b-.022)); S.put(cres,.142,SIL,bev=.012,low=.012,mask=R)
        for k in range(8):
            u,v=turn(a,b,k*np.pi/4+.2); S.line(v,w=.007,mask=R&(u>.265)&(u<.405))
            S.put(np.hypot(u-.437,v)-.013,.09,GUN,bev=.008,low=.008,mask=R)
        teeth=.392+.03*step(-.25,.25,np.cos(ph*14)); S.put(rho-teeth,.114,GUN*1.1,bev=.012,mask=~R)
        S.put(rho-.335,.106,PUR,bev=.02,mask=~R); S.put(np.abs(rho-.30)-.011,.112,MAG*.86,bev=.006,low=.008,glow=MAG*.4,mask=~R)
        u,v=turn(a,b,.6); moon=np.maximum(np.hypot(u,v)-.235,.205-np.hypot(u-.095,v)); S.put(moon,.135,SIL,bev=.03,low=.028,mask=~R)
        S.line(np.hypot(u,v)-.205,w=.006,mask=(~R)&(moon<0)); S.gem(np.where(R,9,u-.075),v,.062,.128,MAG,rimw=.02)
    # the torso: chest, ribs, belt tab
    U,V=lon*np.cos(lat*.75),lat
    S.put(box2(U,V+.20,.30,.36,.05),.052,BLK*1.15)
    for i,vv in enumerate((-.02,-.13,-.24,-.35)):
        w=.255-.018*i; S.put(box2(U,V-vv-.05*(U/.25)**2,w,.026,.012),.066,SIL,bev=.02,low=.022)
    S.put(box2(U,V+.185,.062,.255,.02),.074,DEEP,bev=.016)
    for vv in (-.05,-.18,-.31): S.gem(U,V-vv,.034,.08,MAG,rimw=.012,power=.75)
    S.put(poly(U,V,[(-.40,.50),(-.17,.56),(0,.47),(.17,.56),(.40,.50),(.44,.26),(.30,.06),(0,.0),(-.30,.06),(-.44,.26)]),.098,PUR,bev=.04,low=.045)
    S.line(U,mask=(V>.0)&(V<.5)); S.line(V-.13-.28*np.abs(U),mask=(np.abs(U)<.42)&(V>.02)&(V<.5)&(np.abs(U)>.12))
    S.gem(U,V-.265,.098,.108,MAG,rimw=.032)
    for k in (.245,.315): S.gem(np.abs(U)-k,V-(.395 if k<.3 else .25),.034,.104,MAG,rimw=.014,power=.7)
    S.put(poly(U,V,[(-.17,-.50),(.17,-.50),(.12,-.86),(0,-.98),(-.12,-.86)]),.085,PUR,bev=.03,low=.035); S.line(U,mask=(V<-.5)&(V>-.97))
    if not opened:
        # a ridge over the crown, helmet to halo
        S.put(np.maximum(np.abs(x)-.15,np.maximum(.86-lat,-z-.18)),.075,BLK*1.2,bev=.03,low=.03,mask=y>.5); S.put(np.maximum(np.abs(x)-.055,np.maximum(.9-lat,-z-.2)),.098,DEEP,bev=.02,low=.025,mask=y>.5)
        # the helmet, chin tucked in over the chest
        H=lat-.80; W=lon*np.cos(lat)*1.06; aw=np.abs(W); near=z>.05
        for i,(t,L,w0) in enumerate(((1.02,.30,.050),(1.30,.40,.058),)):
            u,v=turn(aw-.115+.03*i,H-.02-.05*i,t); d,s_,c_=feather(u,v,L,w0,-.55); S.put(d,.112+.012*i,PUR*1.05,bev=.03,low=.03,mask=near)
        hd=np.maximum(np.hypot(W/.92,H+.0)-.225,-.205-H+.10*aw); S.put(hd,.118,PUR,bev=.09,low=.06,mask=near)
        S.line(aw-.115,mask=(hd<0)&(H>.02)); S.line(H-.035-.12*aw,mask=(hd<0)&(aw>.05))
        S.put(poly(aw,H,[(0.,-.040),(.196,-.004),(.204,-.066),(0.,-.098)]),.108,MAG,bev=.008,low=.01,glow=MAG*.8,mask=near)
        S.put(poly(aw,H,[(.118,-.092),(.214,-.078),(.196,-.176),(.110,-.206),(.070,-.150)]),.126,SIL,bev=.02,low=.018,mask=near)
        S.put(poly(W,H,[(0.,.165),(.062,.085),(.044,-.012),(0.,-.036),(-.044,-.012),(-.062,.085)]),.134,SIL,bev=.02,low=.018,mask=near); S.line(W,mask=near&(aw<.02)&(H<.165)&(H>-.036))
        # the halo laid over the crown: the spiked ring and the gear ring inside it
        c=np.array([0,.74,-.67]); c/=np.linalg.norm(c); e1=np.array([1.,0,0]); e2=np.cross(c,e1); hr=np.arccos(np.clip(N@c,-1,1)); hp=np.arctan2(N@e2,N@e1)
        nsp=12; p_=(np.mod(hp/(2*np.pi)*nsp,1)-.5)*2*np.pi/nsp*hr; sp=np.maximum(np.abs(p_)-.034*np.clip((.545-hr)/.115,0,1),np.abs(hr-.49)-.060)
        S.put(hr-.385,.080,BLK*1.3,bev=.02,low=.02)
        S.put(sp,.118,PUR*1.25,bev=.018,low=.022); S.put(np.abs(hr-.395)-.050,.126,BLK*1.25,bev=.03,low=.03); S.put(np.abs(hr-.436)-.011,.132,MAG*.86,bev=.008,low=.01,glow=MAG*.45)
        for k in range(12): S.line(turn(hr*np.cos(hp),hr*np.sin(hp),k*np.pi/6+.26)[1],w=.005,mask=(hr>.345)&(hr<.425)&(turn(hr*np.cos(hp),hr*np.sin(hp),k*np.pi/6+.26)[0]>0))
        gt=.268+.026*step(-.2,.2,np.cos(hp*16)); S.put(np.maximum(hr-gt,.212-hr),.112,GUN*1.2,bev=.012,low=.018)
        S.put(np.abs(hr-.222)-.012,.118,MAG*.8,bev=.008,low=.01,glow=MAG*.35); S.put(hr-.200,.096,DEEP,bev=.03,low=.012)
        q1=np.where(N@c>0,N@e1,9.); q2=N@e2; mo=np.maximum(np.hypot(q1,q2)-.140,.118-np.hypot(q1,q2+.052)); S.put(mo,.116,SIL,bev=.018,low=.014); S.gem(q1,q2+.040,.046,.108,CYN,rim=GUN,rimw=.014)
    if opened:
        # what the folded pieces leave behind: the discs' sockets, the wings' and halo's seats, the wells of the legs
        S.put(rho - .47, .086, BLK * 1.15, bev=.03, low=.04); S.put(rho - .385, .052, GUN * .8, bev=.012); S.put(np.abs(rho - .335) - .014, .066, SIL, bev=.01, low=.01)
        for k in range(8): u, v = turn(a, b, k * np.pi / 4 + .39); S.put(np.hypot(u - .428, v) - .014, .094, GUN * 1.2, bev=.008, low=.008); S.line(v, mask=(rho < .32) & (u > .13))
        S.put(np.hypot(a + .40, b - .52) - .205, .092, DEEP, bev=.03, low=.035); S.put(np.hypot(a + .40, b - .52) - .150, .070, GUN, bev=.015)
        for cx, cy in ((.62, -1.16), (-.62, -1.13)): S.put(np.hypot(a - cx, b - cy) - .215, .078, GUN, bev=.02, low=.02); S.put(np.hypot(a - cx, b - cy) - .165, .050, BLK * .8, bev=.012)
        # the back: a violet hatch with the eclipse on it, silver chevrons down it, dark ribs to both sides
        bl = np.arctan2(x, -z) * np.cos(lat); w = np.abs(bl); back = z < .1
        for i, v0 in enumerate((.44, .20, -.04, -.28, -.52)): S.put(poly(w, lat, [(.30, v0 + .05), (.78, v0 + .20), (.90, v0 + .14), (.90, v0 + .02), (.76, v0 + .02), (.30, v0 - .12)]), .064 + .004 * (i % 2), DEEP if i % 2 else BLK * 1.3, bev=.03, low=.03, mask=back & (rho > .56)); S.line(lat - v0 - .315 * (w - .30) + .005, w=.010, mask=back & (rho > .56) & (w > .33) & (w < .76))
        S.put(poly(bl, lat, [(-.36, .50), (-.22, .66), (.22, .66), (.36, .50), (.40, .06), (.24, -.40), (0, -.60), (-.24, -.40), (-.40, .06)]), .098, PUR, bev=.05, low=.05, mask=back)
        for k in range(3): v = lat + .02 + .15 * k - .55 * w; S.put(np.maximum(np.abs(v) - .020, w - .265 + .055 * k), .110, SIL, bev=.012, low=.012, mask=back)
        S.line(w - .315 + .10 * np.maximum(-lat, 0) * 2, mask=back & (lat < .48) & (lat > -.36)); e = np.hypot(bl, lat - .34)
        S.put(e - .180, .112, BLK * 1.1, bev=.02, low=.02, mask=back); S.put(np.abs(e - .140) - .016, .118, MAG * .9, bev=.008, low=.01, glow=MAG * .5, mask=back); S.put(np.maximum(e - .105, .098 - np.hypot(bl - .045, lat - .37)), .120, SIL, bev=.012, low=.012, mask=back)
        for k in range(4): S.put(box2(lon * np.cos(lat), lat - .60 - .095 * k, .335 - .02 * k, .036, .02), .072 + .004 * k, GUN * (.95 if k % 2 else .75), bev=.02, low=.025, mask=z > 0)
        cw = np.abs(x); cz = np.arctan2(-z, y)
        S.put(np.maximum.reduce([cw - .60, .235 - cw, np.abs(cz - .42) - .40 + .35 * np.maximum(cw - .3, 0)]), .078, PUR, bev=.05, low=.05, mask=y > 0); S.line(cz - .40 - .5 * (cw - .4), mask=(y > 0) & (cw > .24) & (cw < .60) & (cz > .05) & (cz < .8)); S.put(np.maximum(cw - .195, np.abs(cz - .56) - .20), .070, BLK * 1.3, bev=.03, low=.03, mask=y > 0)
        # the halo's seat over the crown and the collar the helmet rises from
        S.put(np.maximum(np.abs(x) - .20, np.abs(np.arctan2(z, y) + .10) - .16), .090, GUN * .9, bev=.02, low=.02, mask=y > 0); S.put(np.maximum(np.abs(x) - .12, np.abs(np.arctan2(z, y) + .10) - .09), .060, BLK * .8, bev=.012, mask=y > 0)
    # tail plumes laid up the back from below
    bl=np.arctan2(x,-z)*np.cos(lat)
    for i,(o,w,L) in enumerate(((.24,.13,.78),(.0,.15,.95))):
        u,v=lat+1.12,np.abs(bl)-o-.05*(o>0); d,s_,c_=feather(u,v,L,w,0.); col=np.tile(PUR if i else DEEP*1.15,(n,1)); col[np.abs(np.abs(c_)-.55)<.09]=SIL; col[np.abs(c_)>.64]=BLK
        S.put(d,.128+.016*i,col,bev=.03,low=.035,extra=.02*np.clip(s_,0,1),mask=(z<0)&(not opened)); S.line(v,mask=(d<0)&(z<0)&(not opened))

def shut(S, x, y, z): plates(S, x, y, z, False)
def spread(S, x, y, z): plates(S, x, y, z, True)


def mirror(f): return lambda p: f(p * [-1, 1, 1])


# ---- the pieces of the open form
HEAD = np.array([0, 1.15, .47])
def head(p):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]
    helm = melt(ellipsoid(q, (0, .02, -.01), (.185, .215, .225)), ellipsoid(q, (0, -.095, .055), (.135, .155, .165)), .06)
    hood = ellipsoid(q, (0, .045, .045), (.198, .040, .200)); slot = np.maximum(np.abs(y + .022 - .10 * np.abs(x)) - .030, .045 - z)
    face = np.maximum(helm, -np.maximum(slot, -helm - .020)); inside = (slot < .003) & (helm > -.030)
    col = np.tile(PUR, (len(p), 1)); col[(y < -.055) & (z > .02)] = DEEP; col[inside] = MAG; col[(slot > .003) & (slot < .013) & (z > .06)] = BLK
    seam = (np.abs(np.abs(x) - .085) < .006) & (y > .05); col[seam] = PUR * .45
    crest = chain(q, curve([(0, .14, .12), (0, .29, .08), (0, .40, -.05), (0, .43, -.20)]), np.interp(np.linspace(0, 1, 28), [0, .35, .7, 1], [.070, .066, .044, .012]))[0]
    side = chain(m, curve([(.12, .13, .0), (.21, .23, -.08), (.27, .35, -.20), (.26, .44, -.34)]), np.interp(np.linspace(0, 1, 28), [0, .4, .75, 1], [.052, .044, .028, .010]))[0]
    low = chain(m, curve([(.16, -.03, -.10), (.25, .01, -.22), (.30, .09, -.33)]), np.linspace(.036, .009, 19))[0]
    cheek = np.maximum(ellipsoid(m, (.148, -.070, .040), (.050, .125, .120)), -(y + .185)); ear = np.maximum(np.hypot(y + .035, z + .005) - .052, np.abs(m[:, 0] - .150) - .062); ec = np.tile(PUR, (len(p), 1)); ec[np.hypot(y + .035, z + .005) < .026] = MAG
    brow = slab(poly(np.abs(x), y, [(0, .225), (.050, .150), (.034, .055), (0, .030), (-.034, .055), (-.050, .150)]), np.linalg.norm((q - [0, .02, -.01]) / [.185, .215, .225], axis=1) * .215 - .218, .014, .010) + 1e3 * (z < .04)
    jaw = np.maximum(np.maximum(ellipsoid(q, (0, -.105, .062), (.128, .160, .180)), np.abs(x) - .040 - .22 * (y + .235)), y + .070 + .25 * np.abs(x)); jc = np.tile(SIL, (len(p), 1)); jc[(np.abs((np.abs(x) / .030) % 1 - .5) < .13) & (y < -.115) & (y > -.200)] = BLK; jc[np.abs(y + .100 + .25 * np.abs(x)) < .005] = BLK; neck = chain(q, [(0, -.46, -.05), (0, -.15, -.02)], [.105, .090])[0]
    return [(face, col, np.where(inside, .85, 0.)), (hood, PUR * 1.06), (crest, PUR), (side, PUR), (low, DEEP), (cheek, SIL), (ear, ec), (brow, SIL), (jaw, jc), (neck, BLK)]
def bust(p):
    x, y, z = p.T; n = len(p); m = np.c_[np.abs(x), y, z]; q = m - [.47, .94, .36]; u, v = turn(q[:, 0], q[:, 1], -.42); q = np.c_[u, v, q[:, 2]]
    bowl = np.linalg.norm(p - [0, 1.04, .46], axis=1); collar = np.maximum(ellipsoid(p, (0, .79, .40), (.40, .19, .32)), .165 - bowl); cc = np.tile(DEEP, (n, 1))
    vee = p[:, 1] - .74 - .55 * np.abs(x); cc[np.abs(vee) < .022] = SIL; cc[vee > .022] = PUR; cc[(np.abs(x) < .007) | (np.abs(np.abs(vee) - .028) < .005)] = BLK; cc[bowl < .188] = SIL
    cap = np.maximum(ellipsoid(q, (0, 0, 0), (.285, .225, .285)), -(v + .040)); under = np.maximum(ellipsoid(q, (0, -.035, 0), (.262, .200, .262)), np.maximum(-(v + .125), v)); k = np.tile(PUR, (n, 1)); t = v + .040
    k[t < .024] = SIL; a = np.arctan2(q[:, 2], u); k[(t > .024) & (np.abs(np.sin(a * 2.5)) < .022)] = PUR * .4; k[np.abs(t - .030) < .005] = PUR * .3; k[np.abs(t - .135) < .005] = PUR * .4
    w = np.tile(BLK * 1.15, (n, 1)); w[v < -.100] = SIL
    horn = chain(q, curve([(.02, .17, .02), (.06, .30, -.02), (.05, .40, -.14)]), np.linspace(.070, .010, 19))[0]; seat = np.maximum(np.hypot(u - .02, q[:, 2] - .02) - .092, np.abs(v - .185) - .035)
    return [(collar, cc), (cap, k), (under, w), (horn, PUR * 1.08), (seat, BLK * 1.3)]

HALO = np.array([0, 1.30, -.06])
def halo(p):
    x, y, z = (p - HALO).T; r = np.hypot(x, y); f = np.arctan2(y, x); n = len(p)
    ring = box2(r - .500, z, .056, .050, .012); c = np.tile(BLK * 1.25, (n, 1)); seam = np.abs((f / (2 * np.pi) * 16) % 1 - .5) < .012; c[seam] = BLK * .5
    rim = r > .533; c[rim] = MAG * .88; glow = np.where(rim, .42, 0.)
    spikes = np.full(n, 9.)
    for g in np.radians([-18, 6, 30, 54, 78, 102, 126, 150, 174, 198]): u, v = turn(x, y, g); spikes = np.minimum(spikes, (np.hypot(v, z) - np.interp(u, [.53, .72], [.054, .008])) * .97 + 1e3 * (u < 0))
    spikes = np.maximum(spikes, np.maximum(.53 - r, r - .725))
    teeth = .362 + .026 * step(-.25, .25, np.cos(f * 18)); gear = np.maximum(np.maximum(r - teeth, .300 - r), np.abs(z) - .036); gc = np.tile(GUN * 1.15, (n, 1)); band = r < .322; gc[band] = MAG * .85
    arms = np.full(n, 9.); hub = np.full(n, 9.)
    for g in np.radians([28, 152, 270]): u, v = turn(x, y, g); arms = np.minimum(arms, box2(u - .41, v, .065, .030, .008) + np.maximum(np.abs(z) - .026, 0)); hub = np.minimum(hub, np.maximum(np.hypot(u - .415, v) - .042, np.abs(z) - .046))
    stem = np.maximum(box2(x, y + .60, .085, .15, .02), np.abs(z) - .060)
    return [(ring, c, glow), (spikes, PUR * 1.1), (gear, gc, np.where(band, .42, 0.)), (arms, PUR), (hub, SIL), (stem, GUN)]

ROOT = np.array([.87, .60, -.36])
def wing(p):
    x, y, z = (p - ROOT).T; z = z + .30 * np.maximum(x, 0); n = len(p); best = np.full(n, 9.); c = np.tile(PUR, (n, 1))
    for i, (t, L, w) in enumerate(zip([.60, .36, .12, -.30, -.56, -.84], [1.16, 1.30, 1.24, 1.26, 1.26, 1.08], [.175, .200, .190, .185, .200, .185])):
        u, v = turn(x, y, t); d, s, k = feather(u, v, L, w, -.24); half = .013 + .010 * np.clip(1 - k * k, 0, 1)
        q = slab(d, z - .060 + .024 * i + .06 * np.clip(s, 0, 1)**2, half, .007); m = q < best; best = np.where(m, q, best)
        col = np.tile(PUR if i % 2 == 0 else DEEP * 1.18, (n, 1)); kk = np.where(z - .060 + .024 * i + .06 * np.clip(s, 0, 1)**2 > 0, -k, k) + .10; dark = kk < 0; col[dark] = BLK; chev = np.mod(s * 2.7 + np.abs(kk) * .32 + .17 * i, 1.)
        col[(chev > .55) & (chev < .60) & dark] = GUN; col[(np.abs(kk) < .075) & (s < .93)] = SIL; col[(chev < .065) & ~dark & (s > .16)] = SIL; c[m] = col[m]
    r = np.hypot(x, y); zz = (p - ROOT)[:, 2]
    hub = np.maximum(np.linalg.norm(np.c_[x, y, zz * 1.05], axis=1) - .170, np.abs(zz) - .118); hc = np.tile(PUR, (n, 1)); hc[np.abs(r - .128) < .006] = PUR * .4; hc[r < .112] = GUN
    gem = ellipsoid(np.c_[x, y, np.abs(zz)], (0, 0, .112), (.082, .082, .040)); post = chain(p - ROOT, [(0, 0, 0), (-.30, -.16, .06)], [.075, .085])[0]
    return [(best, c), (hub, hc), (gem, np.clip(CYN * (.75 + 2.2 * np.maximum(.16 + y - x, 0)[:, None]), 0, 255), .85), (post, GUN)]

OUT = 1.34
def rods(p, x):
    y, z = p[:, 1], p[:, 2]; r = np.hypot(y, z); m = np.c_[x, np.abs(y), np.abs(z)]
    core = np.maximum(r - .095 - .018 * step(-.2, .2, np.sin(x * 70)), np.maximum(x - .02, -.62 - x)); rod = np.maximum(np.hypot(m[:, 1] - .15, m[:, 2] - .15) - .030, np.maximum(x - .02, -.62 - x))
    return [(core, GUN), (rod, PUR)]
def stack(r, x, steps, back=-.075, rim=.43):
    """A turned disc: how high its face stands from each radius in."""
    top = np.full(len(r), steps[0][1])
    for (a, h) in steps[1:]: top = np.where(r < a, top + (h - top) * step(0, .012, a - r), top)
    e = np.maximum(r - rim, np.maximum(x - top, back - x)); c = np.maximum(r - rim + .020, 0); f = np.maximum(np.maximum(x - top + .020, back + .020 - x), 0)
    return np.where((c > 0) & (f > 0), np.hypot(c, f) - .020, e)
def shield(p):
    x = p[:, 0] - OUT; y, z = p[:, 1], p[:, 2]; r = np.hypot(y, z); n = len(p); a, b = z, y
    d = stack(r, x, [(.43, .030), (.370, .044), (.288, .054), (.242, .050), (.150, .062), (.112, .068), (.086, .058)]); c = np.tile(BLK * 1.15, (n, 1)); g = np.zeros(n)
    for lim, col, gl in ((.370, PUR, 0), (.288, MAG * .88, .42), (.242, PUR * .92, 0), (.150, BLK, 0), (.112, MAG * .9, .5), (.086, BLK, 0)): m = (r < lim) & (x > -.02); c[m] = col; g[m] = gl
    moon = (np.hypot(a, b) < .070) & (np.hypot(a - .032, b - .021) > .064) & (x > 0); c[moon] = SIL
    for k in range(8): u, v = turn(a, b, k * np.pi / 4 + .2); m = (np.abs(v) < .006) & (u > .246) & (u < .366) & (x > 0); c[m] *= .4; g[m] = 0; m = np.hypot(u - .400, v) < .014; c[m] = SIL * .7
    return [(d, c, g)] + rods(p, x)
def gear(p):
    p = p * [-1, 1, 1]; x = p[:, 0] - OUT; a, b = p[:, 2], p[:, 1]; r = np.hypot(a, b); n = len(p); f = np.arctan2(b, a); teeth = .395 + .035 * step(-.25, .25, np.cos(f * 14))
    d = np.maximum(stack(r, x, [(.43, .036), (.312, .044)]), r - teeth); c = np.tile(GUN * 1.1, (n, 1)); g = np.zeros(n); m = (r < .312) & (x > -.02); c[m] = PUR; m = (np.abs(r - .283) < .012) & (x > 0); c[m] = MAG * .88; g[m] = .45
    u, v = turn(a, b, .6); moon = np.maximum(np.maximum(np.hypot(u, v) - .222, .192 - np.hypot(u - .090, v)), np.abs(x - .040) - .030)
    q = np.c_[x - .040, u - .070, v]; stone = ellipsoid(q, (0, 0, 0), (.040, .058, .058)); seat = np.maximum(np.hypot(q[:, 1], q[:, 2]) - .076, np.abs(x - .036) - .022)
    return [(d, c, g), (moon, SIL), (seat, SIL), (stone, MAG, .8)] + rods(p, x)

def arm(p):
    """The left arm, its fist raised in front of the chest."""
    s, e, w = np.array([.50, .78, .52]), np.array([.72, .50, .76]), np.array([.54, .52, 1.06]); ax = (w - e) / np.linalg.norm(w - e)
    t = (p - e) @ ax; L = np.linalg.norm(w - e); r = np.linalg.norm(p - e - t[:, None] * ax, axis=1)
    fore = chain(p, [e + ax * .05, w - ax * .06], [.108, .088])[0]; c = np.tile(PUR, (len(p), 1)); c[np.abs(t - .16) < .006] = PUR * .4
    cuff = np.maximum(r - .112, np.abs(t - L + .085) - .030) - .006; h = p - w - ax * .055; side = np.cross(ax, [0, 1., 0]); side /= np.linalg.norm(side); up = np.cross(side, ax)
    q = np.c_[h @ side, h @ up, h @ ax]; fist = box(q, (0, 0, 0), (.082, .090, .088), .036); fc = np.tile(BLK * 1.35, (len(p), 1)); fc[(np.abs((q[:, 1] / .045 + .5) % 1 - .5) < .07) & (q[:, 2] > -.02)] = BLK * .5
    return [(chain(p, [s, e], [.092, .080])[0], BLK), (sphere(p, e, .100), GUN), (fore, c), (cuff, SIL), (fist, fc)]
FIST = np.array([-.54, .52, 1.06]); FIST = FIST + np.array([.18, .02, .30]) / np.linalg.norm([.18, .02, .30]) * .055
POLE = np.array([-.13, 1., .05]); POLE = POLE / np.linalg.norm(POLE)
def staff(p):
    q = p - FIST; t = q @ POLE; off = q - t[:, None] * POLE; r = np.linalg.norm(off, axis=1); lo, hi = -.66, .66; n = len(p)
    pole = np.maximum(r - .030, np.maximum(lo - t, t - hi)); rings = np.maximum(r - .043, np.min([np.abs(t - k) for k in (-.44, -.20, .20, .42)], 0) - .024); knob = sphere(q, POLE * lo, .058)
    S = np.array([-1., 0, 0]); S = S - (S @ POLE) * POLE; S /= np.linalg.norm(S); W = np.cross(S, POLE); u = off @ S; v = t - .80; w = q @ W; rr = np.hypot(u - .06, v)
    g = np.arctan2(v, u - .06); peaks = ((-1.12, .17), (-.60, .23), (-.02, .27), (.52, .21), (.98, .15)); edge = np.full(n, .285)
    for at, up in peaks: e = g - at; edge = np.maximum(edge, .285 + up * np.clip(np.where(e < 0, 1 + e / .50, 1 - e / .15), 0, 1)**1.7)
    fins = np.maximum(np.maximum((rr - edge) * .62, .200 - rr), (np.abs(g) - 1.40) * .28); moon = np.maximum(rr - .285, .250 - np.hypot(u + .060, v - .050))
    fc = np.tile(PUR, (n, 1)); fc[rr > .285 + (edge - .285) * .42 + .012] = SIL
    return [(pole, PUR), (rings, BLK * 1.2), (knob, PUR), (slab(moon, w, .030, .014), SIL), (slab(fins, w, .017, .006), fc), (sphere(q, POLE * hi, .062), BLK * 1.3)]

def leg(front):
    hip = np.array([.44, -.60, .46 if front else -.46]); foot = np.array([.60, -1.27, .70 if front else -.68])
    def f(p):
        h = np.clip((hip[1] - p[:, 1]) / (hip[1] - foot[1]), -.3, 1.2); x = p[:, 0] - hip[0] - (foot[0] - hip[0]) * h; z = p[:, 2] - hip[2] - (foot[2] - hip[2]) * h; y = p[:, 1]; r = np.hypot(x, z); n = len(p)
        core = np.maximum(r - .095, np.maximum(foot[1] + .10 - y, y - hip[1] - .10)); shin = np.maximum(np.maximum(r - np.interp(y, [-1.14, -.86, -.70], [.108, .138, .118]), -1.13 - y), y + .72); c = np.tile(PUR, (n, 1)); c[np.abs(x) < .007] = PUR * .4
        knee = np.maximum(r - .158, np.abs(y + .845 - .10 * np.clip((z if front else -z) / .15, -1, 1)) - .048) - .008; cuff = np.maximum(r - .122, np.abs(y + 1.085) - .026) - .006
        hoof = np.maximum(np.maximum(r - np.interp(y, [-1.27, -1.12], [.172, .118]), -1.27 - y), y + 1.115); hc = np.tile(BLK * 1.2, (n, 1)); hc[(np.abs(x) < .008) & ((z if front else -z) > 0)] = BLK * .4
        bolt = np.maximum(np.hypot(y + .85, z) - .034, np.abs(x) - .185)
        return [(core * .9, BLK), (sphere(np.c_[x, y, z], (0, hip[1] - .06, 0), .135), GUN), (shin * .9, c), (knee * .9, SIL), (cuff * .9, SIL), (hoof * .85, hc), (bolt, GUN)]
    return f


def closed_parts(faces): return [body('body', shut, R0, faces, node='all')]
def open_parts(faces):
    k = faces / 26000
    def P(name, shapes, lo, hi, cell, n, node): s, c = mix(shapes); return Part(name, s, c, lo, hi, cell, int(n * k), node=node)
    out = [body('body', spread, R0, faces, node='body'),
           P('head', head, (-.40, .50, -.02), (.40, 1.68, .80), .0085, 9500, 'head'), P('bust', bust, (-.82, .54, -.02), (.82, 1.42, .78), .011, 5000, 'head'),
           P('halo', halo, (-.79, .50, -.17), (.79, 2.08, .05), .0095, 9000, 'halo'),
           P('wing_l', wing, (.45, -.85, -.98), (2.34, 1.36, -.12), .011, 9000, 'wing_l'), P('wing_r', mirror(wing), (-2.34, -.85, -.98), (-.45, 1.36, -.12), .011, 9000, 'wing_r'),
           P('shield', shield, (.68, -.47, -.47), (1.45, .47, .47), .010, 7600, 'disc_l'), P('gear', gear, (-1.45, -.47, -.47), (-.68, .47, .47), .010, 7600, 'disc_r'),
           P('arm_l', arm, (.36, .34, .38), (.90, .92, 1.25), .011, 2600, 'arm_l'), P('arm_r', mirror(arm), (-.90, .34, .38), (-.36, .92, 1.25), .011, 2600, 'arm_r'), P('staff', staff, (-1.32, -.24, .92), (-.32, 1.82, 1.28), .0085, 5200, 'arm_r')]
    for nm, fr in (('f', True), ('b', False)):
        z = (.26, .92) if fr else (-.92, -.26); f = leg(fr)
        out += [P(f'leg_{nm}l', f, (.22, -1.31, z[0]), (.82, -.46, z[1]), .012, 2300, f'leg_{nm}l'), P(f'leg_{nm}r', mirror(f), (-.82, -1.31, z[0]), (-.22, -.46, z[1]), .012, 2300, f'leg_{nm}r')]
    return out
# where each moving piece turns and slides: its place when open, and folded into the ball
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, .62, .22]), halo=dict(at=HALO, fold=(0, .68, -.62), turn=(0, .835)), disc_l=dict(at=(OUT, 0, 0), fold=(.93, 0, 0)), disc_r=dict(at=(-OUT, 0, 0), fold=(-.93, 0, 0)),
    wing_l=dict(at=ROOT, fold=(.78, .48, -.38), turn=(1, 1.15)), wing_r=dict(at=ROOT * [-1, 1, 1], fold=(-.78, .48, -.38), turn=(1, -1.15)), arm_l=dict(at=(.5, .7, .6), fold=(.28, .35, .0)), arm_r=dict(at=(-.5, .7, .6), fold=(-.28, .35, .0)),
    **{f'leg_{k}{s}': dict(at=(sx * .44, -.6, sz * .46), fold=(sx * .30, -.16, sz * .28)) for k, sz in (('f', 1), ('b', -1)) for s, sx in (('l', 1), ('r', -1))})

LIFT = 1.27 - .944   # from the closed ball's ground to the soles of the hooves

if __name__ == '__main__':
    out = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; which = sys.argv[3] if len(sys.argv) > 3 else 'both'; scale = .5 / .965; forms = []
    if which != 'open': m, p = build(closed_parts(32000), size); forms.append(('ball_closed', dict(closedSwap=True), m, p, {}))
    if which != 'closed': m, p = build(open_parts(23000), size); forms.append(('ball_open', dict(openSwap=True, _lift=LIFT), m, p, MOVES))
    print(out, write(out, forms, scale) // 1000, 'KB')
