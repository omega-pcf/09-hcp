#!/usr/bin/env python3
# Family wiring -- ROUTING ONLY.  Everything from `import sys` down to the
# end of seccion_44() is the author's file verbatim: fuentes_figuras/figura1_background_v207.py
# of the work-9 round (sha256 8dfcd5056cde62fa023572e017794173ee4672115272c0a4e6c32793ef6612cc).  What the pipeline added is the
# registry wrapper: utils.apply_rc() for the determinism pins (forced
# SOURCE_DATE_EPOCH, pdf.fonttype=42) and a temporary chdir so his own
# fig.savefig("fig_background.pdf") lands in images/.  The numerics are untouched.

import os
import sys
from pathlib import Path

# Keep the parent directory (scripts/figures) importable so this module
# resolves `generators` and `utils` both under scripts/figures/main.py and
# when it is executed directly.
_parent_dir = Path(__file__).resolve().parent.parent
if str(_parent_dir) not in sys.path:
    sys.path.insert(0, str(_parent_dir))

from generators import register
from utils import apply_rc

"""Figura 1 de kk_golden_throat_v206: una sola estructura, vista a la vez (seccion 44 de reproduce_v206.py).
Uso: python3 figura1_background_v206.py  ->  fig_background.pdf"""
import sys

def seccion_44():
    """Figura del Background (fig:background): el toro y la tercera dirección; de la diagonal a la cara;
    cada dimensión desde la siguiente; los anillos del throat teselados. Cada enunciado dibujado se comprueba."""
    import numpy as np, math, itertools, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    plt.rcParams.update({"font.family":"serif","mathtext.fontset":"cm","font.size":9})
    phi=(1+5**.5)/2; pb=(1-5**.5)/2; L=math.log(phi); M=6*3**.5*math.pi/L
    INK="#333333"; RED="#c0392b"; BLU="#2f6db3"; GOLD="#c99a2e"; GRN="#2e8b57"; TEAL="#5aa6a6"; VIO="#7b4fa0"
    t=np.linspace(0,2*np.pi,300); w=np.exp(2j*np.pi/3)
    fig=plt.figure(figsize=(17,21))
    def head(x,y,txt,sub,col=INK):
        fig.text(x,y,txt,ha="center",va="top",fontsize=12,color=col); fig.text(x,y-0.0105,sub,ha="center",va="top",fontsize=9,color="0.4")
    def band(y,txt): fig.text(0.5,y,txt,ha="center",va="top",fontsize=12.5,color=INK,style="italic")
    def sep(y): fig.add_artist(Line2D([0.04,0.96],[y,y],color="0.85",lw=.8))
    X3=(0.17,0.50,0.83)
    fig.suptitle("One structure, seen at once",fontsize=15,y=0.995)

    # ======== fila 1: la tercera dirección, en |z| = 1/2
    band(0.975,"The torus and the third direction")
    TRI=[("P",RED,0),("C",GRN,1),("F",BLU,2)]; R=0.5; V3=[R*w**k for k in range(3)]
    assert np.allclose([abs(v) for v in V3],0.5)
    def clean3d(ax,lim,zl):
        ax.set_xlim(-lim,lim); ax.set_ylim(-lim,lim); ax.set_zlim(-zl,zl); ax.set_axis_off(); ax.view_init(20,-120)
    axT=fig.add_axes([0.01,0.795,0.32,0.155],projection="3d")
    def cliff(a,b):
        Xc=np.stack([np.cos(a),np.sin(a),np.cos(b),np.sin(b)])/np.sqrt(2); return Xc[:3]/(1-Xc[3])
    aa,bb=np.meshgrid(np.linspace(0,2*np.pi,40),np.linspace(0,2*np.pi,40)); Pc=cliff(aa,bb)
    assert np.allclose((np.hypot(Pc[0],Pc[1])-np.sqrt(2))**2+Pc[2]**2,1,atol=1e-9)
    wv=np.linspace(0,2*np.pi,400); KK=dict(color="k",lw=0.35)
    for c_ in np.linspace(0,2*np.pi,24,endpoint=False):
        axT.plot(*cliff(wv,0*wv+c_),**KK); axT.plot(*cliff(0*wv+c_,wv),**KK)
    axT.plot(*cliff(wv,0*wv+np.pi),color="k",lw=1.6); axT.plot(*cliff(0*wv,wv),color="k",lw=1.6,ls="--")
    axT.set_xlim(-2.1,2.1); axT.set_ylim(-2.1,2.1); axT.set_zlim(-1.1,1.1); axT.set_box_aspect((1,1,2.2/4.2)); axT.set_axis_off(); axT.view_init(elev=28,azim=-58)
    head(X3[0],0.955,"(a)  the torus","$T^2=\\mathbb{C}/M_{\\rm PCF}\\mathbb{Z}[i]$, $\\tau=i$: two cycles of equal length,\n$M$ (solid) and $Mi$ (dashed) (§8)")
    ax=fig.add_axes([0.36,0.785,0.28,0.145],projection="3d")
    for a_ in np.linspace(0,2*np.pi,24,endpoint=False): ax.plot([R*np.cos(a_)]*2,[R*np.sin(a_)]*2,[-1.2,1.2],color="k",lw=.35)
    for g_ in np.linspace(-0.75,0.75,7):
        ax.plot([g_,g_],[-0.75,0.75],[-phi*.75,phi*.75],color="k",lw=.3,alpha=.7); ax.plot([-0.75,0.75],[g_,g_],[phi*g_]*2,color="k",lw=.3,alpha=.7)
    ax.plot(R*np.cos(t),R*np.sin(t),-1.2+0*t,"k",lw=1.0); ax.plot(R*np.cos(t),R*np.sin(t),phi*R*np.sin(t),"k",lw=1.6)
    for nm,col,k in TRI:
        v=V3[k]; ax.scatter([v.real],[v.imag],[-1.2],c=col,s=14,depthshade=False); ax.scatter([v.real],[v.imag],[phi*v.imag],c=col,s=40,depthshade=False)
        ax.plot([v.real]*2,[v.imag]*2,[-1.2,phi*v.imag],color=col,lw=.7,ls=":"); ax.text(v.real*1.5,v.imag*1.5,phi*v.imag,nm,color=col,fontsize=11,weight="bold")
    ax.view_init(elev=18,azim=-125); ax.set_box_aspect((1,1,1.4)); ax.set_axis_off()
    head(X3[1],0.955,"(b)  the third direction","the ring $|z|=\\frac{1}{2}$ and the plane $z=\\varphi y$:\nthe triad lifts without a kernel (§8)")
    ax=fig.add_axes([0.70,0.80,0.26,0.132]); ax.set_aspect("equal"); ax.axis("off")
    sq=R/2**.5
    for i in range(-3,4): ax.plot([i*sq]*2,[-3*sq,3*sq],color="#9fd6d6",lw=.5); ax.plot([-3*sq,3*sq],[i*sq]*2,color="#9fd6d6",lw=.5)
    ax.plot(R*np.cos(t),R*np.sin(t),"--",color="0.5",lw=.9)
    ax.fill([v.real for v in V3],[v.imag for v in V3],color="#c9a0d6",alpha=.5); ax.plot([v.real for v in V3+[V3[0]]],[v.imag for v in V3+[V3[0]]],"k",lw=1.2)
    ax.add_patch(plt.Rectangle((0,0),sq,sq,fill=False,ec="#1a8f8f",lw=2))
    for nm,col,k in TRI:
        v=V3[k]; ax.plot(v.real,v.imag,"o",color=col,ms=9)
        ax.text(v.real+(.06 if k==0 else 0),v.imag+(.08 if k==1 else -.1 if k==2 else 0),f"{nm} ({120*k}°)",color=col,fontsize=9.5,weight="bold",ha="left" if k==0 else "center",va="center")
    ax.set_xlim(-3.1*sq,3.1*sq); ax.set_ylim(-3.1*sq,3.1*sq)
    head(X3[2],0.955,"(c)  from $120^\\circ$ to $90^\\circ$","the triangle of $\\mathbb{Z}[\\omega]$ and the square cell of $\\mathbb{Z}[i]$,\n$\\tau=i$ (§8)")
    sep(0.78)

    # ======== fila 2: de 1D a 3D
    band(0.7720,"From the diagonal to the face")
    E=[(a,b) for a,b in itertools.combinations(list(itertools.product([0,1],repeat=3)),2) if sum(x!=y for x,y in zip(a,b))==1]
    def prj(d,up):
        d=np.array(d,float); d/=np.linalg.norm(d); up=np.array(up,float); a1=np.cross(up,d); a1/=np.linalg.norm(a1); a2=np.cross(d,a1)
        return lambda p: np.array([np.array(p,float)@a1,np.array(p,float)@a2])
    def slerp(a,b,u):
        a=np.array(a,float)/np.linalg.norm(a); b=np.array(b,float)/np.linalg.norm(b); o=math.acos(np.clip(a@b,-1,1)); return (math.sin((1-u)*o)*a+math.sin(u*o)*b)/math.sin(o)
    AX=[RED,GRN,BLU]
    def cubeview(ax,d,up,face=False):
        f=prj(d,up); c=f((.5,.5,.5))
        for a,b in E: A,Bq=f(a)-c,f(b)-c; ax.plot([A[0],Bq[0]],[A[1],Bq[1]],color="0.55",lw=1)
        for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)-c,xytext=f((0,0,0))-c,arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
        if face:
            q=[f(p)-c for p in [(0,0,1),(1,0,1),(1,1,1),(0,1,1)]]; ax.fill([p[0] for p in q],[p[1] for p in q],color="#1a8f8f",alpha=.18)
        ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.1,1.1)
    d0=(1,1,1); d1=(1e-3,1e-3,1); up=(0,1,0); f=prj(d0,(0,0,1)); Pr=[f(e)-f((0,0,0)) for e in np.eye(3)]
    assert np.allclose([math.degrees(math.acos(Pr[i]@Pr[j]/np.linalg.norm(Pr[i])/np.linalg.norm(Pr[j]))) for i,j in [(0,1),(1,2),(0,2)]],120)
    assert np.allclose([np.linalg.norm(p)**2 for p in Pr],2/3)
    TT=["along $(1,1,1)$: axes at $120^\\circ$, $|\\cdot|^2=\\frac{2}{3}$","turning, $\\frac{1}{3}$","turning, $\\frac{2}{3}$","an axis faces us: the square face [R]","the cells from one corner, sides $M\\varphi^{\\sigma}$"]
    W5=0.16; xs5=[0.035+i*0.19 for i in range(5)]
    sides=[M*phi**s for s in range(6)]
    for i in range(5):
        ax=fig.add_axes([xs5[i],0.635,W5,0.11]); ax.set_aspect("equal"); ax.axis("off")
        if i==0:
            for p in itertools.product(range(-2,3),repeat=3):
                q=f(p); ax.plot(*q,"o",color="0.3" if sum(p)%3 else RED,ms=2.4)
            for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)*1.8,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
            ax.set_xlim(-2.4,2.4); ax.set_ylim(-2.4,2.4)
        elif i<4: cubeview(ax,slerp(d0,d1,i/3) if i<3 else d1,up,face=(i==3))
        else:
            for s in range(6):
                d=phi**s; ax.add_patch(plt.Rectangle((0,0),d,d,fill=False,ec="#1a8f8f",lw=1.1,alpha=0.35+0.11*s)); ax.text(d+.1,d,f"{sides[s]:.0f}",fontsize=7,color="0.35")
                assert abs((L/(6*3**.5))*phi**s*M*phi**-s-math.pi)<1e-12
            ax.set_xlim(-.4,12.5); ax.set_ylim(-.4,12.5)
        fig.text(xs5[i]+W5/2,0.6270,TT[i],ha="center",va="top",fontsize=8.8,color="0.35")
        if i<4: fig.text(xs5[i]+W5+0.015,0.6900,"→",fontsize=18,ha="center",va="center",color="0.45")
    fig.text(0.5,0.6090,"(d)  the turn from the diagonal to the face is a reading [R]; the passage the paper proves is (c). The cell of level $\\sigma$ has side $M\\varphi^{\\sigma}$ and carries the phase $\\varepsilon_0M\\varphi^{2\\sigma}$ (§8)",ha="center",va="top",fontsize=9,color="0.4")
    sep(0.5900)

    # ======== fila 3: el cubo que gira
    band(0.5820,"Each dimension from the next one up: one cut and projection per step")
    ax=fig.add_axes([0.05,0.3950,0.26,0.125])
    pts=[(a,b) for a in range(-12,13) for b in range(-9,10)]
    X1=np.array([a+b*phi for a,b in pts]); X2=np.array([a+b*pb for a,b in pts])
    k=(abs(X1)<12)&(abs(X2)<4); ax.plot(X1[k],X2[k],".",color="0.65",ms=3)
    xs=np.linspace(-12,12,2000)
    for s_ in (1,-1):
        with np.errstate(divide="ignore"): yv=s_/xs
        yv[abs(yv)>4]=np.nan; ax.plot(xs,yv,color=RED,lw=.9,ls="-" if s_==1 else "--")
    for n in range(-4,6):
        x,y=phi**n,(pb)**n; assert abs(x*y-(-1)**n)<1e-9
        if abs(x)<12 and abs(y)<4: ax.plot(x,y,"o",mfc="none",mec=RED,ms=6); ax.text(x+.2,y+.15,f"$\\varphi^{{{n}}}$",fontsize=7,color=RED)
    ax.axhspan(-1,phi-1,color=BLU,alpha=.12); win=k&(X2>=-1)&(X2<phi-1); ax.plot(X1[win],X2[win],"o",color=BLU,ms=3)
    ch=np.sort(X1[win]); ax.plot(ch,0*ch-3.6,"|",color=BLU,ms=9); ax.axhline(-3.6,color=BLU,lw=.6)
    gaps=set(np.round(np.diff(ch),6)); assert gaps<= {round(1.0,6),round(phi,6)} and len(gaps)==2
    ax.set_xlim(-12,12); ax.set_ylim(-4,4); ax.set_xlabel("$x=a+b\\varphi$",fontsize=8,color="0.35"); ax.set_ylabel("$\\bar x=a+b\\bar\\varphi$",fontsize=8,color="0.35",labelpad=1)
    ax.tick_params(labelsize=7,colors="0.5")
    for s_ in ax.spines.values(): s_.set_color("0.75")
    head(X3[0],0.5580,"(e)  1D from 2D","$a+b\\varphi\\mapsto(x,\\bar x)$, units on $x\\bar x=\\pm1$; the window $[-1,\\varphi-1)$\ngives the Fibonacci chain, gaps $1$ and $\\varphi$ (§8)")
    ax=fig.add_axes([0.35,0.3800,0.30,0.17],projection="3d"); n3=np.ones(3)/3**.5
    LAY=[VIO,TEAL,GOLD]
    P3=np.array(list(itertools.product(range(3),repeat=3)),float); c0=np.array([-1.3]*3)
    e1=np.array([1,-1,0])/2**.5; e2=np.cross(n3,e1); uu,vv=np.meshgrid([-2.4,2.4],[-2.4,2.4])
    ax.plot_surface(*(c0[:,None,None]+uu*e1[:,None,None]+vv*e2[:,None,None]),color=TEAL,alpha=.12,lw=0)
    proj=P3-((P3-c0)@n3)[:,None]*n3; sh={}
    for p,q in zip(P3,proj):
        col=LAY[int(p.sum())%3]; ax.scatter(*p,c=col,s=14,depthshade=False); ax.plot(*np.c_[p,q],color=col,lw=.3,alpha=.4); sh.setdefault(tuple(np.round(q,9)),[]).append(p)
    for q,ps in sh.items(): ax.scatter(*q,c=LAY[int(ps[0].sum())%3],s=8+12*len(ps),edgecolor="k" if len(ps)>1 else "none",depthshade=False)
    assert len(sh)==19 and all(len({int(p.sum())%3 for p in ps})==1 for ps in sh.values())
    for Lc in (3,5,7):
        pp=np.array(list(itertools.product(range(Lc),repeat=3)),float); assert len({tuple(np.round([p@e1,p@e2],9)) for p in pp})==3*Lc*Lc-3*Lc+1
    ax.plot([-1.3,2.8],[-1.3,2.8],[-1.3,2.8],"k",lw=1.3); ax.text(2.9,2.9,2.9,"$(1,1,1)$",fontsize=8)
    ax.view_init(14,-20); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[1],0.5580,"(f)  2D from 3D","$\\mathbb{Z}^3$ along its diagonal gives $\\mathbb{Z}[\\omega]$; layers $i+j+k$ mod 3;\noutlined: the kernel $\\mathbb{Z}(1,1,1)$")
    fig.text(X3[1],0.3770,"$\\{0,\\dots,L-1\\}^3$ casts $3L^2-3L+1$ shadows: $19, 61, 127$ for $L=3,5,7$\n(§8)",ha="center",va="top",fontsize=9,color="0.4")
    ax=fig.add_axes([0.69,0.3800,0.28,0.17],projection="3d")
    V=[]
    for s1 in (1,-1):
        for s2 in (1,-1): p=(0,s1,s2*phi); V+=[p,(p[1],p[2],p[0]),(p[2],p[0],p[1])]
    V=np.array(V,float); assert np.allclose((V**2).sum(1),phi+2) and phi+2<4
    Ed=[(i,j) for i,j in itertools.combinations(range(12),2) if abs(((V[i]-V[j])**2).sum()-4)<1e-9]; assert len(Ed)==30
    for i,j in Ed: ax.plot(*np.c_[V[i],V[j]],color="#7a5c2e",lw=.8)
    ax.scatter(*V.T,c="#6a3d9a",s=28,depthshade=False)
    for ii in range(3):
        Rr=np.array([[0,1,phi],[0,-1,phi],[0,-1,-phi],[0,1,-phi]],float)[:,[(0-ii)%3,(1-ii)%3,(2-ii)%3]]
        s1_,s2_=np.linalg.norm(Rr[0]-Rr[1]),np.linalg.norm(Rr[1]-Rr[2]); assert abs(max(s1_,s2_)/min(s1_,s2_)-phi)<1e-12
        ax.add_collection3d(Poly3DCollection([Rr],facecolor=LAY[ii],alpha=.2,edgecolor=LAY[ii]))
    ax.view_init(18,30); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[2],0.5580,"(g)  3D","the icosahedron $(0,\\pm1,\\pm\\varphi)$ and its cyclic permutations;\n$|v|^2=\\varphi+2<4$: kissing $12$ (§8)")
    sep(0.3550)

    # ======== fila 4: las tejas y el throat de lado
    band(0.347,"The rings of the throat: each level one ring, tiled at its boundary")
    words=["AAB"]
    for _ in range(12): words.append("".join({"A":"AB","B":"A"}[c] for c in words[-1]))
    def bd(wd):
        wid=[1 if c=="A" else 1/phi for c in wd]; c=np.cumsum([0]+wid); return c/c[-1]
    F=[0,1]
    for _ in range(20): F.append(F[-1]+F[-2])
    for s_ in range(13):
        A_,B_=words[s_].count("A"),words[s_].count("B")
        assert len(words[s_])==F[s_+4] and A_==F[s_+3] and B_==F[s_+2]
        assert abs(math.pi*(A_/phi**2+B_/phi**3)-math.pi*phi**s_)<1e-9
        if s_<12: assert all(np.min(abs(bd(words[s_+1])-x))<1e-12 for x in bd(words[s_]))
    NL=7; LEV=list(range(NL))
    # (h) las tejas, sigma=6 arriba ... sigma=0 abajo
    axH=fig.add_axes([0.04,0.085,0.27,0.205]); axH.axis("off")
    yrow=lambda s_: s_*1.0
    for s_ in LEV:
        b_=bd(words[s_])
        for i,c in enumerate(words[s_]): axH.add_patch(plt.Rectangle((b_[i],yrow(s_)),b_[i+1]-b_[i],.55,fc="0.78" if c=="A" else "white",ec="k",lw=.45))
        if s_<NL-1:
            b1=bd(words[s_+1])
            for i in range(len(words[s_])):
                for j in range(len(words[s_+1])):
                    if b_[i]-1e-12<=b1[j] and b1[j+1]<=b_[i+1]+1e-12: axH.plot([(b_[i]+b_[i+1])/2,(b1[j]+b1[j+1])/2],[yrow(s_)+.55,yrow(s_+1)],color="0.6",lw=.35)
        A_,B_=words[s_].count("A"),words[s_].count("B")
        axH.text(-0.03,yrow(s_)+.27,f"$\\sigma={s_}$",ha="right",va="center",fontsize=9,color="0.25")
        axH.text(1.03,yrow(s_)+.27,f"{A_+B_} = {A_}+{B_}",ha="left",va="center",fontsize=8.5,color="0.3")
    axH.set_xlim(-0.16,1.3); axH.set_ylim(-0.2,NL-0.3)
    head(0.19,0.322,"(h)  the ring of each level, unrolled","$AAB$, then $A\\to AB$, $B\\to A$; tiles $=$ long $+$ short;\nlines join a tile to its daughters; dotted: each strip to its ring in (i)")
    # (i) el throat, niveles 0..6, con las tejas largas sombreadas en la cara frontal
    axG=fig.add_axes([0.40,0.085,0.57,0.21]); axG.set_axis_off()
    def hgt(r): return np.arccosh(1/r)-np.sqrt(1-r*r)
    top=NL-1; rad=lambda s_: phi**(s_-top)
    Lh=hgt(rad(0)); xpos=lambda s_: Lh-hgt(rad(s_))
    r=np.geomspace(rad(0)*0.8,1,600); Xg=Lh-hgt(r)
    ee=0.16
    for s_ in LEV[:-1]:
        b_=bd(words[s_]); ss=np.linspace(s_,s_+1,25); rr=rad(ss); xx=np.array([xpos(q) for q in ss])
        for i,c in enumerate(words[s_]):
            th=np.linspace(2*np.pi*b_[i],2*np.pi*b_[i+1],30)
            if c=="A":
                fr=np.sin(th)>0
                if fr.sum()>1:
                    tf=th[fr]
                    X0=xpos(s_)+ee*rad(s_)*np.sin(tf); Y0=rad(s_)*np.cos(tf); X1=xpos(s_+1)+ee*rad(s_+1)*np.sin(tf[::-1]); Y1=rad(s_+1)*np.cos(tf[::-1])
                    axG.fill(np.r_[X0,X1],np.r_[Y0,Y1],color="0.82",lw=0,zorder=1)
            a0=2*np.pi*b_[i]
            if math.sin(a0)>0: axG.plot(xx+ee*rr*math.sin(a0),rr*math.cos(a0),color="k",lw=.4,zorder=2)
    axG.plot(Xg,r,"k",lw=1.0); axG.plot(Xg,-r,"k",lw=1.0)
    tb=np.linspace(0,np.pi,100)
    for s_ in LEV:
        rr=rad(s_); xs_=xpos(s_); assert s_==0 or abs(rr/rad(s_-1)-phi)<1e-12
        axG.plot(xs_+ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=1.3,zorder=3); axG.plot(xs_-ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=.6,ls="--",zorder=3)
        axG.text(xs_,-1.16,f"{s_}",ha="center",fontsize=10,color="0.25")
    axG.text(Lh/2,-1.36,"level $\\sigma$",ha="center",fontsize=10,color="0.4")
    axG.set_xlim(-0.05,Lh+0.3); axG.set_ylim(-1.42,1.12)
    head(0.62,0.322,"(i)  the throat, assembled","$e^{A}=\\varphi^{\\sigma}$, rings in the ratio $\\varphi$;\neach ring carries the tiles of (h), $S=\\pi(A/\\varphi^{2}+B/\\varphi^{3})=\\pi\\varphi^{\\sigma}$ exactly")
    fig.canvas.draw()
    FH=lambda xy: fig.transFigure.inverted().transform(axH.transData.transform(xy))
    FG=lambda xy: fig.transFigure.inverted().transform(axG.transData.transform(xy))
    for s_ in LEV:
        p=FH((1.27,yrow(s_)+.27)); q=FG((xpos(s_),rad(s_)))
        fig.add_artist(Line2D([p[0],q[0]],[p[1],q[1]],color="0.7",lw=.6,ls=":"))
    fig.text(0.5,0.072,"Drawn $\\sigma=0,\\dots,6$: $3,5,8,13,21,34,55$ tiles. The same substitution continues to the bottom $\\sigma_{\\rm IR}=12$, where the ring has $987=610+377$ tiles (§8).",ha="center",fontsize=9.5,color="0.35")
    fig.text(0.5,0.05,"Colours are conventions of the drawing: P, C, F and the axes $e_1,e_2,e_3$ in red, green, blue;\nthe layers of (f) and the rectangles of (g) in violet, teal, gold.",ha="center",va="bottom",fontsize=9,color="0.4")
    _DIAG=set()

    # --- textos legibles sin cambiar el tamaño de la figura (v138) ---
    # Cada texto sube a un tamaño objetivo y se encoge solo si choca con otro texto, con el dibujo
    # de otro panel o con el borde de su columna; nunca baja de su tamaño original.
    import matplotlib.text as _mt
    from matplotlib.transforms import IdentityTransform as _Id
    from mpl_toolkits.mplot3d import proj3d as _p3
    def _bb(tx):
        if hasattr(tx,'_z') and tx.axes is not None and tx.axes.name=='3d':
            x,y=tx.get_position(); z=tx._z
            xp,yp,_=_p3.proj_transform(x,y,z,tx.axes.get_proj()); X,Y=tx.axes.transData.transform((xp,yp))
            tmp=_mt.Text(X,Y,tx.get_text(),fontsize=tx.get_fontsize(),fontweight=tx.get_fontweight(),
                         ha=tx.get_ha(),va=tx.get_va(),transform=_Id(),fontproperties=tx.get_fontproperties())
            tmp.set_fontsize(tx.get_fontsize()); tmp.set_figure(fig); return tmp.get_window_extent(_R)
        return tx.get_window_extent(_R)
    fig.canvas.draw(); _R=fig.canvas.get_renderer(); _W,_H=fig.bbox.width,fig.bbox.height
    _T0=fig.get_tightbbox(_R).transformed(fig.dpi_scale_trans)   # contorno original, en px
    _cols=[(0.01,0.325),(0.34,0.66),(0.675,0.99)]
    def _slot(tx):
        x,y=tx.get_position(); s=tx.get_fontsize()
        if tx.axes is not None: return None
        if abs(x-0.5)<1e-6 and abs(y-0.3770)>1e-6: return (0.03,0.97)
        if abs(x-0.5)<1e-6: return (0.33,0.67)
        for i in range(5):
            if abs(x-(xs5[i]+W5/2))<1e-6: return (max(0.005,xs5[i]-0.03),min(0.995,xs5[i]+W5+0.03))
        if abs(x-0.19)<1e-6 and y<0.33: return (0.01,0.37)
        if abs(x-0.62)<1e-6: return (0.37,0.99)
        if abs(x-0.5)>1e-6 and abs(y-0.3770)<1e-6: return (0.33,0.97)
        for a,b in _cols:
            if a<=x<=b: return (a,b)
        return None
    def _contenido0(ax):
        bbs=[]
        for art in list(ax.lines)+list(ax.patches)+list(ax.collections):
            try:
                bb=art.get_window_extent(_R)
                if bb.width>0 and bb.height>0 and bb.width<_W and bb.height<_H: bbs.append(bb)
            except Exception: pass
        if ax.axison and ax.name!="3d":
            bbs.append(ax.get_tightbbox(_R,bbox_extra_artists=[]))
        return bbs
    _obj=[]
    def _cont_all():
        return {id(a_):(a_,[c for c in _contenido0(a_)]) for a_ in fig.axes}
    for tx in list(fig.texts)+[t_ for a_ in fig.axes for t_ in a_.texts]+[a_.xaxis.label for a_ in fig.axes]+[a_.yaxis.label for a_ in fig.axes]:
        if not tx.get_text() or not tx.get_visible(): continue
        s0=tx.get_fontsize()
        if tx.get_text()=="→": continue
        if tx.axes is None:
            tgt={15:18.5,12.5:16.0,12:15.0}.get(s0,15.5) if s0>=12 else 15.5
        else:
            tgt=max(s0*1.5,12.5)
        _obj.append([tx,s0,tgt,_slot(tx),set()])
    _orig={id(o[0]):o[1] for o in _obj}
    _c0={id(a_):_contenido0(a_) for a_ in fig.axes}
    for o in _obj:
        bb=_bb(o[0])
        for a_ in fig.axes:
            if a_ is o[0].axes: continue
            for n_,c in enumerate(_c0[id(a_)]):
                if bb.overlaps(c): o[4].add((id(a_),n_))
        if o[0].axes is None:
            for ln in fig.lines:
                try:
                    if bb.overlaps(ln.get_window_extent(_R)): o[4].add(('L',id(ln)))
                except Exception: pass
    for o in _obj: o[0].set_fontsize(o[2])
    for a_ in fig.axes:
        if a_.xaxis.get_visible(): a_.tick_params(labelsize=11)
    _heads=[(t1,t2) for t1 in fig.texts for t2 in fig.texts if t1 is not t2 and abs(t1.get_position()[0]-t2.get_position()[0])<1e-9
            and 0.009<t1.get_position()[1]-t2.get_position()[1]<0.0115 and _orig.get(id(t1),0)>_orig.get(id(t2),0)]
    _y0={id(t2):t2.get_position()[1] for _,t2 in _heads}
    _pares={frozenset((id(a),id(b))) for a,b in _heads}
    _par=lambda a,b: frozenset((id(a),id(b))) in _pares
    for it in range(60):
        for t1,t2 in _heads:   # el subtítulo baja lo que crezca el título
            fig.canvas.draw(); b1=_bb(t1)
            x2,_=t2.get_position(); t2.set_position((x2,min(_y0[id(t2)],(b1.y0-8)/_H)))
        fig.canvas.draw()
        cont={id(a_):_contenido0(a_) for a_ in fig.axes}
        bbs=[(o,_bb(o[0])) for o in _obj]
        malos=set()
        for i,(o,bb) in enumerate(bbs):
            tx=o[0]
            if bb.x0<_T0.x0 or bb.x1>_T0.x1 or bb.y1>_T0.y1 or bb.y0<_T0.y0: malos.add(i)
            if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): malos.add(i)
            for j,(p,cc) in enumerate(bbs):
                if j>i and not _par(o[0],p[0]) and bb.padded(6).overlaps(cc): malos.add(i); malos.add(j)
            for a_ in fig.axes:
                if a_ is tx.axes: continue
                for n_,c in enumerate(cont[id(a_)]):
                    if (id(a_),n_) not in o[4] and bb.overlaps(c): malos.add(i); break
        _idx={id(o[0]):k for k,o in enumerate(_obj)}
        for t1,t2 in _heads:
            if _idx.get(id(t2)) in malos and id(t1) in _idx: malos.add(_idx[id(t1)])
        malos={i for i in malos if _obj[i][0].get_fontsize()>_obj[i][1]+1e-9}
        if not malos: break
        for i in malos:
            o=_obj[i]; o[0].set_fontsize(max(o[1],o[0].get_fontsize()*0.96))
        _sub_ok() if False else None
    def _choca(o,razon=False):
        fig.canvas.draw(); bb=_bb(o[0]); tx=o[0]
        if bb.x0<_T0.x0 or bb.x1>_T0.x1 or bb.y1>_T0.y1 or bb.y0<_T0.y0: return "borde" if razon else True
        if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): return "columna" if razon else True
        for p_ in _obj:
            if p_ is not o and not _par(o[0],p_[0]) and bb.padded(6).overlaps(_bb(p_[0])): return ("texto "+p_[0].get_text()[:20]) if razon else True
        if tx.axes is None:
            for ln in fig.lines:
                try:
                    c=ln.get_window_extent(_R)
                    if c.width<_W*0.9 and bb.overlaps(c) and ('L',id(ln)) not in o[4]: return "linea de figura" if razon else True
                except Exception: pass
        for k_,a_ in enumerate(fig.axes):
            if a_ is tx.axes: continue
            for n_,c in enumerate(_contenido0(a_)):
                if (id(a_),n_) not in o[4] and bb.overlaps(c): return f"panel {k_} {a_.name}" if razon else True
        return False
    def _sub_ok():
        for t1,t2 in _heads:
            fig.canvas.draw(); b1=_bb(t1); x2,_=t2.get_position(); t2.set_position((x2,min(_y0[id(t2)],(b1.y0-8)/_H)))
    for _pas in range(3):     # crecer de nuevo, de a poco, mientras no choque
        for o in _obj:
            while o[0].get_fontsize()<o[2]-1e-9:
                s=o[0].get_fontsize(); o[0].set_fontsize(min(o[2],s*1.04)); _sub_ok()
                if _choca(o) or any(_choca(p_) for p_ in _obj if p_[0] in [t2 for t1,t2 in _heads if t1 is o[0]]):
                    o[0].set_fontsize(s); _sub_ok(); break
    for o in _obj:
        if o[0].get_text() in _DIAG:
            s=o[0].get_fontsize(); o[0].set_fontsize(s*1.04); print("RAZON",o[0].get_text()[:25],s,_choca(o,True)); o[0].set_fontsize(s)
    if False:
        fig.canvas.draw(); cont={id(a_):_contenido0(a_) for a_ in fig.axes}
        for o in _obj:
            if o[0].get_text() in _DIAG:
                tx=o[0]; s=tx.get_fontsize(); tx.set_fontsize(s*1.1); fig.canvas.draw(); bb=_bb(tx)
                why=[]
                if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): why.append("ancho de columna")
                for p_ in _obj:
                    if p_[0] is not tx and bb.padded(6).overlaps(_bb(p_[0])): why.append("texto: "+p_[0].get_text()[:25])
                for k_,a_ in enumerate(fig.axes):
                    if a_ is tx.axes: continue
                    for c in cont[id(a_)]:
                        if bb.overlaps(c): why.append(f"dibujo del panel {k_} ({a_.name}) {c.bounds}"); break
                tx.set_fontsize(s); print("DIAG",tx.get_text()[:30],why[:4])
    _grupos={}
    for o in _obj:
        tx=o[0]
        if tx.axes is not None: g=('ax',id(tx.axes),o[1])
        elif id(tx) in [id(a) for a,_ in _heads]: g=('titulo',)
        elif id(tx) in [id(b) for _,b in _heads]: g=('sub',round(_y0[id(tx)],3))
        else: g=('fig',round(tx.get_position()[1],3),o[1])
        _grupos.setdefault(g,[]).append(o)
    for g,os_ in _grupos.items():
        crecidos=[o for o in os_ if o[0].get_fontsize()>o[1]+1e-9]
        if not crecidos: continue
        m=min(o[0].get_fontsize() for o in crecidos)
        for o in crecidos: o[0].set_fontsize(m)
    _sub_ok()
    _AGRANDADOS=[(o[0].get_text()[:40],round(o[1],1),round(o[0].get_fontsize(),1)) for o in _obj]
    fig.savefig("fig_background.pdf",bbox_inches="tight"); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura del Background: ok")


@register("background")
def generate_background(output_dir: Path, verbose: bool = False) -> None:
    """Draw fig_background.pdf into output_dir (the repository's images/)."""
    if verbose:
        print("    Drawing fig_background.pdf ...")
    apply_rc()  # shared pins, before every figure
    previous_dir = Path.cwd()
    os.chdir(output_dir)  # his savefig("fig_background.pdf") is relative: route it into images/
    try:
        seccion_44()
    finally:
        os.chdir(previous_dir)


if __name__ == "__main__":
    # One dispatch, through the pin module: python generators/background.py
    generate_background(Path(__file__).resolve().parents[3] / "images")
