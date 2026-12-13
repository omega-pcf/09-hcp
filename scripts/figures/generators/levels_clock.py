#!/usr/bin/env python3
# Family wiring -- ROUTING ONLY.  Everything from `import sys` down to the
# end of seccion_54() is the author's file verbatim: fuentes_figuras/figura7_niveles_v206.py
# of the work-9 round (sha256 55a9796279ecc18686af4841913de14fda4ebf6f667f0dfa062f7cbd852a795e).  What the pipeline added is the
# registry wrapper: utils.apply_rc() for the determinism pins (forced
# SOURCE_DATE_EPOCH, pdf.fonttype=42) and a temporary chdir so his own
# fig.savefig("fig_levels_clock.pdf") lands in images/.  The numerics are untouched.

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

"""Figura 7 de kk_golden_throat_v206: informacion, reloj y memoria a lo largo de los niveles (seccion 54 de reproduce_v206.py).
Uso: python3 figura7_niveles_v206.py  ->  fig_levels_clock.pdf"""
import sys

def seccion_54():
    """Informacion, reloj y memoria a lo largo de los niveles sigma = 0..6, en cinco columnas alineadas por nivel:
    la fase (1/2) cos(theta), theta = eps(sigma) t, en la ventana comun 2 tau(0), con el punto eps tau = pi;
    el throat que se abre, z = phi^sigma, con las fronteras de las tejas (A -> AB, B -> A) naciendo en su nivel;
    el hexagono de area S(sigma) con las celdas de Z[omega]; el periodo que se cierra, tau = M phi^-sigma, con las
    mismas fronteras; y una sola cuerda sobre anillos de radio proporcional a tau(sigma), con fase 2 pi phi^(u+1):
    phi^sigma vueltas de sigma a sigma+1. Cada relacion se comprueba antes de dibujarse; los anchos, los colores,
    la inclinacion de la cuerda y el tamano comun de los hexagonos son convenciones del dibujo."""
    import numpy as np, math
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm"})
    phi = (1 + 5 ** .5) / 2; L = math.log(phi); LEV = range(7)
    M = 6 * math.sqrt(3) * math.pi / L; eps0 = L / (6 * math.sqrt(3))
    assert abs(eps0 * M - math.pi) < 1e-12                                   # eps0 M = pi
    eps = lambda s: eps0 * phi ** s; tau = lambda s: M * phi ** (-s); z = lambda s: phi ** s
    assert all(abs(eps(s) * tau(s) - math.pi) < 1e-12 for s in LEV)         # media vuelta en el periodo propio
    assert all(abs(z(s) * tau(s) - M) < 1e-9 for s in LEV)                  # z tau = M en cada nivel
    S = lambda s: math.pi * phi ** s
    assert all(abs(S(s) - M * eps(s)) < 1e-9 for s in LEV)                  # S = M eps
    # teselado de los anillos
    words = ["AAB"]
    for _ in range(6): words.append("".join({"A": "AB", "B": "A"}[c] for c in words[-1]))
    def bounds(w):
        wid = [1 if c == "A" else 1 / phi for c in w]; c = np.cumsum([0] + wid); return c / c[-1]
    for s in range(6):
        b0, b1 = bounds(words[s]), bounds(words[s + 1]); assert all(np.min(abs(b1 - x)) < 1e-12 for x in b0)
    for s in LEV:
        A, B = words[s].count("A"), words[s].count("B"); assert abs(math.pi * (A / phi ** 2 + B / phi ** 3) - S(s)) < 1e-9 * S(s)
    # hexagono de area S con celdas de Z[omega]
    s_ = math.sqrt(2 / math.sqrt(3)); a_ = np.array([s_, 0.]); b_ = np.array([s_ / 2, s_ * math.sqrt(3) / 2])
    I_, J_ = np.meshgrid(np.arange(-30, 31), np.arange(-30, 31)); PL = I_.ravel()[:, None] * a_ + J_.ravel()[:, None] * b_
    ROT = math.pi / 6
    def inside(p, Rh):
        ang = np.arctan2(p[:, 1], p[:, 0]) - ROT; rr = np.hypot(p[:, 0], p[:, 1]); kk = np.mod(ang, math.pi / 3) - math.pi / 6
        return rr * np.cos(kk) <= Rh * math.cos(math.pi / 6) + 1e-9
    cR = s_ / math.sqrt(3); CV = np.array([[cR * math.cos(math.pi / 6 + j * math.pi / 3), cR * math.sin(math.pi / 6 + j * math.pi / 3)] for j in range(6)])
    cells = []
    for s in LEV:
        Rh = math.sqrt(2 * S(s) / (3 * math.sqrt(3))); pts = PL[inside(PL, Rh)]
        cells.append((Rh, pts, np.array([inside(c + CV, Rh).all() for c in pts])))
    assert [len(c[1]) for c in cells] == [1, 7, 7, 13, 19, 31, 55]

    INK = "#333333"; RED = "#c0392b"; BLU = "#2f6db3"; TEAL = "#1a8f8f"
    fig = plt.figure(figsize=(15.0, 11.0)); ax = fig.add_axes([0.01, 0.01, 0.98, 0.93]); ax.set_aspect("equal"); ax.axis("off")
    dy = 1.0; Y = lambda s: s * dy
    XF0, XF1 = 0.0, 2.3            # Fourier
    XO = 3.55; HWO = 0.80          # throat que se abre
    XH = 5.15; RD = 0.38           # hexagonos
    XC = 6.85; HWC = 0.80          # throat que se cierra
    XS0, XS1 = 8.15, 9.55          # el resorte
    # ---- (1) la fase en la ventana comun [0, tau(0)]
    amp = 0.30
    for s in LEV:
        t = np.linspace(0, 1, 1500); th = eps(s) * 2 * tau(0) * t        # theta = eps(sigma) t, t en unidades de 2 tau(0)
        ax.plot(XF0 + (XF1 - XF0) * t, Y(s) + amp * np.cos(th), color=BLU, lw=0.9)
        ax.plot([XF0, XF1], [Y(s)] * 2, color="0.8", lw=0.4, zorder=0)
        tf = tau(s) / (2 * tau(0))                                       # fin del periodo propio: theta = pi
        assert abs(eps(s) * 2 * tau(0) * tf - math.pi) < 1e-12
        assert abs(eps(s) * 2 * tau(0) / (2 * math.pi) - phi ** s) < 1e-12   # phi^sigma vueltas en la ventana
        ax.plot(XF0 + (XF1 - XF0) * tf, Y(s) - amp, "o", color=RED, ms=3.5, zorder=4)
        ax.text(XF1 + 0.05, Y(s), f"{phi ** s:.2f}", fontsize=9.1, va="center", color=INK)
    ax.text(XF1 + 0.05, Y(6) + 0.33, "turns", fontsize=8.8, ha="left", color=INK, style="italic")
    # ---- (2) y (4) los dos throats, con las mismas fronteras
    def throat(xc, hw0, sign, lw):
        hw = lambda u: hw0 * phi ** (sign * (u - (6 if sign > 0 else 0)))  # abre: hw0 phi^(u-6); cierra: hw0 phi^-u
        u = np.linspace(0, 6, 400)
        ax.plot(xc - hw(u), Y(u), "k", lw=1.0); ax.plot(xc + hw(u), Y(u), "k", lw=1.0)
        for s in range(6):
            uu = np.linspace(s, 6, 200)
            new = [b for b in bounds(words[s])[1:-1] if s == 0 or np.min(abs(bounds(words[s - 1]) - b)) > 1e-12]
            for b in new:                                                  # cada frontera nace en su nivel y sigue arriba
                ax.plot(xc + (2 * b - 1) * hw(uu), Y(uu), color=TEAL, lw=lw)
                ax.plot(xc + (2 * b - 1) * hw(s), Y(s), "o", color=TEAL, ms=1.8)
        for s in LEV:
            ax.plot([xc - hw(s), xc + hw(s)], [Y(s)] * 2, "k", lw=0.5)
        return hw
    hwo = throat(XO, HWO, +1, 0.5); hwc = throat(XC, HWC, -1, 0.3)
    assert all(abs(hwo(s) * hwc(s) - HWO * HWC * phi ** -6) < 1e-12 for s in LEV)   # anchos inversos: producto constante
    # ---- (3) los hexagonos, al mismo tamano
    for s in LEV:
        Rh, pts, full = cells[s]; fh = RD / Rh
        Hx = np.array([[Rh * math.cos(ROT + j * math.pi / 3), Rh * math.sin(ROT + j * math.pi / 3)] for j in range(7)])
        hp = plt.Polygon(np.c_[XH + fh * Hx[:, 0], Y(s) + fh * Hx[:, 1]], closed=True, fill=False, ec="k", lw=0.8, zorder=3); ax.add_patch(hp)
        for c, f in zip(pts, full):
            Vc = c + CV; q = plt.Polygon(np.c_[XH + fh * Vc[:, 0], Y(s) + fh * Vc[:, 1]], closed=True, fc="white" if f else "0.8", ec="k", lw=0.3)
            ax.add_patch(q); q.set_clip_path(hp)
    # ---- (5) el resorte: una sola cuerda, de nivel en nivel. Radio r0 phi^-u y fase theta(u) = 2 pi phi^(u+1):
    #      entre sigma y sigma+1 da exactamente phi^sigma vueltas (phi^2 = phi + 1); paso / radio constante.
    RS0 = 0.42; KA = 0.45; XSc = (XS0 + XS1) / 2
    thf = lambda u: 2 * math.pi * phi ** (u + 1)
    for s in range(6):
        assert abs((thf(s + 1) - thf(s)) / (2 * math.pi) - phi ** s) < 1e-9          # phi^sigma vueltas por nivel
    u = np.linspace(0, 6, 40000); r = RS0 * phi ** (-u); th = thf(u)
    xs = XSc + r * np.cos(th); ys = Y(u) + KA * r * np.sin(th)
    back = np.sin(th) > 0
    ax.plot(np.where(~back, xs, np.nan), ys, color=BLU, lw=1.0); ax.plot(np.where(back, xs, np.nan), ys, color=BLU, lw=0.5, alpha=0.4)
    xL, xR = XC + HWC + 0.12, XSc + RS0 + 0.18                               # los niveles: lineas horizontales del mismo largo
    for s in LEV:
        ax.plot([xL, xR], [Y(s)] * 2, color="0.45", lw=0.9, zorder=0)
    for s in LEV:
        ax.text(xR + 0.06, Y(s), f"$r\\propto\\varphi^{{-{s}}}$", fontsize=9.1, va="center", color=INK)
        if s < 6:
            ax.text(xR + 0.06, Y(s) + 0.5, f"{phi ** s:.2f} turns", fontsize=9.1, va="center", color=INK, style="italic")
    # ---- etiquetas
    for s in LEV:
        ax.text(-0.15, Y(s), f"$\\sigma={s}$\n$S={S(s):.2f}$\n$\\varepsilon/\\varepsilon_0={phi**s:.2f}$\n$\\tau={tau(s):.1f}$", fontsize=9.1, ha="right", va="center", color=INK)
    H6 = Y(6) + 0.62
    for x, txt in [((XF0 + XF1) / 2, "the clock $\\frac{1}{2}\\cos\\theta$, $\\theta=\\varepsilon(\\sigma)t$,\nover the window $2\\tau(0)$;\n$\\bullet$ its half-turn, $\\varepsilon\\tau=\\pi$"),
                   (XO, "the throat opens,\n$z(\\sigma)=\\varphi^{\\sigma}$: the tile\nboundaries branch"),
                   (XH, "the hexagon\nof area $S(\\sigma)$,\nat equal size"),
                   (XC, "the period closes,\n$\\tau(\\sigma)=M\\varphi^{-\\sigma}$: the same\nboundaries compact"),
                   ((XC + HWC + 0.12 + XSc + RS0 + 0.18) / 2, "one cord on rings of\nradius $\\propto\\tau(\\sigma)$, from the side:\n$\\varphi^{\\sigma}$ turns from $\\sigma$ to $\\sigma+1$")]:
        ax.text(x, H6, txt, ha="center", va="bottom", fontsize=9.8, color=INK, style="italic")
    ax.text((XF0 + XS1) / 2 - 0.4, Y(6) + 1.45, "Information, clock and memory along the levels", ha="center", fontsize=16.8, color=INK)
    ax.text((XF0 + XS1) / 2 - 0.4, -0.75, "$z(\\sigma)\\,\\tau(\\sigma)=M_{\\mathrm{PCF}}$ and $S(\\sigma)=M_{\\mathrm{PCF}}\\,\\varepsilon(\\sigma)$ at every level; the widths of the two throats are drawn on a common scale",
            ha="center", fontsize=10.5, color="0.4")
    ax.set_xlim(-1.45, XS1 + 0.55); ax.set_ylim(-1.0, Y(6) + 1.75)
    fig.savefig("fig_levels_clock.pdf", bbox_inches="tight", pad_inches=0.05); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura de los niveles: eps0 M = pi, eps tau = pi, z tau = M, S = M eps; phi^sigma vueltas de sigma a sigma+1; ok")


@register("levels_clock")
def generate_levels_clock(output_dir: Path, verbose: bool = False) -> None:
    """Draw fig_levels_clock.pdf into output_dir (the repository's images/)."""
    if verbose:
        print("    Drawing fig_levels_clock.pdf ...")
    apply_rc()  # shared pins, before every figure
    previous_dir = Path.cwd()
    os.chdir(output_dir)  # his savefig("fig_levels_clock.pdf") is relative: route it into images/
    try:
        seccion_54()
    finally:
        os.chdir(previous_dir)


if __name__ == "__main__":
    # One dispatch, through the pin module: python generators/levels_clock.py
    generate_levels_clock(Path(__file__).resolve().parents[3] / "images")
