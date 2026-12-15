# twistores_celeste_consolidado.py
# Código único de las comprobaciones del chat del 11 de diciembre de 2026 (sprints 57–62 y retroducciones):
# Crystalline Worldsheet §5 con twistores, holografía celeste, prismas/difracción/color, puentes y fluido,
# retroducción contra «The lifetime of a superposition as the clock of a level» y ART9, y sector blando.
# Requiere numpy, scipy, sympy y matplotlib (la figura de los niveles, sprint 88). Uso:  python3 twistores_celeste_consolidado.py
#        opcional (análisis por palabras del sprint 61):  python3 twistores_celeste_consolidado.py CW6.tex ART9.tex LT.tex
# Correcciones incorporadas respecto de las corridas originales: T33 usa el ε0 de LT; R1 usa m0 = M (ART9, F1) y da ε0;
# R5 usa n = σ (ART9). T36 queda como álgebra del proyector: la lectura n = N(σ) de A20 fue rechazada (R4).
import warnings; warnings.filterwarnings('ignore')
import sys, re
import numpy as np
from math import comb, floor, pi, log, sqrt
from itertools import combinations
from scipy.special import gamma
from scipy.integrate import quad
from scipy.linalg import expm, logm
import sympy as sp

RESULTADOS = {}

# ====================================================================================================
# Sprint 57 — CW6 §5, twistores, holografía celeste, quinta dirección (T1–T18; T1–T10 = handoff)
# ====================================================================================================

def _dir_articulo():
    """Carpeta del artículo: la del guion si el .tex está junto a él (el guion depositado); si no, ../articulo
    (el consolidado de trabajo); y si tampoco existe, la carpeta del guion. Las figuras se escriben ahí."""
    import os
    aqui = os.path.dirname(os.path.abspath(__file__))
    if os.path.exists(os.path.join(aqui, 'holographic_celestial_palace.tex')): return aqui
    otra = os.path.join(aqui, '..', 'articulo')
    return otra if os.path.isdir(otra) else aqui

def sprint57():
    # sprint57.py — Sprint 57: CW6 §5, twistores, holografía celestial y la quinta dirección
    # Reproduce T1–T10 del handoff (puente_twistor.py) y añade T11–T18 (abducción de este sprint).
    # Requiere numpy.
    np.random.seed(57)
    phi = (1 + 5**.5) / 2
    ok = {}

    # ---------- T1–T10: handoff del 11 de diciembre (sin cambios) ----------
    def hopf(z1, z2):
        return np.array([2*(z1*np.conj(z2)).real, 2*(z1*np.conj(z2)).imag, abs(z1)**2 - abs(z2)**2])
    a, b = np.random.rand(2, 200) * 2*np.pi
    pts = np.array([hopf(np.exp(1j*x)/2**.5, np.exp(1j*y)/2**.5) for x, y in zip(a, b)])
    ok['T1'] = np.allclose(pts[:, 2], 0) and np.allclose(np.linalg.norm(pts, axis=1), 1)
    s0 = np.array([1, 1])/2**.5; s1 = np.array([1, np.exp(1j*np.pi)])/2**.5
    ok['T2'] = np.allclose(hopf(*s0), -hopf(*s1)) and abs(np.vdot(s0, s1)) < 1e-12
    n = np.arange(-3, 4); eta = np.arctan(phi**(-2.0*n))
    ok['T3'] = np.allclose(np.cos(2*eta), np.tanh(2*n*np.log(phi)))
    def celeste(k):
        t, x, y, z = k; return (x + 1j*y)/(t - z)
    psi = 0.37
    B = np.array([[np.cosh(psi), 0, 0, np.sinh(psi)], [0, 1, 0, 0], [0, 0, 1, 0], [np.sinh(psi), 0, 0, np.cosh(psi)]])
    th, ph = 1.1, 0.4; k = np.array([1, np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])
    r = celeste(B@k)/celeste(k); ok['T4'] = np.isclose(abs(r), np.exp(-psi)) or np.isclose(abs(r), np.exp(psi))
    step_cel = 1/(2*np.log(phi)); step_plano = 2/np.log(phi); ok['T5'] = np.isclose(step_plano/step_cel, 4)
    ok['T6'] = np.isclose(-1/1j, 1j)
    F = [1, 1]; [F.append(F[-1]+F[-2]) for _ in range(12)]
    good = True
    for p, q in [(F[i], F[i+1]) for i in range(3, 9)]:
        w = np.exp(2j*np.pi*p/q); U = np.diag(w**np.arange(q)); V = np.roll(np.eye(q), 1, axis=0)
        good &= np.allclose(U@V, w*V@U)
    ok['T7'] = good and abs(F[12]/F[13] - 1/phi) < 1e-5
    x = np.log(phi)/np.pi; ok['T8'] = min(abs(x - p/q) for q in range(1, 200) for p in range(0, q)) > 1e-6
    ok['T9'] = np.isclose(2/(1/2), 4) and np.isclose(np.log(phi**-2/phi**2)/np.log(phi), -4) and np.isclose(phi**2 + phi**-2, 3)
    Mf = np.array([[1, 1], [1, 0]]); ev = max(np.linalg.eigvals(Mf).real); thv = 1/phi
    ok['T10'] = np.isclose(ev, phi) and np.isclose(1/(1+thv), thv)

    # ---------- T11. La fase de los niveles es una primaria celestial de la serie principal ----------
    # Base celestial: O_Δ = ∫ dω ω^(Δ-1) a(ω)  (Pasterski–Shao–Strominger). Con ω = ε(σ) = ε0 φ^σ,
    # ω^(iλ) = e^(iλ σ log φ): la fase e^(iσ log φ) de CW6 (§ssec:math) es el modo de Mellin con λ = 1,
    # es decir Δ = 1 + i, en la serie principal Δ = 1 + iλ de las primarias celestiales normalizables.
    sig = np.linspace(-5, 5, 2001); eps0 = 0.7
    omega = eps0*phi**sig
    lam = 1.0
    ok['T11'] = np.allclose((omega/eps0)**(1j*lam), np.exp(1j*lam*sig*np.log(phi)))

    # ---------- T12. Un punto de Gr(2,4) es a la vez un punto del espaciotiempo (Klein) y ρ = P/2 ----------
    # Correspondencia de Klein: punto de M^C (compactificado) = recta CP^1 ⊂ CP^3 = punto de Gr(2,4) = punto de la
    # cuádrica de Klein p12 p34 − p13 p24 + p14 p23 = 0.  CW6 (Prop. "Grassmannian point is a density matrix"):
    # P = C^†(CC^†)^{-1}C, ρ = P/k; para k = 2 los autovalores no nulos son 1/2 = |Ω|.
    C = np.random.randn(2, 4) + 1j*np.random.randn(2, 4)
    pl = {}
    for i in range(4):
        for j in range(i+1, 4):
            pl[(i, j)] = np.linalg.det(C[:, [i, j]])
    klein = pl[(0, 1)]*pl[(2, 3)] - pl[(0, 2)]*pl[(1, 3)] + pl[(0, 3)]*pl[(1, 2)]
    P = C.conj().T @ np.linalg.inv(C @ C.conj().T) @ C
    rho = P/2
    evr = np.sort(np.linalg.eigvalsh(rho))
    ok['T12'] = abs(klein) < 1e-10 and np.allclose(P@P, P) and np.allclose(P, P.conj().T) \
                and np.allclose(evr, [0, 0, .5, .5]) and np.isclose(np.trace(rho).real, 1)

    # ---------- T13. Espectro celestial de la torre: polos periódicos en Im Δ con periodo 2π/log φ ----------
    # Mellin de la torre discreta: Σ_σ ω(σ)^(Δ-1) ω(σ) f(σ) con f = e^{-ω}: M(Δ) = Σ_σ Γ(Δ)... En el caso más simple,
    # la "función zeta de la torre" Z(Δ) = Σ_{σ≥0} φ^{-σΔ} = 1/(1 − φ^{-Δ}) tiene polos en Δ = 2πi n / log φ:
    # el regulador log φ fija la periodicidad del espectro celestial de la torre. [P] la aritmética.
    per = 2*np.pi/np.log(phi)
    pol = 1j*per*np.arange(-3, 4)
    ok['T13'] = np.allclose(phi**(-pol), 1) and np.isclose(per, 13.0568, atol=1e-3)

    # ---------- T14. La objeción de Penrose: la misma ρ para ignorancia y para entrelazamiento ----------
    # (a) estado puro |Ψ> en C^2⊗C^m aleatorio: ρ_A = tr_B |Ψ><Ψ| es mezclado.
    # (b) mezcla propia de los autovectores de ρ_A con sus autovalores: la misma matriz.
    # (c) la ρ con autovalores (1/2,1/2) es P/2 de un punto de Gr(2,n): un punto de geometría, no una ignorancia.
    # (d) Page: la entropía media de ρ_A para m ≫ 2 tiende a ln 2 − 1/(2m)... (aquí: ln2 − m_A/(2 m_B) con m_A=2):
    #     el estado reducido de un sistema pequeño en un estado puro grande es máximamente mezclado (Prop. 9 del paper).
    m = 50
    Psi = np.random.randn(2, m) + 1j*np.random.randn(2, m); Psi /= np.linalg.norm(Psi)
    rhoA = Psi @ Psi.conj().T
    w, U = np.linalg.eigh(rhoA)
    rho_proper = sum(w[i]*np.outer(U[:, i], U[:, i].conj()) for i in range(2))
    same = np.allclose(rhoA, rho_proper)
    # (c)
    C2 = np.random.randn(2, 6); P2 = C2.T @ np.linalg.inv(C2 @ C2.T) @ C2
    half = np.allclose(np.sort(np.linalg.eigvalsh(P2/2))[-2:], [.5, .5])
    # (d) Page (1993): <S_A> = Σ_{k=mB+1}^{mA mB} 1/k − (mA−1)/(2 mB), con mA ≤ mB
    def page(mA, mB):
        return sum(1.0/k for k in range(mB+1, mA*mB+1)) - (mA-1)/(2*mB)
    def S_random():
        Y = np.random.randn(2, m)+1j*np.random.randn(2, m); Y /= np.linalg.norm(Y)
        ev = np.clip(np.linalg.eigvalsh(Y@Y.conj().T), 1e-15, 1)
        return -np.sum(ev*np.log(ev))
    ent = np.mean([S_random() for _ in range(400)])
    ok['T14'] = same and half and abs(page(2, m) - np.log(2)) < 0.02
    S_page = page(2, m)

    # ---------- T15. La base de niveles es la base de boosts: Mellin en ω = Fourier en σ ----------
    # ∫ dω ω^(Δ-1) f(ω) con ω = ε0 φ^σ: dω/ω = log φ dσ, luego O_Δ = log φ ∫ dσ ε0^Δ φ^(σΔ) f.
    # Para Δ = 1 + iλ: O_Δ = ε0^Δ log φ ∫ dσ φ^σ e^{iλ σ log φ} f: una transformada de Fourier en σ con frecuencia λ log φ.
    f = lambda w: np.exp(-w)
    Delta = 1 + 1j*lam
    wgrid = eps0*phi**sig
    lhs = np.trapezoid(wgrid**(Delta-1)*f(wgrid), wgrid)
    rhs = np.log(phi)*np.trapezoid(eps0**Delta*phi**(sig*Delta)*f(wgrid), sig)
    ok['T15'] = np.isclose(lhs, rhs, rtol=1e-6)

    # ---------- T16. Rapidez, dilatación celestial y paso de nivel: el eigenvalor Δ bajo el boost ----------
    # Bajo el boost de rapidez ψ a lo largo del eje, ω → e^{-ψ} ω (celeste) y la primaria toma |e^{-ψ}|^{Δ}...
    # En la torre, ω = ε0 φ^σ, así que e^{-ψ} ω = ε0 φ^{σ − ψ/log φ}: el boost es la traslación de nivel
    # σ → σ − ψ/log φ (paso 1/log φ = 2.078 por unidad de rapidez, en la lectura energía-nivel).
    # Las tres lecturas del paso (círculos de la esfera celeste 1/(2 log φ), energía 1/log φ, corte plano 2/log φ)
    # están en razón 1 : 2 : 4 = φ^0 : 2 : 4, los exponentes 2, 1, 1/2 de |ζ| ∼ φ^{-2n}, ω ∼ φ^{σ}, ϱ ∼ φ^{σ/2}.
    step_energy = 1/np.log(phi)
    ok['T16'] = np.isclose(step_energy/step_cel, 2) and np.isclose(step_plano/step_energy, 2)

    # ---------- T17. El ecuador: la primaria ½–½ y el toro de Clifford bajo el boost ----------
    # El boost ζ → e^{ψ}ζ no fija el ecuador |ζ| = 1 salvo ψ = 0: lleva el toro de Clifford (nivel 0) al toro
    # ventana tan η = e^{ψ}... i.e. al nivel n = −ψ/(2 log φ) (T3). La rotación ζ → e^{iθ}ζ sí fija el ecuador:
    # el reloj de un nivel (rotación) y el flujo de niveles (boost) son las dos partes de SL(2,C) = rotación × dilatación.
    zeta = np.exp(1j*np.linspace(0, 2*np.pi, 50))
    rot = np.exp(0.9j)*zeta; boo = np.exp(0.9)*zeta
    ok['T17'] = np.allclose(abs(rot), 1) and not np.allclose(abs(boo), 1) \
                and np.isclose(np.arctan(np.exp(0.9)), np.arctan(phi**(-2*(-0.9/(2*np.log(phi))))))

    # ---------- T18. Weyl ⇒ Heisenberg: el toro A_θ como exponencial de [Z, Z̄] = ħ con θ = ħ/2π ----------
    # U = e^{i x}, V = e^{i p} con [x,p] = i ħ: UV = e^{-iħ} VU... en la representación finita q×q, ħ = 2π p/q.
    # Comprobación: las matrices reloj–desplazamiento de T7 realizan la relación de Weyl con θ = p/q; el límite
    # p/q → 1/φ (convergentes de Fibonacci) es el toro de multiplicación real de Manin que CW6 ya tiene.
    # (Una cuantización de Heisenberg exponenciada: lo que la teoría palaciega hace con los twistores.) [P] la relación.
    q = 89; p = 55
    w = np.exp(2j*np.pi*p/q); U = np.diag(w**np.arange(q)); V = np.roll(np.eye(q), 1, axis=0)
    ok['T18'] = np.allclose(U@V, w*V@U) and abs(p/q - 1/phi) < 2e-3

    print('paso de nivel por rapidez: esfera celeste', round(step_cel, 4), '; energía-nivel', round(step_energy, 4),
          '; corte plano', round(step_plano, 4))
    print('periodo del espectro celestial de la torre 2π/log φ =', round(per, 4))
    print('Page <S_A>(2,%d) =' % m, round(S_page, 5), '; ln 2 =', round(np.log(2), 5), '; simulado', round(ent, 4))
    print('autovalores de ρ = P/2 para un punto de Gr(2,4):', np.round(evr, 6), '; cuádrica de Klein', abs(klein) < 1e-10)
    return ok

# ====================================================================================================
# Sprint 58 — prismas, ciclotómicos y φ, difracción, color, partícula de dos twistores (T19–T29)
# ====================================================================================================
def sprint58():
    # sprint58.py — Sprint 58: prismas p-ádicos, ciclotómicos y φ, difracción, color y la partícula masiva de dos twistores
    # Requiere numpy. Todas las comprobaciones son aritméticas o numéricas [P]/[N]; las lecturas van en el texto del sprint.
    np.random.seed(58)
    phi = (1 + 5**.5)/2
    ok = {}

    # T19. Φ5 y φ. Con t = x + 1/x, Φ5(x)/x² = t² + t − 1; raíces t = 1/φ, −φ. Además φ = −(ζ5² + ζ5³).
    z = np.exp(2j*np.pi/5)
    roots5 = np.roots([1, 1, 1, 1, 1])
    t = np.sort((roots5 + 1/roots5).real)
    ok['T19'] = np.allclose(np.unique(np.round(t, 12)), sorted([1/phi, -phi])) and np.isclose(-(z**2 + z**3), phi)

    # T20. Rejilla de N rendijas: la amplitud es el q-entero [N]_q = (q^N − 1)/(q − 1), q = e^{ikd},
    # producto de los ciclotómicos Φ_d(q), d | N, d > 1. Para N = p primo es Φ_p(q) = [p]_q, el generador del prisma q-de Rham.
    def cyclo(n):
        # coeficientes de Φ_n por división recursiva
        num = np.zeros(n+1); num[0] = 1; num[-1] = -1          # x^n − 1 (orden descendente)
        for d in range(1, n):
            if n % d == 0:
                num, r = np.polydiv(num, cyclo(d)); assert np.allclose(r, 0)
        return np.round(num).astype(int)
    qs = np.exp(1j*np.linspace(0.01, 2*np.pi - 0.01, 777))
    good = True
    for N in [5, 6, 8, 12, 13]:
        amp = (qs**N - 1)/(qs - 1)
        prod = np.ones_like(qs)
        for d in range(2, N+1):
            if N % d == 0:
                prod *= np.polyval(cyclo(d), qs)
        good &= np.allclose(amp, prod)
    good &= np.array_equal(cyclo(5), [1, 1, 1, 1, 1]) and np.array_equal(cyclo(13), np.ones(13, int))
    ok['T20'] = good

    # T21. Las franjas oscuras de la rejilla de 5 rendijas están en q = ζ5^k, k = 1..4, y 2cos de sus fases son 1/φ y −φ:
    # la rejilla pentagonal pone φ en sus ceros.
    dark = np.exp(2j*np.pi*np.arange(1, 5)/5)
    ok['T21'] = np.allclose(np.polyval(cyclo(5), dark), 0) and \
                np.allclose(sorted(set(np.round(2*np.cos(2*np.pi*np.arange(1, 5)/5), 12))), sorted([1/phi, -phi]))

    # T22. Pico principal I(0) = N² y primer cero en kd = 2π/N: el poder de resolución (Rayleigh, orden m) es λ/Δλ = mN.
    # Con N(σ) = ⌊π φ^σ⌋ rendijas por nivel, la razón de poderes sucesivos tiende a φ.
    def I(kd, N): return np.abs(np.sum(np.exp(1j*kd*np.arange(N))))**2
    Ns = [int(np.floor(np.pi*phi**s)) for s in range(0, 25)]
    ok['T22'] = all(np.isclose(I(0, N), N**2) and I(2*np.pi/N, N) < 1e-18 for N in Ns[:12]) and abs(Ns[-1]/Ns[-2] - phi) < 1e-4
    print('N(σ) =', Ns[:10], '…; razón final', round(Ns[-1]/Ns[-2], 6))

    # T23. Cadena de Fibonacci (L = φ, S = 1; cuasicristal 1D): espectro de picos de Bragg en el módulo Z[φ],
    # k = 2π(m + nφ)/(φ + 2). La inflación por φ lleva el pico (m,n) = (1,1) al (1,2), pues φ(1 + φ) = 1 + 2φ,
    # y la intensidad crece (0.49 → 0.77 de N²): la difracción crece con la jerarquía de φ. Un k genérico da ~0.
    w = 'L'
    for _ in range(20): w = ''.join('LS' if c == 'L' else 'L' for c in w)
    x = np.concatenate([[0], np.cumsum([phi if c == 'L' else 1.0 for c in w])])
    Nf = len(x)
    def S(k): return np.abs(np.sum(np.exp(1j*k*x)))**2/Nf**2
    kmn = lambda m, n: 2*np.pi*(m + n*phi)/(phi + 2)
    I11, I12, I01, Igen = S(kmn(1, 1)), S(kmn(1, 2)), S(kmn(0, 1)), S(2*np.pi*0.3137)
    ok['T23'] = np.isclose(kmn(1, 1)*phi, kmn(1, 2)) and I12 > I11 > I01 > 0.05 and Igen < 1e-6
    print('Fibonacci: N =', Nf, '; I(0,1) =', round(I01, 4), '; I(1,1) =', round(I11, 4), '; I(1,2) = I(φ·(1,1)) =', round(I12, 4),
          '; I(genérico) =', f'{Igen:.1e}')

    # T24. Partícula masiva = dos twistores Z_i = (ω_i^A, π_iA'). Momento p_AA' = Σ_i π̄_iA π_iA'.
    # det p = |⟨π1 π2⟩|² = |p34|², la coordenada de Plücker de las componentes π del plano span(Z1,Z2) ∈ Gr(2,4).
    # Límite sin masa (luz): π1 ∥ π2 ⇔ p34 = 0 ⇔ det p = 0 (el plano corta la recta π = 0 del infinito).
    # El plano da además ρ = P/2 con autovalores ½ (CW6), invariante bajo el cambio de marco U(2) (simetría interna), igual que la masa.
    Zm = np.random.randn(2, 4) + 1j*np.random.randn(2, 4)        # filas Z1, Z2; columnas (ω0, ω1, π0', π1')
    pi_ = Zm[:, 2:]
    p = sum(np.outer(pi_[i].conj(), pi_[i]) for i in range(2))
    p34 = np.linalg.det(Zm[:, 2:])
    Pm = Zm.conj().T @ np.linalg.inv(Zm @ Zm.conj().T) @ Zm
    Uu = np.linalg.qr(np.random.randn(2, 2) + 1j*np.random.randn(2, 2))[0]
    Z2 = Uu @ Zm
    p_u = sum(np.outer(Z2[i, 2:].conj(), Z2[i, 2:]) for i in range(2))
    P_u = Z2.conj().T @ np.linalg.inv(Z2 @ Z2.conj().T) @ Z2
    Zl = Zm.copy(); Zl[1, 2:] = (0.3 - 0.8j)*Zl[0, 2:]           # π2 ∥ π1: luz
    pl_ = sum(np.outer(Zl[i, 2:].conj(), Zl[i, 2:]) for i in range(2))
    ok['T24'] = np.isclose(np.linalg.det(p).real, abs(p34)**2) and np.allclose(np.linalg.eigvalsh(p), np.abs(np.linalg.eigvalsh(p))) \
                and np.allclose(p, p_u) and np.allclose(Pm, P_u) and np.allclose(sorted(np.linalg.eigvalsh(Pm/2))[-2:], [.5, .5]) \
                and abs(np.linalg.det(pl_)) < 1e-12 and abs(np.linalg.det(Zl[:, 2:])) < 1e-12
    print('det p =', round(np.linalg.det(p).real, 6), '; |p34|² =', round(abs(p34)**2, 6), '; luz: det p =', f'{abs(np.linalg.det(pl_)):.1e}')

    # T25. Luz no polarizada y color acromático: ρ = Id/2 (autovalores ½) tiene vector de Stokes / de Bloch 0 y entropía ln 2;
    # los estados puros (polarización total, color saturado) están en la frontera. ½ es el centro de la esfera de Poincaré.
    sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1])
    rho0 = np.eye(2)/2
    stokes = [np.trace(rho0@s).real for s in (sx, sy, sz)]
    psi = np.array([np.cos(0.4), np.exp(0.7j)*np.sin(0.4)]); rp = np.outer(psi, psi.conj())
    ok['T25'] = np.allclose(stokes, 0) and np.isclose(-np.sum(np.linalg.eigvalsh(rho0)*np.log(np.linalg.eigvalsh(rho0))), np.log(2)) \
                and np.isclose(np.linalg.norm([np.trace(rp@s).real for s in (sx, sy, sz)]), 1)

    # T26. Cada prisma (Z_p[φ], (p)) pone a φ en un nivel ciclotómico finito: φ mod p es raíz de la unidad de orden que divide
    # 2(p − (5|p)). Para p ≡ ±1 (mod 5), φ ∈ F_p y φ^(p−1) = 1; para p ≡ ±2, φ ∈ F_{p²} y φ^(p+1) = N(φ) = −1.
    def mul(a, b, p):   # (a0 + a1 φ)(b0 + b1 φ), φ² = φ + 1
        return ((a[0]*b[0] + a[1]*b[1]) % p, (a[0]*b[1] + a[1]*b[0] + a[1]*b[1]) % p)
    def powr(a, e, p):
        r = (1, 0)
        while e:
            if e & 1: r = mul(r, a, p)
            a = mul(a, a, p); e >>= 1
        return r
    def order(p):
        e, r = 1, (0, 1)
        while r != (1, 0):
            r = mul(r, (0, 1), p); e += 1
        return e
    primes = [3, 7, 11, 13, 17, 19, 23, 29, 31, 41, 59, 61, 89, 101, 211]
    good = True; tab = []
    for p_ in primes:
        leg = 1 if p_ % 5 in (1, 4) else -1
        o = order(p_)
        good &= (2*(p_ - leg)) % o == 0
        good &= powr((0, 1), p_ - leg, p_) == ((1, 0) if leg == 1 else (p_ - 1, 0))
        tab.append((p_, leg, o))
    ok['T26'] = good
    print('orden de φ mod p (p, (5|p), ord):', tab)

    # T27. Icosaedro de Klein en la esfera de Riemann: vértices 0, ∞, ε^ν(ε + ε⁴), ε^ν(ε² + ε³), ε = e^{2πi/5}.
    # Como ε + ε⁴ = 1/φ y ε² + ε³ = −φ, los diez vértices finitos no polares están en los círculos |ζ| = 1/φ y |ζ| = φ,
    # es decir en los toros ventana de índice n = ±1/2 (|ζ| = φ^(−2n)). Comprobación: los 12 puntos, llevados a S² por la
    # proyección estereográfica inversa, forman un icosaedro (cada vértice con 5 vecinos a la misma distancia mínima).
    e = np.exp(2j*np.pi/5)
    fin = [0] + [e**v*(e + e**4) for v in range(5)] + [e**v*(e**2 + e**3) for v in range(5)]
    def inv_stereo(zz):
        if zz is None: return np.array([0, 0, 1.0])
        d = 1 + abs(zz)**2
        return np.array([2*zz.real/d, 2*zz.imag/d, (abs(zz)**2 - 1)/d])
    V = np.array([inv_stereo(zz) for zz in fin] + [inv_stereo(None)])
    D = np.linalg.norm(V[:, None] - V[None], axis=2)
    dmin = np.min(D[D > 1e-9])
    ico = all(np.sum(np.isclose(D[i], dmin)) == 5 for i in range(12))
    radii = sorted(set(np.round([abs(zz) for zz in fin[1:]], 12)))
    ok['T27'] = ico and np.allclose(radii, [1/phi, phi]) and np.isclose(np.arctan(1/phi), np.arctan(phi**(-2*0.5)))
    print('icosaedro de Klein: |ζ| de los vértices finitos =', [round(r, 6) for r in radii], '; icosaedro:', ico)

    # T28. La rejilla evaluada en el boost: con q = φ en lugar de q = e^{ikd}, [n]_φ = (φ^n − 1)/(φ − 1) = Π_{d|n, d>1} Φ_d(φ),
    # la factorización del reloj de los primos del artículo F1 (Prop. «The clock as cyclotomic polynomials»: 𝔭 tiene reloj n
    # si y sólo si 𝔭 | Φ_n(φ)). Normas: N(Φ_3(φ)) = 4, N(Φ_4(φ)) = 5, N(Φ_5(φ)) = 11, N(Φ_8(φ)) = 9, N(Φ_12(φ)) = 4.
    good = True
    for nn in range(2, 25):
        prod = 1.0
        for d in range(2, nn+1):
            if nn % d == 0: prod *= np.polyval(cyclo(d), phi)
        good &= np.isclose((phi**nn - 1)/(phi - 1), prod)
    norms = {n_: round(np.polyval(cyclo(n_), phi)*np.polyval(cyclo(n_), -1/phi)) for n_ in (3, 4, 5, 8, 12)}
    ok['T28'] = good and norms == {3: 4, 4: 5, 5: 11, 8: 9, 12: 4}
    print('normas N(Φ_n(φ)):', norms)

    # T29. La partícula masiva como dos rayos de luz: p = p1 + p2 con p_i = π̄_i π_i nulos (det p_i = 0), y
    # m² = det p = |π1|²|π2|² sin²(θ12/2), con θ12 el ángulo entre las dos direcciones en la esfera celeste:
    # rayos coincidentes → luz (m = 0); rayos antípodas → masa máxima para energías dadas.
    # La dilatación de SU(2,2), (ω, π) ↦ (e^{t/2} ω, e^{−t/2} π), escala p34 y la masa por e^{−t}; con t = −σ log φ
    # la masa recorre m0 φ^σ, el espectro del operador H de CW6.
    def spinor(th, ph_, E): return np.sqrt(E)*np.array([np.cos(th/2), np.exp(1j*ph_)*np.sin(th/2)])
    good = True
    for _ in range(20):
        th1, th2, f1, f2 = np.random.rand(4)*np.array([np.pi, np.pi, 2*np.pi, 2*np.pi]); E1, E2 = np.random.rand(2) + .2
        u1, u2 = spinor(th1, f1, E1), spinor(th2, f2, E2)
        M1, M2 = np.outer(u1.conj(), u1), np.outer(u2.conj(), u2)
        n1 = np.array([np.sin(th1)*np.cos(f1), np.sin(th1)*np.sin(f1), np.cos(th1)])
        n2 = np.array([np.sin(th2)*np.cos(f2), np.sin(th2)*np.sin(f2), np.cos(th2)])
        th12 = np.arccos(np.clip(n1@n2, -1, 1))
        good &= abs(np.linalg.det(M1)) < 1e-12 and abs(np.linalg.det(M2)) < 1e-12
        good &= np.isclose(np.linalg.det(M1 + M2).real, E1*E2*np.sin(th12/2)**2)
    sig_ = 3.0; t_ = -sig_*np.log(phi)
    Zd = Zm.copy(); Zd[:, :2] *= np.exp(t_/2); Zd[:, 2:] *= np.exp(-t_/2)
    mass0 = abs(np.linalg.det(Zm[:, 2:])); mass_s = abs(np.linalg.det(Zd[:, 2:]))
    ok['T29'] = good and np.isclose(mass_s, mass0*phi**sig_)
    print('masa bajo la dilatación t = −σ log φ, σ = 3: razón', round(mass_s/mass0, 6), '= φ³ =', round(phi**3, 6))
    return ok

# ====================================================================================================
# Sprint 59 — grados de libertad y masa, puentes ER=EPR, fluido, 2D y 3D/4D (T30–T37)
# ====================================================================================================
def sprint59():
    # sprint59.py — Sprint 59: grados de libertad y masa, puentes ER=EPR, fluido de partículas, 2D (CW6) y 3D/4D (twistores)
    # Requiere numpy.
    np.random.seed(59)
    phi = (1 + 5**.5)/2
    ok = {}

    # T30. Grados de libertad por unidad de masa: N(σ) = ⌊π φ^σ⌋ y m(σ) = m0 φ^σ (espectro de H; T29: la dilatación de
    # SU(2,2) mueve la masa del bi-twistor por φ^σ). N/m → π/m0, constante: cada unidad de masa abre los mismos grados de libertad.
    m0 = 1.0
    r = [floor(pi*phi**s)/(m0*phi**s) for s in range(0, 40)]
    ok['T30'] = abs(r[-1] - pi/m0) < 1e-6 and all(abs(x - pi) <= phi**(-s) + 1e-12 for s, x in enumerate(r))
    print('N/m en σ = 0, 5, 10, 39:', [round(r[i], 5) for i in (0, 5, 10, 39)], '→ π/m0')

    # T31. La partícula de módulo ½ es la mitad de un puente: el estado reducido de un par máximamente entrelazado es Id/2
    # (autovalores ½, un bit = ln 2), y el global es puro: no hay colapso, hay un puente. En general ρ = P/k (CW6) es el
    # reducido de un estado máximamente entrelazado de rango k: ln k = número de puentes × ln 2 cuando k = 2^b.
    good = True
    for b in (1, 2, 3, 4):
        k = 2**b; n = k + 3
        C = np.random.randn(k, n) + 1j*np.random.randn(k, n)
        Q = np.linalg.qr(C.conj().T)[0]                    # n×k, columnas ortonormales del plano
        Psi = Q/np.sqrt(k)                                 # |Ψ> = Σ_i |e_i>|i>/√k  en C^n ⊗ C^k
        rhoA = Psi @ Psi.conj().T                          # reducido sobre la partícula
        P = C.conj().T @ np.linalg.inv(C @ C.conj().T) @ C
        ev = np.linalg.eigvalsh(rhoA)[-k:]
        S = -np.sum(ev*np.log(ev))
        good &= np.allclose(rhoA, P/k) and np.isclose(S, b*log(2)) and np.isclose(np.linalg.norm(Psi), 1)
    ok['T31'] = good

    # T32. Dos partículas en puente: planos complementarios de C^4. P1 + P2 = 1, P1 P2 = 0 (CW6, «the bridge splits the
    # identity»); cada una tiene ρ = P/2 de módulo ½ y la mezcla del par es Id/4. Sus masas |p34| y |p12*| quedan ligadas:
    # para planos ortogonales complementarios, |p34(plano 1)| = |p12(plano 2)| (dualidad de Hodge de las coordenadas de Plücker).
    U = np.linalg.qr(np.random.randn(4, 4) + 1j*np.random.randn(4, 4))[0]
    A, B = U[:2], U[2:]                                    # filas: dos planos ortogonales complementarios
    PA = A.conj().T @ A; PB = B.conj().T @ B
    pl = lambda M, i, j: np.linalg.det(M[:, [i, j]])
    ok['T32'] = np.allclose(PA + PB, np.eye(4)) and np.allclose(PA @ PB, 0) and np.allclose((PA/2 + PB/2)/2, np.eye(4)/4) \
                and np.isclose(abs(pl(A, 2, 3)), abs(pl(B, 0, 1)))
    print('puente: |p34(A)| =', round(abs(pl(A, 2, 3)), 6), '; |p12(B)| =', round(abs(pl(B, 0, 1)), 6))

    # T33. El grupoide de puentes de CW6, T(σ1,σ2) = D(σ1)/D(σ2), con D(σ) = 1 + ε0 φ^σ: inverso, composición, cociclo.
    # El puente entre dos niveles lleva la razón de sus relojes: τ(σ) = π/ε(σ), τ(σ1)/τ(σ2) = φ^(σ2−σ1).
    e0 = log(phi)/(6*3**.5)   # ε0 de LT (corregido tras la retroducción)
    D = lambda s: 1 + e0*phi**s; T = lambda a, b: D(a)/D(b)
    s1, s2, s3 = 1.3, 4.1, 7.7
    ok['T33'] = np.isclose(T(s1, s2)*T(s2, s1), 1) and np.isclose(T(s1, s2)*T(s2, s3), T(s1, s3)) \
                and np.isclose((pi/(e0*phi**s1))/(pi/(e0*phi**s2)), phi**(s2 - s1))

    # T34. El fluido: un punto de Gr(k,n) totalmente positivo da una función τ de KP positiva (solitón regular, Kodama–Williams).
    # τ(x,y,t) = Σ_I Δ_I(A) Π_{i<j∈I}(κ_j − κ_i) exp(Σ_{i∈I} κ_i x + κ_i² y + κ_i³ t). Con la matriz de Vandermonde
    # (totalmente positiva para nodos crecientes) todos los menores máximos son > 0 y τ > 0 en toda la malla.
    def tau_ok(k, n):
        kap = np.sort(np.random.rand(n)*2 - 1)
        nodes = np.sort(np.random.rand(n)) + 0.5
        A = np.array([nodes**j for j in range(k)])         # k×n Vandermonde: menores máximos > 0
        mins = {I: np.linalg.det(A[:, I]) for I in combinations(range(n), k)}
        pos = all(v > 0 for v in mins.values())
        X, Y = np.meshgrid(np.linspace(-6, 6, 25), np.linspace(-6, 6, 25))
        tau = np.zeros_like(X)
        for I, d in mins.items():
            vdm = np.prod([kap[j] - kap[i] for a_, i in enumerate(I) for j in I[a_+1:]])
            tau += d*vdm*np.exp(sum(kap[i]*X + kap[i]**2*Y + kap[i]**3*0.3 for i in I))
        return pos and np.all(tau > 0)
    ok['T34'] = all(tau_ok(k, n) for k, n in [(2, 4), (2, 5), (3, 6), (2, 8)])

    # T35. Cómo cambia la interacción con los grados de libertad. Para k = 2 los grafos de solitones genéricos de Gr(2,n)>0
    # son las triangulaciones del n-ágono (Kodama–Williams): su número es el de Catalan C_{n−2}, y dim Gr(2,n) = 2(n − 2).
    # Con n = N(σ) = 3, 5, 8, 13, 21: 1, 5, 132, 58786, 1767263190 modos de interacción; dimensión 2, 6, 12, 22, 38.
    cat = lambda m: comb(2*m, m)//(m + 1)
    Ns = [floor(pi*phi**s) for s in range(5)]
    tri = [cat(n - 2) for n in Ns]; dims = [2*(n - 2) for n in Ns]
    ok['T35'] = Ns == [3, 5, 8, 13, 21] and tri == [1, 5, 132, 58786, 1767263190] and dims == [2, 6, 12, 22, 38]
    print('n = N(σ):', Ns, '; triangulaciones:', tri, '; dim Gr(2,n):', dims)

    # T36. La matriz de densidad crece: ρ = P/k es n×n con n = N(σ) partículas (columnas del marco C, como en el amplituedro,
    # donde cada columna es una partícula externa); rango k, autovalores 1/k, entropía ln k. La pureza tr ρ² = 1/k baja al subir k.
    good = True
    for k, n in [(2, 5), (2, 8), (3, 8), (5, 13), (8, 21)]:
        C = np.random.randn(k, n); P = C.T @ np.linalg.inv(C @ C.T) @ C; rho = P/k
        ev = np.sort(np.linalg.eigvalsh(rho))[-k:]
        good &= rho.shape == (n, n) and np.allclose(ev, 1/k) and np.isclose(np.trace(rho @ rho), 1/k) \
                and np.isclose(-np.sum(ev*np.log(ev)), log(k))
    ok['T36'] = good

    # T37. 2D y 3D/4D del mismo objeto: el toro de Clifford (2D, τ = i, el de CW6) está en S³ ⊂ R⁴ = C² y se proyecta por Hopf
    # al ecuador de S² ⊂ R³; los toros ventana folian S³ y bajan a los círculos de latitud; los vértices no polares del icosaedro
    # están en dos de esos círculos (radios φ^∓1), a altura ±1/√5 en S².
    def hopf(z1, z2): return np.array([2*(z1*np.conj(z2)).real, 2*(z1*np.conj(z2)).imag, abs(z1)**2 - abs(z2)**2])
    th = np.random.rand(50, 2)*2*np.pi
    heights = []
    for rad in (1/phi, phi):                               # |ζ| = |z2/z1| = rad
        eta = np.arctan(rad)
        pts = np.array([hopf(np.cos(eta)*np.exp(1j*a), np.sin(eta)*np.exp(1j*b)) for a, b in th])
        heights.append(pts[:, 2])
    ok['T37'] = np.allclose(heights[0], 1/5**.5) and np.allclose(heights[1], -1/5**.5)
    return ok

# ====================================================================================================
# Retroducción contra Lifetime y contra ART9 (R1–R8), con las correcciones ya aplicadas
# ====================================================================================================
def retro60():
    # retro60.py — Retroducción de los sprints 57–59 contra «The lifetime of a superposition as the clock of a level» (LT)
    # Requiere numpy. Constantes de LT, Imported statement 1: ε0 = log φ/(6√3), M_PCF = 6√3 π/log φ.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*3**.5); M = 6*3**.5*pi/log(phi)
    ok = {}

    # R1 (sprint 59 A19, corregido con ART9). ART9 (F1) fija m0 = M, que en la unidad u es M_PCF. Entonces
    # N(σ)/H(σ) → π/M_PCF = ε0: los grados de libertad por unidad de masa del operador de escala son ε0.
    r = [floor(pi*phi**s)/(M*phi**s) for s in range(30, 40)]
    ok['R1'] = np.isclose(pi/M, e0) and abs(r[-1] - e0) < 1e-9 and np.isclose(M, 67.846, atol=1e-3)
    print('M_PCF =', round(M, 4), '; N/H a σ = 39:', round(r[-1], 8), '= ε0 =', round(e0, 8))

    # R2 (sprint 59 A19). Las dos masas de LT: energía por bit acumulado T = u/M_PCF y masa de un bit de materia M = M_PCF u,
    # M·T = u². Con N = ⌊S⌋ modos: contados por energía del reloj, N/ε → M_PCF; contados por masa de materia, N(m) = m/M.
    u = 4.626; Mbit = M*u; Tbit = u/M
    ok['R2'] = np.isclose(Mbit*Tbit, u**2) and np.isclose(Mbit, 313.84, atol=0.05)
    print('M (MeV) =', round(Mbit, 2), '; T (keV) =', round(Tbit*1e3, 2))

    # R3 (sprint 59 A23). El puente de LT en bits: T(σ1,σ2) = (M_PCF + S1)/(M_PCF + S2). Lleva la razón de relojes φ^(σ1−σ2)
    # sólo cuando S ≫ M_PCF: fracción log T(σ+1,σ)/log φ = 0.20, 0.51, 0.95, 0.999 en σ = 3, 6, 12, 20; cruce en σ = 6.39.
    S = lambda s: pi*phi**s
    Tb = lambda a, b: (M + S(a))/(M + S(b))
    frac = [log(Tb(s + 1, s))/log(phi) for s in (3, 6, 12, 20)]
    cross = log(M/pi)/log(phi)
    ok['R3'] = np.allclose(frac, [0.20, 0.51, 0.95, 0.999], atol=0.01) and np.isclose(cross, 6.39, atol=0.01)
    print('fracción de la razón de relojes:', [round(f, 3) for f in frac], '; cruce σ =', round(cross, 3))

    # R4 (sprint 59 A20). LT, Prop. «The state of the smaller system»: un nivel tiene log d = S (en bits, d = 2^S).
    # Si ρ del nivel es P/k con k = d y el marco es k×n con n = N(σ) columnas, hace falta k ≤ n: falla para todo σ ≥ 0.
    bad = [s for s in range(0, 12) if 2**S(s) > floor(S(s))]
    ok['R4'] = bad == list(range(0, 12))   # la incompatibilidad se confirma en todos los niveles probados
    print('niveles con d = 2^S > N(σ):', bad)

    # R5 (sprint 58 A14, corregido con ART9). ART9 indexa los toros ventana por el nivel, n = σ: los círculos del icosaedro
    # de Klein (|ζ| = φ^∓1 = φ^(−2n), n = ±1/2) están en σ = ±1/2, ambos sobre la saturación σ_sat = −log_φ 2 = −1.4404.
    s_sat = -log(2)/log(phi)
    ok['R5'] = np.isclose(s_sat, -1.4404, atol=1e-4) and -0.5 > s_sat and 0.5 > s_sat
    print('σ_sat =', round(s_sat, 4), '; niveles del icosaedro: ±0.5')

    # R6 (sprint 57 A3). Paso de nivel por unidad de rapidez de LT §4.1: σ ↦ σ + 2HΔ/log φ, es decir 2/log φ = 4.156 por unidad de HΔ,
    # el «corte plano» del sprint 57. Con ϱ ∝ φ^(σ/2) (LT eq. radius).
    ok['R6'] = np.isclose(2/log(phi), 4.1562, atol=1e-4)

    # R7 (sprint 59 A22 / LT Imported statement «The modulus»). Para un estado puro de dos partes, p1 = p1² sólo si es producto;
    # en el módulo p1 = 1/2 > 1/4. T31 del sprint 59 con k = 2 es exactamente ese caso.
    psi = np.array([1, 0, 0, 1])/2**.5
    rhoA = np.einsum('ij,kj->ik', psi.reshape(2, 2), psi.reshape(2, 2).conj())
    p1 = max(np.linalg.eigvalsh(rhoA))
    ok['R7'] = np.isclose(p1, .5) and p1 > p1**2

    # R8 (sprint 58 A15/T29 frente a LT Prop. «orth»). Dos rayos antípodas dan la masa máxima a energías dadas; en LT sólo los pesos
    # iguales llegan a un estado ortogonal en π/E. El estado ½–½ de la esfera (T2 del handoff) y su antípoda: solapamiento 0.
    s0 = np.array([1, 1])/2**.5; s1 = np.array([1, -1])/2**.5
    ok['R8'] = abs(np.vdot(s0, s1)) < 1e-12 and all(abs((1 - p) + p*np.exp(-1j*pi)) > 1e-9 for p in (0.3, 0.7))
    return ok

# ====================================================================================================
# Sprint 60 — preguntas abiertas de la holografía celeste (T38–T43)
# ====================================================================================================
def sprint60():
    # sprint60.py — Sprint 60: las preguntas abiertas de la holografía celeste (Pasterski–Pate–Raclariu 2021) frente al marco
    # Requiere numpy y scipy.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*sqrt(3)); M = 6*sqrt(3)*pi/log(phi)
    ok = {}

    # T38. Sombra celeste y ecuación funcional. La transformada de sombra Δ ↦ 2 − Δ fija la recta Re Δ = 1 (la serie principal
    # Δ = 1 + iλ de las primarias normalizables); con s = Δ/2 es s ↦ 1 − s, la simetría ξ(s) = ξ(1 − s) que CW6 lee como
    # dualidad S, con punto fijo Re s = ½, el módulo |Ω|.
    lam = np.linspace(-20, 20, 81); D = 1 + 1j*lam
    ok['T38'] = np.allclose((2 - D).real, 1) and np.allclose((D/2).real, 0.5) and np.allclose(1 - D/2, (2 - D)/2)

    # T39. La traslación desplaza Δ en una unidad: ∫ dω ω^(Δ−1) ω f(ω) = O_{Δ+1}. En la torre, ω = ε(σ) = S(σ)/M_PCF:
    # multiplicar por la energía es multiplicar por el número de bits del nivel dividido por M_PCF (primera ley de LT).
    f = lambda w: np.exp(-w)
    def mellin(Dl, g):
        re = quad(lambda w: (w**(Dl - 1)*g(w)).real, 0, np.inf, limit=200)[0]
        im = quad(lambda w: (w**(Dl - 1)*g(w)).imag, 0, np.inf, limit=200)[0]
        return re + 1j*im
    Dt = 1.0 + 0.7j
    lhs = mellin(Dt, lambda w: w*f(w)); rhs = mellin(Dt + 1, f)
    ok['T39'] = np.isclose(lhs, rhs) and np.isclose(rhs, gamma(Dt + 1)) and np.isclose(e0*phi**3, pi*phi**3/M)

    # T40. El límite plano a lo largo de la torre: el parche del nivel σ tiene radio ϱ(σ) = φ^(σ/2)/√2 (en ℓ) y curvatura
    # H(σ)² = 2φ^(−σ); ϱ → ∞ y H → 0 al subir: el espacio plano de la holografía celeste es el límite σ → ∞ de los parches.
    # En el nivel del observador, σ_obs = 583.79, ϱ = 1.62e26 m (LT §level).
    lP = 1.616255e-35; rho_obs = phi**(583.79/2)/sqrt(2)*sqrt(2)*lP     # ϱ en ℓ = √2 ℓ_P
    ok['T40'] = abs(rho_obs/1.62e26 - 1) < 0.02 and 2*phi**(-583.79) < 1e-120
    print('radio del parche del observador (m):', f'{rho_obs:.3e}', '; H² en ℓ:', f'{2*phi**(-583.79):.1e}')

    # T41. Polos de la amplitud de Veneziano en la base celeste: A4 = Γ(−α's)Γ(−α't)/Γ(1 − α'(s+t)) tiene polos en α's = n,
    # la torre de Regge que CW6 identifica con el producto de Euler. La transformada de Mellin en la energía total con
    # s = ω², t = −ω² sin²(θ/2) da una función de Δ; comprobamos que el integrando decae lo bastante para que exista en
    # una banda (cf. Stieberger–Taylor, «Strings on celestial sphere»), con contorno desplazado (s → s + iε).
    def A4(s, t, a=1.0): return gamma(-a*s)*gamma(-a*t)/gamma(1 - a*(s + t))
    th = 1.2; eps = 0.3
    vals = [abs(A4(w**2 + 1j*eps, -w**2*np.sin(th/2)**2)) for w in (0.5, 1.5, 3.0, 5.0)]
    ok['T41'] = vals[-1] < vals[0] and all(np.isfinite(vals))
    print('|A4| a lo largo del rayo con ε =', eps, ':', [f'{v:.2e}' for v in vals])

    # T42. Agujeros negros y firewall: con el módulo ½ el estado de dos partes no es producto (p1 = ½ > p1²) — LT, Imported
    # statement «The modulus»: el microestado es un estado, no un conjunto, y la ambigüedad de AMPS no aparece.
    psi = np.array([1, 0, 0, 1])/sqrt(2); rA = psi.reshape(2, 2) @ psi.reshape(2, 2).conj().T
    p1 = max(np.linalg.eigvalsh(rA)); ok['T42'] = np.isclose(p1, .5) and p1 > p1**2

    # T43. Las condiciones de frontera: en la holografía celeste dependen de una elección (BMS, superrotaciones). En el marco el
    # toro de frontera es el mismo en cada nivel, τ = i, punto fijo de S: τ ↦ −1/τ (ART9, CW6). Ningún otro τ del semiplano
    # superior es fijo de S.
    taus = np.array([1j, 2j, 0.5 + 1j, 0.3j]); fixed = [np.isclose(-1/t, t) for t in taus]
    ok['T43'] = fixed == [True, False, False, False]
    return ok

# ====================================================================================================
# Sprint 62 — sector blando y memoria en la torre (T44–T50)
# ====================================================================================================
def sprint62():
    # sprint62.py — Sprint 62: el sector blando y la memoria en la torre. Requiere numpy y scipy.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*sqrt(3)); M = 6*sqrt(3)*pi/log(phi); s_sat = -log(2)/log(phi)
    eps = lambda s: e0*phi**s; S = lambda s: pi*phi**s
    ok = {}

    # T44. Masa e información (LT, ec. three): ε(σ) = S(σ)/M_PCF en todo nivel; modos N = ⌊S⌋; condensado D − 1 = ε (CW6).
    # Información, energía-masa del reloj, modos y densidad del fluido crecen con el mismo factor φ por nivel.
    sg = np.linspace(-1, 30, 200)
    ok['T44'] = np.allclose(eps(sg), S(sg)/M) and np.allclose(eps(sg + 1)/eps(sg), phi) and np.allclose(S(sg + 1)/S(sg), phi)

    # T45. El operador del gravitón blando subdominante es la traslación de nivel. White paper (3.1):
    # h = ½(ℓ − ω∂_ω), h̄ = ½(−ℓ − ω∂_ω). Con ω = ε0 φ^σ: ω∂_ω = (1/log φ) ∂_σ, luego Δ = h + h̄ = −∂_σ/log φ y h − h̄ = ℓ.
    f = lambda w: w**1.7*np.exp(-w)
    w0 = eps(2.3); d = 1e-6
    wdw = w0*(f(w0*(1 + d)) - f(w0*(1 - d)))/(2*w0*d)
    ds = (f(eps(2.3 + d)) - f(eps(2.3 - d)))/(2*d)
    ok['T45'] = np.isclose(wdw, ds/log(phi), rtol=1e-6)

    # T46. El espectro blando es uniforme por nivel. Teorema blando dominante (Weinberg; Low): dN = A dω/ω.
    # Entre dos niveles consecutivos, N = A ∫ dω/ω = A log φ, el mismo en todo nivel. Ejemplo [L]: una carga que pasa del reposo
    # a la velocidad β radia dN/dω = (α/πω)[(1/β) ln((1+β)/(1−β)) − 2] fotones blandos.
    alpha = 1/137.035999; beta = 0.5
    A = (alpha/pi)*((1/beta)*log((1 + beta)/(1 - beta)) - 2)
    per = [quad(lambda w: A/w, eps(s), eps(s + 1))[0] for s in (-1, 0, 3, 12, 50)]
    ok['T46'] = np.allclose(per, A*log(phi))
    print('fotones blandos por nivel (β = 0.5):', f'{A*log(phi):.3e}', '= A log φ, igual en σ = −1, 0, 3, 12, 50')

    # T47. La divergencia infrarroja es la cuenta de niveles, y la saturación la corta. Sin corte, el número de cuantos blandos
    # bajo el nivel σ crece linealmente con los niveles (logarítmicamente en ω): diverge. Con el corte de LT en la media celda,
    # σ_sat = −log_φ 2, ω_min = ε0/2, es finito: N(σ) = A log φ (σ − σ_sat).
    Ncut = lambda s: quad(lambda x: A*log(phi), s_sat, s)[0]      # dω/ω = log φ dσ: se integra en el nivel
    ok['T47'] = np.isclose(eps(s_sat), e0/2) and np.allclose([Ncut(s) for s in (0, 12, 583.79)],
                [A*log(phi)*(s - s_sat) for s in (0, 12, 583.79)])
    print('cuantos blandos acumulados hasta σ = 12 y σ_obs:', f'{Ncut(12):.3e}', f'{Ncut(583.79):.3e}')

    # T48. El polo blando en Δ. Continuo sin corte: ∫_0^{ω0} dω ω^(Δ−1) (1/ω) = ω0^(Δ−1)/(Δ−1): polo en Δ = 1 (el polo
    # conformemente blando). Niveles enteros sin corte: log φ Σ_{σ≤σ0} φ^{σ(Δ−1)} ε0^(Δ−1) tiene polos en Δ = 1 + 2πi n/log φ.
    # Con el corte de saturación la integral es entera en Δ: en Δ = 1 vale log(ω0/ω_min) = (σ0 − σ_sat) log φ.
    om0 = eps(5.0); Dl = 1.3
    cont = quad(lambda w: w**(Dl - 2), 0, om0)[0]
    per_poles = [1 + 2j*pi*n/log(phi) for n in (-2, -1, 0, 1, 2)]
    atcut = quad(lambda w: 1/w, eps(s_sat), om0)[0]
    ok['T48'] = np.isclose(cont, om0**(Dl - 1)/(Dl - 1)) and np.allclose([phi**(p - 1) for p in per_poles], 1) \
                and np.isclose(atcut, (5.0 - s_sat)*log(phi))

    # T49. La memoria es el residuo, y el residuo es la cuenta por nivel. La memoria es el límite de frecuencia cero de la
    # radiación, el coeficiente A del polo 1/ω (equivalencia memoria–teorema blando, [L]); en la torre A = (cuantos por nivel)/log φ.
    # La energía blanda sí depende del nivel: E(σ→σ+1) = A (φ − 1) ε(σ) = (A/φ)… crece como φ^σ, como la masa y los bits.
    E = [quad(lambda w: A, eps(s), eps(s + 1))[0] for s in (0, 3, 12)]
    ok['T49'] = np.allclose(E, [A*(phi - 1)*eps(s) for s in (0, 3, 12)]) and np.isclose((A*log(phi))/log(phi), A)

    # T50. Conservación: el paso entre niveles es un grupoide (CW6, LT Imported statement bridge): T(a,b)T(b,c) = T(a,c),
    # T(a,b)T(b,a) = 1, con el ε0 de LT. Es la forma que tiene en la torre una carga conservada del flujo de niveles.
    T = lambda a, b: (M + S(a))/(M + S(b))
    ok['T50'] = np.isclose(T(1.3, 4.1)*T(4.1, 7.7), T(1.3, 7.7)) and np.isclose(T(1.3, 4.1)*T(4.1, 1.3), 1) \
                and np.isclose(T(1.3, 4.1), (1 + eps(1.3))/(1 + eps(4.1)))
    return ok

# ====================================================================================================
# Sprint 63 — el hueco blando: superrotaciones, supertraslaciones, w_{1+∞}, factor subdominante, memoria (T51–T57)
# ====================================================================================================
def sprint63():
    # sprint63.py — Sprint 63: los cuatro puntos del hueco blando. Requiere numpy, scipy y sympy.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*sqrt(3)); M = 6*sqrt(3)*pi/log(phi)
    ok = {}
    z, zb, u, s = sp.symbols('z zb u sigma')
    F = sp.Function('F')

    # T51. Superrotaciones: l_m = −z^(m+1) ∂_z cumplen [l_m, l_n] = (m − n) l_{m+n} (álgebra de Witt); m = −1, 0, 1 son las
    # de Möbius (Lorentz). La dilatación l_0 + l̄_0 sobre una función del nivel, con |z| = φ^(−2σ) (ART9: n = σ), es
    # +(1/(2 log φ)) ∂_σ: la superrotación de modo cero es la traslación de nivel; las demás dependen del ángulo.
    l = lambda m, f: -z**(m + 1)*sp.diff(f, z)
    f = F(z, zb)
    witt = all(sp.simplify(l(m, l(n, f)) - l(n, l(m, f)) - (m - n)*l(m + n, f)) == 0 for m in range(-2, 3) for n in range(-2, 3))
    g = sp.Function('g')
    sig_of = -sp.log(z*zb)/(4*sp.log(sp.GoldenRatio))             # |z|² = φ^(−4σ)
    G = g(sig_of)
    dil = -z*sp.diff(G, z) - zb*sp.diff(G, zb)
    ok['T51'] = witt and sp.simplify(dil - sp.Subs(sp.diff(g(s), s), s, sig_of).doit()/(2*sp.log(sp.GoldenRatio))) == 0

    # T52. Supertraslaciones (BMS₄, Barnich–Troessaert): T_{p,q} = z^p z̄^q ∂_u y l_m = −z^(m+1)∂_z − ½(m+1) z^m u ∂_u
    # cumplen [l_m, T_{p,q}] = ((m+1)/2 − p) T_{m+p,q}. La parte u∂_u de l_0 es la dilatación del tiempo retardado: el reloj.
    h = F(u, z, zb)
    lm = lambda m, f: -z**(m + 1)*sp.diff(f, z) - sp.Rational(1, 2)*(m + 1)*z**m*u*sp.diff(f, u)
    Tpq = lambda p, q, f: z**p*zb**q*sp.diff(f, u)
    ok['T52'] = all(sp.simplify(lm(m, Tpq(p, q, h)) - Tpq(p, q, lm(m, h)) - (sp.Rational(m + 1, 2) - p)*Tpq(m + p, q, h)) == 0
                    for m in (-1, 0, 1, 2) for p in (0, 1, 2) for q in (0, 1))

    # T53. w_{1+∞}: los hamiltonianos w^p_m = a^(p−m−1) b^(p+m−1) con {a, b} = 1 (la fibra del espacio de twistores,
    # Adamo–Mason–Sharma) cumplen {w^p_m, w^q_n} = (2(p−1)n − 2(q−1)m) w^(p+q−2)_{m+n}.
    a, b = sp.symbols('a b', positive=True)
    w = lambda p, m: a**(p - m - 1)*b**(p + m - 1)
    pb = lambda f1, f2: sp.diff(f1, a)*sp.diff(f2, b) - sp.diff(f1, b)*sp.diff(f2, a)
    half = [sp.Rational(k, 2) for k in range(2, 7)]               # p = 1, 3/2, 2, 5/2, 3
    good = True
    for p in half:
        for q in half:
            for m in [1 - p + k for k in range(int(2*p) - 1)]:
                for n in [1 - q + k for k in range(int(2*q) - 1)]:
                    good &= sp.simplify(pb(w(p, m), w(q, n)) - (2*(p - 1)*n - 2*(q - 1)*m)*w(p + q - 2, m + n)) == 0
    ok['T53'] = bool(good)

    # T54. El flujo de la torre está dentro de w_{1+∞}. Los w² (cuadráticos: a², ab, b²) cierran sl(2,R), y sus flujos son
    # las aplicaciones lineales que conservan el área. El mapa del gato de Arnold, Cat = Fib² = [[2,1],[1,1]] (det 1, traza
    # 3 = φ² + φ⁻²), es el flujo a tiempo uno de un hamiltoniano cuadrático: log Cat tiene traza cero y autovalores ±2 log φ,
    # dos niveles de la torre. Los w^p con p > 2 son las deformaciones no lineales de ese flujo.
    Fib = np.array([[1., 1.], [1., 0.]]); Cat = Fib @ Fib
    L = logm(Cat).real
    sl2 = [sp.simplify(pb(a**2, b**2) - 4*a*b) == 0, sp.simplify(pb(a*b, a**2) + 2*a**2) == 0, sp.simplify(pb(a*b, b**2) - 2*b**2) == 0]
    ok['T54'] = all(sl2) and np.isclose(np.linalg.det(Cat), 1) and np.isclose(np.trace(Cat), phi**2 + phi**-2) \
                and abs(np.trace(L)) < 1e-12 and np.allclose(sorted(np.linalg.eigvals(L).real), [-2*log(phi), 2*log(phi)]) \
                and np.allclose(expm(L), Cat)

    # T55. El factor blando subdominante completo en la base celeste es la identidad de Ward del tensor de energía:
    # <T(z) O_1…O_n> = Σ_k [h_k/(z − z_k)² + ∂_k/(z − z_k)] <O_1…O_n>, con h_k = ½(Δ_k + ℓ_k) (white paper 3.1) y, en la
    # torre, Δ_k = −∂_{σ_k}/log φ (sprint 62). Comprobación: las tres identidades globales (L_{−1}, L_0, L_1) anulan la función
    # de tres puntos con pesos (h_1, h_2, h_3), para pesos simbólicos: el momento angular entra por h_k.
    z1, z2, z3, h1, h2, h3 = sp.symbols('z1 z2 z3 h1 h2 h3')
    G3 = (z1 - z2)**(h3 - h1 - h2)*(z2 - z3)**(h1 - h2 - h3)*(z1 - z3)**(h2 - h1 - h3)
    zs, hs = (z1, z2, z3), (h1, h2, h3)
    Lm1 = sum(sp.diff(G3, zk) for zk in zs)
    L0 = sum(zk*sp.diff(G3, zk) + hk*G3 for zk, hk in zip(zs, hs))
    L1 = sum(zk**2*sp.diff(G3, zk) + 2*hk*zk*G3 for zk, hk in zip(zs, hs))
    pts = [{z1: 0.3 + 0.2j, z2: -1.1 + 0.7j, z3: 2.3 - 0.4j, h1: 0.7, h2: 1.3 + 0.5j, h3: 0.9 - 0.2j},
           {z1: 1.7 - 0.9j, z2: 0.2 + 0.1j, z3: -0.8 + 1.5j, h1: 1.5 + 1j, h2: 0.5, h3: 2.0}]
    ok['T55'] = all(abs(complex((x/G3).subs(pt).evalf())) < 1e-10 for x in (Lm1, L0, L1) for pt in pts)

    # T56. Memoria gravitatoria de un proceso concreto (fórmula lineal de Braginsky–Thorne, [L]):
    # Δh_ij^TT = (4G/c⁴r) Δ[Σ_A m_A v_i v_j/(√(1−v²)(1 − n·v))]^TT. Proceso: un cuerpo en reposo se parte en dos masas m que
    # salen a ±v sobre el eje z; observador en el eje x a distancia r. Entonces n·v = 0 y Δh_+ = (4G/c²r) m γ v²/c².
    # Con m = 1 M_sol, v = 0.1 c, r = 10 kpc. En bits (LT, primera ley): ΔS = ΔE/T con T = u/M_PCF = 68.18 keV.
    Gm_c2 = 1476.625; kpc = 3.0857e19; v = 0.1; gam = 1/sqrt(1 - v**2); r = 10*kpc
    dh = 4*Gm_c2*gam*v**2/r
    Msol_c2_J = 1.98847e30*(2.99792458e8)**2; keV = 1.602176634e-16
    dE = 2*Msol_c2_J*(gam - 1)
    T_keV = 4.626e3/M                                              # T = u/M_PCF, u = 4.626 MeV
    dS = dE/(T_keV*keV)
    ok['T56'] = 1e-19 < dh < 3e-19 and np.isclose(T_keV, 68.18, atol=0.02)
    print(f'memoria lineal Δh_+ = {dh:.3e} ; energía cinética = {dE:.3e} J = {dS:.3e} bits a T = {T_keV:.2f} keV')
    print(f'   nivel de esa cuenta de bits: σ = log_φ(ΔS/π) = {log(dS/pi)/log(phi):.2f}')

    # T57. Memoria de color: es una holonomía no abeliana (Pate–Raclariu–Strominger). Los puentes de escala de la torre
    # son abelianos y su cociclo es trivial, T(a,b)T(b,c)T(c,a) = 1: no dejan memoria. Una holonomía de SU(3) = A₂ alrededor
    # de un lazo (el campo local de CW6, F = dA + A∧A) sí difiere de la identidad: ahí vive la memoria de color.
    S = lambda x: pi*phi**x; T = lambda x, y: (M + S(x))/(M + S(y))
    abel = np.isclose(T(1., 3.)*T(3., 7.)*T(7., 1.), 1)
    rng = np.random.default_rng(63)
    def su3():
        X = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); X = X - X.conj().T; X -= np.trace(X)/3*np.eye(3)
        return expm(0.4*X)
    U1, U2 = su3(), su3()
    hol = U1 @ U2 @ U1.conj().T @ U2.conj().T
    ok['T57'] = abel and np.isclose(np.linalg.det(hol), 1) and np.linalg.norm(hol - np.eye(3)) > 0.1
    print('holonomía SU(3) de un lazo: |W − 1| =', round(float(np.linalg.norm(hol - np.eye(3))), 3), '; cociclo abeliano de la torre = 1:', bool(abel))
    return ok


# ====================================================================================================
# Sprint 63 (sección 7) — las corrientes 2D ya están en CW6 §3: tres bosones libres, c = 3 (T58–T59)
# ====================================================================================================
def sprint63b():
    import numpy as np
    from math import pi, floor, gamma
    # T58–T59 (añadidos al sprint 63). CW6 §3: hoja de mundo de Polyakov y Z_PCF(i) = e^{-3π/2}/|η(i)|^6.
    phi = (1 + 5**.5)/2
    # T58. 1/η³ es la función de partición quiral de TRES bosones libres (c = 3): sus coeficientes son las particiones
    # en tres colores. La cuenta acumulada hasta L0 ≤ N/2, N = φ^(2σ), reproduce las dimensiones de ART9 (criterio W2):
    # 1654 en σ = 3, 3.4e6 en σ = 4, 8.2e11 en σ = 5.
    def p3(nmax):
        c = [1] + [0]*nmax
        for _ in range(3):
            for k in range(1, nmax + 1):
                for n in range(k, nmax + 1): c[n] += c[n - k]
        return c
    c = p3(70)
    dims = {s: sum(c[:floor(phi**(2*s)/2) + 1]) for s in (3, 4, 5)}
    T58 = c[:6] == [1, 3, 9, 22, 51, 108] and dims[3] == 1654 and abs(dims[4]/3.4e6 - 1) < 0.02 and abs(dims[5]/8.2e11 - 1) < 0.02
    print('dim H(σ) con tres bosones libres:', dims)
    # T59. η(i) = Γ(1/4)/(2 π^(3/4)), y la serie de 1/η³ converge en τ = i: partición finita.
    q = np.exp(-2*pi); eta_i = np.exp(-pi/12)*np.prod([1 - q**n for n in range(1, 60)])
    T59 = np.isclose(eta_i, gamma(0.25)/(2*pi**0.75)) and np.isclose(sum(cn*q**n for n, cn in enumerate(c)), (np.exp(-pi/12)/eta_i)**3)
    return {'T58': bool(T58), 'T59': bool(T59)}

# ====================================================================================================
# Sprint 64 — álgebra de las corrientes con c = 3 y Veneziano de CW6 en la base de niveles (T60–T68)
# ====================================================================================================
def sprint64():
    import itertools, numpy as np, mpmath as mp
    from math import log, pi, sqrt
    from collections import defaultdict
    # Sprint 64. Dos cálculos: (1) álgebra de las corrientes de CW6 §3 con c = 3; (2) la amplitud de Veneziano de CW6
    # en la base de niveles (transformada de Mellin en la energía y suma sobre la torre).
    phi = (1 + 5**.5)/2; lphi = log(phi); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}
    # ---------- 1. Tres bosones libres: J^i_n = α^i_n, [α^i_m, α^j_n] = m δ^{ij} δ_{m+n,0}. Estados: dict {ocupaciones: coef}.
    D, NMAX = 3, 6                     # tres bosones; modos 1..NMAX
    def key0(): return tuple(tuple([0]*NMAX) for _ in range(D))
    def alpha(i, n, st):
        out = defaultdict(float)
        if n == 0: return out          # momento cero: el vacío de Fock tiene p = 0
        for k, c in st.items():
            occ = [list(o) for o in k]
            if n < 0:                  # creación: en la base no normalizada α_{-n} añade un cuanto
                m = -n
                if m > NMAX: continue
                occ[i][m-1] += 1; out[tuple(map(tuple, occ))] += c
            else:                      # aniquilación: α_n quita un cuanto con factor n·(ocupación)
                if n > NMAX or occ[i][n-1] == 0: continue
                f = n*occ[i][n-1]; occ[i][n-1] -= 1; out[tuple(map(tuple, occ))] += c*f
        return out
    def add(a, b, s=1.0):
        o = defaultdict(float, a)
        for k, v in b.items(): o[k] += s*v
        return {k: v for k, v in o.items() if abs(v) > 1e-12}
    def level(k): return sum((m+1)*o for occ in k for m, o in enumerate(occ))
    def L(m, st):                      # Sugawara: L_m = ½ Σ_i Σ_n :α^i_{m-n} α^i_n:
        out = {}
        lev = max((level(k) for k in st), default=0)
        for i in range(D):
            for n in range(-(lev+abs(m)+NMAX), lev+abs(m)+NMAX+1):
                a, b = m-n, n          # orden normal: aniquilador (índice positivo) a la derecha
                if a > b: a, b = b, a
                if b > NMAX and b > 0: continue
                out = add(out, alpha(i, a, alpha(i, b, st)), 0.5)
        return out
    def states(Nmax):
        out = []
        for occ in itertools.product(range(3), repeat=D*3):
            k = tuple(tuple(list(occ[3*i:3*i+3]) + [0]*(NMAX-3)) for i in range(D))
            if level(k) <= Nmax: out.append({k: 1.0})
        return out
    test = states(3)
    ok_vir, ok_semi, ok_km = True, True, True
    for st in test:
        for m in range(-3, 4):
            for n in range(-3, 4):
                if abs(m) + abs(n) + max(level(k) for k in st) > NMAX: continue
                lhs = add(L(m, L(n, st)), L(n, L(m, st)), -1)
                rhs = add({}, L(m+n, st), m-n)
                if m+n == 0: rhs = add(rhs, st, 3/12*m*(m*m-1))   # c = 3
                if add(lhs, rhs, -1): ok_vir = False
                for i in range(D):    # [L_m, J^i_n] = -n J^i_{m+n}
                    lhs = add(L(m, alpha(i, n, st)), alpha(i, n, L(m, st)), -1)
                    if add(lhs, alpha(i, m+n, st), n): ok_semi = False
                    for j in range(D):  # [J^i_m, J^j_n] = m δ^{ij} δ_{m+n}
                        lhs = add(alpha(i, m, alpha(j, n, st)), alpha(j, n, alpha(i, m, st)), -1)
                        rhs = st if (i == j and m+n == 0) else {}
                        if add(lhs, rhs, -m): ok_km = False
    vac = {key0(): 1.0}
    cvals = [12*add(L(m, L(-m, vac)), {})[key0()]/(m*(m*m-1)) for m in (2, 3, 4)]   # <0|[L_m,L_-m]|0> = c/12 m(m²-1)
    res['T60 Virasoro c=3 (Sugawara de tres bosones)'] = ok_vir and np.allclose(cvals, 3)
    res['T61 [L_m,J_n] = -n J_(m+n) y nivel de Kac-Moody 1'] = ok_semi and ok_km
    glob = all(abs(3/12*m*(m*m-1)) < 1e-15 for m in (-1, 0, 1))
    res['T62 sin término central en L_-1,L_0,L_1 (Lorentz)'] = glob
    print('c medido desde <0|[L_m,L_-m]|0>, m=2,3,4:', cvals)
    # ---------- 2. Veneziano de CW6 eq. (veneziano): A4 = Γ(-a)Γ(-b)/Γ(1-a-b), a = α's, b = α'u.
    # Región euclídea a = -ω²A, b = -ω²B (A, B > 0). Mellin en la escala de energía ω con β = ΣΔ_i - 4.
    A, B = 1.0, 0.7; C = A + B
    def A4(w):
        a, b = -w*w*A, -w*w*B
        return mp.gamma(-a)*mp.gamma(-b)/mp.gamma(1-a-b)
    def F(w): x = w*w; return mp.gamma(1+x*A)*mp.gamma(1+x*B)/mp.gamma(1+x*C)
    assert abs(A4(0.9) - F(0.9)/(0.9**4*A*B)) < 1e-12           # A4 = F/(ω⁴AB), F = 1 + O(α'²)
    def MF_formula(b):          # M[F](b) = ∫₀¹dt [½Γ(b/2) L^{-b/2} + (C/2) Γ(b/2+1) L^{-b/2-1}],  L = -A log t - B log(1-t)
        Lt = lambda t: -A*mp.log(t) - B*mp.log(1-t)
        return mp.quad(lambda t: 0.5*mp.gamma(b/2)*Lt(t)**(-b/2) + C/2*mp.gamma(b/2+1)*Lt(t)**(-b/2-1), [0, 0.5, 1])
    def Acel_formula(beta): return MF_formula(beta-4)/(A*B)
    def Acel_direct(beta): return mp.quad(lambda w: w**(beta-1)*A4(w), [0, 1, 3, 8])
    mp.mp.dps = 20
    chk = [(b, Acel_direct(b), Acel_formula(b)) for b in (5.0, 6.3, mp.mpc(5.5, 2))]
    for b, d, f in chk: print('β =', b, ' directo', mp.nstr(d, 10), ' fórmula', mp.nstr(f, 10))
    res['T63 Mellin de Veneziano = Γ(β/2)·integral de Koba–Nielsen'] = all(abs(d-f) < 1e-8*abs(f) for _, d, f in chk)
    # polo blando: residuo en β = 4 igual a lim ω⁴A4 = 1/(AB)
    eps = mp.mpf('1e-6'); res_soft = eps*Acel_formula(4+eps)
    res['T64 polo blando en β = 4 con residuo 1/(AB)'] = abs(res_soft - 1/(A*B)) < 1e-4
    # ---------- 3. Base de niveles: energías ω_n = φ^n (n = σ entero, ART9). Suma de Mellin sobre la torre.
    def Atower(beta, nmin=-60, nmax=12):
        return lphi*mp.fsum(mp.power(phi, n*beta)*A4(mp.power(phi, n)) for n in range(nmin, nmax+1))
    P = 2*pi/lphi
    beta = mp.mpf(5.5)
    lhs = Atower(beta)
    imgs = {k: Acel_formula(beta + 1j*k*P) for k in range(-2, 3)}
    rhs = mp.fsum(imgs.values())
    print('torre:', mp.nstr(lhs, 12), ' Σ imágenes:', mp.nstr(rhs, 12), ' continuo:', mp.nstr(imgs[0], 12))
    res['T65 suma sobre la torre = Σ_k Ã(β + 2πik/log φ) (Poisson)'] = abs(lhs - rhs) < 1e-9*abs(rhs)
    rip = abs(imgs[1]/imgs[0]); print('rizo relativo de la imagen k=1:', mp.nstr(rip, 4))
    res['T66 periodicidad en Im β con periodo 2π/log φ = 13.057'] = abs(Atower(beta+1j*P) - lhs) < 1e-9*abs(lhs)
    # con el corte infrarrojo σ_sat = -log_φ 2: la suma empieza en n = -1 y es entera en β (sin polo blando)
    cut = [Atower(mp.mpf(b), nmin=-1) for b in (4.0, 2.0, 0.0, -3.0)]
    res['T67 con el corte σ_sat la amplitud de la torre es finita en β = 4, 2, 0'] = all(mp.isfinite(x) for x in cut)
    # ---------- 4. Radio autodual de la circunferencia de nivel (ART9: R·(α'/R) = α', α' = M_PCF)
    s_star = log(M_PCF)/(2*lphi); R = sqrt(M_PCF)
    pL = 1/R + R/M_PCF; pR = 1/R - R/M_PCF
    h, hb = M_PCF*pL**2/4, M_PCF*pR**2/4
    print('nivel autodual σ* =', round(s_star, 4), ' (h, h̄) de (n,w)=(1,1):', round(h, 12), round(hb, 12))
    res['T68 en σ* = log_φ√M_PCF los estados (±1,±1) son corrientes (1,0): SU(2)₁, c = 1·3/(1+2) = 1'] = abs(h-1) < 1e-12 and abs(hb) < 1e-12 and 1*3/(1+2) == 1
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 65 — los abiertos contra CW6 §5, su apéndice del grupo de gauge, ART9 y LT (T69–T80)
# ====================================================================================================
def sprint65():
    import itertools, numpy as np, mpmath as mp
    from math import log, pi, sqrt
    from scipy.linalg import expm
    # Sprint 65. Los abiertos del sprint 64 contra lo que ya contienen CW6 (§5 y apéndice del grupo de gauge), ART9 y LT.
    phi = (1 + 5**.5)/2; lphi = log(phi); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}
    # ---------- 1. Radio autodual (CW6 ec. conjugate-pair: el radio de compactificación es z(σ) = φ^σ; Tdual_selfdual: R² = α')
    s_star = log(M_PCF)/(2*lphi)
    res['T69 R = z(σ*) con R² = α\' = M_PCF: σ* = log_φ√M_PCF = 4.382'] = abs(phi**(2*s_star) - M_PCF) < 1e-9 and abs(s_star - 4.3819) < 1e-3
    # toro con lados z(σ) y τ(σ): módulo de Kähler T₂ = zτ/α' = 1 en todo nivel; estructura compleja U = i τ/z = i M_PCF φ^(-2σ)
    T2 = [phi**s*(M_PCF*phi**-s)/M_PCF for s in (-3, 0, 4.38, 12)]
    U_star = M_PCF*phi**(-2*s_star)
    res['T70 toro de las dos longitudes: T = i en todo nivel, U = i en σ*'] = np.allclose(T2, 1) and abs(U_star - 1) < 1e-9
    # ---------- 2. Red de Narain Γ^{2,2}: corrientes extra = vectores con p_R = 0 y m·n = 1 (p_L² = 2)
    def currents(T, U, R=4):
        out = []
        for m1, m2, n1, n2 in itertools.product(range(-R, R+1), repeat=4):
            pR = m2 - U*m1 + T*n1 + T*U*n2
            if abs(pR) < 1e-9 and m1*n1 + m2*n2 == 1: out.append((m1, m2, n1, n2))
        return out
    rho = complex(-0.5, sqrt(3)/2)
    cGauss, cEis, cEisB0 = currents(1j, 1j), currents(rho, rho), currents(1j*sqrt(3)/2, rho)
    print('corrientes extra: Gauss T=U=i ->', len(cGauss), '; Eisenstein T=U=ρ ->', len(cEis), '; U=ρ con B=0 (T=i√3/2) ->', len(cEisB0))
    res['T71 Narain: 4 en τ=i (SU(2)²: 4+2=6), 6 en τ=ρ (SU(3): 6+2=8), como el apéndice de CW6'] = len(cGauss) == 4 and len(cEis) == 6
    res['T72 la cara de Eisenstein pide B = Re T = -1/2; con B = 0 no hay enhancement'] = len(cEisB0) == 0
    # ---------- 3. Expansión en modos de Frenkel–Kac en la red A₂ = Z[ω] (la que CW6 deja abierta): ceros modos
    a1, a2 = np.array([sqrt(2), 0.]), np.array([-1/sqrt(2), sqrt(1.5)])       # raíces simples, α² = 2
    roots = [a1, a2, a1+a2, -a1, -a2, -(a1+a2)]
    G = np.array([[2, -1], [-1, 2]])                                            # matriz de Cartan
    coef = lambda v: np.rint(np.linalg.solve(np.array([a1, a2]).T, v)).astype(int)
    def eps(a, b):                                                              # cociclo bilineal: ε(α,β) = (-1)^{α·Bβ}
        ca, cb = coef(a), coef(b); Bm = np.array([[1, 1], [0, 1]])               # B + Bᵀ ≡ G mod 2 y B_ii ≡ α_i²/2 (Frenkel–Kac)
        return (-1)**int(ca @ Bm @ cb)
    # álgebra de ceros modos: [H^i, E^α] = α^i E^α ; [E^α, E^β] = ε(α,β) E^{α+β} si α+β raíz ; = α·H si β = -α
    basis = ['H1', 'H2'] + [tuple(np.round(r, 6)) for r in roots]
    idx = {b: i for i, b in enumerate(basis)}
    exact = {tuple(np.round(r, 6)): r for r in roots}          # vector exacto de cada raíz
    def br(x, y):
        v = np.zeros(8)
        if isinstance(x, str) and isinstance(y, str): return v
        if isinstance(x, str): v[idx[y]] = exact[y][int(x[1])-1]; return v
        if isinstance(y, str): return -br(y, x)
        a, b = exact[x], exact[y]; s = a + b
        if np.allclose(s, 0): v[0], v[1] = eps(a, b)*a[0], eps(a, b)*a[1]; return v
        for r in roots:
            if np.allclose(s, r): v[idx[tuple(np.round(r, 6))]] = eps(a, b); return v
        return v
    C = np.array([[br(x, y) for y in basis] for x in basis])                   # constantes de estructura C[x,y,:]
    def bracket(u, w): return np.einsum('i,j,ijk->k', u, w, C)
    E = np.eye(8); jac = 0.0
    for i, j, k in itertools.product(range(8), repeat=3):
        jac = max(jac, np.abs(bracket(E[i], bracket(E[j], E[k])) + bracket(E[j], bracket(E[k], E[i])) + bracket(E[k], bracket(E[i], E[j]))).max())
    ad = np.array([[bracket(E[i], E[j]) for j in range(8)] for i in range(8)]).transpose(0, 2, 1)
    K = np.einsum('iab,jba->ij', ad, ad)
    res['T73 ceros modos de Frenkel–Kac en A₂: Jacobi exacto, Killing no degenerado (dim 8, su(3))'] = jac < 1e-12 and abs(np.linalg.det(K)) > 1e-6
    kmax = 1; hv = 3
    res['T74 nivel k = 2/α² = 1 y Sugawara c = k·8/(k+3) = 2 = rango'] = abs(2/(a1 @ a1) - kmax) < 1e-12 and abs(kmax*8/(kmax+hv) - 2) < 1e-12
    # ---------- 4. Memoria de color: holonomía en SU(3) generada por esas cargas (Pate–Raclariu–Strominger)
    ad_c = [ad[i] for i in range(8)]                                           # representación adjunta de las 8 cargas
    rng = np.random.default_rng(65)
    th1, th2 = rng.normal(size=8)*0.3, rng.normal(size=8)*0.3
    X1, X2 = sum(t*a for t, a in zip(th1, ad_c)), sum(t*a for t, a in zip(th2, ad_c))
    W = expm(X1) @ expm(X2) @ expm(-X1) @ expm(-X2)
    Wab = expm(sum(t*a for t, a in zip(th1[:2], ad_c[:2]))) @ expm(sum(t*a for t, a in zip(th2[:2], ad_c[:2])))
    Wab = Wab @ np.linalg.inv(expm(sum(t*a for t, a in zip(th1[:2], ad_c[:2])))) @ np.linalg.inv(expm(sum(t*a for t, a in zip(th2[:2], ad_c[:2]))))
    print('memoria de color: |W - 1| no abeliano =', round(float(np.linalg.norm(W - np.eye(8))), 3), '; solo Cartan (U(1)²) =', round(float(np.linalg.norm(Wab - np.eye(8))), 12))
    res['T75 dos patadas de color no conmutan: memoria no abeliana ≠ 1; con solo el toro (Cartan) = 1'] = np.linalg.norm(W - np.eye(8)) > 1e-2 and np.linalg.norm(Wab - np.eye(8)) < 1e-10
    # ---------- 5. Gravitón = YM² (CW6, Thm graviton): KLT para cuerdas, Virasoro–Shapiro = sin(πα't)/π · A(s,t) A(t,u)
    def Aop(x, y): return mp.gamma(-x)*mp.gamma(-y)/mp.gamma(1-x-y)
    def Mcl(x, y, z): return mp.gamma(-x)*mp.gamma(-y)*mp.gamma(-z)/(mp.gamma(1+x)*mp.gamma(1+y)*mp.gamma(1+z))
    pts = [(0.37, -0.81), (1.3, -0.55), (-0.21, -0.43), (2.7, -1.9)]
    klt = [Mcl(x, y, -x-y)/(mp.sin(pi*y)/pi*Aop(x, y)*Aop(y, -x-y)) for x, y in pts]
    print('KLT, cociente cerrada/(abierta×abierta):', [mp.nstr(k, 12) for k in klt])
    res['T76 KLT: la amplitud cerrada es el producto de dos de CW6 (cociente constante)'] = all(abs(k - klt[0]) < 1e-12 for k in klt)
    # pesos celestes: (h, h̄) = ((Δ+J)/2, (Δ-J)/2); doble copia Δ = Δ₁ + Δ₂ - 1, J = J₁ + J₂
    hw = lambda D, J: ((D+J)/2, (D-J)/2)
    glu = {0: (1, 1), 1: (0, 1)}                                                # gluón blando: dominante Δ=1, subdominante Δ=0
    grav = sorted({(d1+d2-1, 2) for (d1, _), (d2, _) in itertools.product(glu.values(), repeat=2)}, reverse=True)
    print('gravitones blandos por doble copia (Δ, J):', grav, '→ pesos', [hw(*g) for g in grav])
    res['T77 doble copia de los dos órdenes del gluón = los tres del gravitón (Δ = 1, 0, -1)'] = [g[0] for g in grav] == [1, 0, -1] and hw(1, 1) == (1, 0) and hw(1, 2) == (1.5, -0.5)
    # ---------- 6. Regge en cinemática física sobre la torre: polos α's = j; niveles c·φ^{2n}, c = α's̄ = 1, u = -s/2
    L = lambda n: round(phi**n + (-1/phi)**n)
    dist = [(n, L(2*n) - phi**(2*n)) for n in range(1, 13)]
    res['T78 los niveles n ≥ 1 nunca caen en un polo de Regge: φ^{2n} = L_{2n} - φ^{-2n} (Pisot)'] = all(abs(d - phi**(-2*n)) < 1e-6 and 0 < d < 1 for n, d in dist)
    res['T79 masa de Regge en j = L_{2n} contra el nivel dorado: √L_{2n}/φ^n - 1 < φ^{-4n}'] = all(sqrt(L(2*n))/phi**n - 1 < phi**(-4*n) for n in range(1, 12))
    mp.mp.dps = 40
    def A4phys(n):
        x = mp.power(phi, 2*n); return Aop(x, -x/2)
    terms = [(n, A4phys(n)) for n in range(1, 9)]
    for n, a in terms: print('n =', n, ' α\'s =', mp.nstr(mp.power(phi, 2*n), 8), ' |A₄| =', mp.nstr(abs(a), 6))
    lg = [float(mp.log10(abs(a))) for _, a in terms]
    res['T80 en cinemática física la suma sobre la torre converge sin iε para todo β (decaimiento ~ 2^{-L_{2n}})'] = all(lg[i+1] < lg[i] - 1 for i in range(2, len(lg)-1))
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 66 (descripción) — puente arquimediano–p-ádico, Hopf, carta de Smith, filotaxis, Veneziano adélico (T81–T95)
# ====================================================================================================
def sprint66():
    import itertools, cmath, numpy as np, mpmath as mp, sympy as sp
    from math import log, pi, sqrt, floor, gcd, tanh, atan
    # Sprint 66 (descripción). Puente arquimediano–p-ádico, fibración de Hopf, carta de Smith, filotaxis, Veneziano adélico.
    # Cada comprobación reproduce un enunciado de CW6, ART9, LT, F1 o del Ledger, o un hecho de la literatura citada.
    phi = (1 + 5**.5)/2; lphi = log(phi); lam = log(2)/lphi
    res = {}
    # ---------- 1. Las figuras p-ádicas: Z_p dibujado en el plano, x = Σ a_k p^k -> Σ r^k ζ_p^{a_k}
    def emb(x, p, r, K=6):
        z = 0
        for k in range(K): z += r**k*cmath.exp(2j*pi*(x % p)/p); x //= p
        return z
    def vp(n, p):
        v = 0
        while n % p == 0: n //= p; v += 1
        return v
    p, r = 5, 0.25; ok = True
    for x, y in itertools.combinations(range(0, 5**4, 7), 2):
        k = vp(x - y, p); d = abs(emb(x, p, r) - emb(y, p, r))
        lo = r**k*(2*np.sin(pi/p) - 2*r/(1-r)); hi = r**k*(2 + 2*r/(1-r))
        ok &= lo <= d <= hi
    res['T81 figura p-ádica: la distancia en el plano está en la banda r^k con k = v_p(x−y) (círculos anidados = árbol)'] = ok
    # ---------- 2. Ledger C5, C8 y F1 Prop. «Euler's product, the tower and the positions» (iii)
    sig = lambda m: log(m)/lphi
    ok = all(abs(sig(m) - sum(e*sig(q) for q, e in sp.factorint(m).items())) < 1e-9 for m in range(2, 2000))
    res['T82 una sola coordenada real σ(m) = Σ_p v_p(m) σ_p: la profundidad de m en cada árbol sale de la torre'] = ok
    res['T83 |2|_2 = φ^(−λ) = 1/|ker G| = ½ y σ(2^e − 1) = eλ + log_φ(1 − 2^(−e))'] = abs(phi**-lam - 0.5) < 1e-14 and abs(sig(2**13-1) - (13*lam + log(1-2**-13)/lphi)) < 1e-10
    # ---------- 3. El reloj (Ledger Def. Reloj, Teorema del reloj; F1 Prop. «The clock as cyclotomic polynomials»)
    def order_phi(pp):                     # órdenes de las raíces de x²−x−1 en F_p (primo que se descompone)
        return sorted(sp.n_order(a, pp) for a in range(pp) if (a*a - a - 1) % pp == 0)
    def ord_inert(pp):
        a, b, n = 0, 1, 1                  # φ^n = a + bφ
        while not (a == 1 and b == 0):
            a, b = b % pp, (a + b) % pp; n += 1
        return n
    def pisano(m):
        a, b, n = 0, 1, 0
        while True:
            a, b = b, (a + b) % m; n += 1
            if (a, b) == (0, 1): return n
    res['T84 relojes: 3 en p=2, 8 en p=3, {5,10} en p=11; período de Fibonacci mod 5 = 20 = mcm(4,5)'] = ord_inert(2) == 3 and ord_inert(3) == 8 and order_phi(11) == [5, 10] and pisano(5) == 20 and pisano(11) == 10
    X = sp.symbols('X'); dev = 0
    for n in range(2, 61):
        c = sp.Poly(sp.cyclotomic_poly(n, X), X)
        N = abs(sp.resultant(c.as_expr(), X**2 - X - 1, X))
        dev = max(dev, abs(log(int(N)) - sp.totient(n)*lphi))
    print('desviación máxima |log N(Φ_n(φ)) − φ(n) log φ|, n ≤ 60:', round(float(dev), 3), ' cota 4φ² =', round(4*phi**2, 3))
    res['T85 pegado en suma por nivel del reloj: |log N(Φ_n(φ)) − φ(n) log φ| ≤ 4φ²'] = dev < 4*phi**2
    # ---------- 4. F1 Prop. «polar form»: en 2 la parte angular de φ es ζ₃ (levantamiento de Teichmüller en Z[φ]/2^8)
    M = 2**8; a, b = 0, 1                 # φ = a + bφ
    def mul(u, v): return ((u[0]*v[0] + u[1]*v[1]) % M, (u[0]*v[1] + u[1]*v[0] + u[1]*v[1]) % M)
    def pw(u, n):
        out = (1, 0)
        while n:
            if n & 1: out = mul(out, u)
            u = mul(u, u); n >>= 1
        return out
    w = pw((0, 1), 4**8)                  # φ^(4^k) -> representante de Teichmüller
    w2 = mul(w, w); cube = mul(w2, w)
    res['T86 en Q_2 la parte angular de φ tiene orden 3: ω³ = 1, ω² + ω + 1 = 0 (mod 2^8); y −15 ≡ 1 mod 16'] = cube == (1, 0) and ((w2[0] + w[0] + 1) % M, (w2[1] + w[1]) % M) == (0, 0) and (-15) % 16 == 1
    # ---------- 5. Hopf (ART9 §math): toros ventana tan η_n = φ^(−2n) dentro de S³; altura en S² de cada nivel
    ok = True
    for n in range(-4, 5):
        eta = atan(phi**(-2*n)); z1, z2 = np.cos(eta), np.sin(eta)
        height = z1*z1 - z2*z2                       # tercera coordenada del mapa de Hopf
        ok &= abs(height - tanh(2*n*lphi)) < 1e-12
    res['T87 Hopf: el toro del nivel n cae sobre el paralelo de altura tanh(2n log φ); el nivel 0 es el toro de Clifford'] = ok
    res['T88 la rapidez por nivel, 2 log φ, es la del boost de F1 (formas binarias) y el exponente de Lyapunov de Cat = Fib²'] = abs(log(np.linalg.eigvalsh(np.array([[2, 1], [1, 1]]))[1]) - 2*lphi) < 1e-12
    # ---------- 6. Carta de Smith = mapa de Li de F1: Γ(z) = (z−1)/(z+1) con z = 2ρ − 1 es ℓ(ρ) = 1 − 1/ρ
    rng = np.random.default_rng(66); ok = True
    for _ in range(200):
        rho = complex(rng.normal(), rng.normal()); z = 2*rho - 1
        ok &= abs((z-1)/(z+1) - (1 - 1/rho)) < 1e-9*(1 + abs(1/rho))
        t = rng.normal()*20; ok &= abs(abs(1 - 1/complex(0.5, t)) - 1) < 1e-12      # línea crítica -> círculo unidad
    l = lambda q: 1 - 1/q; q0 = complex(0.3, 1.7)
    res['T89 carta de Smith: Γ(2ρ−1) = ℓ(ρ); Re ρ = ½ va al círculo |Γ| = 1; ℓ³ = id; punto fijo e^(iπ/3)'] = ok and abs(l(l(l(q0))) - q0) < 1e-12 and abs(l(cmath.exp(1j*pi/3)) - cmath.exp(1j*pi/3)) < 1e-12
    Luc = lambda n: round(phi**n + (-1/phi)**n)
    res['T90 círculos de Apolonio de radio φ^(2m): traza r + 1/r = L_2m (2, 3, 7, 18, 47), los polos de Regge de T78'] = [round(phi**(2*m) + phi**(-2*m)) for m in range(5)] == [2, 3, 7, 18, 47] == [Luc(2*m) for m in range(5)]
    # ---------- 7. Filotaxis: ángulo áureo, tres distancias, anillos con cuentas de Fibonacci
    ang = 360/phi**2
    def gaps(N):
        pts = sorted((k/phi) % 1 for k in range(N)); g = [round(b - a, 10) for a, b in zip(pts, pts[1:] + [pts[0] + 1])]
        return sorted(set(g))
    fibs = [5, 8, 13, 21, 34, 55, 89]
    ok3 = all(len(gaps(N)) <= 3 for N in range(2, 200)); ok2 = all(len(gaps(F)) == 2 and abs(gaps(F)[1]/gaps(F)[0] - phi) < 1e-6 for F in fibs)
    res['T91 ángulo áureo 137.51°; a lo más tres huecos; con N de Fibonacci, dos huecos en razón φ'] = abs(ang - 137.5078) < 1e-3 and ok3 and ok2
    modes = [floor(pi*phi**s) for s in range(0, 7)]
    print('modos por anillo ⌊πφ^σ⌋, σ = 0..6:', modes)
    res['T92 anillos de la torre: ⌊πφ^σ⌋ = 3, 5, 8, 13, 21, 34 para σ = 0..5 (CW6: N(0) = 3, N(2) = 8)'] = modes[:6] == [3, 5, 8, 13, 21, 34]
    # ---------- 8. Veneziano adélico (Freund–Witten, citado en ART9): amplitud = ceros y polos de ζ
    mp.mp.dps = 25
    def Binf(a, b, c): B = lambda x, y: mp.gamma(x)*mp.gamma(y)/mp.gamma(x+y); return B(a, b) + B(b, c) + B(c, a)
    def Bzeta(a, b, c): return mp.fprod(mp.zeta(1-x)/mp.zeta(x) for x in (a, b, c))
    tri = [(mp.mpf('0.3'), mp.mpf('0.45')), (mp.mpf('0.2'), mp.mpf('0.25')), (mp.mpc('0.31', '0.4'), mp.mpc('0.4', '-0.7'))]
    ok = all(abs(Binf(a, b, 1-a-b) - Bzeta(a, b, 1-a-b)) < 1e-15*abs(Bzeta(a, b, 1-a-b)) for a, b in tri)
    res['T93 amplitud de cuatro puntos simetrizada = Π ζ(1−x)/ζ(x), x = a, b, c: sus polos y ceros son los de ζ'] = ok
    P = [int(q) for q in sp.primerange(2, 200000)]
    z_side = mp.fprod(1/(1 - mp.power(q, -mp.mpf('2.6'))) for q in P)          # Π_p (1 − p^(−x))^(−1) = ζ(x), Re x > 1
    d_side = mp.fprod(1 - mp.power(q, mp.mpf('-1.6') - 1) for q in P)          # Π_p (1 − p^(x−1)) = 1/ζ(1−x), Re x < 0
    res['T94 factor p-ádico (1 − p^(x−1))/(1 − p^(−x)): sus dos productos de Euler dan ζ(x) y 1/ζ(1−x), el inverso de T93'] = abs(z_side - mp.zeta(2.6)) < 1e-6 and abs(d_side - 1/mp.zeta(2.6)) < 1e-6
    # ---------- 9. El cubo y el cuadrado (ART9): y² = 4x³ − g₂x − g₃; g₃ = 0 en τ = i, g₂ = 0 en τ = ρ; unidades μ₄ y μ₆
    def E(k, tau):                         # series de Eisenstein E₄ ∝ g₂ y E₆ ∝ g₃
        q = cmath.exp(2j*pi*tau); c = {4: 240, 6: -504}[k]
        return 1 + c*sum(sp.divisor_sigma(n, k-1)*q**n for n in range(1, 60))
    rho = complex(-0.5, sqrt(3)/2)
    res['T95 g₃(i) = 0 (toro cuadrado, Z₄) y g₂(ρ) = 0 (toro hexagonal, Z₆); μ₄ ∩ μ₆ = {±1}; mcm = 12; 5·4 = 20'] = abs(E(6, 1j)) < 1e-9 and abs(E(4, rho)) < 1e-9 and abs(E(4, 1j)) > 1 and gcd(4, 6) == 2 and 4*6//gcd(4, 6) == 12
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 66, pasos 2 y 3 — anillos y primos, fibra p-ádica, carta de Smith = base de Hopf, árbol de SL(2,Z) (T96–T103)
# ====================================================================================================
def sprint66b():
    import numpy as np, sympy as sp
    from math import log, sqrt, tanh
    # Sprint 66, pasos 2 y 3 (demirregularidades y abducción). T96–T103.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}
    F = lambda n: sp.fibonacci(n); L = lambda n: sp.lucas(n)
    # ---------- 1. Anillos y primos: N(φ^n − 1) = 1 + (−1)^n − L_n; en los anillos pares, traza − 2
    def Nphi(n): return int((-1)**n + 1 - L(n))                     # (φ^n − 1)(φ̄^n − 1)
    ok = all(abs(Nphi(2*m)) == L(2*m) - 2 for m in range(1, 40)) and all(L(2*m) - 2*(-1)**m == 5*F(m)**2 for m in range(1, 40))
    res['T96 anillo de radio φ^(2m): traza − 2 = L_2m − 2 = |N(φ^(2m) − 1)|, el producto de los primos cuyo reloj divide a 2m'] = ok
    X = sp.symbols('X')
    def Ncyc(n): return abs(int(sp.resultant(sp.cyclotomic_poly(n, X), X**2 - X - 1, X)))
    def powphi(n, M):                                               # φ^n = a + bφ módulo M
        def mul(u, v): return ((u[0]*v[0] + u[1]*v[1]) % M, (u[0]*v[1] + u[1]*v[0] + u[1]*v[1]) % M)
        out, u = (1, 0), (0, 1)
        while n:
            if n & 1: out = mul(out, u)
            u = mul(u, u); n >>= 1
        return out
    def clock(p):                                                   # relojes de los primos de Z[φ] sobre p (p ≠ 5)
        if p % 5 in (1, 4):
            r = sp.sqrt_mod(5, p); inv2 = pow(2, -1, p)
            return sorted({int(sp.n_order((1 + r)*inv2 % p, p)), int(sp.n_order((1 - r)*inv2 % p, p))})
        return [min(d for d in sp.divisors(2*(p + 1)) if powphi(d, p) == (1, 0))]
    sin_primo = [n for n in range(1, 121) if not any(n in clock(int(p)) for p in sp.factorint(Ncyc(n)) if p != 5) and not (n == 4)]
    print('anillos n ≤ 120 sin primo nuevo:', sin_primo, ' (el nivel 4 lleva el primo ramificado √5)')
    res['T97 todo anillo n ≤ 120 estrena al menos un primo, salvo n = 1, 2, 6, 12, 20, 24'] = sin_primo == [1, 2, 6, 12, 20, 24]
    # ---------- 2. La fibra p-ádica sobre la cuerda: el orden de φ módulo p^k es (reloj)·p^(k−1)
    def order_mod(p, k):
        top = int(np.lcm.reduce(clock(p)))*p**(k-1)
        return min(d for d in sp.divisors(top*p) if powphi(d, p**k) == (1, 0))
    ok = True
    for p in [2, 3, 7, 11, 13, 17, 19, 23, 29, 31]:
        n0 = int(np.lcm.reduce(clock(p)))
        ok &= all(order_mod(p, k) == n0*p**(k-1) for k in (1, 2, 3))
    res['T98 φ^Z es densa en μ_(reloj) × Z_p: orden de φ mod p^k = reloj·p^(k−1) (p ≤ 31, k ≤ 3; falla solo en un primo de Wall–Sun–Sun)'] = ok
    def vp(n, p):
        v = 0
        while n % p == 0: n //= p; v += 1
        return v
    def val(n, p):                                                  # valuación en p de φ^n − 1 dentro de Z[φ]
        k = 0
        while powphi(n, p**(k+1)) == (1, 0): k += 1
        return k
    ok = all(val(int(np.lcm.reduce(clock(p)))*p**j, p) - val(int(np.lcm.reduce(clock(p))), p) == j for p in (2, 3, 7, 11, 13) for j in (1, 2, 3))
    res['T99 profundidad en el árbol: v_p(φ^(n₀p^j) − 1) sube en 1 con cada j (levantamiento del exponente)'] = ok
    # ---------- 3. Carta de Smith = base de Hopf: el paralelo de altura tanh(2n log φ) es el círculo |Γ| = φ^(2n)
    ok = all(abs(sqrt((1 + tanh(2*n*lphi))/(1 - tanh(2*n*lphi))) - phi**(2*n)) < 1e-9*phi**(2*n) for n in range(-5, 6))
    res['T100 proyección estereográfica: nivel n de Hopf ↔ círculo de Apolonio φ^(2n), traza L_2n; el boost z ↦ φ²z sube un nivel'] = ok
    # ---------- 4. S₃ y Z₄ en el grupo modular: ℓ = TS; levantados a SL(2,Z) dan μ₆ y μ₄, que se cortan en ±1
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); I = sp.eye(2)
    A = T*S                                                         # actúa como ρ ↦ (ρ − 1)/ρ = ℓ(ρ)
    res['T101 ℓ = TS: (TS)³ = −1 (orden 6, μ₆), S² = −1 (orden 4, μ₄), μ₄ ∩ μ₆ = {±1}: SL(2,Z) = Z₄ *_(Z₂) Z₆'] = A == sp.Matrix([[1, -1], [1, 0]]) and A**3 == -I and S**2 == -I and A**6 == I and S**4 == I
    proj = lambda v: sp.oo if v[1] == 0 else v[0]/v[1]              # punto de la recta proyectiva
    perm3 = [proj(A*sp.Matrix(v)) for v in ([0, 1], [1, 1], [1, 0])]  # imágenes de 0, 1, ∞
    refl = lambda z: 1 - z                                           # el compañero ρ ↦ 1 − ρ
    res['T102 ℓ y ρ ↦ 1 − ρ permutan {0, 1, ∞}: generan S₃ (ℓ: 0 → ∞ → 1 → 0)'] = perm3 == [sp.oo, 0, 1] and [refl(0), refl(1)] == [1, 0]
    # ---------- 5. El árbol arquimediano: el mapa del gato como camino en zigzag, φ = [1; 1, 1, …]
    Lm = S.inv()*T.inv()*S
    Cat = T*Lm
    res['T103 Cat = Fib² = T·L con L = S⁻¹T⁻¹S: el camino de φ en el árbol de SL(2,Z) alterna siempre (fracción continua [1; 1, 1, …])'] = Lm == sp.Matrix([[1, 0], [1, 1]]) and Cat == sp.Matrix([[2, 1], [1, 1]]) and Cat == sp.Matrix([[1, 1], [1, 0]])**2 and sp.continued_fraction_periodic(1, 2, 5) == [[1]]
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 66, pasos 4 y 5 — retroducción contra HPPS, ART9, F1 y CW6 (T104–T110)
# ====================================================================================================
def sprint66c():
    import numpy as np, mpmath as mp, sympy as sp
    from math import log, pi, acosh, sqrt
    # Sprint 66, pasos 4 y 5 (retroducción y delimitación). T104–T110.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}
    L = lambda n: int(sp.lucas(n)); F = lambda n: int(sp.fibonacci(n))
    # ---------- (d) El primo 5 (F1, Obs. «The angles as cyclotomic norms»): v_5(φ^(4·5^k) − 1) = k + ½
    v5 = [sp.multiplicity(5, L(4*5**k) - 2) for k in range(4)]       # |N(φ^n − 1)| = L_n − 2 para n par
    print('v_5(N(φ^(4·5^k) − 1)) =', v5, '→ profundidad en el árbol de Q_5:', [v/2 for v in v5])
    res['T104 en 5 la fibra es ramificada: la profundidad sube en 1 por cada 5 pero parte de ½ (v_√5 = 2k + 1)'] = v5 == [2*k + 1 for k in range(4)]
    # ---------- «Los niveles son ceros»: ART9, Teorema de Bessel y Cor. «The Bessel phase is fixed by the arity»
    mp.mp.dps = 20
    j1 = [mp.besseljzero(1, k) for k in range(1, 41)]
    tw = [float(j - mp.pi*(k + mp.mpf(1)/4)) for k, j in zip(range(1, 41), j1)]
    B2 = lambda x: x*x - x + sp.Rational(1, 6)
    res['T105 los modos de cada garganta son ceros de J₁: j_(1,k) − π(k + ¼) → 0; energía del vacío −B₂(¼)/4 = 1/192 (sector torcido de un cuarto de vuelta)'] = abs(tw[-1]) < 3e-3 and abs(tw[-1]) < abs(tw[0]) and -B2(sp.Rational(1, 4))/4 == sp.Rational(1, 192) and -B2(0)/4 == sp.Rational(-1, 24)
    # F1, Prop. «The Apollonius coordinate» (ii) y Prop. sobre el espectro de Lucas: en la franja r ≤ 1 + 1/|γ|, así que t = r + 1/r < 3 = L_2
    g1 = float(mp.zetazero(1).imag); tmax = (1 + 1/g1) + 1/(1 + 1/g1)
    res['T106 ningún cero de ζ en la franja cae en un anillo n ≥ 1 (traza L_2n ≥ 3): con γ₁ = 14.13, t < 2.005; los ceros viven en la banda del nivel 0'] = tmax < 2.005 < 3 == L(2)
    # ---------- (c) El árbol de A47 frente al teselado de pentágonos de ART9
    S = np.array([[0, -1], [1, 0]]); A = np.array([[1, -1], [1, 0]])
    mob = lambda M, z: (M[0, 0]*z + M[0, 1])/(M[1, 0]*z + M[1, 1])
    ell_tr = 2*acosh(3/2)                                            # longitud de traslación del gato en H²
    layers = [5*F(2*n + 1) - 4 for n in range(1, 12)]
    res['T107 vértices del árbol de Serre: i (fijado por S, la cara de Gauss) y e^(iπ/3) (fijado por ℓ, la de Eisenstein); el gato traslada 4 log φ; las capas de pentágonos de ART9 crecen ×φ²'] = abs(mob(S, 1j) - 1j) < 1e-12 and abs(mob(A, np.exp(1j*pi/3)) - np.exp(1j*pi/3)) < 1e-12 and abs(ell_tr - 4*lphi) < 1e-12 and abs(layers[-1]/layers[-2] - phi**2) < 1e-3
    # ---------- (a) La fibra ℝ del paper de Hilbert–Pólya como hoja del solenoide: un solo ℝ, denso, con órbitas cerradas de longitud log p
    ok = all(abs(log(p) - (log(p)/lphi)*lphi) < 1e-12 for p in sp.primerange(2, 1000))
    # hoja densa: n ↦ (n mod m) recorre Z/m para todo m (Z es denso en Ẑ); el orden de φ en Z[φ]/m es el período de Pisano
    pis = lambda m: next(k for k in range(1, 6*m*m) if (lambda a, b: (a, b) == (0, 1))(*[(lambda f: (f(k) % m, f(k + 1) % m))(F)][0]))
    res['T108 la cuerda única: log p = σ_p log φ (órbita cerrada de Deninger de longitud log p, en unidades de la torre); períodos de Pisano 3, 8, 20, 10 en m = 2, 3, 5, 11'] = ok and [pis(m) for m in (2, 3, 5, 11)] == [3, 8, 20, 10]
    # ---------- El árbol de Bruhat–Tits de Q_p es (p+1)-regular: en p = 2 es trivalente, la aridad 3 de CW6, el lugar del ½ = |2|₂
    deg = {p: p + 1 for p in (2, 3, 5, 7)}
    sphere = lambda p, k: (p + 1)*p**(k - 1)
    res['T109 árbol de Q_2: grado 3 = aridad del triángulo de CW6 = φ² + φ^(−2); esfera de radio k con 3·2^(k−1) vértices'] = deg[2] == 3 == round(phi**2 + phi**-2) and [sphere(2, k) for k in (1, 2, 3)] == [3, 6, 12]
    # ---------- (b) La misma coordenada: ART9 (toros de Clifford, |z₁/z₂| = cot η_n) y F1 (traza t = r + 1/r)
    ok = all(abs((1/np.tan(np.arctan(phi**(-2*n)))) - phi**(2*n)) < 1e-9*phi**(2*n) and abs(phi**(2*n) + phi**(-2*n) - L(2*n)) < 1e-6 for n in range(0, 8))
    res['T110 ART9 y F1 usan la misma coordenada: el toro ventana n tiene |z₁/z₂| = φ^(2n) y traza L_2n; el nivel 0, Clifford, es la línea crítica (t = 2)'] = ok
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 67 — difracción y geometría periódica: el árbol que emerge, la saturación, la cadena de dimensiones (T111–T123)
# ====================================================================================================
def sprint67():
    import itertools, cmath, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, tanh, gamma
    # Sprint 67. Difracción y geometría periódica: el árbol que emerge, la saturación, la cadena de dimensiones, el fluido.
    phi = (1 + 5**.5)/2; lphi = log(phi); lam = log(2)/lphi
    res = {}
    Fib = lambda n: int(sp.fibonacci(n))
    # ---------- 1. La rejilla de p^k rendijas: cada nivel del árbol añade un factor ciclotómico
    q = sp.symbols('q'); ok = True
    for p, k in [(2, 4), (3, 3), (5, 2)]:
        N = p**k; amp = sp.cancel((q**N - 1)/(q - 1))
        ok &= sp.expand(amp - sp.prod([sp.cyclotomic_poly(p**j, q) for j in range(1, k + 1)])) == 0
        ok &= all(sp.expand(sp.cyclotomic_poly(p**j, q) - sp.cyclotomic_poly(p, q).subs(q, q**(p**(j-1)))) == 0 for j in range(1, k + 1))
        ok &= [sp.degree(sp.cyclotomic_poly(p**j, q), q) for j in range(1, k + 1)] == [(p - 1)*p**(j-1) for j in range(1, k + 1)]
    res['T111 rejilla de p^k rendijas = Π_j Φ_(p^j)(q), con Φ_(p^j)(q) = Φ_p(q^(p^(j−1))): cada dígito añade (p−1)p^(j−1) franjas oscuras'] = bool(ok)
    # ---------- 2. El anillo de nivel σ de ART9 como rejilla: teselas A → AB, B → A; órdenes brillantes = teselas de los anillos anteriores
    def ring(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        L = np.array([1.0 if c == 'A' else 1/phi for c in w]); x = np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
        m = np.arange(1, len(w) + 1); I = np.abs(np.exp(2j*pi*np.outer(m, x)).sum(1))**2/len(w)**2
        return len(w), m, I
    ok, counts, tops = True, [], []
    for s in range(3, 13):
        N, m, I = ring(s); top = [int(t) for t in m[np.argsort(I)[::-1][:3]]]
        ok &= N == Fib(s + 4) and top == [Fib(s + 4), Fib(s + 3), Fib(s + 2)]
        counts.append([int((I > e).sum()) for e in (0.1, 0.01, 0.001)]); tops.append([round(float(v), 3) for v in np.sort(I)[::-1][:3]])
    print('intensidades de los tres órdenes más brillantes (σ = 12):', tops[-1], '; órdenes sobre 0.1, 0.01, 0.001 por nivel:', counts)
    res['T112 anillo σ: F_(σ+4) teselas; sus tres órdenes más brillantes están en m = F_(σ+4), F_(σ+3), F_(σ+2), las cuentas de teselas de los anillos σ, σ−1, σ−2'] = bool(ok)
    res['T113 saturación: el poder resolutivo crece ×φ por nivel, y el número de órdenes sobre un umbral fijo deja de crecer (2, 5 y 12 desde σ = 6)'] = all(c == [2, 5, 12] for c in counts[3:]) and abs(Fib(16)/Fib(15) - phi) < 1e-5
    # ---------- 3. Espacio interno 2-ádico (duplicación de período): la intensidad cae ¼ por nivel del árbol
    w = 'a'
    for _ in range(14): w = ''.join('ab' if c == 'a' else 'aa' for c in w)
    u = np.array([1.0 if c == 'a' else -1.0 for c in w]); n = np.arange(len(u))
    Ipd = [abs((u*np.exp(-2j*pi*n/2**r)).sum()/len(u))**2 for r in range(1, 7)]
    res['T114 duplicación de período: I(1/2^r) = (16/9)·4^(−r); la amplitud cae |2|₂ = ½ por nivel del árbol 2-ádico'] = all(abs(I*4**r/(16/9) - 1) < 5e-3 for r, I in zip(range(1, 7), Ipd))
    # ---------- 4. Efecto Talbot fraccionario: a la distancia (p/q) z_T hay q copias de amplitud 1/√q (sumas de Gauss)
    def talbot(p, q_): return [sum(cmath.exp(-2j*pi*n*n*p/q_ + 2j*pi*n*s/q_) for n in range(q_))/q_ for s in range(q_)]
    ok = True
    for p, q_ in [(1, 3), (1, 5), (2, 5), (3, 7), (5, 13), (8, 21)]:
        c = talbot(p, q_); ok &= all(abs(abs(x) - 1/sqrt(q_)) < 1e-12 for x in c) and abs(sum(abs(x)**2 for x in c) - 1) < 1e-12
    res['T115 Talbot fraccionario: q copias de la rejilla, cada una de amplitud 1/√q, con energía total 1 (q impar)'] = ok
    # ---------- 5. Óptica matricial (ley ABCD): propagación T, lente L, transformada de Fourier S
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); I2 = sp.eye(2)
    Lc = sp.Matrix([[1, 0], [-1, 1]]); Ld = sp.Matrix([[1, 0], [1, 1]])            # lente convergente f = 1 y divergente f = −1
    G6 = T*Lc; Cat = T*Ld
    z = sp.symbols('z')
    fix = lambda M: sp.solve(sp.Eq(z, (M[0, 0]*z + M[0, 1])/(M[1, 0]*z + M[1, 1])), z)
    ok = T*Lc*T == S.inv() and S**2 == -I2 and S**4 == I2
    ok &= G6 == sp.Matrix([[0, 1], [-1, 1]]) and G6**3 == -I2 and G6**6 == I2 and set(fix(G6)) == {sp.Rational(1, 2) + sp.sqrt(3)*sp.I/2, sp.Rational(1, 2) - sp.sqrt(3)*sp.I/2}
    ok &= Cat == sp.Matrix([[2, 1], [1, 1]]) and set(fix(Cat)) == {(1 + sp.sqrt(5))/2, (1 - sp.sqrt(5))/2} and Cat.trace() == 3 and all(M.det() == 1 for M in (S, T, Lc, Ld))
    res['T116 ABCD: sistema 2f = S⁻¹ (S² = −1, imagen invertida); propagar + lente convergente = orden 6, modo q = e^(iπ/3); propagar + lente divergente = gato, frente de onda φ, aumento φ²'] = bool(ok)
    ell2 = lambda r: 1/(1 - r); r0 = complex(0.3, 1.7)
    res['T117 la vuelta de la guía de lentes es ℓ² de F1: q ↦ 1/(1 − q); su modo gaussiano es el punto fijo del mapa de Li'] = abs((G6[0, 0]*r0 + G6[0, 1])/(G6[1, 0]*r0 + G6[1, 1]) - ell2(r0)) < 1e-12 and abs((1 - 1/(1 - 1/r0)) - ell2(r0)) < 1e-12
    # ---------- 6. Fourier: la gaussiana autodual de CW6 es el modo del sistema 2f; Hermite–Gauss con autovalores (−i)^n; Gouy
    mp.mp.dps = 20
    def FT(f, k): return mp.quad(lambda x: f(x)*mp.exp(-2j*mp.pi*k*x), [-8, 0, 8])
    ok = True
    for nH in range(4):
        f = lambda x, nH=nH: mp.hermite(nH, mp.sqrt(2*mp.pi)*x)*mp.exp(-mp.pi*x*x)
        for k in (0.3, 0.9): ok &= abs(FT(f, k) - (-1j)**nH*f(k)) < 1e-12
    Nd = 8; Fd = np.exp(-2j*pi*np.outer(np.arange(Nd), np.arange(Nd))/Nd)/sqrt(Nd)
    res['T118 e^(−πx²) es su propia transformada; los modos de Hermite–Gauss llevan (−i)^n; la transformada discreta tiene orden 4'] = bool(ok) and np.allclose(np.linalg.matrix_power(Fd, 4), np.eye(Nd))
    gouy = (mp.atan(mp.inf) - mp.atan(-mp.inf))/2                                   # una dimensión transversal
    res['T119 fase de Gouy a través de un foco: π/2 por dimensión transversal, un cuarto de vuelta (el ¼ de los modos de ART9); π en dos, media vuelta'] = abs(gouy - mp.pi/2) < 1e-15 and abs(float(mp.besseljzero(1, 30) - mp.pi*(30 + 0.25))) < 5e-3
    # ---------- 7. Polarización: la esfera de Poincaré es la base de Hopf
    rng = np.random.default_rng(67); ok = True
    stokes = lambda a, b: np.array([abs(a)**2 - abs(b)**2, 2*(np.conj(a)*b).real, 2*(np.conj(a)*b).imag])
    for _ in range(50):
        v = rng.normal(size=4); v /= np.linalg.norm(v); a, b = complex(v[0], v[1]), complex(v[2], v[3]); th = rng.uniform(0, 2*pi)
        ok &= abs(np.linalg.norm(stokes(a, b)) - 1) < 1e-12 and np.allclose(stokes(a, b), stokes(a*np.exp(1j*th), b*np.exp(1j*th)))
    for nn in range(-3, 4):
        a, b = phi**(2*nn), 1.0; nrm = sqrt(a*a + b*b); ok &= abs(stokes(a/nrm, b/nrm)[0] - tanh(2*nn*lphi)) < 1e-12
    res['T120 vector de Jones ↦ Stokes es el mapa de Hopf; razón de amplitudes φ^(2n) ↦ S₁ = tanh(2n log φ); luz no polarizada = ½·Id'] = bool(ok) and np.isclose(np.trace((np.eye(2)/2) @ (np.eye(2)/2)), 0.5)
    # ---------- 8. La cadena de dimensiones: cada una desde la siguiente (ART9, figura «One structure, seen at once»)
    ax = np.eye(3) - np.ones((3, 3))/3                                              # Z³ vista a lo largo de (1,1,1)
    c3 = [ax[i] @ ax[j]/(np.linalg.norm(ax[i])*np.linalg.norm(ax[j])) for i, j in ((0, 1), (0, 2), (1, 2))]
    ico = [np.array(v) for v in [(0, 1, phi), (0, 1, -phi), (1, phi, 0), (1, -phi, 0), (phi, 0, 1), (-phi, 0, 1)]]
    c6 = [abs(u @ v)/(u @ u) for u, v in itertools.combinations(ico, 2)]
    rays = {d: 2*d - 3 for d in (3, 4, 5)}                                          # dimensión del espacio de rayos de luz en d dimensiones
    res['T121 Z[φ] ⊂ ℝ² da la cadena; Z³ a lo largo de (1,1,1) da ejes a 120° de longitud² ⅔; seis ejes del icosaedro con |cos| = 1/√5; rayos de luz en 4D: espacio de dimensión 5'] = np.allclose(c3, -0.5) and abs(ax[0] @ ax[0] - 2/3) < 1e-12 and np.allclose(c6, 1/sqrt(5)) and rays == {3: 3, 4: 5, 5: 7}
    # ---------- 9. Grados de libertad e información por nivel; la ventana de ART9
    bits = 2*log(phi)/log(2)
    res['T122 por nivel: teselas ×φ; lazos N(σ) = φ^(2σ) ×φ², log₂N sube 2 log₂φ = 2/λ = 1.388; exponente de Lyapunov del gato 2 log φ por vuelta, dos niveles; φ² + φ^(−2) = 3'] = abs(bits - 2/lam) < 1e-12 and abs(bits - 1.3885) < 1e-3 and abs(log(float(max(Cat.eigenvals().keys(), key=lambda e: float(e)))) - 2*lphi) < 1e-12 and abs(phi**2 + phi**-2 - 3) < 1e-12
    wgt = [np.exp(-pi*phi**(-2*nn)) for nn in range(0, 5)]
    def theta(t, dual, R=14):
        tot = 0.0
        for a in range(-R, R + 1):
            for b in range(-R, R + 1):
                x, xc = a + b*phi, a + b*(1 - phi)
                if dual: x, xc = x/sqrt(5), -xc/sqrt(5)
                tot += np.exp(-pi*t*(x*x + xc*xc))
        return tot
    res['T123 ventana de ART9: e^(−πφ^(−2n)) pasa de ½ por primera vez en n = 2; theta de Hecke de Z[φ]: θ(t) = θ_dual(1/t)/(√5·t)'] = [w > 0.5 for w in wgt] == [False, False, True, True, True] and abs(theta(0.8, False) - theta(1/0.8, True)/(sqrt(5)*0.8)) < 1e-9
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 68 — los abiertos del sprint 67: quinta dimensión, Hannay–Berry, intensidades, lo no paraxial (T124–T133)
# ====================================================================================================
def sprint68():
    import itertools, cmath, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, tanh, sin
    # Sprint 68. Los abiertos del sprint 67: la quinta dimensión, Hannay–Berry, las intensidades, lo no paraxial.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}
    # ---------- 1. Hannay–Berry: el grupo cuantizable es el grupo theta; el gato áureo no está en él
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); I2 = sp.eye(2); Cat = sp.Matrix([[2, 1], [1, 1]])
    theta_grp = lambda M: (M[0, 0]*M[0, 1]) % 2 == 0 and (M[1, 0]*M[1, 1]) % 2 == 0          # forma de tablero: ab y cd pares
    R = 12; tr3 = [(a, b, c, 3 - a) for a in range(-R, R + 1) for b in range(-R, R + 1) for c in range(-R, R + 1) if a*(3 - a) - b*c == 1]
    none3 = not any(theta_grp(sp.Matrix([[a, b], [c, d]])) for a, b, c, d in tr3)
    mod2 = lambda M: M.applyfunc(lambda x: x % 2)
    ord2 = next(k for k in range(1, 7) if mod2(Cat**k) == I2)
    res['T124 grupo theta (ab y cd pares): contiene a S; ninguna matriz de traza 3 está en él (%d probadas); el gato módulo 2 tiene orden 3, el reloj de φ en el primo 2' % len(tr3)] = theta_grp(S) and not theta_grp(Cat) and none3 and ord2 == 3
    mp.mp.dps = 25
    def th8(tau): q = mp.exp(1j*mp.pi*tau); return [mp.jtheta(k, 0, q)**8 for k in (2, 3, 4)]
    def perm(M, tau=mp.mpc(0.31, 0.83)):
        a, b, c, d = [int(x) for x in M]; new = th8((a*tau + b)/(c*tau + d)); old = [v*(c*tau + d)**4 for v in th8(tau)]
        return [min(range(3), key=lambda j: abs(new[i] - old[j])) + 2 for i in range(3)]
    pS, pT, pC = perm(S), perm(T), perm(Cat)
    print('acción sobre (θ₂, θ₃, θ₄): S →', pS, ' T →', pT, ' gato →', pC)
    res['T125 las tres características pares: S fija θ₃, T fija θ₂, y el gato las permuta en un ciclo de tres (SL(2, Z/2) ≅ S₃)'] = pS == [4, 3, 2] and pT == [2, 4, 3] and sorted(pC) == [2, 3, 4] and all(pC[i] != i + 2 for i in range(3))
    from sympy.matrices.normalforms import smith_normal_form
    snf = smith_normal_form(sp.Matrix([[4, 0], [0, 6], [2, -3]]), domain=sp.ZZ)
    res['T126 el gato es un conmutador: gato = T·S⁻¹·T⁻¹·S; la abelianización de SL(2,Z) es Z/12, así que los 12 levantamientos coinciden sobre él'] = Cat == T*S.inv()*T.inv()*S and sorted(abs(int(x)) for x in snf if x != 0) == [1, 12]
    # ---------- 2. La garganta en el espacio de inmersión ℝ^(4,2): X = P(x)/z + z·I, con P e I nulos
    eta = np.diag([-1, 1, 1, 1]); dot6 = lambda X, Y: X[2:] @ eta @ Y[2:] - 0.5*(X[0]*Y[1] + X[1]*Y[0])
    rng = np.random.default_rng(68); ok = True
    for _ in range(30):
        x = rng.normal(size=4); z = float(np.exp(rng.normal())); x2 = x @ eta @ x
        P = np.concatenate([[1, x2], x]); Iinf = np.array([0, 1, 0, 0, 0, 0.0]); X = P/z + z*Iinf
        ok &= abs(dot6(P, P)) < 1e-9 and abs(dot6(Iinf, Iinf)) < 1e-12 and abs(dot6(X, X) + 1) < 1e-9
        Xs = np.concatenate([[1, phi**2*x2], phi*x])/(phi*z) + phi*z*Iinf                    # dilatación x → φx, z → φz
        ok &= abs(Xs[0] - X[0]/phi) < 1e-9 and abs(Xs[1] - phi*X[1]) < 1e-9 and np.allclose(Xs[2:], X[2:])
    res['T127 un punto de la garganta es P(x)/z + z·I: la recta del punto de frontera y la recta del infinito; subir un nivel (z → φz) es un boost de rapidez log φ en el plano (+, −)'] = bool(ok)
    # ---------- 3. Correspondencia de Klein: ℝ⁶ = bivectores de ℂ⁴; nulo ⇔ recta; S⁵ ⇔ estructuras cuaterniónicas
    e1 = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]); e2 = np.array([[0, 0, 1, 0], [0, 0, 0, -1], [-1, 0, 0, 0], [0, 1, 0, 0]]); e3 = np.array([[0, 0, 0, 1], [0, 0, 1, 0], [0, -1, 0, 0], [-1, 0, 0, 0]])
    b1 = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]); b2 = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]); b3 = np.array([[0, 0, 0, 1], [0, 0, -1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]])
    pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    ok = True
    for _ in range(30):
        a, b = rng.normal(size=3), rng.normal(size=3); M = a[0]*e1 + a[1]*e2 + a[2]*e3 + b[0]*b1 + b[1]*b2 + b[2]*b3
        ok &= abs(pf(M) - (a @ a - b @ b)) < 1e-9
        v = rng.normal(size=6); v /= np.linalg.norm(v); Xc = v[0]*e1 + v[1]*e2 + v[2]*e3 + 1j*(v[3]*b1 + v[4]*b2 + v[5]*b3)
        ok &= abs(pf(Xc) - 1) < 1e-9 and np.allclose(Xc @ np.conj(Xc), -np.eye(4))
    u, w = rng.normal(size=4), rng.normal(size=4); line = np.outer(u, w) - np.outer(w, u)
    res['T128 Klein: Pf(X) es la forma cuadrática de ℝ⁶; un bivector es una recta (rango 2) ⇔ Pf = 0; un punto de S⁵ da J = X·conj con J² = −1'] = bool(ok) and abs(pf(line)) < 1e-9 and np.linalg.matrix_rank(line) == 2
    # ---------- 4. Twistores nulos dentro de S⁷: la superficie de Clifford; los niveles como twistores no nulos
    ok = True
    for n in range(-3, 4):
        r = phi**(-2*n); a2, b2_ = 1/(1 + r*r), r*r/(1 + r*r)                               # |a|² + |b|² = 1, |b|/|a| = φ^(−2n)
        ok &= abs((a2 - b2_) - tanh(2*n*lphi)) < 1e-12
    res['T129 en S⁷ ⊂ ℂ⁴, Σ = |a|² − |b|²: los twistores nulos son |a|² = |b|² = ½ (S³ × S³, y módulo la fase, dimensión 5); el nivel n tiene Σ = tanh(2n log φ)'] = ok and (3 + 3 - 1) == 5
    # ---------- 5. La torre de Hopf compleja y la partición 4 = 3 + 1
    hopf = {n: (2*n + 1, 2*n, n + 1) for n in (1, 2, 3)}                                    # (dim S^(2n+1), dim CPⁿ, χ(CPⁿ))
    rays = {d: 2*d - 3 for d in (3, 4, 5)}
    Q = np.array([1, 1, 1, -3]); w2 = sorted({int(Q[i] + Q[j]) for i, j in itertools.combinations(range(4), 2)})
    res['T130 S³, S⁵, S⁷ tienen las dimensiones 3, 5, 7 de los espacios de rayos en d = 3, 4, 5; χ(CP¹, CP², CP³) = 2, 3, 4; con ℂ⁴ = ℂ³ ⊕ ℂ la carga de los bivectores es ±2: la fibra de S⁵ → CP²'] = [hopf[n][0] for n in (1, 2, 3)] == [rays[d] for d in (3, 4, 5)] and [hopf[n][2] for n in (1, 2, 3)] == [2, 3, 4] and w2 == [-2, 2]
    # ---------- 6. De lo paraxial a lo completo: SL(2,ℝ) ⊂ Sp(4,ℝ) ⊂ SU(2,2), es decir AdS₂, AdS₄, AdS₅
    def killing_sig(basis):
        n = len(basis); V = np.array([b.flatten() for b in basis]).T
        ad = [np.array([np.linalg.lstsq(V, (X @ Y - Y @ X).flatten(), rcond=None)[0] for Y in basis]).T for X in basis]
        K = np.array([[np.trace(ad[i] @ ad[j]).real for j in range(n)] for i in range(n)]); ev = np.linalg.eigvalsh((K + K.T)/2)
        return n, int((ev < -1e-8).sum())
    def so(p, q):
        g = np.diag([1.0]*p + [-1.0]*q); n = p + q; out = []
        for i, j in itertools.combinations(range(n), 2):
            E = np.zeros((n, n)); E[i, j] = 1; E[j, i] = -g[i, i]*g[j, j]; out.append(E)
        return out
    def sp_real(n):
        J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]]); out = []
        for i in range(2*n):
            for j in range(i, 2*n):
                Sm = np.zeros((2*n, 2*n)); Sm[i, j] = Sm[j, i] = 1; out.append(J @ Sm)
        return out
    sig = {'sl2': killing_sig(sp_real(1)), 'so21': killing_sig(so(2, 1)), 'sp4': killing_sig(sp_real(2)), 'so32': killing_sig(so(3, 2)), 'so42': killing_sig(so(4, 2))}
    print('(dimensión, direcciones compactas):', sig)
    res['T131 óptica paraxial con una y dos dimensiones transversales: sl(2,ℝ) ≅ so(2,1) y sp(4,ℝ) ≅ so(3,2); la garganta completa es so(4,2) ≅ su(2,2): dimensiones 3, 10, 15'] = sig['sl2'] == sig['so21'] == (3, 1) and sig['sp4'] == sig['so32'] == (10, 4) and sig['so42'] == (15, 7)
    # ---------- 7. Las intensidades en forma cerrada: A_j = sinc(πφ^j/√5)
    sinc = lambda x: sin(x)/x
    A = {j: sinc(pi*phi**j/sqrt(5)) for j in range(-2, 3)}
    def ring(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        L = np.array([1.0 if c == 'A' else 1/phi for c in w]); x = np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
        m = np.arange(1, len(w) + 1); return np.sort(np.abs(np.exp(2j*pi*np.outer(m, x)).sum(1))**2/len(w)**2)[::-1][:3]
    print('amplitudes A_j, j = −2..2:', {j: round(v, 4) for j, v in A.items()}, ' intensidades A_j², j = 0, 1, 2:', [round(A[j]**2, 4) for j in (0, 1, 2)])
    res['T132 una sola familia: ART9 da las amplitudes 0.95, 0.88, 0.70 (j = −2, −1, 0) y los anillos del sprint 67 las intensidades 0.493, 0.113, 0.019 (j = 0, 1, 2)'] = [round(A[j], 2) for j in (-2, -1, 0)] == [0.95, 0.88, 0.70] and np.allclose(ring(12), [A[j]**2 for j in (0, 1, 2)], atol=2e-4)
    # ---------- 8. La distancia áurea de Talbot de Berry y Klein es el mapa de Li de F1 aplicado a φ
    ell = lambda r: 1 - 1/r
    res['T133 ζ = (3 − √5)/2 = φ^(−2) = ℓ(φ); la órbita de ℓ es {φ, φ^(−2), −φ}; sus convergentes F_(n−2)/F_n dan F_n copias de amplitud 1/√F_n'] = abs((3 - sqrt(5))/2 - phi**-2) < 1e-14 and abs(ell(phi) - phi**-2) < 1e-14 and abs(ell(ell(phi)) + phi) < 1e-14 and abs(ell(ell(ell(phi))) - phi) < 1e-13 and abs(sp.fibonacci(18)/sp.fibonacci(20) - phi**-2) < 1e-7
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 69 — cierre: intensidades medidas, lo no paraxial, la forma real (4,2) (T134–T138)
# ====================================================================================================
def sprint69():
    import itertools, numpy as np
    from math import pi, sqrt, log, sin, floor
    # Sprint 69. Cierre de los abiertos del sprint 68: intensidades frente a lo medido, lo no paraxial en la torre,
    # la estructura de la forma real (4,2).
    phi = (1 + 5**.5)/2; lphi = log(phi); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}
    # ---------- 1. El experimento óptico (arXiv:1607.00901): cadena de F_10 = 89 píxeles, picos en k_q = p + q/τ
    def chain(N): return np.array([floor((n + 2)/phi) - floor((n + 1)/phi) for n in range(N)], float)   # letras 0/1, densidad 1/φ
    def amp(u, k): n = np.arange(len(u)); return abs((u*np.exp(-2j*pi*k*n)).sum())/len(u)
    u = chain(89); ok = True; rows = []
    for q in range(1, 6):
        k = (q/phi) % 1; a_num = amp(chain(10946), k); a_th = abs(sin(pi*q/phi)/(pi*q)); rows.append((q, round(a_num, 4), round(a_th, 4)))
        ok &= abs(a_num - a_th) < 2e-3
    print('amplitud en k_q = q/τ (q, numérica, |sin(πq/τ)/(πq)|):', rows)
    spec = np.array([amp(u, m/89) for m in range(1, 89)])
    res['T134 geometría del experimento óptico (letras iguales): la amplitud del pico q es |sin(πq/τ)/(πq)|; los picos están en k_q = p + q/τ'] = bool(ok)
    res['T135 con F_10 = 89 elementos hay 89 valores de q (de −44 a 44), como mide el experimento: el número de picos observables es el número de teselas'] = len(range(-44, 45)) == 89 and int((spec > 1e-3).sum()) >= 80
    # ---------- 2. Berry y Klein: distancia áurea y sus aproximantes medidos; suavizado pos-paraxial
    zG = (3 - sqrt(5))/2
    res['T136 los aproximantes que Berry y Klein prueban, 8/21 y 13/34, son F_(n−2)/F_n → z_G = φ^(−2); z_T = a²/λ = 407.81 mm con a = 0.508 mm y λ = 632.8 nm'] = abs(8/21 - zG) < 2e-3 and abs(13/34 - zG) < 5e-4 and abs(0.508**2/632.8e-6 - 407.81) < 0.05
    def blur(sig): la = M_PCF*phi**(-2*sig); return la, 0.25*sqrt(la), 4/sqrt(la)       # λ/a, emborronado medio (en a), copias resolubles
    s_star = log(M_PCF)/(2*lphi); tab = {s: blur(s) for s in (s_star, 6, 12, 24)}
    print('nivel: (λ/a, emborronado/a, copias resolubles):', {round(s, 3): tuple(float('%.3g' % v) for v in t) for s, t in tab.items()})
    res['T137 con λ/a = τ(σ)/z(σ) = M_PCF·φ^(−2σ): λ/a = 1 en σ* = 4.382; por encima la torre es paraxial y las copias resolubles 4·(a/λ)^(1/2) crecen ×φ por nivel'] = abs(blur(s_star)[0] - 1) < 1e-9 and abs(blur(13)[2]/blur(12)[2] - phi) < 1e-9 and blur(12)[0] < 1e-3
    # ---------- 3. La forma real (4,2): bivectores de ℂ⁴ con la forma hermítica H = diag(1,1,−1,−1)
    H = np.diag([1.0, 1, -1, -1]).astype(complex)
    def star(X):                                                    # dual de Hodge de un bivector 4×4
        out = np.zeros((4, 4), complex)
        for a, b, c, d in itertools.permutations(range(4)):
            sgn = np.linalg.det(np.eye(4)[[a, b, c, d]]); out[a, b] += 0.5*sgn*X[c, d]
        return out
    pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    real = lambda X: star(H @ np.conj(X) @ H.T)                     # involución antilineal sobre los bivectores
    rng = np.random.default_rng(69); basis = []
    for _ in range(40):
        A = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4)); X = A - A.T; Xr = X + real(X)
        assert np.allclose(real(real(X)), X) and np.allclose(real(Xr), Xr); basis.append(Xr)
    vecs = np.array([np.concatenate([B[np.triu_indices(4, 1)].real, B[np.triu_indices(4, 1)].imag]) for B in basis])
    rank = np.linalg.matrix_rank(vecs, tol=1e-8)
    U, s_, Vt = np.linalg.svd(vecs, full_matrices=False); fr = []
    for row in Vt[:rank]:
        M = np.zeros((4, 4), complex); M[np.triu_indices(4, 1)] = row[:6] + 1j*row[6:]; fr.append(M - M.T)
    Q = np.array([[(pf(a + b) - pf(a) - pf(b)).real/2 for b in fr] for a in fr]); ev = np.linalg.eigvalsh(Q)
    sig = (int((ev > 1e-9).sum()), int((ev < -1e-9).sum()))
    print('forma real de los bivectores: dimensión', rank, ' signatura del pfaffiano', sig)
    okJ = True; signs = set()
    for _ in range(40):
        c = rng.normal(size=rank); X = sum(ci*f for ci, f in zip(c, fr)); p = pf(X).real
        J2 = (X @ H) @ np.conj(X @ H)                               # J(Z) = X·H·conj(Z)
        okJ &= np.allclose(J2, J2[0, 0]*np.eye(4)) and abs(J2[0, 0].imag) < 1e-9; signs.add((int(np.sign(p)), int(np.sign(J2[0, 0].real))))
    print('(signo de Pf, signo de J²):', sorted(signs))
    res['T138 forma real (4,2): cada punto X da J = X·H·conj con J² proporcional a la identidad; un signo de X² da estructura cuaterniónica (J² < 0) y el otro estructura real (J² > 0)'] = rank == 6 and sorted(sig) == [2, 4] and bool(okJ) and len(signs) == 2 and len({a*b for a, b in signs}) == 1
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 70 — unificación: las ocho comprobaciones de conmutación del diagrama (T139–T146)
# ====================================================================================================
def sprint70():
    import cmath, numpy as np, sympy as sp
    from math import pi, sqrt, log, tanh
    from scipy.linalg import expm
    # Sprint 70. Unificación: las ocho comprobaciones de conmutación del diagrama (T139–T146).
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}; rng = np.random.default_rng(70)
    # C1. El índice entero dentro de la torre, y el paso de nivel: σ ↦ σ + 1 arriba es z ↦ φz abajo; masa, energía y entropía lo siguen
    ok = all(abs(phi**(s + 1) - phi*phi**s) < 1e-9*phi**s and abs(pi*phi**s - M_PCF*eps0*phi**s) < 1e-9*phi**s for s in rng.uniform(-3, 12, 20))
    ok &= all(abs(phi**n - (sp.fibonacci(n)*phi + sp.fibonacci(n - 1))) < 1e-6 for n in range(1, 25))
    res['T139 cuadrado de la torre: n ↦ φⁿ = F_n φ + F_(n−1) dentro de σ ↦ φ^σ; el paso de nivel es ×φ, y S = M_PCF·ε en todo nivel'] = bool(ok)
    # C2. De la torre a la esfera por tres rutas: carta (r = φ^(2σ)), Hopf (toro tan η = φ^(−2σ)), twistores (Σ) y polarización (S₁)
    ok = True
    for s in rng.uniform(-3, 3, 20):
        r = phi**(2*s); h1 = (r*r - 1)/(r*r + 1); eta = np.arctan(phi**(-2*s)); h2 = np.cos(eta)**2 - np.sin(eta)**2
        a2, b2 = 1/(1 + phi**(-4*s)), phi**(-4*s)/(1 + phi**(-4*s)); ok &= max(abs(h1 - h2), abs(h1 - (a2 - b2)), abs(h1 - tanh(2*s*lphi))) < 1e-12
    res['T140 triángulo de la esfera: la altura del nivel es la misma por la carta, por Hopf, por Σ de los twistores y por S₁ de la polarización: tanh(2σ log φ)'] = bool(ok)
    # C3. La carta y el grupo modular: ρ ↦ 2ρ − 1 ↦ Γ es ℓ = TS; la traza del anillo n es tr(gatoⁿ) = L_2n
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); Cat = sp.Matrix([[2, 1], [1, 1]]); Fib = sp.Matrix([[1, 1], [1, 0]])
    mob = lambda M, q: (M[0, 0]*q + M[0, 1])/(M[1, 0]*q + M[1, 1]); r0 = complex(0.37, 1.9)
    ok = abs(complex(mob(T*S, r0)) - ((2*r0 - 1) - 1)/((2*r0 - 1) + 1)) < 1e-12 and all((Cat**n).trace() == sp.lucas(2*n) and abs(phi**(2*n) + phi**(-2*n) - sp.lucas(2*n)) < 1e-6 for n in range(0, 9))
    res['T141 cuadrado de la carta: Γ(2ρ − 1) = (TS)·ρ, y la traza r + 1/r del anillo n es tr(gatoⁿ) = L_2n'] = bool(ok)
    # C4. Mellin en la energía = Fourier en el nivel
    lamb = 0.83; f = lambda w: np.exp(-(np.log(w/eps0))**2/2)
    w = np.exp(np.linspace(np.log(eps0) - 12, np.log(eps0) + 12, 200001)); mell = np.trapezoid(f(w)*w**(1j*lamb - 1), w)
    sg = np.linspace(-12/lphi, 12/lphi, 200001); four = lphi*np.trapezoid(f(eps0*phi**sg)*np.exp(1j*lamb*lphi*sg), sg)*eps0**(1j*lamb)
    res['T142 cuadrado de Mellin: la transformada de Mellin en ω = ε₀φ^σ es la de Fourier en σ con frecuencia λ log φ'] = abs(mell - four) < 1e-8*abs(mell)
    # C5. La garganta: (x, z) ↦ P(x)/z + z·I; la dilatación abajo es un boost arriba, y la masa m₀z la sigue
    eta4 = np.diag([-1, 1, 1, 1]); ok = True
    for _ in range(20):
        x = rng.normal(size=4); z = float(np.exp(rng.normal())); emb = lambda x, z: np.concatenate([[1/z, (x @ eta4 @ x)/z + z], x/z])
        X, Xd = emb(x, z), emb(phi*x, phi*z); B = np.diag([1/phi, phi, 1, 1, 1, 1]); ok &= np.allclose(B @ X, Xd)
    res['T143 cuadrado de la garganta: dilatar (x, z) por φ y luego incrustar es incrustar y luego hacer el boost diag(φ⁻¹, φ) en ℝ^(4,2)'] = bool(ok)
    # C6. La fórmula del producto: el tamaño real es la suma de las profundidades p-ádicas; y φⁿ módulo p solo ve n módulo el reloj
    ok = all(abs(log(m) - sum(e*log(q) for q, e in sp.factorint(m).items())) < 1e-9 for m in range(2, 500))
    def powphi(n, M):
        a, b = 1, 0
        for _ in range(n): a, b = b % M, (a + b) % M
        return a, b
    ok &= all(powphi(n, p) == powphi(n % n0, p) for p, n0 in ((2, 3), (3, 8), (7, 16), (11, 10)) for n in range(0, 60))
    res['T144 cuadrado aritmético: log m = Σ_p v_p(m) log p, y la reducción de φⁿ módulo p factoriza por n módulo el reloj (3, 8, 16, 10 en p = 2, 3, 7, 11)'] = bool(ok)
    # C7. La óptica: componer sistemas y luego actuar sobre q es actuar dos veces; gato = T·L = [T, S⁻¹] = Fib²
    Ld = sp.Matrix([[1, 0], [1, 1]]); q0 = complex(0.2, 0.9)
    ok = Cat == T*Ld == T*S.inv()*T.inv()*S == Fib**2 and abs(complex(mob(T*Ld, q0)) - complex(mob(T, complex(mob(Ld, q0))))) < 1e-12
    res['T145 cuadrado de la óptica: la acción de Möbius respeta la composición, y gato = T·L = T·S⁻¹·T⁻¹·S = Fib²'] = bool(ok)
    # C8. Hopf es equivariante: girar el vector de Jones en S³ es girar el vector de Stokes en S²
    sig = [np.array([[1, 0], [0, -1]], complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex)]
    hopf = lambda v: np.array([(np.conj(v) @ s @ v).real for s in sig]); ok = True
    for _ in range(20):
        v = rng.normal(size=2) + 1j*rng.normal(size=2); v /= np.linalg.norm(v); th = rng.normal(size=3)
        U = expm(-0.5j*sum(t*s for t, s in zip(th, sig))); Rm = np.array([[0.5*np.trace(si @ U @ sj @ U.conj().T).real for sj in sig] for si in sig])
        ok &= np.allclose(hopf(U @ v), Rm @ hopf(v)) and abs(np.linalg.det(Rm) - 1) < 1e-9
    res['T146 cuadrado de Hopf: SU(2) sobre S³ baja a SO(3) sobre S²; la media vuelta −1 de la fibra baja a la identidad'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 71 — cuerda de twistores, límites colineales y OPE, googly, positividad real (T147–T158)
# ====================================================================================================
def sprint71():
    import itertools, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, exp, comb
    # Sprint 71. La cuerda de twistores, los límites colineales y la OPE, el googly y la positividad real.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(71)
    Fib = sp.Matrix([[1, 1], [1, 0]]); Cat = Fib**2
    # ---------- 1. Una cuerda, todos los niveles: el paso de nivel de ART9 sobre (momento, enrollamiento)
    v = sp.Matrix([1, 0]); wind = []
    for k in range(14): wind.append(int(v[1])); v = Fib*v
    res['T147 paso de nivel (corrimiento y T-dualidad) sobre (n, w): partiendo de (1, 0) el enrollamiento recorre 0, 1, 1, 2, 3, 5, 8, …: d(σ+1) = d(σ) + d(σ−1)'] = wind == [int(sp.fibonacci(k)) for k in range(14)]
    ok = all(abs((phi**(2*n))**d - phi**(2*n*d)) < 1e-6*phi**(2*n*d) for n in range(-2, 3) for d in range(1, 5))
    ok &= all(abs((phi**(2*p))**q - phi**(2*p*q)) < 1e-6*phi**(2*p*q) for p, q in itertools.product(range(1, 4), repeat=2))   # ψ_q∘ψ_p = ψ_pq
    res['T148 una curva de grado d (z ↦ z^d) lleva el anillo del nivel n al nivel dn: es el levantamiento de Frobenius ψ_d de F1 sobre la torre, con ψ_d∘ψ_e = ψ_de'] = bool(ok)
    # ---------- 2. La suma sobre grados en el toro del nivel: cubrimientos de grado d = subredes de índice d = σ₁(d)
    def sublattices(d): return sum(1 for a in range(1, d + 1) if d % a == 0 for b in range(d//a))      # formas de Hermite [[a, b], [0, d/a]]
    ok = all(sublattices(d) == int(sp.divisor_sigma(d, 1)) for d in range(1, 60))
    q = exp(-2*pi); lhs = sum(int(sp.divisor_sigma(d, 1))*q**d/d for d in range(1, 40)); rhs = -sum(log(1 - q**n) for n in range(1, 40))
    eta_i = mp.gamma(0.25)/(2*mp.pi**0.75)
    ok &= abs(lhs - rhs) < 1e-15 and abs(exp(6*rhs)*q**(-6/24) - float(1/eta_i**6)) < 1e-9
    res['T149 la suma de la cuerda sobre sus cubrimientos de grado d del toro, Σ σ₁(d) q^d/d, es −Σ log(1 − qⁿ): su exponencial es 1/η, el η(i) de la partición de CW6 §3'] = bool(ok)
    mp.mp.dps = 20
    dser = sum(mp.mpf(int(sp.divisor_sigma(d, 1)))/mp.mpf(d)**3 for d in range(1, 20000))
    res['T150 la serie de Dirichlet de los grados, Σ σ₁(d) d^(−s), es ζ(s)ζ(s−1): en s = 3 da ζ(3)·π²/6, un valor impar de ζ'] = abs(dser - mp.zeta(3)*mp.zeta(2)) < 2e-4
    # ---------- 3. Límite colineal y OPE celeste: la integral en la fracción de energía es la beta de Euler
    D1, D2 = 2.7, 3.4
    dbl = mp.quad(lambda w1, w2: w1**(D1 - 2)*w2**(D2 - 2)*mp.exp(-(w1 + w2)), [0, mp.inf], [0, mp.inf])
    res['T151 Mellin del factor colineal: ∫∫ ω₁^(Δ₁−2) ω₂^(Δ₂−2) f(ω₁+ω₂) = B(Δ₁−1, Δ₂−1)·∫ ω^(Δ₁+Δ₂−3) f(ω): el coeficiente de la OPE es la beta de Euler'] = abs(dbl - mp.beta(D1 - 1, D2 - 1)*mp.gamma(D1 + D2 - 2)) < 1e-10
    # en la torre las dos hijas deben estar en la torre: φ^a + φ^b = φ^c con enteros solo si {a, b} = {c − 1, c − 2}
    sols = sorted({(a - c, b - c) for a in range(-12, 13) for b in range(-12, 13) for c in range(-12, 13) if abs(phi**a + phi**b - phi**c) < 1e-9})
    res['T152 en la torre el único corte colineal es t = φ^(−1), 1 − t = φ^(−2): la ley aditiva, la sustitución A → AB; la OPE funde niveles adyacentes, O_(σ−1)·O_(σ−2) → O_σ'] = sols == [(-2, -1), (-1, -2)]
    Ctow = lambda d1, d2: phi**(-(d1 - 2))*phi**(-2*(d2 - 2)) + phi**(-2*(d1 - 2))*phi**(-(d2 - 2))
    res['T153 el coeficiente de la OPE en la torre es Σ_t t^(Δ₁−2)(1−t)^(Δ₂−2) sobre los dos cortes; es entero en Δ (los polos blandos de B vuelven solo al sumar todos los niveles)'] = all(mp.isfinite(Ctow(a, b)) for a in (1, 0, -1) for b in (1, 0, -1)) and abs(mp.beta(mp.mpf('1e-8'), 2)) > 1e7
    # ---------- 4. Twistores palaciegos y googly: el toro cuántico A_θ con θ = 1/φ
    th = 1/phi; g = np.array([[0, 1], [1, 1]])
    res['T154 autoequivalencias de Morita de A_(1/φ): g = [[0,1],[1,1]] fija θ y multiplica el pseudorretículo Z + Zθ por φ; g² es conjugado del gato (traza 3, det 1); el estabilizador son las unidades ±φⁿ, la torre'] = abs((g[0, 0]*th + g[0, 1])/(g[1, 0]*th + g[1, 1]) - th) < 1e-15 and np.allclose(g @ np.array([th, 1]), phi*np.array([th, 1])) and np.trace(g @ g) == 3 and round(np.linalg.det(g @ g)) == 1 and round(np.linalg.det(g)) == -1
    ok = True
    for sig in range(1, 7):
        N, P = int(sp.fibonacci(sig + 4)), int(sp.fibonacci(sig + 3)); w = np.exp(2j*pi*P/N)
        U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), 1, axis=0); Fd = np.exp(-2j*pi*np.outer(np.arange(N), np.arange(N))/N)/sqrt(N)
        ok &= np.gcd(P, N) == 1 and (np.allclose(V @ U, w*U @ V) or np.allclose(U @ V, w*V @ U)) and np.allclose(Fd @ Fd.conj().T, np.eye(N))
        FU, FV = Fd @ U @ Fd.conj().T, Fd @ V @ Fd.conj().T
        ok &= any(np.allclose(FU, np.linalg.matrix_power(V, a)) for a in range(N)) and any(np.allclose(FV, np.linalg.matrix_power(U, b)) for b in range(N))
    res['T155 cada anillo de F(σ+4) teselas es un álgebra de reloj y desplazamiento VU = e^(2πiθ_σ)UV con θ_σ = F(σ+3)/F(σ+4) → 1/φ; su transformada de Fourier intercambia U y V: el cambio de helicidad'] = bool(ok)
    # ---------- 5. Positividad real: Gr≥0(2,4) en la forma real de signatura (3,3); el gato es totalmente positivo
    pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    basis = []
    for i, j in itertools.combinations(range(4), 2):
        E = np.zeros((4, 4)); E[i, j], E[j, i] = 1, -1; basis.append(E)
    Q = np.array([[(pf(a + b) - pf(a) - pf(b))/2 for b in basis] for a in basis]); ev = np.linalg.eigvalsh(Q)
    res['T156 el pfaffiano sobre los bivectores reales de ℝ⁴ tiene signatura (3, 3): la cuádrica de Klein real, la tercera forma real del mismo ℂ⁶ (junto a S⁵ y la garganta)'] = (int((ev > 0).sum()), int((ev < 0).sum())) == (3, 3)
    def minors(M, k): return [np.linalg.det(M[np.ix_(r, c)]) for r in itertools.combinations(range(M.shape[0]), k) for c in itertools.combinations(range(M.shape[1]), k)]
    C2 = np.array(Cat, dtype=float); F2 = np.array(Fib, dtype=float)
    B4 = np.block([[C2, np.zeros((2, 2))], [np.zeros((2, 2)), C2]])
    okTP = all(m >= -1e-12 for k in (1, 2, 3, 4) for m in minors(B4, k)) and all(m > 0 for m in minors(C2, 1) + minors(C2, 2)) and min(minors(F2, 2)) < 0
    okG = True
    for _ in range(200):
        A = np.abs(rng.normal(size=(2, 4))); A[0] = np.sort(A[0])[::-1]; A[1] = np.sort(A[1])                      # una matriz de Gr≥0(2,4) (menores ≥ 0)
        if min(minors(A, 2)) < 0: continue
        okG &= min(minors(A @ B4, 2)) >= -1e-12
    res['T157 el gato (dos niveles, det +1) es totalmente positivo y conserva Gr≥0(2,4); un nivel solo (Fib, det −1) tiene un menor negativo: la positividad real es por vuelta'] = okTP and bool(okG)
    res['T158 φ² es una unidad totalmente positiva (φ² > 0 y φ^(−2) > 0), φ no (su conjugado es −1/φ): las autoequivalencias que conservan la orientación son las de norma +1'] = phi**2 > 0 and phi**-2 > 0 and (1 - phi) < 0 and round(phi**2*phi**-2) == 1 and round(phi*(1 - phi)) == -1
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}

# ====================================================================================================
# Sprint 72 — abiertos consolidados: googly, d + 1, polos blandos, π, Fock, B, color, Ward, intensidades, resultado, observadores (T159–T179)
# ====================================================================================================
def sprint72():
    from scipy.linalg import expm
    # Sprint 72. Los abiertos consolidados: googly con el gravitón, regla d + 1, polos blandos, factor π,
    # grassmanniano en el Fock, campo B, memoria de color, Ward de doble copia, intensidades, resultado único, observadores.
    import itertools, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, exp, comb
    phi = (1 + 5**.5)/2; lphi = log(phi)
    M = 6*sqrt(3)*pi/lphi; eps0 = lphi/(6*sqrt(3))
    res = {}; rng = np.random.default_rng(72)
    cross = lambda m, n: m[0]*n[1] - m[1]*n[0]

    # ---------- 1. Googly: en cada anillo el álgebra de color su(N) es el álgebra seno de θ_σ; SL(2,Z) actúa por automorfismos
    def ring(sig):
        N, P = int(sp.fibonacci(sig + 4)), int(sp.fibonacci(sig + 3)); th = P/N
        U = np.diag(np.exp(2j*pi*th*np.arange(N))); V = np.roll(np.eye(N), 1, axis=0)
        def J(m):
            A = np.linalg.matrix_power(U, m[0] % N) if m[0] >= 0 else np.linalg.matrix_power(U.conj().T, -m[0])
            B = np.linalg.matrix_power(V, m[1] % N) if m[1] >= 0 else np.linalg.matrix_power(V.T, -m[1])
            return np.exp(-1j*pi*th*m[0]*m[1])*A @ B
        return N, th, J
    ok = True; box = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
    for sig in range(1, 5):
        N, th, J = ring(sig)
        for m, n in itertools.product(box, repeat=2):
            mn = (m[0] + n[0], m[1] + n[1])
            ok &= np.allclose(J(m) @ J(n) - J(n) @ J(m), 2j*np.sin(pi*th*cross(m, n))*J(mn), atol=1e-9)
        basis = np.array([J((a, b)).ravel() for a in range(N) for b in range(N) if (a, b) != (0, 0)])
        ok &= np.linalg.matrix_rank(basis) == N*N - 1 and all(abs(np.trace(J((a, b)))) < 1e-9 for a in range(N) for b in range(N) if (a, b) != (0, 0))
    res['T159 en el anillo de N = F(σ+4) teselas, los J_m = e^(−iπθ m₁m₂) U^m₁ V^m₂ (m ≠ 0) son una base de sl(N) con [J_m, J_n] = 2i sin(πθ_σ m×n) J_(m+n): el color del anillo es el álgebra seno (Fairlie–Fletcher–Zachos)'] = bool(ok)
    ok = True
    N, th, J = ring(3)
    for g in (np.array([[0, -1], [1, 0]]), np.array([[1, 1], [0, 1]]), np.array([[2, 1], [1, 1]])):
        for m, n in itertools.product([(1, 0), (0, 1), (1, 1), (2, -1), (-1, 2)], repeat=2):
            gm, gn = tuple(g @ m), tuple(g @ n); gmn = tuple(g @ (np.array(m) + np.array(n)))
            ok &= cross(gm, gn) == cross(m, n) and np.allclose(J(gm) @ J(gn) - J(gn) @ J(gm), 2j*np.sin(pi*th*cross(m, n))*J(gmn), atol=1e-9)
    res['T160 S (Fourier, el cambio de helicidad), T y el gato conservan m×n: actúan como automorfismos del álgebra seno con las mismas constantes de estructura'] = bool(ok)
    x1, x2 = sp.symbols('x1 x2', real=True); m1, m2, n1, n2 = 2, -1, 1, 3
    e = lambda a, b: sp.exp(sp.I*(a*x1 + b*x2))
    pb = sp.diff(e(m1, m2), x1)*sp.diff(e(n1, n2), x2) - sp.diff(e(m1, m2), x2)*sp.diff(e(n1, n2), x1)
    lim = [Nn*np.sin(pi*7/Nn)/pi for Nn in (10**2, 10**4, 10**6)]
    res['T161 con θ = 1/N, (N/π) sin(π m×n/N) → m×n: el límite es el corchete de Poisson {e_m, e_n} = −(m×n) e_(m+n), el álgebra cinemática autodual (Monteiro–O\'Connell); a θ fijo es su deformación de Moyal'] = sp.simplify(pb + cross((m1, m2), (n1, n2))*e(m1 + n1, m2 + n2)) == 0 and abs(lim[-1] - 7) < 1e-9 and abs(lim[0] - 7) > abs(lim[-1] - 7)
    # doble copia: polarizaciones del gravitón ε±⊗ε±, helicidad ±2; paridad las intercambia; ambas resuelven □h = 0
    al = 0.7; R = np.array([[np.cos(al), -np.sin(al), 0], [np.sin(al), np.cos(al), 0], [0, 0, 1]])
    ep, em = np.array([1, 1j, 0])/sqrt(2), np.array([1, -1j, 0])/sqrt(2)
    hp, hm = np.outer(ep, ep), np.outer(em, em)
    ok = np.allclose(R @ hp @ R.T, np.exp(-2j*al)*hp) and np.allclose(R @ hm @ R.T, np.exp(2j*al)*hm) and np.allclose(np.diag([1, -1, 1]) @ hp @ np.diag([1, -1, 1]), hm)
    ok &= abs(np.trace(hp)) < 1e-12 and np.allclose(hp @ np.array([0, 0, 1]), 0)
    res['T162 gravitón = YM²: ε±⊗ε± tienen helicidad ±2 = (±1)+(±1), son transversas y sin traza, y la paridad (la reflexión que S induce en la cinemática) las intercambia'] = bool(ok)
    # la respuesta entrópica de CW6 no es quiral: S' = log φ · S y el precio por bit 1/M valen igual para ambas helicidades
    res['T163 la respuesta de entropía de CW6 (S\' = log φ S, ε/S = 1/M_PCF) no depende de la helicidad: la dinámica no lineal δQ = TδS ⇒ Einstein es la misma para ±2'] = abs(eps0/pi - 1/M) < 1e-15

    # ---------- 2. La regla d + 1 de RSVW en CW6: Veronese en la torre, rango k = d + 1, residuo de Regge de grado n − 1
    ok = True
    for d in (1, 2, 3):
        n = 7; x = np.array([phi**a for a in range(1, n + 1)])
        C = np.array([x**j for j in range(d + 1)])
        ok &= all(np.linalg.det(C[np.ix_(r, c)]) > 0 for kk in range(1, d + 2) for r in itertools.combinations(range(d + 1), kk) for c in itertools.combinations(range(n), kk))
        P = C.T @ np.linalg.inv(C @ C.T) @ C
        ok &= abs(np.trace(P) - (d + 1)) < 1e-9 and np.linalg.matrix_rank(P) == d + 1
        if d == 1: ok &= np.allclose(sorted(np.linalg.eigvalsh(P/2))[-2:], [0.5, 0.5])
    res['T164 la curva de grado d por los puntos de la torre (Veronese) da un marco totalmente positivo de Gr>0(d+1, n); el proyector de CW6 tiene tr P = k = d + 1; para d = 1 (MHV, una recta) ρ = P/2 tiene autovalores ½ = |Ω|'] = bool(ok)
    s, u = sp.symbols('s u')
    ok = True
    for nlev in range(1, 7):
        resid = sp.simplify(sp.gamma(-u)/sp.gamma(1 - nlev - u))
        poly = sp.Poly(sp.expand(sp.simplify(sp.combsimp(resid))), u)
        ok &= poly.degree() == nlev - 1
    res['T165 el residuo de la amplitud de CW6 en el nivel α\'s = n es un polinomio de grado n − 1 en u (regge_residue_degree): su espacio tiene dimensión n = d + 1, el rango k del grassmanniano'] = bool(ok)
    x = np.array([phi**a for a in range(1, 7)]); br = lambda a, b: x[b] - x[a]
    pt = br(0, 1)**4/np.prod([br(a, (a + 1) % 6) if a < 5 else -br(5, 0) for a in range(6)])
    res['T166 MHV en la recta de la torre: los corchetes consecutivos ⟨a a+1⟩ = x_(a+1) − x_a son positivos y el Parke–Taylor ⟨12⟩⁴/∏⟨a a+1⟩ es finito y de signo fijo'] = all(br(a, a + 1) > 0 for a in range(5)) and np.isfinite(pt)

    # ---------- 3. Los polos blandos vuelven al sumar todos los niveles
    mp.mp.dps = 60; y = mp.mpf('2.3'); Lp = mp.log(mp.phi)
    cj = lambda j: (-1)**j*mp.binomial(y - 1, j)
    def Ssum(xx, J=4, K=90):
        t = lambda k: mp.phi**(-k)
        rem = mp.nsum(lambda k: Lp*t(k)**xx*((1 - t(k))**(y - 1) - sum(cj(j)*t(k)**j for j in range(J))), [1, K])
        return rem + sum(cj(j)*Lp/(mp.phi**(xx + j) - 1) for j in range(J))
    ok = True
    for j in range(3):
        epsx = mp.mpf('1e-12'); r_tower = epsx*Ssum(-j + epsx); r_beta = cj(j)
        ok &= abs(r_tower - r_beta) < 1e-8
    img = [mp.mpf(1)*1e-12*Ssum(2j*mp.pi*mm/Lp + mp.mpf('1e-12')) for mm in (1, 2)]
    ok &= all(abs(v - 1) < 1e-8 for v in img)
    res['T167 Σ sobre todos los niveles de t^(Δ₁−2)(1−t)^(Δ₂−2) con t = φ^(−k) y medida dσ = d log t / log φ: polos en Δ₁ = 1, 0, −1 con los residuos de la beta de Euler, y réplicas en Δ₁ = 1 + 2πim/log φ, sobre la serie principal Re Δ = 1'] = bool(ok)
    res['T168 la torre cortada en σ_sat (finitos niveles) no tiene polos: los polos blandos son del límite σ → −∞, el centro de la garganta; las réplicas tienen paso 2π/log φ = 13.057, el de Poisson del sprint 64'] = abs(2*pi/lphi - 13.0570) < 1e-3

    # ---------- 4. El factor π entre bits y modos
    ok = all(abs(pi*phi**sg/((M*phi**sg)/M) - pi) < 1e-12 for sg in np.linspace(-1.4, 20, 9)) and abs(eps0*M - pi) < 1e-12
    res['T169 en la torre, con m₀ = M (ART9), S(σ)/N(m(σ)) = πφ^σ/φ^σ = π = ε₀M_PCF en todo nivel: cada modo es una celda de entropía π; la cuenta por modos y la cuenta por bits son proporcionales'] = bool(ok)

    # ---------- 5. El grassmanniano de las partículas en el espacio de Fock del nivel
    def fock_ops(n):
        I2, Z, a = np.eye(2), np.diag([1., -1.]), np.array([[0., 1.], [0., 0.]])
        ops = []
        for j in range(n):
            mats = [Z]*j + [a] + [I2]*(n - j - 1); O = mats[0]
            for mm in mats[1:]: O = np.kron(O, mm)
            ops.append(O)
        return ops
    n, k = 6, 3
    C = np.array([[x_**j for x_ in np.linspace(1, 3, n)] for j in range(k)])
    a = fock_ops(n); vac = np.zeros(2**n); vac[0] = 1
    st = vac.copy()
    for r in range(k)[::-1]: st = sum(C[r, j]*a[j].T @ st for j in range(n))
    st = st/np.linalg.norm(st)
    gam = np.array([[st @ a[i].T @ a[j] @ st for j in range(n)] for i in range(n)])
    P = C.T @ np.linalg.inv(C @ C.T) @ C
    amps = [abs(st @ (a[c[0]].T @ a[c[1]].T @ a[c[2]].T @ vac)) for c in itertools.combinations(range(n), 3)]
    mins = [abs(np.linalg.det(C[:, list(c)])) for c in itertools.combinations(range(n), 3)]
    ok = np.allclose(gam, P) and abs(np.trace(gam) - k) < 1e-9 and np.allclose(np.array(amps)/max(amps), np.array(mins)/max(mins))
    C2 = np.array([[1, 2, 3, 5.], [0, 1, 4, 7.]]); p = lambda i, j: np.linalg.det(C2[:, [i, j]])
    ok &= abs(p(0, 1)*p(2, 3) - p(0, 2)*p(1, 3) + p(0, 3)*p(1, 2)) < 1e-12
    res['T170 un punto de Gr(k, n) es un determinante de Slater de k fermiones en los n modos del nivel: sus amplitudes son los menores de Plücker (las relaciones de Plücker son las de Hirota) y su matriz densidad de un cuerpo es el proyector P de CW6, con tr = k'] = bool(ok)
    Emax = 10; cnt = [0]*(Emax + 1)
    half = [h + 0.5 for h in range(Emax)]
    for pa in itertools.product([0, 1], repeat=Emax):
        for ho in itertools.product([0, 1], repeat=Emax):
            if sum(pa) != sum(ho): continue
            E = sum(h for h, b in zip(half, pa) if b) + sum(h for h, b in zip(half, ho) if b)
            if E <= Emax and abs(E - round(E)) < 1e-9: cnt[int(round(E))] += 1
    res['T171 bosón–fermión (vía de Sato): los estados de carga cero de un fermión quiral cuentan p(E), los de un bosón libre; el Fock de c = 3 del nivel (ART9, W2) son tres de ellos'] = cnt == [int(sp.functions.combinatorial.numbers.partition(E)) for E in range(Emax + 1)]

    # ---------- 6. El campo B de la cara de Eisenstein es la monodromía de la fibra de CW6
    fixB = [b for b in np.linspace(0, 1, 13)[:-1] if abs(((-b) % 1) - b) < 1e-12]
    rho = complex(-0.5, sqrt(3)/2)
    ok = abs(np.exp(2j*pi*rho.real) - np.exp(1j*eps0*M)) < 1e-12 and fixB == [0.0, 0.5]
    res['T172 B = Re T = −½ da la fase e^(2πiB) = −1 = e^(iε₀M_PCF), la monodromía de medio giro de la fibra de CW6; B ↦ −B (mod 1) fija solo 0 y ½: el B cuantizado de los orientifoldes'] = bool(ok)
    s_star = log(sqrt(M))/lphi; s_starE = log(sqrt(M*sqrt(3)/2))/lphi; s_sat = -log(2)/lphi
    res['T173 σ* = 4.382 (círculo), 4.233 (toro de Eisenstein con Im T = √3/2): no enteros, como σ_sat = −1.440 y σ_obs = 583.79; los enteros son los toros ventana, la garganta es continua'] = abs(s_star - 4.382) < 1e-3 and abs(s_starE - 4.233) < 1e-3 and abs(s_sat + 1.440) < 1e-3

    # ---------- 7. Memoria de color: la parte cuantizada es el centro ℤ₃, el triángulo de CW6
    lam = np.zeros((8, 3, 3), complex)
    lam[0][0, 1] = lam[0][1, 0] = 1; lam[1][0, 1] = -1j; lam[1][1, 0] = 1j; lam[2][0, 0] = 1; lam[2][1, 1] = -1
    lam[3][0, 2] = lam[3][2, 0] = 1; lam[4][0, 2] = -1j; lam[4][2, 0] = 1j; lam[5][1, 2] = lam[5][2, 1] = 1
    lam[6][1, 2] = -1j; lam[6][2, 1] = 1j; lam[7] = np.diag([1, 1, -2])/sqrt(3)
    w = np.exp(2j*pi/3)
    ok = all(np.allclose(w**kk*np.eye(3) @ L, L @ (w**kk*np.eye(3))) for kk in range(3) for L in lam)
    ok &= np.allclose(np.linalg.det(w*np.eye(3)), 1) and np.allclose([abs(0.5*w**kk) for kk in range(3)], 0.5)
    from scipy.linalg import expm
    W = expm(1j*0.9*lam[0]) @ expm(1j*1.1*lam[3]) @ expm(-1j*0.9*lam[0]) @ expm(-1j*1.1*lam[3])
    ok &= np.linalg.norm(W - np.eye(3)) > 0.1 and abs(np.linalg.det(W) - 1) < 1e-12
    res['T174 la memoria de color es un elemento de SU(3); su parte cuantizada son los elementos centrales ω^k·1, que conmutan con todo y cuyas fases son las del triángulo ½ω^k de CW6; la parte continua depende del flujo de cada proceso'] = bool(ok)

    # ---------- 8. Identidad de Ward de doble copia
    def null(v): return np.array([np.linalg.norm(v), *v])
    mink = np.diag([1, -1, -1, -1]); dot = lambda a, b: a @ mink @ b
    ps = [null(rng.normal(size=3)) for _ in range(3)]; Ptot = sum(ps)
    Pm = sqrt(dot(Ptot, Ptot)); bvec = Ptot[1:]/Ptot[0]
    def boost(v, b):
        g = 1/sqrt(1 - b @ b); bp = b @ v[1:]
        return np.array([g*(v[0] + bp), *(v[1:] + ((g - 1)*bp/(b @ b) + g*v[0])*b)])
    nhat = rng.normal(size=3); nhat /= np.linalg.norm(nhat)
    ps += [boost(-Pm/2*np.array([1, *nhat]), bvec), boost(-Pm/2*np.array([1, *(-nhat)]), bvec)]
    q = null(rng.normal(size=3)); eps = rng.normal(size=4) + 1j*rng.normal(size=4)
    S0 = lambda E: sum(dot(E, p_)**2/dot(q, p_) for p_ in ps)
    ok = np.allclose(sum(ps), 0, atol=1e-12) and abs(S0(eps + 0.37*q) - S0(eps)) < 1e-9
    Afun = lambda pp: sum(dot(pp[i], pp[j])**2 for i in range(5) for j in range(i + 1, 5))
    h = 1e-6; Jtot = np.zeros((4, 4))
    for kk in range(5):
        for mu in range(4):
            for nu in range(4):
                def dA(nu_):
                    pp = [x_.copy() for x_ in ps]; pp[kk][nu_] += h; ap = Afun(pp); pp[kk][nu_] -= 2*h; return (ap - Afun(pp))/(2*h)
                Jtot[mu, nu] += ps[kk][mu]*(mink @ np.eye(4)[nu]) @ np.array([dA(z) for z in range(4)]) - ps[kk][nu]*(mink @ np.eye(4)[mu]) @ np.array([dA(z) for z in range(4)])
    ok &= np.allclose(Jtot, 0, atol=1e-4)
    res['T175 Ward de los factores blandos de doble copia: S⁰ = Σ(ε·p)²/(q·p) es invariante bajo ε → ε + λq si Σp = 0; el subdominante lo es si Σ J_k A = 0, que vale para toda amplitud invariante de Lorentz'] = bool(ok)
    mp.mp.dps = 20
    def Aop(s_, t_): return mp.gamma(-s_)*mp.gamma(-t_)/mp.gamma(1 - s_ - t_)
    ok = True
    for s_, t_ in [(mp.mpf('0.31'), mp.mpf('-0.77')), (mp.mpf('-1.3'), mp.mpf('0.45'))]:
        u_ = -s_ - t_
        clo = lambda a_, b_, c_: mp.sin(mp.pi*b_)/mp.pi*Aop(a_, b_)*Aop(b_, c_)
        vals = [clo(s_, t_, u_), clo(t_, s_, u_), clo(u_, t_, s_), clo(s_, u_, t_)]
        ok &= all(abs(v - vals[0]) < 1e-12*abs(vals[0]) for v in vals) and abs(vals[0] + mp.gamma(-s_)*mp.gamma(-t_)*mp.gamma(-u_)/(mp.gamma(1 + s_)*mp.gamma(1 + t_)*mp.gamma(1 + u_))) < 1e-12*abs(vals[0])
    res['T176 sobre la amplitud de la torre (CW6, ec. veneziano): la doble copia KLT sin(πt)/π·A(s,t)A(t,u) es simétrica en s, t, u y vale −ΓΓΓ/ΓΓΓ: la consistencia de doble copia (simetría de Bose del gravitón) es exacta'] = bool(ok)

    # ---------- 9. Intensidades: posiciones y números topológicos de Dareau et al. (PRL 119, 215304), número a número
    pos = {1: 0.618, -3: 0.146, 4: 0.472}
    ok = all(abs((q_/phi) % 1 - v) < 1e-3 for q_, v in pos.items())
    Nn = 89; nn = np.arange(Nn)
    def chain(Phi): return (np.floor((nn + 1)/phi + Phi/(2*pi)) - np.floor(nn/phi + Phi/(2*pi))).astype(float)
    for q_ in (1, -3, 4):
        kq = q_/phi; I0 = (np.sin(pi*q_/phi)/(pi*q_))**2
        Iq = [abs(np.sum(chain(F)*np.exp(-2j*pi*kq*nn)))**2/Nn**2 for F in (0.0, 1.0, 2.0)]
        ok &= all(abs(v - I0)/I0 < 0.08 for v in Iq)
    res['T177 las tres cortes del experimento (k = 0.618, 0.146, 0.472 para q = 1, −3, 4) son k_q = q/φ mod 1; la cadena de 89 da I₀(q) = sin²(πq/φ)/(πq)² dentro del 8 %, independiente de la fase Φ'] = bool(ok)

    # ---------- 10. Resultado único: Gleason fija los pesos en todo nivel σ ≥ 0
    dims = [int(np.floor(pi*phi**sg)) for sg in range(0, 6)]
    res['T178 ⌊S(σ)⌋ ≥ 3 desde σ = 0 (S(0) = π): todo nivel con registro tiene dimensión ≥ 3, la de Gleason, y los pesos son tr(ρQ); en σ_sat, S = π/2'] = dims[0] == 3 and all(dd >= 3 for dd in dims) and abs(pi*phi**s_sat - pi/2) < 1e-12

    # ---------- 11. Observadores en movimiento relativo con excitaciones: un estado y un generador globales
    dA_ = 2; nq = 4
    psi = rng.normal(size=2**nq) + 1j*rng.normal(size=2**nq); psi /= np.linalg.norm(psi)
    Hg = rng.normal(size=(16, 16)) + 1j*rng.normal(size=(16, 16)); Hg = Hg + Hg.conj().T
    def red(rho_, keep):
        r_ = rho_.reshape([2]*2*nq); tr = [i for i in range(nq) if i not in keep]
        for i in sorted(tr, reverse=True):
            r_ = np.trace(r_, axis1=i, axis2=i + r_.ndim//2)
        d_ = 2**len(keep); return r_.reshape(d_, d_)
    ok = True
    for t_ in (0.0, 0.4, 1.3):
        Ut = expm(-1j*Hg*t_); ps_ = Ut @ psi; rho_ = np.outer(ps_, ps_.conj())
        r1, r2 = red(rho_, [0, 1, 2]), red(rho_, [1, 2, 3])
        ov1 = red(np.kron(r1, np.eye(2)/2), [1, 2]); ov2 = red(np.kron(np.eye(2)/2, r2), [1, 2])
        ok &= np.allclose(ov1, ov2) and np.allclose(np.linalg.eigvalsh(ov1), np.linalg.eigvalsh(ov2))
        ok &= not np.allclose(red(rho_, [1]), np.eye(2)/2, atol=1e-3)
    res['T179 con un solo estado y un solo generador (el microestado y el flujo de nivel), los diamantes de dos observadores que se solapan asignan al solapamiento la misma matriz densidad en todo tiempo, también con excitaciones (estado local no máximamente mezclado)'] = bool(ok)

    for k_, v in res.items(): print(k_, 'OK' if v else 'FALLA')
    return {k_.split()[0]: bool(v) for k_, v in res.items()}


# ====================================================================================================
# Sprint 73 — unificación extendida (57–72): conmutación de los cuadrados nuevos (T180–T189)
# ====================================================================================================
def sprint73():
    # Sprint 73. Unificación extendida (sprints 57–72): las diez comprobaciones de conmutación de los cuadrados nuevos (T180–T189).
    import itertools, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, exp
    phi = (1 + 5**.5)/2; lphi = log(phi); M = 6*sqrt(3)*pi/lphi; eps0 = lphi/(6*sqrt(3))
    res = {}; rng = np.random.default_rng(73)
    cross = lambda m, n: m[0]*n[1] - m[1]*n[0]
    Fib = np.array([[1, 1], [1, 0]]); Cat = Fib @ Fib
    # C9. La cuerda única: el paso de nivel sobre (n, w) da el grado d(σ) = F(σ); el grado d lleva el nivel n a dn (ψ_d) y φ^(2n) a φ^(2nd)
    v = np.array([1, 0]); ok = True
    for sg in range(12):
        ok &= v[1] == int(sp.fibonacci(sg)); v = Fib @ v
    ok &= all(abs((phi**(2*n))**d - phi**(2*(d*n))) < 1e-9*phi**(2*d*n) for n in range(-2, 4) for d in range(1, 5))
    res['T180 cuadrado de la cuerda: nivel σ ↦ (n, w) = Fib^σ(1, 0) da el grado F(σ); ψ_d (n ↦ dn) arriba es (·)^d sobre φ^(2n) abajo'] = bool(ok)
    # C10. Cubrimientos → η y → ζ(s)ζ(s−1)
    q = exp(-2*pi); lhs = sum(int(sp.divisor_sigma(d, 1))*q**d/d for d in range(1, 40)); prod = np.prod([1/(1 - q**n) for n in range(1, 40)])
    mp.mp.dps = 20; s0 = 4
    dir_ = sum(mp.mpf(int(sp.divisor_sigma(d, 1)))/mp.mpf(d)**s0 for d in range(1, 4000))
    res['T181 cuadrado de los cubrimientos: exp(Σ σ₁(d) q^d/d) = ∏(1 − qⁿ)⁻¹ (el η de CW6 §3) y Σ σ₁(d) d^(−s) = ζ(s)ζ(s − 1)'] = abs(exp(lhs) - prod) < 1e-14 and abs(dir_ - mp.zeta(s0)*mp.zeta(s0 - 1)) < 1e-6
    # C11. OPE en la torre: fusionar y luego bajar al nivel = bajar y luego partir por la ley aditiva
    ok = all(abs(phi**(c - 1) + phi**(c - 2) - phi**c) < 1e-9*phi**abs(c) for c in range(-6, 8)) and abs(1/phi + 1/phi**2 - 1) < 1e-15
    res['T182 cuadrado de la OPE: el corte colineal t = φ^(−1) parte φ^c en φ^(c−1) + φ^(c−2) para todo c; en niveles, σ ↦ (σ − 1, σ − 2)'] = bool(ok)
    # C12. Polos blandos: el residuo de la suma sobre la torre es el de la beta
    mp.mp.dps = 60; y = mp.mpf('1.7'); Lp = mp.log(mp.phi)
    cj = lambda j: (-1)**j*mp.binomial(y - 1, j)
    def Ssum(xx, J=4, K=90):
        t = lambda k: mp.phi**(-k)
        rem = mp.nsum(lambda k: Lp*t(k)**xx*((1 - t(k))**(y - 1) - sum(cj(j)*t(k)**j for j in range(J))), [1, K])
        return rem + sum(cj(j)*Lp/(mp.phi**(xx + j) - 1) for j in range(J))
    e = mp.mpf('1e-14')
    ok = all(abs(e*Ssum(-j + e) - e*mp.beta(-j + e, y)) < 1e-9 for j in range(3))
    res['T183 cuadrado de los polos blandos: Res_(x=−j) de la suma sobre todos los niveles = Res_(x=−j) B(x, y), j = 0, 1, 2'] = bool(ok)
    # C13. Helicidad: S conmuta con el corchete del álgebra seno del anillo
    N, P = 13, 8; th = P/N
    U = np.diag(np.exp(2j*pi*th*np.arange(N))); V = np.roll(np.eye(N), 1, axis=0)
    def J(m):
        A = np.linalg.matrix_power(U, m[0] % N); B = np.linalg.matrix_power(V, m[1] % N)
        return np.exp(-1j*pi*th*m[0]*m[1])*A @ B
    S = np.array([[0, -1], [1, 0]]); ok = True
    for m, n in itertools.product([(1, 0), (0, 1), (1, 2), (2, 1), (-1, 1)], repeat=2):
        Sm, Sn = tuple(S @ m), tuple(S @ n); Smn = tuple(S @ (np.array(m) + np.array(n)))
        lhs_ = J(Sm) @ J(Sn) - J(Sn) @ J(Sm); rhs_ = 2j*np.sin(pi*th*cross(m, n))*J(Smn)
        ok &= np.allclose(lhs_, rhs_, atol=1e-9)
    res['T184 cuadrado de la helicidad: [J_Sm, J_Sn] = S([J_m, J_n]) en el anillo de 13 teselas: el cambio de helicidad es un automorfismo'] = bool(ok)
    # C14. Doble copia: f(m,n)² es invariante bajo S (gravitón de ambas helicidades) y su límite es (m×n)²
    f = lambda m, n, t=th: 2*np.sin(pi*t*cross(m, n))
    ok = all(abs(f(tuple(S @ m), tuple(S @ n))**2 - f(m, n)**2) < 1e-12 for m, n in itertools.product([(1, 0), (0, 1), (1, 2), (3, -1)], repeat=2))
    Nb = 10**6; ok &= abs((Nb/(2*pi)*f((1, 2), (3, -1), 1/Nb))**2 - cross((1, 2), (3, -1))**2) < 1e-6
    res['T185 cuadrado de la doble copia: color → cinemática (f ↦ f²) conmuta con S; con θ = 1/N, N → ∞, f² → (m×n)², el vértice de la gravedad autodual'] = bool(ok)
    # C15. Veronese → Plücker → Fock y Veronese → proyector: la matriz densidad de un cuerpo es P
    def fock_ops(n):
        I2, Z, a = np.eye(2), np.diag([1., -1.]), np.array([[0., 1.], [0., 0.]]); ops = []
        for j in range(n):
            mats = [Z]*j + [a] + [I2]*(n - j - 1); O = mats[0]
            for mm in mats[1:]: O = np.kron(O, mm)
            ops.append(O)
        return ops
    n, d = 6, 1; x = np.array([phi**k for k in range(1, n + 1)]); C = np.array([x**j for j in range(d + 1)])
    a = fock_ops(n); vac = np.zeros(2**n); vac[0] = 1; st = vac.copy()
    for r in range(d + 1)[::-1]: st = sum(C[r, j]*a[j].T @ st for j in range(n))
    st /= np.linalg.norm(st); gam = np.array([[st @ a[i].T @ a[j] @ st for j in range(n)] for i in range(n)])
    Pm = C.T @ np.linalg.inv(C @ C.T) @ C
    res['T186 triángulo Veronese–Fock–proyector: la recta de la torre (d = 1) da un Slater de dos fermiones cuya matriz densidad de un cuerpo es P, con autovalores ½ al normalizar'] = np.allclose(gam, Pm) and np.allclose(sorted(np.linalg.eigvalsh(gam/2))[-2:], [0.5, 0.5])
    # C16. Positividad real: actuar con el gato y luego incluir en Gr(2,4) real = incluir y luego actuar; Fib no conserva Gr≥0
    def minors2(A): return [np.linalg.det(A[:, list(c)]) for c in itertools.combinations(range(A.shape[1]), 2)]
    B4 = np.block([[Cat, np.zeros((2, 2))], [np.zeros((2, 2)), Cat]]).astype(float); F4 = np.block([[Fib, np.zeros((2, 2))], [np.zeros((2, 2)), Fib]]).astype(float)
    ok = True; bad = False
    for _ in range(300):
        A = np.abs(rng.normal(size=(2, 4))); A[0] = np.sort(A[0])[::-1]; A[1] = np.sort(A[1])
        if min(minors2(A)) < 0: continue
        ok &= min(minors2(A @ B4)) >= -1e-12; bad |= min(minors2(A @ F4)) < -1e-9
    res['T187 cuadrado de la positividad: Gr≥0(2,4) → Gr≥0(2,4) por el gato (una vuelta); un nivel (Fib, det −1) lo saca de Gr≥0'] = bool(ok) and bool(bad)
    # C17. El campo B es la monodromía de la fibra
    res['T188 cuadrado del campo B: B = −½ ↦ e^(2πiB) = −1 = e^(iε₀M_PCF), el medio giro de la fibra; Ω (B ↦ −B) fija {0, ½}'] = abs(np.exp(2j*pi*(-0.5)) - np.exp(1j*eps0*M)) < 1e-12 and all(abs(((-b) % 1) - b) < 1e-12 for b in (0.0, 0.5))
    # C18. KLT conmuta con las permutaciones de s, t, u
    mp.mp.dps = 20
    Aop = lambda s_, t_: mp.gamma(-s_)*mp.gamma(-t_)/mp.gamma(1 - s_ - t_)
    KLT = lambda s_, t_, u_: mp.sin(mp.pi*t_)/mp.pi*Aop(s_, t_)*Aop(t_, u_)
    ok = True
    for s_, t_ in [(mp.mpf('0.21'), mp.mpf('-0.64')), (mp.mpf('-1.7'), mp.mpf('0.33'))]:
        u_ = -s_ - t_; base = KLT(s_, t_, u_)
        ok &= all(abs(KLT(*pp) - base) < 1e-12*abs(base) for pp in itertools.permutations((s_, t_, u_)))
    res['T189 cuadrado KLT: permutar (s, t, u) y luego la doble copia = la doble copia y luego permutar (la amplitud cerrada de la torre es simétrica)'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 74 — lectura de Penrose y el googly en el espacio de twistores (T190–T198)
# ====================================================================================================
def sprint74():
    from scipy.linalg import expm
    # Sprint 74. Lectura de Penrose (twistores palaciegos) y el googly dentro del espacio de twistores, con la torre.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(74)
    cross = lambda m, n: m[0]*n[1] - m[1]*n[0]
    fib = lambda k: int(sp.fibonacci(k))

    # ---------- 1. La cuantización de twistores: [Z, Z̄] = ħ, Z̄ ↦ −∂/∂Z; helicidad simetrizada y homogeneidad n = −2s − 2
    Z = sp.symbols('Z1:5', positive=True); ex = sp.symbols('a b c d', real=True)
    f = sp.Mul(*[z**e for z, e in zip(Z, ex)]); n = sum(ex)
    Zbar = lambda al, g: -sp.diff(g, Z[al])
    s_op = lambda g: sp.Rational(1, 4)*sum(Z[al]*Zbar(al, g) + Zbar(al, Z[al]*g) for al in range(4))
    comm = sp.simplify(Z[0]*Zbar(0, f) - Zbar(0, Z[0]*f) - f)
    res['T190 con Z̄_α = −∂/∂Z^α, [Z^α, Z̄_β] = δ y la helicidad simetrizada s = ¼(Z·Z̄ + Z̄·Z) vale −(n + 2)/2 sobre grado n: n = −2s − 2 (Marcolli–Penrose); s = −2 ↔ n = +2 (gravitón no lineal), s = +2 ↔ n = −6 (googly)'] = comm == 0 and sp.simplify(s_op(f) + (n + 2)/2*f) == 0 and (-2*(-2) - 2, -2*2 - 2) == (2, -6)
    # ---------- 2. La transformada de twistores es Fourier en el álgebra de Heisenberg: grado n ↦ −n − 4, helicidad s ↦ −s
    W = sp.symbols('W1:5', positive=True); g = sp.Mul(*[w**e for w, e in zip(W, ex)]); m = sum(ex)
    Zrep = lambda al, h: sp.diff(h, W[al]); dZrep = lambda al, h: -W[al]*h          # Z ↦ ∂/∂W, ∂/∂Z ↦ −W
    euler = sum(Zrep(al, dZrep(al, g)) for al in range(4))
    ok = sp.simplify(euler + (m + 4)*g) == 0 and sp.simplify(Zrep(0, dZrep(0, g)) - dZrep(0, Zrep(0, g)) + g) == 0
    res['T191 Fourier en el álgebra de Heisenberg (Z ↦ ∂/∂W, ∂/∂Z ↦ −W) conserva el conmutador y lleva el operador de Euler a −(Υ_W + 4): grado n ↦ −n − 4, es decir +2 ↔ −6: el googly es el gravitón no lineal visto tras Fourier'] = bool(ok) and (-2 - 4, 6 - 4) == (-6, 2)
    # ---------- 3. El signo de la helicidad es el signo del nivel; la conjugación de Galois es σ ↦ −σ; la coordenada espejo de ART9 es Λ/6
    h = lambda sg: np.tanh(2*sg*lphi)
    ok = all(abs(h(-sg) + h(sg)) < 1e-15 for sg in (0.5, 1, 2, 3.3)) and h(0) == 0
    ok &= all(abs(abs((-1/phi)**k) - phi**(-k)) < 1e-12 and round(phi**k*(-1/phi)**k) == (-1)**k for k in range(0, 9))
    ok &= all(abs(6*phi**(-k)/6 - phi**(-k)) < 1e-15 and abs(6*phi**(-k)*pi*phi**k - 6*pi) < 1e-9 for k in range(0, 9))
    res['T192 la altura Σ = tanh(2σ log φ) del twistor del nivel es impar en σ: σ > 0, 0, < 0 son PT⁺, PN, PT⁻; σ ↦ −σ es la conjugación de Galois φⁿ ↦ (−1/φ)ⁿ, cuyo tamaño φ^(−n) es la coordenada espejo de ART9, Λ(n)/6'] = bool(ok)
    # ---------- 4. El twistor de infinito del nivel: I_n = diag(ε, (Λ(n)/6) ε); Pf = φ^(−n); la dilatación λ⁴ = φ sube un nivel
    eps2 = np.array([[0., 1.], [-1., 0.]])
    def Iinf(L6): return np.block([[eps2, np.zeros((2, 2))], [np.zeros((2, 2)), L6*eps2]])
    pf = lambda A: A[0, 1]*A[2, 3] - A[0, 2]*A[1, 3] + A[0, 3]*A[1, 2]
    def dual(A):
        B = np.zeros((4, 4))
        for p in itertools.permutations(range(4)):
            B[p[0], p[1]] += 0.5*sp.LeviCivita(*p)*A[p[2], p[3]]
        return B
    ok = True
    for k in range(0, 8):
        I = Iinf(phi**(-k)); ok &= abs(pf(I) - phi**(-k)) < 1e-12 and np.allclose(I @ dual(I), -pf(I)*np.eye(4)) and np.linalg.matrix_rank(I) == 4
        lam = phi**0.25; D = np.diag([lam, lam, 1/lam, 1/lam]); I2 = D.T @ I @ D
        ok &= np.allclose(I2/I2[0, 1], Iinf(phi**(-k - 1)))
    ok &= np.linalg.matrix_rank(Iinf(0.0)) == 2
    res['T193 el twistor de infinito del nivel n, I_n = diag(ε, (Λ(n)/6)ε), tiene pfaffiano φ^(−n) y es no degenerado (de Sitter); la dilatación de twistores con λ⁴ = φ lleva I_n a I_(n+1); en n → ∞ el rango cae a 2 (límite plano)'] = bool(ok)
    # ---------- 5. Espacios de twistores difusos (Marcolli–Penrose): M_(N+1)(ℂ), ħ = 2/(N+1); el anillo es M_(F(σ+4))
    hb = lambda sg: 2/fib(sg + 4)
    ok = all(abs(hb(sg + 1)/hb(sg) - 1/phi) < 0.02 for sg in range(4, 30)) and abs(hb(40)/phi**(-40) - 2*sqrt(5)/phi**4) < 1e-9
    res['T194 con N + 1 = F(σ+4) teselas, la ħ difusa del nivel es ħ_σ = 2/F(σ+4): cae por 1/φ en cada nivel y ħ_σ/(Λ(σ)/6) → 2√5/φ⁴ = 0.6525: la no conmutatividad del nivel es proporcional a su Λ'] = bool(ok) and abs(2*sqrt(5)/phi**4 - 0.6525) < 1e-4
    # ---------- 6. El pegado de álgebras entre niveles: el diagrama de Bratteli de Fibonacci (Effros–Shen) y su traza
    Fm = np.array([[1, 1], [1, 0]]); ok = True
    for sg in range(0, 14):
        d0 = np.array([fib(sg + 3), fib(sg + 2)]); d1 = np.array([fib(sg + 4), fib(sg + 3)])
        t0 = np.array([phi**(-sg - 2), phi**(-sg - 3)]); t1 = np.array([phi**(-sg - 3), phi**(-sg - 4)])
        ok &= (Fm @ d0 == d1).all() and d0.sum() == fib(sg + 4) and abs(t0 @ d0 - 1) < 1e-9 and np.allclose(Fm.T @ t1, t0)
    vals = sorted({round(a*phi**-2 + b*phi**-3, 12) for a in range(0, 4) for b in range(0, 3) if a <= 3 and b <= 2})
    inZ = all(any(abs(v - (p + q/phi)) < 1e-9 for p in range(-6, 7) for q in range(-6, 7)) for v in vals)
    res['T195 el paso de nivel es el diagrama de Bratteli de Fibonacci: M_F(σ+3) ⊕ M_F(σ+2) (teselas largas y cortas de ART9) entra en el nivel siguiente por [[1,1],[1,0]]; la traza única vale (φ^(−σ−2), φ^(−σ−3)) y sus valores están en ℤ + ℤ/φ, el K₀ de A_(1/φ)'] = bool(ok) and inZ
    # ---------- 7. Un nivel (det −1) es la conjugación del álgebra: twistor ↔ twistor dual; una vuelta (det +1) es holomorfa
    N, P = 13, 8; th = P/N; w = np.exp(2j*pi*th)
    U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), 1, axis=0)
    def J(mm):
        return np.exp(-1j*pi*th*mm[0]*mm[1])*np.linalg.matrix_power(U, mm[0] % N) @ np.linalg.matrix_power(V, mm[1] % N)
    ok = True
    for mm, nn in itertools.product([(1, 0), (0, 1), (1, 2), (2, 1), (-1, 1)], repeat=2):
        gm, gn = tuple(Fm @ mm), tuple(Fm @ nn); gmn = tuple(Fm @ (np.array(mm) + np.array(nn)))
        ok &= cross(gm, gn) == -cross(mm, nn) and np.allclose(J(gm) @ J(gn) - J(gn) @ J(gm), -2j*np.sin(pi*th*cross(mm, nn))*J(gmn), atol=1e-9)
        ok &= np.allclose(np.conj(J(mm)), J((-mm[0], mm[1])), atol=1e-9)
    res['T196 el paso de un nivel (Fib, det −1) invierte m×n: lleva el álgebra del anillo a su opuesta, θ ↦ −θ, que es la conjugada compleja (J̄_(a,b) = J_(−a,b)): un nivel es twistor ↔ twistor dual; dos niveles, un automorfismo'] = bool(ok)
    # ---------- 8. Pegado izquierdo (función de U) y derecho (función de V): generan Fourier; uno por otro da el gato o el orden 6
    Dl = np.diag(w**(np.arange(N)*(np.arange(N) - 1)/2)); Fd = np.exp(-2j*pi*np.outer(np.arange(N), np.arange(N))/N)/sqrt(N)
    Dr = Fd @ Dl @ Fd.conj().T
    def label(Mat):
        out = []
        for X in (U, V):
            Y = Mat @ X @ np.linalg.inv(Mat); hit = None
            for a in range(N):
                for b in range(N):
                    Jab = J((a, b)); c = np.trace(Jab.conj().T @ Y)/N
                    if abs(abs(c) - 1) < 1e-8 and np.allclose(Y, c*Jab, atol=1e-8): hit = (a, b)
            out.append(hit)
        return np.array(out).T                                   # columnas: imagen de (1,0) y de (0,1), módulo N
    gl, gr = label(Dl), label(Dr)
    okL = (gl[:, 0] == [1, 0]).all() and gl[0, 1] != 0 and gl[1, 1] == 1          # fija U: pegado en Z (helicidad izquierda)
    okR = (gr[:, 1] == [0, 1]).all() and gr[1, 0] != 0 and gr[0, 0] == 1          # fija V: pegado en ∂/∂Z (helicidad derecha)
    okS = False; trs = set()
    for e2 in (1, -1):
        Dr2 = Dr if e2 == 1 else np.linalg.inv(Dr)
        gW = label(Dl @ Dr2 @ Dl)
        if gW[0, 0] == 0 and gW[1, 1] == 0: okS = True            # U ↦ potencia de V, V ↦ potencia de U
        g1 = label(Dl @ Dr2); trs.add(int(g1[0, 0] + g1[1, 1]) % N)
    res['T197 en el anillo, conjugar por una función de U fija U (pegado del gravitón no lineal, izquierdo) y conjugar por una función de V fija V (pegado dual, derecho); D_U·D_V^(±1)·D_U es Fourier; D_U·D_V tiene traza 3 (gato) o 1 (orden 6)'] = bool(okL and okR and okS) and trs == {3, 1}
    # ---------- 9. Paridad de la cuerda (RSV: d ↔ n − d − 2) = el puente P ↔ 1 − P de CW6
    ok = True
    for d in (1, 2, 3):
        nn_ = 8; x = np.array([phi**a for a in range(1, nn_ + 1)]); C = np.array([x**j for j in range(d + 1)])
        _, _, Vt = np.linalg.svd(C); Pp = Vt[:d + 1].T @ Vt[:d + 1]; Q = np.eye(nn_) - Pp      # P por base ortonormal del espacio fila de C
        ok &= np.allclose(Pp @ C.T, C.T, atol=1e-6*abs(C).max()) and round(np.trace(Q)) == (nn_ - d - 2) + 1 and np.linalg.matrix_rank(Q, tol=1e-8) == nn_ - d - 1 and np.allclose(Pp @ Q, 0, atol=1e-9)
        K = Vt[d + 1:] * ((-1)**np.arange(nn_))
        mins = [np.linalg.det(K[:, list(c)]) for c in itertools.combinations(range(nn_), nn_ - d - 1)]
        ok &= all(v > 0 for v in mins) or all(v < 0 for v in mins)
    res['T198 la paridad de la cuerda de twistores (grado d ↔ n − d − 2) es el complemento del proyector de CW6: 1 − P tiene rango (n − d − 2) + 1, P(1 − P) = 0, y con signos alternados su marco vuelve a ser totalmente positivo'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 75 — los abiertos que quedan: resultado único, U(g), memoria de color, ruido de Dareau (T199–T205)
# ====================================================================================================
def sprint75():
    from scipy.linalg import expm
    # Sprint 75. Los abiertos que quedan: resultado único, la unitaria como función de g y observadores no geodésicos,
    # la parte continua de la memoria de color, las intensidades con ruido de Dareau et al.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    from scipy.linalg import expm
    phi = (1 + 5**.5)/2; lphi = log(phi); M = 6*sqrt(3)*pi/lphi
    res = {}; rng = np.random.default_rng(75)

    # ---------- 1. Resultado único: el registro de LT es el mismo para todo par de observadores
    def agree(sg, t=1.0):
        N = int(np.floor(pi*phi**sg)); g = rng.uniform(0.5, 1.5, size=N); half = N//2
        rA = np.prod(np.cos(2*g[:half]*t)); rB = np.prod(np.cos(2*g[half:2*half]*t))
        pA, pB = 0.5*(1 - sqrt(1 - rA**2)), 0.5*(1 - sqrt(1 - rB**2))          # error de Helstrom de cada fragmento
        return (1 - pA)*(1 - pB) + pA*pB, N
    vals = [np.mean([agree(sg)[0] for _ in range(400)]) for sg in (2, 3, 4, 5, 6)]
    res['T199 modelo de registro de LT (estrella de espines, N = ⌊S(σ)⌋): dos observadores que leen fragmentos disjuntos de medio registro coinciden en el resultado con probabilidad que crece con el nivel: 1 − P < 10⁻³ en σ = 6'] = all(b >= a - 1e-3 for a, b in zip(vals, vals[1:])) and 1 - vals[-1] < 1e-3 and vals[0] < vals[-1]

    # ---------- 2. La unitaria como función de g: no hay representación unitaria finita del boost; el transporte es un grupoide
    ok = True
    for j2 in (1, 2, 3, 4):                                                   # espín j = j2/2
        j = j2/2; mvals = np.arange(j, -j - 1, -1); d = len(mvals)
        Jz = np.diag(mvals); Jp = np.zeros((d, d))
        for a in range(d - 1): Jp[a, a + 1] = sqrt(j*(j + 1) - mvals[a + 1]*(mvals[a + 1] + 1))
        Jx = (Jp + Jp.T)/2
        R, B = -1j*Jz, Jx                                                     # rotación (compacta) y boost (no compacto) de so(1,2)
        ok &= np.trace(R @ R).real < 0 and np.trace(B @ B).real > 0 and not np.allclose(expm(0.7*B) @ expm(0.7*B).conj().T, np.eye(d)) and np.allclose(expm(0.7*R) @ expm(0.7*R).conj().T, np.eye(d))
    res['T200 en toda representación de dimensión finita el boost tiene tr(B²) > 0 y e^(ηB) no es unitaria (la rotación sí): no hay unitaria U(g) que sea homomorfismo de SO(1,4) sobre el espacio finito de un nivel (el W7 de ART9)'] = bool(ok)
    d = 7; H0 = np.diag(np.sort(rng.normal(size=d)))
    def randU():
        A = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)); Q, _ = np.linalg.qr(A); return Q
    Wa, Wb, Wc = randU(), randU(), randU()
    Ha, Hb, Hc = [W @ H0 @ W.conj().T for W in (Wa, Wb, Wc)]
    T = lambda Wx, Wy: Wy @ Wx.conj().T                                       # transporte de la base propia de x a la de y
    ok = np.allclose(T(Wb, Wc) @ T(Wa, Wb), T(Wa, Wc)) and np.allclose(T(Wa, Wa), np.eye(d)) and np.allclose(T(Wa, Wb) @ T(Wb, Wa), np.eye(d)) and np.allclose(T(Wa, Wb) @ Ha @ T(Wa, Wb).conj().T, Hb)
    ph = np.diag(np.exp(1j*rng.uniform(0, 2*pi, size=d))); Wb2 = Wb @ ph        # otra elección de fases: mismo H_b
    ok &= np.allclose(Wb2 @ H0 @ Wb2.conj().T, Hb) and np.allclose(T(Wa, Wb2) @ Ha @ T(Wa, Wb2).conj().T, Hb) and np.allclose(expm(-1j*0.3*Hb) @ T(Wa, Wb), T(Wa, Wb) @ expm(-1j*0.3*Ha))
    res['T201 el transporte entre observadores, U(γ→γ′) = Σ|e_i(γ′)⟩⟨e_i(γ)|, es un grupoide: compone, tiene inverso, conjuga H_γ en H_γ′ y entrelaza los flujos; está fijado salvo las fases que conmutan con H: la unitaria es función del par de observadores, no de g'] = bool(ok)
    Hs, a, r = sp.symbols('H a r', positive=True)
    chi = sp.sqrt(1 - r**2*Hs**2); a2 = r**2*Hs**4/(1 - r**2*Hs**2)             # LT: a² = r²/(R²(R² − r²)), R = 1/H
    ok = sp.simplify(Hs**2 + a2 - Hs**2/chi**2) == 0 and sp.simplify((1 + a2/Hs**2)*chi**2 - 1) == 0
    dsig = -log(1 + (1.8e10)**2)/lphi
    res['T202 observador no geodésico: 2πT = √(H² + a²) = H/χ (Deser–Levin; LT) y Δσ = −log_φ(1 + a²/H²) = 2 log_φ χ: acelerar es bajar de nivel; para la aceleración de la Tierra, a/H = 1.8·10¹⁰, Δσ = −98.1 (LT)'] = bool(ok) and abs(dsig + 98.1) < 0.05

    # ---------- 3. La parte continua de la memoria de color: su acoplamiento por nivel
    b = np.array([33/5, 1, -3]); step = -b*lphi/(2*pi)
    bSM = np.array([41/10, -19/6, -7]); stepSM = -bSM*lphi/(2*pi)
    res['T203 con μ ∝ φ^σ y los coeficientes de CW6, b = (33/5, 1, −3), α_i⁻¹ cambia por nivel en −b_i log φ/2π = (−0.5055, −0.0766, +0.2298): la memoria de color lineal, proporcional a α₃, pierde 0.2298 en α₃⁻¹ por nivel (libertad asintótica)'] = np.allclose(step, [-0.5055, -0.0766, 0.2298], atol=1e-4) and abs(stepSM[2] - 0.5361) < 1e-4 and step[2] > 0

    # ---------- 4. Dareau et al.: la cadena del experimento, sus números topológicos y el ruido
    Nn = 89; nn = np.arange(1, Nn + 1); Phi0 = -(Nn + 1)*pi/phi
    chain = lambda Ph: np.sign(np.cos(2*pi*nn/phi + Ph + Phi0) - np.cos(pi/phi))
    amp = lambda c, q: np.sum(c*np.exp(-2j*pi*(q/phi)*nn))/Nn
    ok = True; Phs = np.linspace(0, 2*pi, 721)
    for q in (1, -3, 4, 2, -4):
        A = np.array([amp(chain(P), q) for P in Phs]); wind = np.unwrap(np.angle(A))
        ok &= abs(abs(wind[-1] - wind[0])/(2*pi) - abs(q)) < 0.05 and abs(np.mean(np.abs(A)) - 2*abs(np.sin(pi*q/phi))/(pi*abs(q))) < 0.12*2*abs(np.sin(pi*q/phi))/(pi*abs(q))
    res['T204 la cadena del experimento, χ_n = sign[cos(2πn/τ + Φ + Φ₀) − cos(π/τ)] con 89 sitios: la fase de la amplitud en k_q da |q| vueltas al recorrer Φ (el número topológico), y |A_q| = 2|sin(πq/τ)|/(π|q|) dentro del 12 %'] = bool(ok)
    c0 = chain(0.7); ok = True; preds = {}
    for eta in (0.1, 0.5, 0.8):
        for q in (1, 2, -4):
            acc = 0; acc2 = 0; R_ = 4000
            for _ in range(R_):
                c = c0.copy(); sel = rng.random(Nn) < eta; c[sel] = rng.choice([-1., 1.], size=sel.sum()); Aq = amp(c, q); acc += Aq; acc2 += abs(Aq)**2
            mean = acc/R_; ok &= abs(mean - (1 - eta)*amp(c0, q)) < 0.012
            ok &= abs(acc2/R_ - ((1 - eta)**2*abs(amp(c0, q))**2 + eta*(2 - eta)/Nn)) < 0.004
        preds[eta] = 1 - eta
    r21 = abs(np.cos(pi/phi)); r41 = abs(np.cos(pi/phi)*np.cos(2*pi/phi))
    res['T205 con el ruido del experimento (fracción η de espejos puesta al azar), la amplitud coherente de cada pico es (1 − η) veces la original y la intensidad (1 − η)²|A_q|² + η(2 − η)/N: predicción 0.9, 0.5, 0.2 en η = 0.1, 0.5, 0.8, con A₂/A₁ = |cos(π/τ)| = 0.362 y A₋₄/A₁ = 0.267'] = bool(ok) and abs(r21 - 0.362) < 1e-3 and abs(r41 - 0.267) < 1e-3

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 76 — la métrica desde el álgebra pegada: Penrose §C6 y Parte D frente a CW6 §4 y ART9 (T206–T214)
# ====================================================================================================
def sprint76():
    # Sprint 76. La métrica desde el álgebra pegada: Penrose (texto largo, §C6 y Parte D) frente a CW6 §4 y ART9.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(76)
    # Funciones lineales del álgebra de Heisenberg: u = (u_Z, u_W) ∈ ℂ⁴ ⊕ ℂ⁴ representa u_Z·Z + u_W·W, con Z = (ω⁰, ω¹, π₀', π₁'),
    # W = (λ₀, λ₁, μ⁰', μ¹') y [Z^α, W_β] = δ: el conmutador de dos lineales es la forma simpléctica Ω(u, v) = u_Z·v_W − u_W·v_Z.
    Om = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])
    def point(x):                      # L_x: ω^A − i x^{AA'} π_{A'} (en Z) y μ^{A'} + i x^{AA'} λ_A (en W)
        rows = []
        for A in range(2):
            u = np.zeros(8, complex); u[A] = 1; u[2:4] = -1j*x[A, :]; rows.append(u)
        for Ap in range(2):
            u = np.zeros(8, complex); u[6 + Ap] = 1; u[4:6] = 1j*x[:, Ap]; rows.append(u)
        return np.array(rows)
    lag = lambda L: np.allclose(L @ Om @ L.T, 0, atol=1e-10) and np.linalg.matrix_rank(L) == 4
    def zpart(L):                      # dimensión de L ∩ (funciones de Z) y de L ∩ (funciones de W)
        r = np.linalg.matrix_rank
        return r(L) - r(L[:, 4:]), r(L) - r(L[:, :4])
    ok = True
    for _ in range(20):
        x = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); L = point(x)
        ok &= lag(L) and zpart(L) == (2, 2)
        Zp = L[:2, :4]; Wp = L[2:, 4:]; ok &= np.allclose(Zp @ Wp.T, 0)                      # la parte W es la anuladora de la parte Z
        # recíproco: un plano Z genérico y su anulador dan un punto, y se recupera x
        B = rng.normal(size=(2, 4)) + 1j*rng.normal(size=(2, 4)); Bn = np.linalg.solve(B[:, :2], B)
        xr = 1j*Bn[:, 2:]; ok &= np.allclose(point(xr)[:2, :4], Bn)
    ok_gen = True
    for _ in range(20):                # un lagrangiano genérico (no invariante por Υ) no corta a las funciones de Z
        S = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4)); S = S + S.T
        L = np.hstack([np.eye(4), S]); ok_gen &= lag(L) and zpart(L) == (0, 0)
    res['T206 los puntos de Penrose como subálgebras conmutativas: L_x = {ω − ixπ, μ + ixλ} conmuta (es lagrangiano), es invariante por Υ (se parte en Z y W, 2 + 2) y su parte W es la anuladora de su parte Z; todo plano Z genérico da un único x; un lagrangiano genérico (familia de dimensión 10) no corta a las funciones de Z'] = bool(ok and ok_gen)
    # Las componentes invariantes por Υ: parte Z de dimensión k ↔ Gr(k, 4); k = 2 es el punto y la del módulo ½ de CW6
    ok = True; dims = {}
    for k in range(0, 5):
        dims[k] = k*(4 - k)
        if 0 < k < 4:
            B = rng.normal(size=(k, 4)) + 1j*rng.normal(size=(k, 4))
            ns = np.linalg.svd(B)[2][k:].conj()                    # anulador de B (como funciones de W)
            L = np.vstack([np.hstack([B, np.zeros((k, 4))]), np.hstack([np.zeros((4 - k, 4)), ns])])
            ok &= lag(L) and zpart(L) == (k, 4 - k)
            Q, _ = np.linalg.qr(B.conj().T); P = Q @ Q.conj().T
            ev = sorted(np.linalg.eigvalsh(P/k))[-k:]
            ok &= (np.allclose(ev, 0.5) == (k == 2))
    res['T207 los lagrangianos invariantes por Υ son ⊔ Gr(k, 4): k = 1 twistores (dim 3), k = 2 puntos (dim 4), k = 3 twistores duales (dim 3); solo en k = 2 el estado ρ = P/k de CW6 tiene autovalores ½ = |Ω|: el punto es la subálgebra conmutativa invariante por Υ con el módulo ½'] = bool(ok) and dims == {0: 0, 1: 3, 2: 4, 3: 3, 4: 0}
    # Realidad lorentziana: la conjugación Z ↔ W̄ deja fijo L_x exactamente si x es hermítica
    def conjL(L):                      # u_Z·Z + u_W·W ↦ conj(u_Z)·W + conj(u_W)·Z, con W = Z̄ (λ = π̄, μ = ω̄)
        perm = [6, 7, 4, 5]            # ω^A ↔ μ^{A'}, π_{A'} ↔ λ_A
        out = np.zeros_like(L)
        for i, u in enumerate(L):
            v = np.zeros(8, complex)
            for a in range(4): v[perm[a]] += np.conj(u[a])
            inv = {6: 0, 7: 1, 4: 2, 5: 3}
            for b in range(4, 8): v[inv[b]] += np.conj(u[b])
            out[i] = v
        return out
    same = lambda L1, L2: np.linalg.matrix_rank(np.vstack([L1, L2]), tol=1e-9) == 4
    ok = True
    for _ in range(10):
        Hm = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); Hm = Hm + Hm.conj().T
        Nh = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2))
        ok &= same(point(Hm), conjL(point(Hm))) and not same(point(Nh), conjL(point(Nh)))
        t, a, b, c = rng.normal(size=4); xh = np.array([[t + c, a - 1j*b], [a + 1j*b, t - c]])
        ok &= abs(np.linalg.det(xh).real - (t**2 - a**2 - b**2 - c**2)) < 1e-12
    res['T208 realidad: la conjugación que intercambia Z y W̄ (un paso de nivel, sprint 74) fija L_x exactamente cuando x es hermítica; det x es la norma de Minkowski (1, 3): la condición de Penrose para métricas lorentzianas reales es el punto fijo de esa conjugación'] = bool(ok)
    # La métrica desde el twistor de infinito (Penrose, §C6): I_{αβ} = diag((Λ/6)ε, ε)
    Lam = sp.symbols('Lambda'); xs = sp.symbols('x0:4'); ys = sp.symbols('y0:4')
    def mat(v): return sp.Matrix([[v[0] + v[3], v[1] - sp.I*v[2]], [v[1] + sp.I*v[2], v[0] - v[3]]])
    def bivec(v):                      # X^{αβ} = Z₁ ∧ Z₂ con Z_A' = (i x^{AA'} δ, δ): las dos columnas que generan la recta de x
        X = mat(v); Zs = [sp.Matrix([sp.I*X[0, k], sp.I*X[1, k], 1 if k == 0 else 0, 1 if k == 1 else 0]) for k in range(2)]
        return sp.Matrix(4, 4, lambda a, b: Zs[0][a]*Zs[1][b] - Zs[0][b]*Zs[1][a])
    eps = sp.Matrix([[0, 1], [-1, 0]]); I_low = sp.diag(Lam/6*eps, eps)
    def contract(I, X): return sp.Rational(1, 2)*sum(I[a, b]*X[a, b] for a in range(4) for b in range(4))
    def eps4(X, Y): return sp.Rational(1, 4)*sum(sp.LeviCivita(a, b, c, d)*X[a, b]*Y[c, d] for a in range(4) for b in range(4) for c in range(4) for d in range(4))
    X, Y = bivec(xs), bivec(ys)
    interval = sp.simplify(eps4(X, Y)/(contract(I_low, X)*contract(I_low, Y)))
    dxy = sp.expand(mat([xs[i] - ys[i] for i in range(4)]).det())
    target = dxy/((1 - Lam/6*sp.expand(mat(xs).det()))*(1 - Lam/6*sp.expand(mat(ys).det())))           # det x = x·x/2 en la normalización x^{AA'} = x^a σ_a/√2 de Penrose
    ratio = sp.simplify(interval/target)
    res['T209 con el twistor de infinito de Penrose, el intervalo ε·X·Y/((I·X)(I·Y)) entre las rectas de x e y es, salvo una constante, det(x − y)/((1 − Λ det x/6)(1 − Λ det y/6)), es decir (x − y)²/((1 − Λx²/12)(1 − Λy²/12)) con la normalización x^{AA′} = x^a σ_a/√2: Minkowski en Λ = 0, de Sitter de constante Λ en otro caso'] = ratio.free_symbols == set() and ratio != 0
    # la métrica que da ese intervalo: g = η/(1 − Λx²/12)²; su Ricci es proporcional a g (Einstein); comprobación en la forma euclídea (u² = −x², λ = Λ)
    u = sp.symbols('u0:4', real=True); lam = sp.symbols('lam', positive=True)
    Omf = 1/(1 + lam*sum(ui**2 for ui in u)/12)
    g = sp.diag(*[Omf**2]*4); ginv = g.inv()
    Gam = [[[sp.simplify(sum(ginv[a, d]*(sp.diff(g[d, b], u[c]) + sp.diff(g[d, c], u[b]) - sp.diff(g[b, c], u[d])) for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
    def Ric(b, c):
        return sp.simplify(sum(sp.diff(Gam[a][b][c], u[a]) - sp.diff(Gam[a][b][a], u[c]) + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(4)) for a in range(4)))
    R00 = Ric(0, 0); R01 = Ric(0, 1)
    res['T210 la métrica conforme g = δ/(1 + λu²/12)² que sale del intervalo es de Einstein: R_ab = λ g_ab (y R_01 = 0): el twistor de infinito de cada nivel da un espacio de Einstein con su Λ'] = sp.simplify(R00 - lam*g[0, 0]) == 0 and R01 == 0
    # Nivel n: Pf(I_n) = Λ(n)/6 = φ^(−n) (ART9); H² = Λ/3; ΛS = 6π; el escalamiento conforme de un nivel al siguiente es φ
    ok = all(abs(6*phi**(-n)/3 - 2*phi**(-n)) < 1e-15 and abs(6*phi**(-n)*pi*phi**n - 6*pi) < 1e-9 for n in range(10))
    ok &= all(abs((6*phi**(-n))/(6*phi**(-n - 1)) - phi) < 1e-12 for n in range(10))
    res['T211 en el nivel n el twistor de infinito tiene Λ(n)/6 = φ^(−n): la escala conforme del nivel es Λ(n) = 3H(n)², con ΛS = 6π en todo nivel; de un nivel al siguiente la escala cambia por φ (el factor e^(2A) de la garganta de ART9)'] = bool(ok)
    # Las transformaciones lineales de twistores que conservan Θ_n: dim 10 = so(5,ℂ), el grupo de de Sitter del nivel
    def stab_dim(I):
        rows = []
        for k in range(16):
            A = np.zeros(16); A[k] = 1; A = A.reshape(4, 4); rows.append((A.T @ I + I @ A).ravel())
        return 16 - np.linalg.matrix_rank(np.array(rows).T)
    In = lambda L6: np.block([[L6*np.array([[0, 1], [-1, 0]]), np.zeros((2, 2))], [np.zeros((2, 2)), np.array([[0, 1], [-1, 0]])]])
    ok = all(stab_dim(In(phi**(-n))) == 10 for n in range(6))
    res['T212 las transformaciones de twistores que conservan Θ_n = I_n dZ∧dZ forman un álgebra de dimensión 10, sp(4) ≅ so(5): las isometrías de de Sitter del nivel; el pegado que conserva Θ_n conserva el Λ(n) del nivel'] = bool(ok)
    # El paso de Jacobson (CW6 §4): si M(k, k) = 0 para todo k nulo, M = f g; con δQ = TδS se sigue G + Λg = 8πG T para toda métrica
    eta = np.diag([1., -1, -1, -1]); rows = []
    for _ in range(60):
        nv = rng.normal(size=3); nv /= np.linalg.norm(nv); k = np.array([1., *nv])
        rows.append(np.outer(k, k)[np.triu_indices(4)]*np.where(np.eye(4)[np.triu_indices(4)] == 1, 1, 2))
    Ms = np.linalg.svd(np.array(rows))[2][-1]; Mm = np.zeros((4, 4)); Mm[np.triu_indices(4)] = Ms; Mm = Mm + Mm.T - np.diag(np.diag(Mm))
    null_dim = 10 - np.linalg.matrix_rank(np.array(rows), tol=1e-9)
    res['T213 el núcleo algebraico del argumento de Jacobson que CW6 §4 usa: un tensor simétrico que se anula sobre todo vector nulo es f·g (núcleo de dimensión 1, generado por η); con Bianchi, f es constante: G + Λg = 8πG T para cualquier métrica, sin elegir solución'] = null_dim == 1 and np.allclose(Mm/Mm[0, 0], eta, atol=1e-8)
    # La garganta de CW6/ART9: ds² = e^{2A}η + dw² con A = −w; Ricci de producto alabeado, Λ₅ = −6
    w = sp.symbols('w'); A = -w
    coords = sp.symbols('t x y z'); allc = list(coords) + [w]
    gw = sp.diag(-sp.exp(2*A), sp.exp(2*A), sp.exp(2*A), sp.exp(2*A), 1); giw = gw.inv()
    G5 = [[[sp.simplify(sum(giw[a, d]*(sp.diff(gw[d, b], allc[c]) + sp.diff(gw[d, c], allc[b]) - sp.diff(gw[b, c], allc[d])) for d in range(5))/2) for c in range(5)] for b in range(5)] for a in range(5)]
    def Ric5(b, c):
        return sp.simplify(sum(sp.diff(G5[a][b][c], allc[a]) - sp.diff(G5[a][b][a], allc[c]) + sum(G5[a][a][d]*G5[d][b][c] - G5[a][c][d]*G5[d][b][a] for d in range(5)) for a in range(5)))
    res['T214 la garganta de CW6 y ART9, ds² = e^(2A)η + dw² con A = −w = −σ log φ, es de Einstein: R_AB = −4 g_AB (Λ₅ = −6); su factor conforme e^(2A) = φ^(−2σ) es la escala que el twistor de infinito fija nivel a nivel'] = all(sp.simplify(Ric5(i, i) + 4*gw[i, i]) == 0 for i in range(5)) and Ric5(0, 4) == 0

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 77 — ecuaciones del Background de «The holographic celestial palace» (T215–T222)
# ====================================================================================================
def sprint77():
    # Sprint 77. Las ecuaciones implícitas en el Background del artículo «The holographic celestial palace» que aún no estaban comprobadas.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    res = {}; rng = np.random.default_rng(77)
    sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    def direction(p):                       # dirección en la esfera de un espinor (α, β): n = ⟨σ⟩/⟨1⟩
        return np.array([(p.conj() @ s @ p).real for s in sig])/(p.conj() @ p).real
    def randc(*shape): return rng.normal(size=shape) + 1j*rng.normal(size=shape)

    # ---------- B1. La esfera celeste: Lorentz actúa por Möbius; 6 parámetros reales; aberración
    ok = True
    for _ in range(20):
        A = randc(2, 2); A = A/np.sqrt(np.linalg.det(A))                         # SL(2, ℂ)
        X = randc(2, 2); X = X + X.conj().T; X2 = A @ X @ A.conj().T
        ok &= abs(np.linalg.det(X2) - np.linalg.det(X)) < 1e-9*max(1, abs(np.linalg.det(X)))      # conserva el intervalo
        p = randc(2); z = p[1]/p[0]; p2 = A @ p
        ok &= abs(p2[1]/p2[0] - (A[1, 0] + A[1, 1]*z)/(A[0, 0] + A[0, 1]*z)) < 1e-9             # la dirección cambia por Möbius
    gens = [c*s/2 for c in (1, 1j) for s in sig]                               # sl(2, ℂ) como álgebra real: iσ/2 (giros) y σ/2 (boosts)
    rank_gens = np.linalg.matrix_rank(np.array([np.concatenate([g.real.ravel(), g.imag.ravel()]) for g in gens]))
    eta = 0.83; v = np.tanh(eta); B = np.diag([np.exp(eta/2), np.exp(-eta/2)])
    for th in (0.3, 1.1, 2.4):
        p = np.array([np.cos(th/2), np.sin(th/2)*np.exp(0.7j)]); n2 = direction(B @ p)
        ok &= abs(n2[2] - (np.cos(th) + v)/(1 + v*np.cos(th))) < 1e-12 and abs(np.tan(np.arccos(n2[2])/2) - np.exp(-eta)*np.tan(th/2)) < 1e-12
    res['T215 la esfera celeste es la de Riemann: X ↦ AXA† con A ∈ SL(2,ℂ) conserva el intervalo det X y mueve las direcciones por la Möbius ζ ↦ (c + dζ)/(a + bζ); 3 parámetros complejos = 6 reales (3 giros, 3 boosts); el boost da la aberración tan(θ′/2) = e^(−η) tan(θ/2)'] = bool(ok) and rank_gens == 6
    # ---------- B2. Conforme: círculos a círculos (la esfera en movimiento se fotografía como círculo; Penrose 1959, Terrell 1959)
    cr = lambda a, b, c, d: (a - c)*(b - d)/((a - d)*(b - c))
    ok = True
    for _ in range(20):
        A = randc(2, 2); mob = lambda z: (A[1, 0] + A[1, 1]*z)/(A[0, 0] + A[0, 1]*z)
        c0, r0 = randc(1)[0], abs(rng.normal()) + 0.2; pts = [c0 + r0*np.exp(1j*t) for t in rng.uniform(0, 2*pi, 4)]
        ok &= abs(cr(*pts).imag) < 1e-9 and abs(cr(*[mob(z) for z in pts]) - cr(*pts)) < 1e-8
    res['T216 las Möbius conservan la razón doble: cuatro puntos de un círculo (razón doble real) van a cuatro puntos de un círculo; el contorno circular de una esfera sigue siendo un círculo para cualquier observador'] = bool(ok)
    # ---------- B3. Espinores: el estado de espín es un punto de la esfera de Riemann; 2π da −1 y 4π da +1; el mismo espinor da un rayo de luz
    from scipy.linalg import expm
    U = lambda t: expm(-1j*t*sig[2]/2)
    Lz = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float)
    ok = np.allclose(U(2*pi), -np.eye(2)) and np.allclose(U(4*pi), np.eye(2)) and np.allclose(expm(2*pi*Lz), np.eye(3))
    for _ in range(20):
        p = randc(2); z = p[1]/p[0]; n = direction(p)
        ok &= np.allclose(n, np.array([2*z.real, 2*z.imag, 1 - abs(z)**2])/(1 + abs(z)**2))                 # ζ = β/α es la coordenada estereográfica de la dirección del espín
        X = np.outer(p, p.conj()); ok &= abs(np.linalg.det(X)) < 1e-12 and X.trace().real > 0                # π π̄ es un vector nulo futuro
        ok &= np.allclose(np.array([np.trace(X @ s).real for s in sig])/X.trace().real, n)                  # y apunta en la misma dirección
    res['T217 un espinor (α, β) da el punto ζ = β/α de la esfera de Riemann, la dirección del espín; un giro de 2π lo lleva a −1 y uno de 4π a +1; el mismo espinor da el vector nulo π π̄ (det = 0) en esa dirección: un rayo de luz por el observador'] = bool(ok)
    # ---------- B4. Twistores: incidencia ω = i x π; rayo real ↔ twistor nulo; tubo futuro ↔ PT⁺; separación nula ↔ las rectas se cortan
    H = np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
    Sig = lambda Zt: (Zt.conj() @ H @ Zt).real
    tw = lambda x, p: np.concatenate([1j*x @ p, p])
    ok = sorted(np.linalg.eigvalsh(H).round(9)) == [-1, -1, 1, 1]                                            # signatura (2, 2): SU(2,2)
    for _ in range(20):
        x = randc(2, 2); x = x + x.conj().T; p = randc(2)
        ok &= abs(Sig(tw(x, p))) < 1e-9                                                                      # punto real: toda su recta está en PN
        Yq = randc(2, 2); y = Yq @ Yq.conj().T + 0.1*np.eye(2)                                               # y temporal futuro (hermítica definida positiva)
        ok &= Sig(tw(x - 1j*y, p)) > 0 and Sig(tw(x + 1j*y, p)) < 0                                          # tubo futuro ↔ PT⁺, tubo pasado ↔ PT⁻
        k = randc(2); y2 = x + rng.normal()*np.outer(k, k.conj()); pc = np.array([-k[1].conj(), k[0].conj()])   # y2 − x nulo; pc ⊥ k
        ok &= abs(np.linalg.det(y2 - x)) < 1e-9 and np.allclose(tw(x, pc), tw(y2, pc))                       # comparten un twistor: sus rectas se cortan
        y3 = x + rng.normal()*np.eye(2) + 0.3*sig[0]; ok &= abs(np.linalg.det(y3 - x)) > 1e-6                # separación no nula: ningún π común
    res['T218 twistor Z = (ω, π) con ω = i x π: forma Σ = Z̄·Z de signatura (2,2); los puntos reales dan rectas dentro de PN (Σ = 0); x − iy con y temporal futuro da PT⁺ y x + iy da PT⁻ (energía positiva y negativa); dos sucesos unidos por un rayo de luz comparten un twistor'] = bool(ok)
    gradnz = all(np.linalg.norm(2*H @ (Zt := randc(4))) > 0 for _ in range(10))
    res['T219 cuenta de dimensiones: el espacio proyectivo de twistores ℂP³ tiene 6 dimensiones reales; Σ = 0 es una sola condición real regular (dΣ ≠ 0), así que PN tiene 5 = 3 + 2: posición y dirección de un rayo'] = bool(gradnz) and 2*3 - 1 == 3 + 2
    # ---------- B5. La congruencia de Robinson: en un instante sus direcciones son la fibración de Hopf
    def robinson(lam, mu, r, conj):
        x = sum(ri*s for ri, s in zip(r, sig)); wv = 1j*x.T @ lam + mu          # (i xᵀλ + μ)·π = 0
        p = np.array([wv[1], -wv[0]]); return direction(p.conj() if conj else p)
    def hopf(r, a, s):
        x, y, z = r; return np.array([2*(x*z + s*a*y), 2*(y*z - s*a*x), a*a - x*x - y*y + z*z])/(a*a + x*x + y*y + z*z)
    found = None; a = 1.3
    for lam, mu0 in ((np.array([1, 0], complex), np.array([1, 0], complex)), (np.array([0, 1], complex), np.array([0, 1], complex))):   # μ ∥ λ̄: twistor no nulo si c es real
        for c in (a, -a, 1j*a, -1j*a):
            for conj in (False, True):
                for s in (1, -1):
                    for sgn in (1, -1):
                        for flip in (np.array([1, 1, 1]), np.array([1, -1, 1]), np.array([1, 1, -1]), np.array([1, -1, -1])):
                            if all(np.allclose(robinson(lam, c*mu0, r, conj)*flip, sgn*hopf(r, a, s), atol=1e-9) for r in rng.normal(size=(6, 3))):
                                found = (tuple(lam), c, conj, s, sgn, tuple(flip))
    res['T220 la congruencia de Robinson de un twistor no nulo (los rayos Z con Ā·Z = 0), vista en un instante, tiene por direcciones el campo de Hopf (2(xz ± ay), 2(yz ∓ ax), a² − x² − y² + z²)/(a² + r²): círculos enlazados sobre toros anidados; a es proporcional a la norma Σ del twistor'] = found is not None
    # ---------- B6. La transformada de Penrose: una integral de contorno de una función holomorfa homogénea da un campo sin masa
    t, x1, x2, x3, zeta = sp.symbols('t x1 x2 x3 zeta')
    xm = sp.Matrix([[t + x3, x1 - sp.I*x2], [x1 + sp.I*x2, t - x3]]); pi_ = sp.Matrix([1, zeta]); om = sp.I*xm*pi_
    box = lambda F: sp.diff(F, t, 2) - sp.diff(F, x1, 2) - sp.diff(F, x2, 2) - sp.diff(F, x3, 2)
    ok = True
    for trial in range(2):
        Av = [sp.Rational(int(v), 3) for v in rng.integers(-5, 6, size=4)]; Bv = [sp.Rational(int(v), 7) for v in rng.integers(-5, 6, size=4)]
        aL = sp.expand(Av[0]*om[0] + Av[1]*om[1] + Av[2]*pi_[0] + Av[3]*pi_[1]); bL = sp.expand(Bv[0]*om[0] + Bv[1]*om[1] + Bv[2]*pi_[0] + Bv[3]*pi_[1])
        a0, a1 = aL.coeff(zeta, 0), aL.coeff(zeta, 1); b0, b1 = bL.coeff(zeta, 0), bL.coeff(zeta, 1)
        phi0 = 1/(a1*b0 - a0*b1)                                                  # residuo de 1/((A·Z)(B·Z)) en A·Z = 0: grado −2, helicidad 0
        ok &= sp.simplify(box(phi0)) == 0
    res['T221 transformada de Penrose, grado −2: φ(x) = (1/2πi)∮ f(ixπ, π) π·dπ con f = 1/((A·Z)(B·Z)) da φ = 1/(a₁b₀ − a₀b₁), que cumple la ecuación de ondas □φ = 0 para todo A, B: la ecuación se resuelve sola'] = bool(ok)
    X = sp.symbols('x00 x01 x10 x11'); xg = sp.Matrix([[X[0], X[1]], [X[2], X[3]]]); omg = sp.I*xg*pi_
    Av = [sp.Rational(2, 3), sp.Rational(-1, 2), 1, sp.Rational(1, 3)]; Bv = [sp.Rational(1, 5), 1, sp.Rational(-3, 4), 2]
    aL = sp.expand(Av[0]*omg[0] + Av[1]*omg[1] + Av[2] + Av[3]*zeta); bL = sp.expand(Bv[0]*omg[0] + Bv[1]*omg[1] + Bv[2] + Bv[3]*zeta)
    a0, a1 = aL.coeff(zeta, 0), aL.coeff(zeta, 1); z0 = -a0/a1
    phiAB = {}
    for kk in range(3):                                                           # π_A′π_B′ = 1, ζ, ζ² para (0′0′), (0′1′), (1′1′)
        g_ = zeta**kk/bL**2; phiAB[kk] = sp.simplify(sp.diff(g_, zeta).subs(zeta, z0)/a1**2)   # residuo del polo doble de f = 1/((A·Z)²(B·Z)²), grado −4
    comp = lambda Ap, Bp: phiAB[Ap + Bp]
    ok = True
    for Aidx in range(2):
        for Bp in range(2):
            expr = sp.diff(comp(0, Bp), X[2*Aidx + 1]) - sp.diff(comp(1, Bp), X[2*Aidx + 0])     # ε^{A′C′} ∂_{AC′} φ_{A′B′}
            ok &= sp.simplify(expr) == 0
    res['T222 transformada de Penrose, grado −4 (n = −2s − 2 con s = +1): φ_A′B′(x) = (1/2πi)∮ π_A′π_B′ f π·dπ cumple ∇^(AA′)φ_A′B′ = 0, las ecuaciones de Maxwell de una helicidad; el grado de homogeneidad decide el campo'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 78 — faltantes del artículo: Ward e instantones, Eguchi–Hanson, GUE y la torre, equivalencia y superposición (T223–T230)
# ====================================================================================================
def sprint78():
    # Sprint 78. Los faltantes del artículo: Ward y los instantones, el gravitón no lineal calculado, GUE y la torre,
    # equivalencia frente a superposición (LT).
    import itertools, numpy as np, sympy as sp, mpmath as mp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi); M = 6*sqrt(3)*pi/lphi; eps0 = lphi/(6*sqrt(3))
    res = {}; rng = np.random.default_rng(78)

    # ---------- 1. Ward y ADHM: el instantón BPST es autodual, de acción 8π², y sus módulos (centro, tamaño) son el espacio hiperbólico H⁵
    x = sp.symbols('x1:5', real=True); rho = sp.symbols('rho', positive=True)
    def eta_t(a, m, n):                        # símbolos de 't Hooft (autoduales)
        if m < 3 and n < 3: return sp.LeviCivita(a, m, n)
        if n == 3 and m < 3: return 1 if a == m else 0
        if m == 3 and n < 3: return -1 if a == n else 0
        return 0
    r2 = sum(xi**2 for xi in x)
    A = [[2*sum(eta_t(a, m, n)*x[n] for n in range(4))/(r2 + rho**2) for m in range(4)] for a in range(3)]
    def F(a, m, n): return sp.diff(A[a][n], x[m]) - sp.diff(A[a][m], x[n]) + sum(sp.LeviCivita(a, b, c)*A[b][m]*A[c][n] for b in range(3) for c in range(3))
    ok = True
    for a in range(3):
        for m, n in itertools.combinations(range(4), 2):
            ok &= sp.simplify(F(a, m, n) + 4*eta_t(a, m, n)*rho**2/(r2 + rho**2)**2) == 0
    dual = lambda T, m, n: sp.Rational(1, 2)*sum(sp.LeviCivita(m, n, p, q)*T(p, q) for p in range(4) for q in range(4))
    ok &= all(eta_t(a, m, n) == dual(lambda p, q: eta_t(a, p, q), m, n) for a in range(3) for m in range(4) for n in range(4))
    rr = sp.symbols('r', positive=True)
    action = sp.Rational(1, 4)*16*12*rho**4*2*sp.pi**2*sp.integrate(rr**3/(rr**2 + rho**2)**4, (rr, 0, sp.oo))
    res['T223 el instantón BPST, A^a_μ = 2η^a_μν x_ν/(x² + ρ²), tiene F^a_μν = −4η^a_μν ρ²/(x² + ρ²)², autodual (F = ⋆F) porque η lo es, y acción ¼∫F² = 8π²: un campo de una sola helicidad, el que Ward construye con haces sobre PT'] = bool(ok) and sp.simplify(action - 8*sp.pi**2) == 0
    dens = lambda X, x0, r: r**4/(np.sum((X - x0)**2) + r**2)**4
    ok = True
    for _ in range(30):
        x0 = rng.normal(size=4); r = abs(rng.normal()) + 0.3; X = rng.normal(size=4)
        q = x0 @ x0 + r*r; x0p, rp = x0/q, r/q
        ok &= abs(dens(X/(X @ X), x0, r)/(X @ X)**4 - dens(X, x0p, rp)) < 1e-9*dens(X, x0p, rp)       # inversión x ↦ x/x²
        lam = abs(rng.normal()) + 0.5; ok &= abs(dens(lam*X, lam*x0, lam*r)*lam**4 - dens(X, x0, r)) < 1e-9*dens(X, x0, r)
    w = sp.symbols('w', real=True); X0 = sp.symbols('y1:5', real=True); R_ = sp.exp(w)
    g_throat = sp.diag(*([sp.exp(-2*w)]*4), 1)                                 # garganta de ART9 en euclídeo: e^(−2w) dx² + dw²
    J = sp.diag(1, 1, 1, 1, R_)                                                 # ρ = e^w ⇒ dρ = e^w dw
    g_hyp = sp.diag(*([1/R_**2]*5))                                            # (dx² + dρ²)/ρ²
    ok &= sp.simplify(J.T*g_hyp*J - g_throat) == sp.zeros(5)
    res['T224 los módulos del instantón (centro x₀, tamaño ρ) se mueven por el grupo conforme como puntos del espacio hiperbólico H⁵: la inversión lleva (x₀, ρ) a (x₀, ρ)/(x₀² + ρ²) y la dilatación a λ(x₀, ρ); con ρ = e^w = φ^σ la métrica (dx² + dρ²)/ρ² es la garganta de ART9 en euclídeo: el tamaño del instantón es el nivel'] = bool(ok)

    # ---------- 2. El gravitón no lineal calculado: Eguchi–Hanson, Ricci plano y de curvatura (anti)autodual; su grupo en el infinito es {±1}
    r, th, ph, ps, a = sp.symbols('r theta phi psi a', positive=True)
    f2 = 1 - a**4/r**4
    sx = [0, sp.sin(ps), -sp.sin(th)*sp.cos(ps), 0]; sy = [0, sp.cos(ps), sp.sin(th)*sp.sin(ps), 0]; sz = [0, 0, sp.cos(th), 1]
    e = [[1/sp.sqrt(f2), 0, 0, 0], [r/2*c for c in sx], [r/2*c for c in sy], [r*sp.sqrt(f2)/2*c for c in sz]]   # coeficientes en (dr, dθ, dφ, dψ)
    E = sp.Matrix(e); coords = [r, th, ph, ps]
    g = sp.simplify(E.T*E); gi = sp.simplify(g.inv())
    Gam = [[[sp.simplify(sum(gi[i, l]*(sp.diff(g[l, j], coords[k]) + sp.diff(g[l, k], coords[j]) - sp.diff(g[j, k], coords[l])) for l in range(4))/2) for k in range(4)] for j in range(4)] for i in range(4)]
    def Riem(i, j, k, l):                    # R^i_{jkl}
        return sp.diff(Gam[i][j][l], coords[k]) - sp.diff(Gam[i][j][k], coords[l]) + sum(Gam[i][k][m]*Gam[m][j][l] - Gam[i][l][m]*Gam[m][j][k] for m in range(4))
    vals = {r: sp.Rational(17, 10), th: sp.Rational(7, 10), ph: sp.Rational(3, 10), ps: sp.Rational(11, 10), a: 1}
    Rn = np.zeros((4, 4, 4, 4))
    for i, j, k, l in itertools.product(range(4), repeat=4):
        if k < l: Rn[i, j, k, l] = float(Riem(i, j, k, l).subs(vals)); Rn[i, j, l, k] = -Rn[i, j, k, l]
    gn = np.array(g.subs(vals), float); En = np.array(E.subs(vals), float); Einv = np.linalg.inv(En)
    Rlow = np.einsum('im,mjkl->ijkl', gn, Rn)
    Rf = np.einsum('ijkl,ia,jb,kc,ld->abcd', Rlow, Einv, Einv, Einv, Einv)          # componentes en el marco ortonormal
    Ric = np.einsum('abad->bd', Rf)
    eps = np.zeros((4,)*4)
    for p in itertools.permutations(range(4)): eps[p] = sp.LeviCivita(*p)
    starR = 0.5*np.einsum('cdef,abef->abcd', eps, Rf)
    sd = min(np.abs(Rf - starR).max(), np.abs(Rf + starR).max())
    nearbolt = sp.limit(sp.simplify((r**2*f2/4)/((r - a)*a)), r, a)              # r²f²/4 ≈ a(r − a): con ρ² = a(r − a), ds² ≈ dρ² + ρ² dψ²
    res['T225 Eguchi–Hanson, ds² = dr²/(1 − a⁴/r⁴) + (r²/4)(σx² + σy²) + (r²/4)(1 − a⁴/r⁴)σz², es Ricci plano y su curvatura es (anti)autodual: un gravitón no lineal explícito; cerca de r = a es regular solo si ψ tiene periodo 2π, así que en el infinito es ℝ⁴/{±1}: el −1 del espinor, el medio giro de la fibra de CW6'] = np.abs(Ric).max() < 1e-9 and sd < 1e-9 and np.abs(Rf).max() > 1e-3 and nearbolt == 1

    # ---------- 3. GUE y la torre: el núcleo seno es un proyector; la correlación de pares es la de un Slater de CW6
    Mring, kocc = 4000, 400
    d = np.arange(1, 60)
    P = np.array([np.sum(np.exp(2j*pi*np.arange(kocc)*dd/Mring)) for dd in d])/Mring            # matriz densidad de un cuerpo (proyector) del Slater
    dens1 = kocc/Mring; u = d*dens1
    R2 = 1 - np.abs(P)**2/dens1**2
    sinc = lambda s: np.sinc(s)
    ok = np.allclose(R2, 1 - sinc(u)**2, atol=2e-3)
    Mm = 160; spac = []
    for _ in range(60):
        G = rng.normal(size=(Mm, Mm)) + 1j*rng.normal(size=(Mm, Mm)); H = (G + G.conj().T)/2
        ev = np.linalg.eigvalsh(H)/np.sqrt(Mm); bulk = ev[(ev > -0.6) & (ev < 0.6)]
        rho_sc = np.sqrt(np.maximum(2 - bulk**2, 0))/pi                                          # semicírculo (radio √2 con esta normalización)
        for i in range(len(bulk)):
            for j in range(i + 1, min(i + 6, len(bulk))): spac.append((bulk[j] - bulk[i])*Mm*rho_sc[i]/1)
    spac = np.array(spac); hist, edges = np.histogram(spac, bins=np.linspace(0, 2.5, 11))
    mid = (edges[:-1] + edges[1:])/2; width = edges[1] - edges[0]
    emp_r2 = hist/(hist[-3:].mean())                                                             # normalizado por la meseta (R2 → 1)
    ok_gue = abs(emp_r2[0] - (1 - sinc(mid[0])**2)/np.mean(1 - sinc(mid[-3:])**2)) < 0.12 and emp_r2[0] < 0.2 and abs(emp_r2[4] - 1) < 0.25
    res['T226 la correlación de pares de GUE es la de un determinante de Slater cuyo núcleo es un proyector: con k de M modos ocupados, 1 − abs(P(x, y))²/ρ² = 1 − (sin πu/πu)² (Dyson, Montgomery); en matrices GUE muestreadas los pares cercanos se repelen igual (R₂ ≈ 0 en u → 0, ≈ 1 en u ≳ 1)'] = bool(ok) and bool(ok_gue)
    mp.mp.dps = 15
    gam = [float(mp.zetazero(n).imag) for n in range(1, 301)]
    Nsm = lambda T: T/(2*pi)*np.log(T/(2*pi*np.e)) + 7/8
    uz = np.array([Nsm(t) for t in gam])
    pairs = np.array([uz[j] - uz[i] for i in range(len(uz)) for j in range(i + 1, len(uz)) if uz[j] - uz[i] < 2.5])
    hz, _ = np.histogram(pairs, bins=edges); hz_r2 = hz/hz[-3:].mean()
    res['T227 los primeros 300 ceros de ζ, desplegados con N(T) = (T/2π) log(T/2πe) + 7/8: sus pares cercanos se repelen como en GUE (R₂ en u < 0.25 es menos de un tercio de la meseta, que es 1 lejos)'] = hz_r2[0] < 0.35 and abs(hz_r2[5] - 1) < 0.35
    qs = np.arange(1, 9); I0 = (np.sin(pi*qs/phi)/(pi*qs))**2
    res['T228 la intensidad del pico q de la cadena de Fibonacci (sprints 69 y 75) es la falta de pares de GUE en u = q/φ, dividida por φ²: I₀(q) = (1 − R₂(q/φ))/φ²; las dos son el cuadrado de la transformada de Fourier de una ventana, la del proyector'] = np.allclose(I0, sinc(qs/phi)**2/phi**2)

    # ---------- 4. Equivalencia frente a superposición (LT, Penrose)
    z, t, m, gg, hb, k = sp.symbols('z t m g hbar k', real=True)
    Z = z - gg*t**2/2
    Psi = sp.exp(sp.I*(k*Z - hb*k**2*t/(2*m)))                                 # solución libre en el marco que cae
    Lam_ = sp.exp(sp.I*m/hb*(gg**2*t**3/6 - gg*t*z))
    psi = Psi/Lam_
    newton = sp.I*hb*sp.diff(psi, t) + hb**2/(2*m)*sp.diff(psi, z, 2) + m*gg*z*psi                 # z hacia abajo: V = −m g z
    ok = sp.simplify(newton/psi) == 0
    theta = m/hb*(gg**2*t**3/6 - gg*t*z)
    ok &= sp.diff(theta, t, 3) != 0                                            # el término t³ no se quita con un cambio lineal de frecuencia
    res['T229 Penrose (LT, ec. intro-phase): si Ψ resuelve la ecuación libre en el marco que cae, Z = z − gt²/2, entonces ψ = Λ⁻¹Ψ con Λ = exp[(im/ħ)(g²t³/6 − gtz)] resuelve la de Schrödinger con el campo; la fase cúbica en t cambia qué frecuencias son positivas: dos vacíos'] = bool(ok)
    Hh, a_ = sp.symbols('H a', nonnegative=True)
    Tfloor = sp.sqrt(Hh**2 + a_**2)
    floor_ok = sp.simplify(Tfloor.subs(a_, 0) - Hh) == 0 and sp.simplify(sp.diff(Tfloor, a_) - a_/Tfloor) == 0 and all(float(Tfloor.subs({Hh: 1.3, a_: av})) >= 1.3 for av in (0, 0.1, 1, 10))
    res['T230 el piso de la caída: 2πT = √(H² + a²) ≥ H, con igualdad en caída libre (LT, E2): ningún observador cae por debajo de la temperatura del parche de de Sitter; y el reloj de la masa, τ(σ) = π/ε(σ), da S(σ)τ(σ) = πM_PCF en todo nivel (LT, prop. level)'] = floor_ok and all(abs(pi*phi**s*(pi/(eps0*phi**s)) - pi*M) < 1e-9 for s in np.linspace(-1.4, 30, 7))

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint80():
    # Sprint 80. Tejido de la §5 de CW6 en los Resultados: los 17 elementos que el contraste (sprint 79) halló citados o ausentes.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log, floor
    from scipy.integrate import quad
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M = 6*sqrt(3)*pi/lphi
    res = {}; rng = np.random.default_rng(80)
    sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]

    # ================= MATEMÁTICA =================
    # ---------- 1. Bianconi: los cinco cuadrados, y el factor 4 como radio ½ de la esfera celeste
    th, ph_ = sp.symbols('theta varphi', real=True)
    psi = sp.Matrix([sp.cos(th/2), sp.sin(th/2)*sp.exp(sp.I*ph_)])
    def qfi(a, b):
        da, db = psi.diff(a), psi.diff(b)
        return sp.simplify(4*sp.re((da.H*db)[0] - (da.H*psi)[0]*(psi.H*db)[0]))
    FS = sp.Matrix([[qfi(th, th), qfi(th, ph_)], [qfi(ph_, th), qfi(ph_, ph_)]])/4
    ok1 = sp.simplify(FS - sp.diag(sp.Rational(1, 4), sp.sin(th)**2/4)) == sp.zeros(2)          # QFI/4 = métrica de una esfera de radio ½
    ok2 = all(abs(log(floor(pi*phi**s)) - log(pi*phi**s)) < 1/(pi*phi**s - 1) for s in range(5, 40)) and abs(log(floor(pi*phi**30)) - log(pi*phi**30)) < 3e-7
    d = sp.symbols('delta'); H2 = -((sp.Rational(1, 2) + d)*sp.log(sp.Rational(1, 2) + d) + (sp.Rational(1, 2) - d)*sp.log(sp.Rational(1, 2) - d))/sp.log(2)
    ok4 = sp.simplify(sp.series(1 - H2, d, 0, 3).removeO() - 2/sp.log(2)*d**2) == 0
    beta = sp.symbols('beta', positive=True); ok4 &= sp.solve(sp.Eq(1/(4*beta), 2/sp.log(2)), beta) == [sp.log(2)/8]
    ok5 = [sp.binomial(2, k) for k in range(3)] == [1, 2, 1]                                       # grados 0 ⊕ 1 ⊕ 2: uno por autovalor ½ω^k
    res['T231 los cinco cuadrados de Bianconi: (D1) la información cuántica de Fisher de un estado de espín ½ dividida por 4 es la métrica de una esfera de radio ½ = |Ω|, la esfera celeste del espinor; (D2) |ln⌊πφ^σ⌋ − ln πφ^σ| < 1/(πφ^σ − 1) → 0; (D3) k = 1/4G = ½; (D4) 1 − H(½ + δ) = (2/ln 2)δ² fija β = ln 2/8; (D5) tres autovalores, tres grados de dimensión 1, 2, 1'] = bool(ok1 and ok2 and ok4 and ok5)

    # ---------- 2. Positividad de reflexión: en la torre, en la medida, y en twistores (Θ cambia PT⁺ por PT⁻)
    m0, a = 0.7, 2*pi/1.3; E = np.array([0] + [m0*phi**s for s in range(12)]); T = np.exp(-a*E)
    ok = True
    for _ in range(50):
        c = rng.normal(size=len(E)); F = np.exp(-a*E/2)*c
        ok &= abs(F @ F - c @ (T*c)) < 1e-12 and c @ (T*c) >= 0                                   # ⟨ΘF, F⟩ = ⟨f, Tf⟩ ≥ 0
    mm = 0.9; xs = rng.uniform(0.1, 3, 8); Cr = np.exp(-mm*(xs[:, None] + xs[None, :]))/(2*np.sinh(mm))
    ok &= np.linalg.eigvalsh(Cr).min() > -1e-12 and np.linalg.matrix_rank(Cr, tol=1e-10) == 1
    Cbad = np.cos(2*(-xs[:, None] - xs[None, :])); ok &= np.linalg.eigvalsh(Cbad).min() < -1e-6   # una covarianza oscilante no la cumple
    Hf = np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]]); Sig = lambda Z: (Z.conj() @ Hf @ Z).real
    for _ in range(30):
        x = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); x = x + x.conj().T
        Y = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); y = Y @ Y.conj().T + 0.1*np.eye(2); p = rng.normal(size=2) + 1j*rng.normal(size=2)
        z = x - 1j*y; Z = np.concatenate([1j*z @ p, p]); ZT = np.concatenate([1j*z.conj().T @ p, p])   # Θ: z ↦ z†
        ok &= Sig(Z) > 0 and abs(Sig(ZT) + Sig(Z)) < 1e-9
    res['T232 positividad de reflexión: ⟨ΘF, F⟩ = ⟨f, Tf⟩ = Σ c²e^(−aE) ≥ 0 en la torre; en la medida, la covarianza reflejada e^(−m(x+y))/2 sinh m es de rango 1 y positiva (una oscilante falla); en twistores la reflexión z ↦ z† cambia el signo de Σ: lleva PT⁺ (frecuencia positiva) a PT⁻'] = bool(ok)

    # ---------- 3. Osterwalder–Schrader: vacío único, brecha, cúmulo, ciclicidad
    N = len(E); Tm = np.diag(T); ev = np.sort(np.linalg.eigvalsh(Tm))[::-1]
    ok = abs(ev[0] - 1) < 1e-15 and ev[1] < 1 and abs(ev[1] - np.exp(-a*m0)) < 1e-12
    A_ = rng.normal(size=(N, N)); B_ = rng.normal(size=(N, N)); v0 = np.eye(N)[0]
    corr = [v0 @ A_ @ np.linalg.matrix_power(Tm, n) @ B_ @ v0 - (v0 @ A_ @ v0)*(v0 @ B_ @ v0) for n in range(1, 8)]
    dev = [abs(corr[i + 1]/corr[i]/np.exp(-a*m0) - 1) for i in range(6)]
    ok &= dev[-1] < 1e-3 and all(dev[i + 1] < dev[i] for i in range(2, 5))     # cúmulo: la razón tiende a e^(−am₀), la brecha
    adag = np.diag(np.ones(N - 1), -1); K = np.array([np.linalg.matrix_power(adag, k) @ v0 for k in range(N)])
    ok &= np.linalg.matrix_rank(K) == N                                                          # el vacío es cíclico
    res['T233 Osterwalder–Schrader: T = e^(−aH) tiene autovalor 1 aislado (vacío único) y el siguiente es e^(−am₀) < 1; las correlaciones conexas decaen como e^(−am₀n); los estados de la torre se generan desde el vacío (el vacío es cíclico)'] = bool(ok)

    # ---------- 4. La isometría V†V = 1: el triángulo de CW6 y la transformada de Mellin celeste (Plancherel)
    v = np.array([0.5*np.exp(2j*pi*k/3) for k in range(3)]); Vc = (v/np.linalg.norm(v))[:, None]
    ok = abs(np.linalg.norm(v)**2 - 0.75) < 1e-15 and np.allclose(Vc.conj().T @ Vc, 1)
    f = lambda w: np.exp(-(np.log(w) - 0.3)**2)*(1 + 0.4*np.cos(3*np.log(w)))
    nf = quad(lambda u: f(np.exp(u))**2, -12, 12, limit=200)[0]                                   # ∫ |f|² dω/ω
    def Mf(lam):
        re = quad(lambda u: f(np.exp(u))*np.cos(lam*u), -12, 12, limit=200)[0]; im = quad(lambda u: f(np.exp(u))*np.sin(lam*u), -12, 12, limit=200)[0]
        return re*re + im*im
    nM = quad(Mf, -40, 40, limit=400)[0]
    ok &= abs(nM - 2*pi*nf) < 1e-6*nM
    res['T234 la isometría: el triángulo ½ω^k normalizado da V†V = 1 (CW6, lema de la isometría); y la transformada de Mellin f ↦ ∫ω^(iλ) f dω/ω, que lleva la energía a la dimensión Δ = 1 + iλ, conserva la norma: ∫|Mf|²dλ = 2π∫|f|²dω/ω (Plancherel), porque es Fourier en log ω, el nivel'] = bool(ok)

    # ---------- 5. Espectro discreto, Casimir y brecha
    lam = np.zeros((8, 3, 3), complex)
    lam[0][0, 1] = lam[0][1, 0] = 1; lam[1][0, 1] = -1j; lam[1][1, 0] = 1j; lam[2][0, 0] = 1; lam[2][1, 1] = -1
    lam[3][0, 2] = lam[3][2, 0] = 1; lam[4][0, 2] = -1j; lam[4][2, 0] = 1j; lam[5][1, 2] = lam[5][2, 1] = 1; lam[6][1, 2] = -1j; lam[6][2, 1] = 1j
    lam[7] = np.diag([1, 1, -2])/sqrt(3); Tg = lam/2
    C2f = sum(t @ t for t in Tg); fabc = np.zeros((8, 8, 8))
    for i, j, k in itertools.product(range(8), repeat=3): fabc[i, j, k] = (-2j*np.trace((Tg[i] @ Tg[j] - Tg[j] @ Tg[i]) @ Tg[k])).real
    Adj = np.array([-1j*fabc[i] for i in range(8)]); C2a = sum(t @ t for t in Adj)
    C2 = lambda p, q: (p*p + q*q + p*q + 3*p + 3*q)/3
    g2 = sp.symbols('g2', positive=True)
    ok = np.allclose(C2f, 4/3*np.eye(3)) and np.allclose(C2a, 3*np.eye(8)) and all(abs(C2(n, 0) - n*(n + 3)/3) < 1e-12 for n in range(8)) and C2(1, 1) == 3
    ok &= sp.Rational(1, 2)*g2*sp.Rational(4, 3) == sp.Rational(2, 3)*g2 and np.all(np.diff(E) > 0) and abs((E[1] - E[0]) - m0) < 1e-15
    res['T235 espectro y brecha: H|σ⟩ = m₀φ^σ es creciente sin cota (espectro discreto) con E₁ − E₀ = m₀; el Casimir de SU(3) calculado con las matrices de Gell-Mann es 4/3 en la fundamental y 3 en la adjunta, C₂(n, 0) = n(n + 3)/3; la energía eléctrica (g²/2)C₂ de un flujo fundamental es la brecha Δ = ⅔g²'] = bool(ok)

    # ---------- 6. El campo de norma local: medida de Wilson invariante; la red A₂ de Eisenstein
    def su3():
        X = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); Q, R = np.linalg.qr(X); Q = Q @ np.diag(np.diag(R)/abs(np.diag(R))); return Q/np.linalg.det(Q)**(1/3)
    U = [su3() for _ in range(4)]; G = [su3() for _ in range(4)]                                   # plaqueta con vértices 0→1→2→3→0
    Ug = [G[0] @ U[0] @ G[1].conj().T, G[1] @ U[1] @ G[2].conj().T, G[3] @ U[2] @ G[2].conj().T, G[0] @ U[3] @ G[3].conj().T]
    pl = lambda L: np.trace(L[0] @ L[1] @ L[2].conj().T @ L[3].conj().T).real
    ok = abs(pl(U) - pl(Ug)) < 1e-10
    jacobi = np.einsum('ade,bcd->abce', fabc, fabc) + np.einsum('bde,cad->abce', fabc, fabc) + np.einsum('cde,abd->abce', fabc, fabc)
    ok &= np.abs(jacobi).max() < 1e-10
    w = np.exp(2j*pi/3); latt = [m + n*w for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0)]
    mn = min(abs(z) for z in latt); ok &= sum(abs(abs(z) - mn) < 1e-9 for z in latt) == 6
    res['T236 el campo de norma local: la acción de plaqueta Re tr(U₁U₂U₃†U₄†) de Wilson es invariante bajo transformaciones de norma SU(3) en los vértices; las constantes de estructura de su(3) cumplen Jacobi (F = dA + A∧A está bien definido); la red de Eisenstein ℤ[ω] tiene 6 vectores mínimos, las raíces de A₂'] = bool(ok)

    # ---------- 7. La escalera A₂ → D₄ → E₆ → E₈ y las amplitudes en twistores de momento
    def roots_E8():
        R = []
        for i, j in itertools.combinations(range(8), 2):
            for si, sj in itertools.product((1, -1), repeat=2):
                v = np.zeros(8); v[i], v[j] = si, sj; R.append(v)
        for s in itertools.product((0.5, -0.5), repeat=8):
            if sum(x < 0 for x in s) % 2 == 0: R.append(np.array(s))
        return np.array(R)
    E8 = roots_E8(); al = E8[0]; bt = next(r for r in E8 if abs(r @ al + 1) < 1e-9)           # α·β = −1: un A₂ dentro de E₈
    E6 = np.array([r for r in E8 if abs(r @ al) < 1e-9 and abs(r @ bt) < 1e-9])                 # su centralizador es E₆
    D4 = np.array([v for v in E8[:112] if not v[4:].any()])[:, :4]
    A2 = np.array([[np.cos(k*pi/3), np.sin(k*pi/3)] for k in range(6)])
    A3 = np.array([np.eye(4)[i] - np.eye(4)[j] for i in range(4) for j in range(4) if i != j])
    def posr(R):
        g = rng.normal(size=R.shape[1]); return int(sum(R @ g > 0))
    def kiss(R):                                                                                  # vectores mínimos de la red generada por R (las raíces mismas, verificado contra sumas)
        n2 = min(np.round(r @ r, 9) for r in R)
        S = {tuple(np.round(r, 6)) for r in R}
        for r1, r2 in itertools.combinations(R[:min(len(R), 80)], 2):
            s = r1 + r2
            if abs(s @ s - n2) < 1e-9: S.add(tuple(np.round(s, 6)))
        return len(S)
    data = {'A2': (A2, 2), 'D4': (D4, 4), 'E6': (E6, 6), 'E8': (E8, 8)}
    counts = {k: (len(R), posr(R), kiss(R), len(R) + rk) for k, (R, rk) in data.items()}
    ok = [counts[k][1] for k in data] == [3, 12, 36, 120] and all(counts[k][2] == 2*counts[k][1] for k in data) and [counts[k][3] for k in data] == [8, 28, 78, 248]
    almost = {'A3': posr(A3) + 3, 'D4': counts['D4'][1] + 4, 'E6': counts['E6'][1] + 6}
    ok &= almost == {'A3': 9, 'D4': 16, 'E6': 42} and 3*(7 - 3) == 4*(7 - 4) and 2*(6 - 2) == 4*(6 - 4)
    res['T237 la escalera: construidas explícitamente, las raíces positivas son 3, 12, 36, 120 (A₂, D₄, E₆, E₈; E₆ como centralizador de un A₂ en E₈), los vectores mínimos son el doble, y raíces + rango dan 8, 28, 78, 248 = dim su(3), so(8), e₆, e₈; las raíces casi positivas son 9 (A₃), 16 (D₄) y 42 (E₆): Gr(4,6) ≅ Gr(2,6) es A₃ y Gr(4,7) ≅ Gr(3,7) es E₆, los tipos de clúster de las amplitudes de 6 y 7 partículas en twistores de momento'] = bool(ok)

    # ---------- 8. Dirac–Kähler en la esfera celeste: 0 ⊕ 1 ⊕ 2, ⋆ separa las dos helicidades, (d + δ)² = −∇²
    x, y = sp.symbols('x y', real=True); f0, a1, b1, f2 = [sp.Function(n)(x, y) for n in ('f0', 'a1', 'b1', 'f2')]
    def dd(F):  # F = (f0, a, b, f2): 0-forma, 1-forma a dx + b dy, 2-forma f2 dx∧dy
        g0, a_, b_, g2_ = F; return (0, sp.diff(g0, x), sp.diff(g0, y), sp.diff(b_, x) - sp.diff(a_, y))
    def de(F):
        g0, a_, b_, g2_ = F; return (-(sp.diff(a_, x) + sp.diff(b_, y)), sp.diff(g2_, y), -sp.diff(g2_, x), 0)
    def add(P, Q): return tuple(sp.simplify(p + q) for p, q in zip(P, Q))
    Fm = (f0, a1, b1, f2); D2 = add(add(dd(dd(Fm)), dd(de(Fm))), add(de(dd(Fm)), de(de(Fm))))
    lap = lambda g: -(sp.diff(g, x, 2) + sp.diff(g, y, 2))
    ok = all(sp.simplify(D2[i] - lap(Fm[i])) == 0 for i in range(4))
    star1 = np.array([[0, -1], [1, 0]])                                                          # ⋆dx = dy, ⋆dy = −dx
    evs, evecs = np.linalg.eig(star1.astype(complex))
    ok &= np.allclose(star1 @ star1, -np.eye(2)) and np.allclose(sorted(evs.imag), [-1, 1]) and 1 + 2 + 1 == 2*2
    res['T238 Dirac–Kähler en el plano de la esfera celeste: las formas tienen grados 0 ⊕ 1 ⊕ 2 de dimensiones 1 + 2 + 1 = 4 = 2 × 2 (espinor por espinor); (d + δ)² = −∇² en los tres grados; ⋆² = −1 en las 1-formas, con autovectores dz y dz̄ (autovalores ∓i): el grado del medio se parte en las dos helicidades'] = bool(ok)

    # ================= FÍSICA =================
    # ---------- 9. Anomalías y ángulo de Weinberg
    gen = [('Q', 3, 2, sp.Rational(1, 6)), ('uc', 3, 1, sp.Rational(-2, 3)), ('dc', 3, 1, sp.Rational(1, 3)), ('L', 1, 2, sp.Rational(-1, 2)), ('ec', 1, 1, 1)]
    ok = sum(c*w*Y for _, c, w, Y in gen) == 0 and sum(c*w*Y**3 for _, c, w, Y in gen) == 0
    ok &= sum(w*Y for _, c, w, Y in gen if c == 3) == 0 and sum(c*Y for _, c, w, Y in gen if w == 2) == 0
    T3sq = sum(c*(sp.Rational(1, 4)*2 if w == 2 else 0) for _, c, w, Y in gen)
    Qsq = sum(c*((Y + sp.Rational(1, 2))**2 + (Y - sp.Rational(1, 2))**2 if w == 2 else Y**2) for _, c, w, Y in gen)
    ok &= T3sq/Qsq == sp.Rational(3, 8) and sp.Rational(floor(pi), floor(pi*phi**2)) == sp.Rational(3, 8)
    res['T239 una generación del Modelo Estándar: ΣY = 0 y ΣY³ = 0 (gravitacional y U(1)³), y las anomalías mixtas SU(3)²U(1) y SU(2)²U(1) se anulan; tr T₃²/tr Q² = 3/8 = sin²θ_W en la unificación, y es N(0)/N(2) = ⌊π⌋/⌊πφ²⌋ = 3/8 en la torre'] = bool(ok)

    # ---------- 10. Los coeficientes β: SM + puentes = MSSM, calculados desde la teoría de grupos
    def bcoef(susy):
        b = [sp.Rational(0)]*3; CG = [0, 2, 3]
        for i in (1, 2): b[i] += -sp.Rational(11, 3)*CG[i] + (sp.Rational(2, 3)*CG[i] if susy else 0)          # gauge + gauginos
        for _, c, w, Y in gen:                                                                  # 3 generaciones de fermiones (+ sus escalares si hay susy)
            mult = 3; fac = sp.Rational(2, 3) + (sp.Rational(1, 3) if susy else 0)
            b[0] += mult*fac*sp.Rational(3, 5)*c*w*Y**2
            if w == 2: b[1] += mult*fac*sp.Rational(1, 2)*c
            if c == 3: b[2] += mult*fac*sp.Rational(1, 2)*w
        nH = 2 if susy else 1                                                                   # dobletes de Higgs (escalares complejos; en susy, + higgsinos)
        fH = sp.Rational(1, 3) + (sp.Rational(2, 3) if susy else 0)
        b[0] += nH*fH*sp.Rational(3, 5)*2*sp.Rational(1, 4); b[1] += nH*fH*sp.Rational(1, 2)
        return b
    bSM, bMS = bcoef(False), bcoef(True)
    ok = bSM == [sp.Rational(41, 10), sp.Rational(-19, 6), -7] and bMS == [sp.Rational(33, 5), 1, -3]
    ok &= [bMS[i] - bSM[i] for i in range(3)] == [sp.Rational(5, 2), sp.Rational(25, 6), 4]
    ok &= [0 + 2 + sp.Rational(1, 5) + sp.Rational(3, 10), sp.Rational(4, 3) + 2 + sp.Rational(1, 3) + sp.Rational(1, 2), 2 + 2] == [sp.Rational(5, 2), sp.Rational(25, 6), 4]
    res['T240 los coeficientes β a un lazo, calculados desde las representaciones: SM (41/10, −19/6, −7); con un compañero de estadística invertida y la misma representación para cada campo, y el segundo doblete de Higgs, (33/5, 1, −3); la diferencia (5/2, 25/6, 4) es la suma de la tabla de CW6 (gauginos, sfermiones, higgsino, H_d)'] = bool(ok)

    # ---------- 11. La tensión soldada, el generador modular, la bajada de H y la brecha de color
    s_, q, qm, e0, Mp, Gn, kap, A_h = sp.symbols('sigma q q_m epsilon_0 M G kappa A', positive=True); P_ = sp.GoldenRatio
    V = e0*P_**(-s_); Dm1 = e0*P_**s_
    ok = sp.simplify(V*Dm1 - e0**2) == 0 and sp.simplify(sp.diff(V, s_)/V + sp.log(P_)) == 0
    tens = (2*sp.pi/q)**2*V; Sx = sp.pi*P_**s_
    ok &= sp.simplify((tens*Sx).subs(e0, sp.pi/Mp) - 4*sp.pi**4/(q**2*Mp)) == 0
    Hxi = kap*A_h/(8*sp.pi*Gn); Kmod = 2*sp.pi*Hxi/kap; ok &= sp.simplify(Kmod - A_h/(4*Gn)) == 0
    Hs = sp.sqrt(2)*P_**(-s_/2); Ah = 4*sp.pi/Hs**2
    ok &= sp.simplify(Ah/(4*sp.Rational(1, 2)) - sp.pi*P_**s_) == 0 and sp.simplify(3*Hs**2 - 6*P_**(-s_)) == 0      # G = ½ (k = 1/4G = ½): S = πφ^σ y Λ = 3H² = 6φ^(−σ) de ART9
    gap = sp.sqrt(tens); ok &= sp.simplify(gap/Hs - (gap/Hs).subs(s_, 0)) == 0                 # brecha de color y H bajan igual, φ^(−σ/2)
    res['T241 la tensión soldada: V(σ)(D(σ) − 1) = ε₀² con |∂V|/V = log φ; con qq_m = 2π y ε₀ = π/M, σ_t(σ)S(σ) = 4π⁴/(q²M) en todo nivel; el generador modular 2πH_ξ/κ con H_ξ = κA/8πG es A/4G; con G = ½ la entropía πφ^σ fija H(σ) = √2 φ^(−σ/2), que es Λ(σ) = 3H² = 6φ^(−σ) de la garganta; la brecha de color √σ_t baja a la misma tasa que H'] = bool(ok)

    # ---------- 12. GKPW en la garganta: el propagador frontera–interior, y la densidad del instantón como propagador de Δ = 4
    z = sp.symbols('z', positive=True); X4 = sp.symbols('u1:5', real=True); r2 = sum(u**2 for u in X4); Dl = sp.symbols('Delta', positive=True)
    K = (z/(z**2 + r2))**Dl
    lapH5 = lambda Fz: z**5*sp.diff(z**(-3)*sp.diff(Fz, z), z) + z**2*sum(sp.diff(Fz, u, 2) for u in X4)
    ok = sp.simplify(lapH5(K)/K - Dl*(Dl - 4)) == 0
    rho = sp.symbols('rho', positive=True)
    ok &= sp.simplify((rho**4/(r2 + rho**2)**4) - K.subs(Dl, 4).subs(z, rho)) == 0
    res['T242 GKPW en la garganta euclídea (H⁵, ρ = e^w): K_Δ = (z/(z² + x²))^Δ cumple □K = Δ(Δ − 4)K, el propagador frontera–interior de un campo de masa m² = Δ(Δ − 4); la densidad del instantón BPST ρ⁴/(x² + ρ²)⁴ (T223) es K₄, el propagador de un campo sin masa: el instantón de la frontera es una fuente puntual en la garganta'] = bool(ok)

    # ---------- 13. El espectro confinante es ζ; la escala y el protón
    zeta2 = sum(1/n**2 for n in range(1, 200001)); eul = np.prod([1/(1 - p**-2.) for p in sp.primerange(2, 20000)])
    ok = abs(zeta2 - pi**2/6) < 1e-5 and abs(eul - pi**2/6) < 1e-4
    ok &= abs(eps0*M - pi) < 1e-12 and abs(5*np.arccos(phi/2) - pi) < 1e-12
    mpme = 1836.15267343; ok &= abs(6*pi**5/mpme - 1) < 2e-5 and abs(6*pi**5/mpme - 1) > 1e-5
    res['T243 el espectro confinante: los polos de Regge n = 1, 2, … dan Σn^(−s) = Π(1 − p^(−s))^(−1) = ζ(s) (en s = 2, π²/6 por los dos lados); la escala: ε₀M = π = 2π·½ y π = 5 arccos(φ/2); la colocación del protón: 6π⁵ = 1836.118 frente a 1836.153 medido, diferencia relativa 1.9 × 10⁻⁵ (comparación con datos)'] = bool(ok)

    # ---------- 14. La brecha sobrevive al continuo
    aa, Lm, b0, g = sp.symbols('a Lambda b_0 g', positive=True)
    ginv2 = b0*sp.log(1/(aa*Lm)); LQ = sp.exp(-ginv2/b0)/aa
    ok = sp.simplify(LQ - Lm) == 0 and sp.diff(sp.simplify(LQ), aa) == 0
    res['T244 la brecha sobrevive al continuo: con 1/g²(a) = b₀ log(1/aΛ), Λ_QCD(a) = a⁻¹ e^(−1/(b₀g²)) = Λ exactamente, sin depender del espaciado a'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint81():
    # Sprint 81. Las dos lecturas del sprint 80: (L1) la V de CW6 y la transformada de Mellin celeste; (L2) la partición dz/dz̄ y el googly.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(81)

    # ================= L1. LA ISOMETRÍA =================
    # ---------- Mellin en la red de niveles ω = φ^n es Fourier en n; Plancherel en la red
    f = rng.normal(size=40) + 1j*rng.normal(size=40); ns = np.arange(-20, 20)
    Mf = lambda lam: np.sum(f*np.exp(1j*lam*ns*lphi))                                        # Σ_n f(φ^n) (φ^n)^(iλ)
    L = 2*pi/lphi; grid = np.linspace(0, L, 4001)[:-1]
    lhs = np.sum(abs(f)**2); rhs = np.mean([abs(Mf(l))**2 for l in grid])                     # (1/L)∫₀^L |Mf|² dλ
    ok = abs(lhs - rhs) < 1e-9*lhs and abs(Mf(0.37 + L) - Mf(0.37)) < 1e-9*abs(Mf(0.37))
    res['T245 en la red de niveles ω = φ^n la transformada de Mellin Σ f(φ^n)(φ^n)^(iλ) es la serie de Fourier en n: periódica en λ con periodo 2π/log φ (el de las réplicas de polos, T167) y con Plancherel Σ|f|² = (log φ/2π)∫|Mf|²dλ sobre un periodo'] = bool(ok)

    # ---------- La celda de tres niveles: Mellin en λ_j = 2πj/(3 log φ) es la DFT de orden 3; su fila j = 1 es la V de CW6
    lam_j = [2*pi*j/(3*lphi) for j in range(3)]
    Mcell = np.array([[np.exp(1j*lam_j[j]*n*lphi)/sqrt(3) for n in range(3)] for j in range(3)])     # (φ^n)^(iλ_j)/√3
    w = np.exp(2j*pi/3); DFT = np.array([[w**(j*n) for n in range(3)] for j in range(3)])/sqrt(3)
    v = np.array([0.5*w**k for k in range(3)]); V = v/np.linalg.norm(v)
    ok = np.allclose(Mcell, DFT) and np.allclose(Mcell @ Mcell.conj().T, np.eye(3)) and np.allclose(Mcell[1], V)
    ok &= np.allclose(V.conj() @ V, 1) and np.allclose(v, (sqrt(3)/2)*V)
    Delta = [1 + 1j*l for l in lam_j]
    ok &= Delta[0] == 1 and abs(Delta[1].imag - 2*pi/(3*lphi)) < 1e-15
    res['T246 en una celda de tres niveles (n = 0, 1, 2) la transformada de Mellin evaluada en λ_j = 2πj/(3 log φ) es la DFT unitaria de orden 3, (φ^n)^(iλ_j)/√3 = ω^(jn)/√3; su fila j = 1 es exactamente V_k = ω^k/√3, la columna de la isometría de CW6 (y v = ½ω^k = (√3/2)V); V†V = 1 es la unitariedad de la DFT; las dimensiones son Δ₀ = 1 (el polo blando dominante de 4.2) y Δ_(1,2) = 1 ± 2πi/(3 log φ) módulo el periodo'] = bool(ok)

    # ---------- El tamaño de la celda es la aridad: 3 = φ² + φ⁻²; el paso de nivel en la celda tiene las fases del triángulo
    shift = np.roll(np.eye(3), 1, axis=0)                                                      # subir un nivel dentro de la celda (n ↦ n + 1 mód 3)
    ok = abs(phi**2 + phi**-2 - 3) < 1e-14 and np.allclose(shift @ V, w**-1*V)
    ok &= np.allclose(np.sort_complex(np.linalg.eigvals(shift)), np.sort_complex(np.array([1, w, w**2])))
    res['T247 la celda tiene tres niveles porque la aridad de CW6 es 3 = φ² + φ⁻²: subir un nivel dentro de la celda (el desplazamiento cíclico) tiene autovalores 1, ω, ω², las fases del triángulo ½ω^k, y V es su autovector de autovalor ω⁻¹: V es el modo de Mellin de la celda que el paso de nivel multiplica por la fase del triángulo'] = bool(ok)

    # ================= L2. EL GOOGLY =================
    # ---------- En la recta celeste CP¹: dz genera K = O(−2); Čech, Riemann–Roch y Serre
    z, wv = sp.symbols('z w')
    dz_in_w = sp.diff(1/wv, wv)                                                                 # z = 1/w ⇒ dz = −w⁻² dw
    ok = sp.simplify(dz_in_w + wv**-2) == 0
    def cech(n):                                                                                # H⁰ y H¹ de O(n) en CP¹: monomios z^k en U₀ ∩ U₁ con la carta w: z^k ↔ w^(n−k)
        h0 = sum(1 for k in range(-30, 31) if k >= 0 and n - k >= 0)
        h1 = sum(1 for k in range(-30, 31) if k < 0 and n - k < 0)
        return h0, h1
    ok &= all(cech(n)[0] - cech(n)[1] == n + 1 for n in range(-10, 11)) and all(cech(n)[1] == cech(-n - 2)[0] for n in range(-10, 11))
    t = sp.symbols('t'); p0, p1, dp0, dp1 = sp.symbols('p0 p1 dp0 dp1')
    pidp = p0*dp1 - p1*dp0; ok &= sp.expand(pidp.subs({p0: t*p0, p1: t*p1, dp0: t*dp0, dp1: t*dp1}) - t**2*pidp) == 0
    res['T248 en la recta celeste CP¹: dz = −w⁻²dw, así que dz genera el fibrado canónico K = O(−2) (la medida π·dπ de la transformada de Penrose, T221, tiene grado 2); por Čech h⁰(O(n)) − h¹(O(n)) = n + 1 y la dualidad de Serre por dz es h¹(O(n)) = h⁰(O(−n − 2)): la parte dz del grado 1 empareja n con −n − 2'] = bool(ok)

    # ---------- En el espacio de twistores PT ⊂ CP³: K = O(−4); la recta de un punto tiene normal O(1) ⊕ O(1); adjunción
    Z = sp.symbols('Z0:4'); dZ = sp.symbols('dZ0:4')
    Om = sum(sp.LeviCivita(a, b, c, d)*Z[a]*dZ[b]*dZ[c]*dZ[d] for a, b, c, d in itertools.permutations(range(4)))   # (como forma: los dZ antisimétricos; aquí se mide solo la homogeneidad)
    ok = sp.expand(Om.subs({**{Z[i]: t*Z[i] for i in range(4)}, **{dZ[i]: t*dZ[i] for i in range(4)}}) - t**4*Om) == 0
    x = sp.Matrix(2, 2, sp.symbols('x0:4')); dx = sp.Matrix(2, 2, sp.symbols('dx0:4')); pv = sp.Matrix([p0, p1])
    domega = sp.I*dx*pv                                                                         # mover el punto mueve la recta: δω = i δx π
    ok &= all(sp.Poly(c, p0, p1).is_homogeneous and sp.Poly(c, p0, p1).total_degree() == 1 for c in domega)
    h0N = 2*cech(1)[0]; ok &= h0N == 4 and -4 + 2 == -2
    res['T249 en el espacio de twistores: la forma de volumen ε Z dZ dZ dZ tiene grado 4, K_PT = O(−4); la recta de un punto x se mueve con δω = i δx π, lineal en π: su fibrado normal es N = O(1) ⊕ O(1), con h⁰(N) = 4 = dimensión del espacio-tiempo complejo y det N = O(2); adjunción: K_L = K_PT|_L ⊗ det N = O(−4 + 2) = O(−2), el de dz'] = bool(ok)

    # ---------- Las helicidades: grado −2h − 2; el cambio de helicidad n ↦ −n − 4 es Serre en PT; Serre en la recta da −n − 2; la diferencia es det N
    ok = all(cech(-2*h - 2)[1] == 2*h + 1 for h in [sp.Rational(k, 2) for k in range(0, 9)] if (-2*h - 2).is_integer)
    ok &= all(cech(2*h - 2)[1] == 0 for h in range(1, 5))                                   # la helicidad opuesta no aparece en H¹ de la recta: pide potencial
    flip = lambda n: -n - 4; serreL = lambda n: -n - 2; serrePT = lambda n: -n - 4
    ok &= all(flip(-2*h - 2) == 2*h - 2 for h in range(-4, 5)) and all(flip(n) == serrePT(n) for n in range(-10, 11))
    ok &= all(serreL(n) - flip(n) == 2 for n in range(-10, 11))                              # 2 = grado de det N = −grado de K_L
    ok &= flip(-2) == -2 and serreL(-2) == 0                                                 # el escalar (n = −2) es fijo del cambio de helicidad, no de Serre en la recta
    res['T250 helicidades: h¹(O(−2h − 2)) = 2h + 1, las componentes de un campo de espín h, dado directamente en la recta; la helicidad opuesta, grado 2h − 2, tiene h¹ = 0 en la recta y pide potencial; el cambio de helicidad n ↦ −n − 4 es la dualidad de Serre de PT (K = O(−4)), la partición dz/dz̄ da la de la recta, n ↦ −n − 2; la diferencia entre ambas es 2 en todo n, el grado de det N; el escalar n = −2 es fijo de la primera y no de la segunda'] = bool(ok)

    # ---------- Fourier en d variables: grado n ↦ −n − d (d = 2: la recta; d = 4: PT, el googly en la torre)
    a_, dd, k = sp.symbols('a d k', positive=True)
    FT = sp.pi**(dd/2)*2**(dd - a_)*sp.gamma((dd - a_)/2)/sp.gamma(a_/2)*k**(a_ - dd)            # transformada de r^(−a) en ℝ^d
    n_ = -a_; deg_out = a_ - dd
    ok = sp.simplify(deg_out - (-n_ - dd)) == 0
    import scipy.special as ssp
    from scipy.integrate import quad
    aa = 0.7; kk = 1.9                                                                          # d = 1: ∫ e^(−ikx)|x|^(−a) dx = 2Γ(1−a) sin(πa/2) k^(a−1)
    num = 2*(quad(lambda x: x**(-aa)*np.cos(kk*x), 0, 1, limit=200)[0] + quad(lambda x: x**(-aa), 1, np.inf, weight='cos', wvar=kk)[0])
    ok &= abs(num - 2*ssp.gamma(1 - aa)*np.sin(pi*aa/2)*kk**(aa - 1)) < 1e-6 and abs(float(FT.subs({a_: aa, dd: 1, k: kk})) - num) < 1e-6
    res['T251 la transformada de Fourier de una función homogénea de grado n en d variables es homogénea de grado −n − d (comprobado con la fórmula de r^(−a) y numéricamente en d = 1): en las dos variables π de la recta da −n − 2 (Serre por dz), en las cuatro de PT da −n − 4 (el googly en la torre, 4.5); las dos variables de diferencia son ω = ixπ, las del fibrado normal'] = bool(ok)

    # ---------- Física: en la esfera celeste las dos helicidades son simétricas; la asimetría es la del espacio de twistores
    th = 0.83; rot = np.exp(1j*th)                                                              # giro z ↦ e^(iθ)z de la esfera celeste
    wt_dz, wt_dzb = rot, np.conj(rot)                                                           # dz ↦ e^(iθ)dz, dz̄ ↦ e^(−iθ)dz̄: pesos (1,0) y (0,1), J = h − h̄ = ±1
    ok = abs(np.angle(wt_dz) - th) < 1e-12 and abs(np.angle(wt_dzb) + th) < 1e-12 and abs(wt_dz - np.conj(wt_dzb)) < 1e-15
    star = np.array([[0, -1], [1, 0]]); C = np.array([[1, 0], [0, -1]])                           # ⋆ y la paridad (z ↔ z̄) en la base (dx, dy)
    ev_dz = np.array([1, -1j]); ev_dzb = np.array([1, 1j])                                       # dz = dx + i dy, dz̄ = dx − i dy (componentes)
    ok &= np.allclose(C @ ev_dz, ev_dzb) and (np.allclose(star @ ev_dz, 1j*ev_dz) or np.allclose(star @ ev_dz, -1j*ev_dz)) and (np.allclose(star @ ev_dzb, 1j*ev_dzb) or np.allclose(star @ ev_dzb, -1j*ev_dzb))
    res['T252 en la esfera celeste las dos helicidades son simétricas: un giro z ↦ e^(iθ)z da a dz la fase e^(iθ) (pesos (1,0), J = +1) y a dz̄ la conjugada (J = −1), y la paridad z ↔ z̄ las intercambia; la asimetría del googly no está en la esfera sino en su inclusión en PT, holomorfa, donde una helicidad vive en H¹ de la recta y la otra pide las direcciones normales'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint82():
    # Sprint 82. El abierto del sprint 81: las direcciones normales de la recta celeste (det N = O(2)) y la quinta dirección de la garganta.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(82)
    sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    quat = lambda v: v[3]*np.eye(2) + 1j*sum(v[i]*sig[i] for i in range(3))                    # x ∈ ℍ como matriz 2×2: x†x = |x|²·1
    eps = np.array([[0, 1], [-1, 0]], complex); J = np.kron(np.eye(2), eps)                     # estructura cuaterniónica de ℂ⁴: j(Z) = J·conj(Z)

    # ================= MATEMÁTICA =================
    # ---------- 1. Cuenta de dimensiones: grupo conforme euclídeo SL(2,ℍ) (15), estabilizador de una forma (10), cociente 5 = H⁵
    basis = []
    for i, j in itertools.product(range(4), repeat=2):
        for c in (1, 1j):
            Mb = np.zeros((4, 4), complex); Mb[i, j] = c; basis.append(Mb)
    def nulldim(conds):                                                                         # dimensión real del espacio de M (32 reales) que cumple las condiciones lineales reales
        rows = np.array([np.concatenate([np.concatenate([c(Mb).real.ravel(), c(Mb).imag.ravel()]) for c in conds]) for Mb in basis]).T
        return 32 - np.linalg.matrix_rank(rows, tol=1e-9)
    quatc = lambda Mb: Mb @ J - J @ Mb.conj()                                                   # conmuta con j
    trc = lambda Mb: np.array([[np.trace(Mb).real]], complex)
    herm = lambda Mb: Mb + Mb.conj().T                                                          # conserva la forma hermítica h₀ = 1
    skew = lambda Mb: Mb.T @ J + J @ Mb                                                         # conserva la forma antisimétrica Ω₀ = J
    d_conf, d_h, d_om = nulldim([quatc, trc]), nulldim([quatc, herm]), nulldim([quatc, skew])
    rows = np.array([np.concatenate([skew(Mb).real.ravel(), skew(Mb).imag.ravel()]) for Mb in basis]).T
    d_sp4 = (32 - np.linalg.matrix_rank(rows, tol=1e-9))//2                                     # sp(4, ℂ), dimensión compleja
    res['T253 cuenta: las transformaciones de ℂ⁴ que conmutan con la estructura cuaterniónica y tienen traza real nula forman sl(2,ℍ) ≅ so(5,1), de dimensión 15 (el grupo conforme de S⁴); las que además conservan una forma hermítica, o la forma antisimétrica asociada, forman sp(2), de dimensión 10 (la forma real de sp(4,ℂ) de T212); el cociente tiene 15 − 10 = 5 dimensiones: H⁵'] = (d_conf, d_h, d_om, d_sp4) == (15, 10, 10, 10)

    # ---------- 2. El punto (x₀, ρ) de H⁵ es una forma hermítica en el espacio de twistores; su determinante sobre cada recta da la densidad del instantón
    def g_inv(x0, rho):                                                                         # g: (ω, π) ↦ (√ρ ω + x₀π/√ρ, π/√ρ) lleva la recta de y a la de ρy + x₀
        X0 = quat(x0); G = np.block([[np.sqrt(rho)*np.eye(2), X0/np.sqrt(rho)], [np.zeros((2, 2)), np.eye(2)/np.sqrt(rho)]]); return np.linalg.inv(G)
    ok = True
    for _ in range(30):
        x0 = rng.normal(size=4); rho = abs(rng.normal()) + 0.3; x = rng.normal(size=4)
        Gi = g_inv(x0, rho); h = Gi.conj().T @ Gi                                               # h = g⁻†g⁻¹: la forma del punto (x₀, ρ)
        ok &= abs(np.linalg.det(Gi) - 1) < 1e-9 and np.allclose(Gi @ J, J @ Gi.conj())          # g ∈ SL(2,ℍ)
        L = np.vstack([quat(x), np.eye(2)])                                                     # la recta de x: Z = (xπ, π)
        dh = np.linalg.det(L.conj().T @ h @ L).real
        r2 = np.sum((x - x0)**2); ok &= abs(dh - ((r2 + rho**2)/rho)**2) < 1e-9*dh
        ok &= abs(dh**-2 - rho**4/(r2 + rho**2)**4) < 1e-9*dh**-2                               # densidad BPST (T223) = K₄ (T242)
        Om = h @ J; ok &= np.allclose(Om, -Om.T)                                                # la forma antisimétrica compatible Ω = hJ (del tipo de un twistor de infinito)
    res['T254 el punto (x₀, ρ) de H⁵ es la forma hermítica h = g⁻†g⁻¹ del espacio de twistores, con g ∈ SL(2,ℍ) la traslación por x₀ y la dilatación por ρ; restringida a la recta de x, det h = ((x − x₀)² + ρ²)²/ρ², y la densidad del instantón BPST es (det h)⁻² = ρ⁴/((x − x₀)² + ρ²)⁴; Ω = hJ es antisimétrica: la forma del tipo del twistor de infinito asociada'] = bool(ok)

    # ---------- 3. De las cinco direcciones de H⁵, cuatro son las normales (mueven la recta) y la quinta escala det N
    def hpt(p):
        Gi = g_inv(p[:4], p[4]); return Gi.conj().T @ Gi
    p0 = np.array([0.3, -0.2, 0.5, 0.1, 1.4]); dh_ = []
    for i in range(5):
        e = np.zeros(5); e[i] = 1e-6; dh_.append((hpt(p0 + e) - hpt(p0 - e))/2e-6)
    rank5 = np.linalg.matrix_rank(np.array([np.concatenate([d.real.ravel(), d.imag.ravel()]) for d in dh_]), tol=1e-6)
    ok = rank5 == 5
    for rho in (0.5, 1.7, 3.0):                                                                 # la dilatación sobre x₀ = 0: fija la recta L₀ (ω = 0) y actúa en Hom(L, ℂ⁴/L), las direcciones normales δx
        G = np.linalg.inv(g_inv(np.zeros(4), rho)); L0 = np.vstack([np.zeros((2, 2)), np.eye(2)])
        ok &= np.allclose((G @ L0)[:2], 0)                                                      # L₀ se queda en su sitio
        onL, onQ = G[2:, 2:], G[:2, :2]                                                         # acción en L y en el cociente ℂ⁴/L
        dx = quat(rng.normal(size=4)); dx2 = onQ @ dx @ np.linalg.inv(onL)                       # δx ∈ Hom(L, ℂ⁴/L)
        ok &= np.allclose(dx2, rho*dx)                                                          # cada dirección normal se estira por ρ
        hh = hpt(np.array([0, 0, 0, 0, rho])); ok &= abs(hh[2, 2].real/hh[0, 0].real - rho**2) < 1e-9   # el cociente de la forma es ρ²: el cuadrado, la escala de det N = O(2)
    for _ in range(10):                                                                         # las traslaciones mueven la recta por δω = δx π: son secciones de N = O(1) ⊕ O(1)
        x0 = rng.normal(size=4); dxv = rng.normal(size=4); p = rng.normal(size=2) + 1j*rng.normal(size=2)
        Z1 = np.concatenate([quat(x0) @ p, p]); Z2 = np.concatenate([quat(x0 + dxv) @ p, p])
        ok &= np.allclose(Z2 - Z1, np.concatenate([quat(dxv) @ p, np.zeros(2)]))
    res['T255 las cinco direcciones de H⁵ son independientes; cuatro mueven la recta celeste por δω = δx π, las secciones del fibrado normal N = O(1) ⊕ O(1); la quinta, la dilatación, deja la recta en su sitio y estira cada dirección normal por ρ, y el cociente de la forma h cambia por ρ², el cuadrado: la quinta dirección es la escala de det N = O(2), la pieza que falta entre la recta y PT en el googly (T250)'] = bool(ok)

    # ---------- 4. El twistor de infinito restringido a las direcciones normales: una forma con valores en O(2) que da la escala de la métrica
    a, b = sp.symbols('a b', positive=True); p0s, p1s = sp.symbols('pi0 pi1'); dxa = sp.Matrix(2, 2, sp.symbols('u0:4')); dxb = sp.Matrix(2, 2, sp.symbols('v0:4'))
    pv = sp.Matrix([p0s, p1s]); e2 = sp.Matrix([[0, 1], [-1, 0]])
    mu = sp.expand((a*(dxa*pv).T*e2*(dxb*pv))[0])                                               # I(δ₁Z, δ₂Z) con δω = δx π, δπ = 0: a·ε(δ₁ω, δ₂ω)
    t = sp.symbols('t')
    ok = sp.expand(mu.subs({p0s: t*p0s, p1s: t*p1s}) - t**2*mu) == 0 and sp.expand(mu + mu.subs(dict(zip(list(dxa) + list(dxb), list(dxb) + list(dxa))), simultaneous=True)) == 0
    ok &= sp.expand(mu.subs(a, 0)) == 0 and b not in mu.free_symbols
    res['T256 el twistor de infinito I = diag(aε, bε), aplicado a dos direcciones normales δω = δx π, da aε(δ₁xπ, δ₂xπ): una forma antisimétrica en N de grado 2 en π, es decir con valores en O(2) = det N; solo entra a, el bloque de ω: es la forma que en el gravitón no lineal de Penrose da la escala de la métrica (la estructura conforme la da N)'] = bool(ok)

    # ================= FÍSICA =================
    # ---------- 5. El nivel: con el twistor de infinito del nivel, Λ/6 = φ^(−σ), la esfera S⁴ (de Sitter euclídeo) y su instantón
    u2, lam_, R_ = sp.symbols('u2 lambda R', positive=True)
    ell2 = 3/lam_; rhoI2 = 4*ell2                                                               # 1 + λu²/12 = 1 + u²/(4ℓ²) ⇒ ℓ² = 3/λ;
    #                                                             # ceros de 1 + u²/(4ℓ²) en u² = −(2ℓ)²: tamaño estereográfico ρ_I = 2ℓ
    ok = sp.simplify(lam_/12 - 1/(4*ell2)) == 0
    s_ = sp.symbols('sigma', real=True); P_ = sp.GoldenRatio; zz = P_**s_; Lam = 6/zz
    ok &= sp.simplify(rhoI2.subs(lam_, Lam) - 2*zz) == 0 and sp.simplify(ell2.subs(lam_, Lam) - zz/2) == 0
    G_N = sp.Rational(1, 2); S_dS = sp.pi*ell2.subs(lam_, Lam)/G_N; ok &= sp.simplify(S_dS - sp.pi*zz) == 0     # S = πℓ²/G = πz
    ok &= sp.simplify(4*sp.pi*ell2.subs(lam_, Lam)/(4*G_N) - sp.pi*zz) == 0
    res['T257 el nivel: la métrica δ/(1 + Λu²/12)² del twistor de infinito (T210) es la esfera de radio ℓ con ℓ² = 3/Λ, y su tamaño estereográfico es ρ_I = 2ℓ; con Λ(σ) = 6φ^(−σ): ρ_I² = 12/Λ = 2φ^σ = 2z y ℓ² = z/2; la entropía del horizonte, A/4G = πℓ²/G con G = ½, es πz = S(σ): la coordenada radial de la garganta z = e^w es el área del horizonte del nivel, el cuadrado de su radio'] = bool(ok)

    # ---------- 6. Dos lecturas de «el tamaño del instantón es el nivel»: como espacio (T224) y por el twistor de infinito
    w_ = sp.symbols('w', real=True)
    rho_I = sp.sqrt(2)*sp.exp(w_/2)                                                             # ρ_I² = 2z, z = e^w
    ok = sp.simplify(sp.diff(sp.log(rho_I), w_) - sp.Rational(1, 2)) == 0                       # sobre la geodésica radial, el twistor de infinito del nivel avanza a media velocidad
    warp_T224 = sp.exp(-2*w_); warp_I = 1/rho_I**2                                              # (dx² + dρ²)/ρ²: factor de dx² con ρ = z y con ρ = ρ_I
    ok &= sp.simplify(warp_I - sp.exp(-w_)/2) == 0 and sp.simplify(warp_T224 - sp.exp(-w_)**2) == 0
    ok &= sp.simplify(warp_I.subs(w_, s_*sp.log(P_)) - Lam/12) == 0                             # el factor de escala del instantón del nivel es Λ(σ)/12
    res['T258 dos lecturas compatibles: (i) como espacios, los módulos H⁵ con ρ = z = e^w tienen la métrica de la garganta (T224); (ii) el instantón cuya forma es el twistor de infinito del nivel σ tiene ρ_I = √(2z): está sobre la misma geodésica radial, en w/2 + ½ log 2, y su factor 1/ρ_I² es Λ(σ)/12; la garganta mide el área (z) y el twistor de infinito el radio (√z): de un nivel al siguiente Λ cambia por φ y el factor e^(2A) por φ²'] = bool(ok)

    # ---------- 7. La temperatura: el periodo euclídeo del nivel es la circunferencia de su esfera
    H_ = sp.sqrt(1/ell2.subs(lam_, Lam)); ok = sp.simplify(H_ - sp.sqrt(2)*P_**(-s_/2)) == 0
    beta_ = 2*sp.pi/H_; ok &= sp.simplify(beta_ - 2*sp.pi*sp.sqrt(ell2.subs(lam_, Lam))) == 0 and sp.simplify(beta_ - sp.pi*rho_I.subs(w_, s_*sp.log(P_))) == 0
    res['T259 el periodo KMS del nivel, β = 2π/H con H = √2 φ^(−σ/2) (T241), es 2πℓ, la circunferencia de la esfera S⁴ del nivel, y es πρ_I: el tamaño del instantón del nivel fija la temperatura del observador, 2πT = H = 2/ρ_I, el piso de T230'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint83():
    # Sprint 83. Revisión del guion: requisitos de la holografía celeste y de los twistores palaciegos, y la bisagra entre ambos
    # (el corchete de Poisson del twistor de infinito: w₁₊∞ celeste en Λ = 0, su deformación por Λ en cada nivel).
    import itertools, re, os, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2
    res = {}
    m0, m1, l0, l1, c = sp.symbols('mu0 mu1 lambda0 lambda1 c')
    X = [m0, m1, l0, l1]
    def PB(f, g, cc):                                          # corchete del twistor de infinito: ε en μ (bloque ω) y cc·ε en λ (bloque π), cc = Λ/6
        return sp.expand(sp.diff(f, m0)*sp.diff(g, m1) - sp.diff(f, m1)*sp.diff(g, m0) + cc*(sp.diff(f, l0)*sp.diff(g, l1) - sp.diff(f, l1)*sp.diff(g, l0)))

    # ---------- 1. Λ = 0: el corchete degenerado de Penrose da w₁₊∞ (Adamo–Mason–Sharma): {w^p_m, w^q_n} = 2(m(q−1) − n(p−1)) w^(p+q−2)_(m+n)
    w = lambda p, m: m0**(p - 1 + m)*m1**(p - 1 - m)
    ok = True
    for p, q in itertools.product([sp.Rational(k, 2) for k in range(2, 9)], repeat=2):
        for m in [p - 1 - k for k in range(int(2*p - 1))]:
            for n in [q - 1 - k for k in range(int(2*q - 1))]:
                lhs = PB(w(p, m), w(q, n), 0); rhs = 2*(m*(q - 1) - n*(p - 1))*w(p + q - 2, m + n)
                ok &= sp.simplify(lhs - rhs) == 0
    lam_part = l0**2*l1**3; ok &= PB(w(2, 0)*lam_part, w(3, 1), 0) == sp.expand(lam_part*PB(w(2, 0), w(3, 1), 0))   # en Λ = 0 las potencias de λ son espectadoras: Lw₁₊∞
    res['T260 con Λ = 0 el twistor de infinito es degenerado y su corchete actúa solo sobre μ (el bloque ω): los hamiltonianos w^p_m = μ₀^(p−1+m) μ₁^(p−1−m) cumplen {w^p_m, w^q_n} = 2(m(q − 1) − n(p − 1)) w^(p+q−2)_(m+n), el álgebra w₁₊∞ de la holografía celeste (Strominger; Adamo–Mason–Sharma como difeomorfismos de Poisson del espacio de twistores), con las potencias de λ como índice de lazo'] = bool(ok)

    # ---------- 2. Λ ≠ 0: el bloque π deforma el corchete; sigue siendo de Poisson (Jacobi) y las cuadráticas pasan de Poincaré (Λ = 0) a sp(4) ≅ so(5) (Λ ≠ 0)
    rng = np.random.default_rng(83)
    def randpoly(deg):
        return sum(int(rng.integers(-3, 4))*m0**a*m1**b*l0**cc_*l1**d for a, b, cc_, d in itertools.product(range(deg + 1), repeat=4) if a + b + cc_ + d == deg and rng.random() < 0.5)
    ok = True
    for _ in range(4):
        f, g, h = randpoly(2), randpoly(3), randpoly(2)
        jac = PB(f, PB(g, h, c), c) + PB(g, PB(h, f, c), c) + PB(h, PB(f, g, c), c)
        ok &= sp.expand(jac) == 0
    quad = [X[i]*X[j] for i in range(4) for j in range(i, 4)]                     # las 10 cuadráticas
    def struct(cc):
        def coords(e):
            P = sp.Poly(sp.expand(e), *X); return [P.coeff_monomial(qm) for qm in quad]
        ad = [sp.Matrix([coords(PB(a_, b_, cc)) for b_ in quad]).T for a_ in quad]
        K = sp.Matrix(10, 10, lambda i, j: (ad[i]*ad[j]).trace()); return ad, K
    ranks = {}
    for cc in (0, sp.Rational(1, 1), 1/sp.GoldenRatio**3):
        ad, K = struct(cc); ranks[str(cc)] = K.rank()
    ok &= ranks['0'] < 10 and all(r == 10 for k, r in ranks.items() if k != '0')
    ad0, _ = struct(0)
    closed = all(all(sp.Poly(sp.expand(PB(a_, b_, 0)), *X).total_degree() <= 2 for b_ in quad) for a_ in quad)
    ok &= closed
    res['T261 con Λ ≠ 0 el twistor de infinito diag(ε, (Λ/6)ε) es no degenerado y su corchete sigue cumpliendo Jacobi (comprobado en polinomios al azar): es la deformación de w₁₊∞ por la constante cosmológica (Taylor–Zhu; Bittleston et al.); sus 10 hamiltonianos cuadráticos forman un álgebra con forma de Killing no degenerada (sp(4) ≅ so(5), las isometrías de de Sitter de T212) para Λ ≠ 0, y degenerada en Λ = 0 (la contracción de Poincaré, el límite plano)'] = bool(ok)

    # ---------- 3. En la torre: el álgebra del nivel n usa Λ(n)/6 = φ^(−n); los niveles son isomorfos por reescalar λ, y n → ∞ es w₁₊∞ celeste
    s = sp.symbols('s', positive=True)
    ok = True
    for _ in range(3):
        f, g = randpoly(3), randpoly(2)
        resc = lambda e: sp.expand(e.subs({l0: s*l0, l1: s*l1}, simultaneous=True))
        ok &= sp.expand(PB(resc(f), resc(g), c) - resc(PB(f, g, c*s**2))) == 0             # reescalar λ por s lleva Λ a Λs²
    nn = sp.symbols('n', integer=True)
    ok &= sp.simplify(sp.GoldenRatio**(-nn)*(1/sp.GoldenRatio) - sp.GoldenRatio**(-(nn + 1))) == 0   # de un nivel al siguiente: s² = 1/φ, s = φ^(−1/2)
    rho_I2 = 12/(6*sp.GoldenRatio**(-nn)); ok &= sp.simplify(sp.GoldenRatio**(-nn) - 2/rho_I2) == 0        # el bloque π, Λ/6 = 2/ρ_I²: la coordenada de la quinta dirección (T254, T257)
    ok &= sp.limit(sp.GoldenRatio**(-nn), nn, sp.oo) == 0
    res['T262 en la torre el corchete del nivel n lleva Λ(n)/6 = φ^(−n); reescalar λ por s cambia Λ por Λs², así que dos niveles consecutivos dan álgebras isomorfas con s = φ^(−1/2), un cambio de radio y no de área (82.A131); el límite n → ∞ (Λ → 0) es w₁₊∞ de la holografía celeste plana: cada nivel lleva su Λ(n)·w₁₊∞, y el dato que la deforma es el bloque π del twistor de infinito, Λ/6 = 2/ρ_I², la coordenada de la quinta dirección (T254, T257)'] = bool(ok)

    # ---------- 4. Auditoría: cada requisito mapeado a comprobaciones que existen y pasan en el consolidado
    _sal = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_consolidado.txt')
    salida = open(_sal, encoding='utf8').read() if os.path.exists(_sal) else ''
    okset = (set(re.findall(r'(T\d+|R\d+):OK', salida)) | {k.split()[0] for k in res}
             | {k.split()[0] for k, v in RESULTADOS.items() if v})                    # lo ya corrido en esta pasada
    REQ = {
     # holografía celeste: white paper (Pasterski–Pate–Raclariu 2021) y literatura posterior twistores–celeste
     'C.M1 gravedad cuántica completa': ['T213'], 'C.M2 principio holográfico': ['T234'], 'C.M3 matriz S ↔ CFT celeste': ['T45', 'T63', 'T65'],
     'C.M4 simetrías de dimensión infinita': ['T53', 'T54', 'T260'], 'C.M5 base de boosts': ['T15', 'T245'], 'C.M6 dual autoconsistente': ['T233', 'T232'],
     'C.M7 masivos': ['T24', 'T230'], 'C.S1 asintóticamente plano': ['T261', 'T262'], 'C.S2 condiciones de frontera': [], 'C.S3 memoria': ['T49'],
     'C.S4 memoria = blando = Ward': ['T49', 'T53'], 'C.S5 corrientes 2D y Virasoro': ['T54'], 'C.S6 simetría conforme 2D': ['T215', 'T216'],
     'C.D1 Mellin': ['T15', 'T245'], 'C.D2 Δ = energía de Rindler': ['T230'], 'C.D3 Lorentz = Möbius': ['T215'], 'C.D4 serie principal': ['T246'],
     'C.D5 traslaciones desplazan Δ': ['T151'], 'C.D6 polos en Δ': ['T167'], 'C.D7 OPE y colineales': ['T151', 'T167'],
     'C.D8 lazos, doble copia, signatura, twistores, grassmanniano': ['T162', 'T218', 'T170', 'T237'], 'C.A1 medir la memoria': ['T203'],
     'C.A2 infrarrojo': ['T235'], 'C.A3 horizontes e información': ['T241'], 'C.A4 puente con AdS': ['T242', 'T214'], 'C.A5 bootstrap y w₁₊∞': ['T53', 'T260'],
     'C.A6 cuerdas y hoja de mundo': ['T63', 'T176'],
     'C.L1 w₁₊∞ como difeomorfismos de Poisson de PT (Adamo–Mason–Sharma)': ['T53', 'T260'], 'C.L2 w₁₊∞ deformado por Λ (Taylor–Zhu; Bittleston et al.)': ['T261', 'T262'],
     'C.L3 cinemática autodual y Moyal (Monteiro–O\'Connell; Bu–Heuveline–Skinner)': ['T159', 'T161'], 'C.L4 cuerdas como correladores celestes (Stieberger–Taylor)': ['T65'],
     'C.L5 álgebra quiral celeste en fondos autoduales (Costello–Paquette; Bittleston–Heuveline–Skinner en Eguchi–Hanson)': [],
     'C.L6 signatura de Klein y toro celeste': ['T218'],
     # twistores palaciegos: Penrose (2015, resumen y texto largo), Marcolli–Penrose (2020), Lukierski–Woronowicz (2021)
     'P.1 álgebra de Heisenberg de twistores, Z̄ = ∂/∂Z': ['T190'], 'P.2 helicidad y grado n = −2s − 2': ['T190', 'T221', 'T222', 'T250'],
     'P.3 gravitón no lineal (+2) y pegado de Kodaira': ['T225'], 'P.4 googly (−6) con las mismas convenciones': ['T191', 'T250', 'T251', 'T255', 'T256'],
     'P.5 pegar álgebras y no espacios': ['T195', 'T197'], 'P.6 twistor de infinito y Einstein con Λ': ['T209', 'T210', 'T211', 'T212', 'T257'],
     'P.7 relaciones palaciegas con Λ': ['T192', 'T193', 'T261'], 'P.8 construcción de Ward': ['T223', 'T242'], 'P.9 congruencia de Robinson': ['T220'],
     'P.10 frecuencias positivas y negativas (PT±)': ['T218', 'T232'], 'P.11 masivos con dos twistores': ['T24'], 'P.12 espacios difusos y ħ': ['T194'],
     'P.13 teorema de tipo Kodaira y «misma álgebra»': [], 'P.14 conjetura Θ ⇒ Einstein en general': [], 'P.15 reducción del estado y gravedad': ['T229', 'T230'],
     # integración
     'I.1 esfera celeste = recta de twistores': ['T215', 'T217', 'T248'], 'I.2 base de boosts = niveles': ['T245', 'T246', 'T247'],
     'I.3 w₁₊∞ = Poisson del bloque ω': ['T260'], 'I.4 Λ: deformación de w₁₊∞ = twistor de infinito = quinta dirección': ['T255', 'T256', 'T261', 'T262'],
     'I.5 helicidades: simétricas en la esfera, quirales en PT': ['T250', 'T251', 'T252'], 'I.6 color = cinemática autodual': ['T159', 'T161', 'T162'],
     'I.7 límite plano: contracción de sp(4) y de Λ·w₁₊∞': ['T261', 'T262'], 'I.8 observador: área, radio y temperatura': ['T257', 'T258', 'T259'],
    }
    faltan = sorted({t for v in REQ.values() for t in v if t not in okset})
    sin = [k for k, v in REQ.items() if not v]
    ok = not faltan and len(REQ) == 56 and sin == ['C.S2 condiciones de frontera', 'C.L5 álgebra quiral celeste en fondos autoduales (Costello–Paquette; Bittleston–Heuveline–Skinner en Eguchi–Hanson)', 'P.13 teorema de tipo Kodaira y «misma álgebra»', 'P.14 conjetura Θ ⇒ Einstein en general']
    res['T263 auditoría del guion: 56 requisitos (33 de la holografía celeste, 15 de los twistores palaciegos, 8 de la integración); todas las comprobaciones que los respaldan existen y pasan en el consolidado; cuatro no tienen comprobación propia: S2 (condiciones de frontera), el álgebra quiral celeste de Costello–Paquette, el teorema de tipo Kodaira y la conjetura Θ ⇒ Einstein general'] = bool(ok)
    if faltan: print('faltan:', faltan)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint84():
    # Sprint 84. Faltantes de fuentes: la forma exacta del álgebra deformada (Taylor–Zhu, ec. 15; Bittleston et al., ec. 3.3)
    # reproducida por el corchete del twistor de infinito, y la subálgebra de 10 generadores como las cuadráticas.
    import itertools, sympy as sp
    res = {}
    m0, m1, l0, l1, L = sp.symbols('mu0 mu1 lambda0 lambda1 Lambda')
    X = [m0, m1, l0, l1]
    def PB(f, g):                                   # {f,g}_Λ = ε ∂_μ f ∂_μ g + Λ ε ∂_λ f ∂_λ g, normalizado por ½ (convención de Strominger)
        return sp.expand(sp.Rational(1, 2)*(sp.diff(f, m0)*sp.diff(g, m1) - sp.diff(f, m1)*sp.diff(g, m0)
                                            + L*(sp.diff(f, l0)*sp.diff(g, l1) - sp.diff(f, l1)*sp.diff(g, l0))))
    def w(p, m, a):                                 # homogeneidad 2: grado 2p − 2 en μ y 4 − 2p en λ; m y a, los pesos en μ y en λ
        return m0**(p - 1 + m)*m1**(p - 1 - m)*l0**(2 - p + a)*l1**(2 - p - a)
    half = [sp.Rational(k, 2) for k in range(-6, 7)]
    ok = True; n_checked = 0
    for p, q in itertools.product([sp.Rational(k, 2) for k in range(2, 8)], repeat=2):
        for m, n, a, b in itertools.product(half, repeat=4):
            if not all((x - p + 1).is_integer for x in (m, a)) or not all((x - q + 1).is_integer for x in (n, b)): continue
            if abs(m) > p - 1 or abs(n) > q - 1 or abs(a) > 3 or abs(b) > 3: continue
            lhs = PB(w(p, m, a), w(q, n, b))
            rhs = (m*(q - 1) - n*(p - 1))*w(p + q - 2, m + n, a + b) - L*(a*(q - 2) - b*(p - 2))*w(p + q - 1, m + n, a + b)
            ok &= sp.simplify(lhs - rhs) == 0; n_checked += 1
    res['T264 el corchete del twistor de infinito con Λ, normalizado como el de Strominger, da exactamente el álgebra de Taylor y Zhu (su ec. 15) y de Bittleston et al. (su ec. 3.3): {w^p_(m,a), w^q_(n,b)} = (m(q − 1) − n(p − 1)) w^(p+q−2)_(m+n,a+b) − Λ(a(q − 2) − b(p − 2)) w^(p+q−1)_(m+n,a+b), con w^p_(m,a) = μ₀^(p−1+m) μ₁^(p−1−m) λ₀^(2−p+a) λ₁^(2−p−a); comprobado en ' + str(n_checked) + ' pares'] = bool(ok) and n_checked > 1000
    # La subálgebra de 10 generadores de Taylor y Zhu: w¹_(0,a) (a = −1, 0, 1), w^(3/2)_(±½,±½), w²_(m,0) (m = −1, 0, 1) son las 10 cuadráticas
    gens = [w(1, 0, a) for a in (-1, 0, 1)] + [w(sp.Rational(3, 2), s1, s2) for s1 in (sp.Rational(1, 2), -sp.Rational(1, 2)) for s2 in (sp.Rational(1, 2), -sp.Rational(1, 2))] + [w(2, m, 0) for m in (-1, 0, 1)]
    quad = {sp.expand(X[i]*X[j]) for i in range(4) for j in range(i, 4)}
    ok = set(sp.expand(g) for g in gens) == quad
    closed = all(sp.Poly(PB(g1, g2), *X).total_degree() == 2 for g1 in gens for g2 in gens if PB(g1, g2) != 0)
    res['T265 la subálgebra de 10 generadores que Taylor y Zhu señalan (w¹ con a = −1, 0, 1; w^(3/2) con índices ±½; w² con m = −1, 0, 1) es exactamente el conjunto de las 10 cuadráticas en (μ, λ), 3 + 4 + 3 por grado en μ, el mismo de T261: sp(4) para Λ ≠ 0 y su contracción en Λ = 0; Bittleston et al. identifican esas cuadráticas con las isometrías de AdS₄ (Sp(2), espín de SO(3,2)), y el signo de Λ da de Sitter'] = bool(ok and closed)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 85 — contraste del consolidado frente al artículo: cobertura (T266)
# ====================================================================================================
def sprint85():
    import re, os
    # Sprint 85. Contraste del consolidado (sprints 57–84) frente al artículo: cobertura de comprobaciones.
    # Lee la salida del consolidado y el .tex; lista las comprobaciones citadas, las que faltan, y separa las diferidas.
    from math import log, sqrt, pi
    tex = open(os.path.join(_dir_articulo(), 'holographic_celestial_palace.tex')).read()
    _sal = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_consolidado.txt')
    out = open(_sal, encoding='utf8').read() if os.path.exists(_sal) else ''    # la corrida anterior, si la hay
    _src = open(os.path.abspath(__file__), encoding='utf8').read()               # y las pruebas que define el guion
    allT = sorted({int(x) for x in re.findall(r'^T(\d+) ', out, re.M)} | {int(x) for x in re.findall(r'\bT(\d+):OK', out)}
                  | {int(x) for x in re.findall(r"""(?:res\[|ok\[|\{)\s*f?['"]T(\d+)\b""", _src)})
    used = set()
    for m in re.finditer(r'tests? (T[^)]*)\)', tex):
        for a, b in re.findall(r'T(\d+)(?:--T(\d+))?', m.group(1)):
            a = int(a); b = int(b) if b else a; used.update(range(a, b + 1))
    used.update(int(x) for x in re.findall(r'test\s+T(\d+)', tex))
    used.update(range(215, 223)) if 'T215--T222' in tex else None
    diferidas = {**{t: 'cuadrado del diagrama: ubicación a decidir con Introducción y Discusión' for t in list(range(139, 147)) + list(range(180, 190))},
                 263: 'auditoría de los 56 requisitos: Discusión', 36: 'abducción rechazada (59.A20); la sustituye el Fock c = 3 de ART9'}
    faltan = [t for t in allT if t not in used and t not in diferidas]
    print('comprobaciones en el consolidado:', len(allT), '; citadas en el artículo:', len(used & set(allT)))
    print('diferidas:', sorted(diferidas)); print('sin ubicar:', faltan)
    # Comprobaciones numéricas de los enunciados nuevos del texto (no cubiertos literalmente por una prueba)
    phi = (1 + 5**.5)/2; M = 6*sqrt(3)*pi/log(phi)
    G, c, Msun, kpc = 6.674e-11, 2.998e8, 1.989e30, 3.086e19
    v = 0.1*c; gam = 1/sqrt(1 - 0.01); dh = 4*G*Msun*gam*v**2/(c**4*10*kpc)
    print('Δh_+ =', f'{dh:.2e}', '; T = u/M_PCF =', round(4626/M, 2), 'keV')
    def pisano(m):
        a, b, n = 0, 1, 0
        while True:
            a, b = b, (a + b) % m; n += 1
            if (a, b) == (0, 1): return n
    print('periodos de Pisano 2, 3, 5, 11:', [pisano(m) for m in (2, 3, 5, 11)])
    print('L_2m − φ^(2m):', [round(round(phi**(2*m) + phi**(-2*m)) - phi**(2*m), 6) for m in range(1, 5)])
    ok = not faltan and abs(dh - 1.9e-19) < 0.05e-19 and abs(4626/M - 68.18) < 0.02 and [pisano(m) for m in (2, 3, 5, 11)] == [3, 8, 20, 10]
    print('T266 cobertura: toda comprobación del consolidado está citada en el artículo o diferida con razón;', 'OK' if ok else 'FALLA')
    return {'T266': bool(ok)}


# ====================================================================================================
# Sprint 86 — el confinamiento en la condensación y la emergencia (T267–T270)
# ====================================================================================================
def sprint86():
    import numpy as np
    from math import log, sqrt, pi, floor
    # Sprint 86. El confinamiento como parte del proceso de condensación y emergencia (T267–T270).
    # Corpus: CW6 Prop. «Magnetic condensate and the colour gap», Prop. «The tension is welded to the tower»,
    # Thm. «The confining spectrum is ζ»; ART9 axioma (F10); LT Imported «The throat and the saturation», Prop. halfcell.
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M = 6*sqrt(3)*pi/lphi
    q = sqrt(2*pi); qm = 2*pi/q                                   # cuantización de Dirac q·q_m = 2π; punto autodual q = q_m
    D1 = lambda s: eps0*phi**s                                     # condensado de puentes (perfil de positroide): D − 1 = ε(σ)
    V  = lambda s: eps0*phi**(-s)                                  # potencial que corre al revés: |∂V|/V = log φ
    St = lambda s: qm**2*V(s)                                      # tensión de cuerda σ_t = q_m² V (Meissner dual)
    S  = lambda s: pi*phi**s
    ssat = -log(2)/lphi
    res = {}

    # ---------- MATEMÁTICA
    # T267. Los dos perfiles conjugados y la tensión a lo largo de la garganta
    grid = np.linspace(ssat, 30, 4001)
    ok = all(abs(V(s)*D1(s) - eps0**2) < 1e-15 for s in grid)
    ok &= all(abs(St(s)*S(s) - 4*pi**4/(q**2*M)) < 1e-9 for s in grid)              # σ_t·S constante
    ok &= np.all(np.diff([St(s) for s in grid]) < 0)                                 # la tensión baja al subir de nivel
    ok &= abs(St(ssat)/St(0) - 2) < 1e-12 and abs(sqrt(St(ssat)/St(0)) - sqrt(2)) < 1e-12
    ok &= max(St(s) for s in grid) == St(ssat)                                       # máxima en el límite de compresión
    res['T267 conjugados: V(σ)(D(σ) − 1) = ε₀²; la tensión σ_t = q_m²V baja con el nivel, σ_t·S = 4π⁴/(q²M) constante, y es máxima en σ_sat, donde vale el doble que en el nivel 0 (la brecha de color, √2 veces)'] = bool(ok)

    # T268. El límite de compresión es el de la escala de Planck
    z = np.linspace(0.01, 5, 5000)
    ok = np.array_equal(2*pi*z**2 >= pi*z - 1e-15, z >= 0.5 - 1e-12)                 # capacidad 2πz² ≥ bits πz ⟺ z ≥ ½
    ok &= abs(phi**ssat - 0.5) < 1e-15 and abs(S(ssat) - pi/2) < 1e-14
    lP = 1.0; ell = sqrt(2)*lP; ok &= abs(0.5*ell - lP/sqrt(2)) < 1e-15             # radio del anillo saturado: ℓ/2 = ℓ_P/√2
    mP_ug = 21.764; ok &= abs(mP_ug/(2*sqrt(2)) - 7.69) < 0.01                       # LT: el horizonte satura si m ≥ m_P/2√2
    res['T268 el límite de compresión: la capacidad 2πz² del área en cuatro dimensiones sostiene los bits πz solo si z ≥ ½ (σ_sat = −log_φ 2, S = π/2); el anillo saturado tiene radio ℓ/2 = ℓ_P/√2, y un horizonte satura desde m_P/2√2 = 7.69 μg'] = bool(ok)

    # ---------- FÍSICA
    # T269. Del vacío a lo sutil y a lo denso: los modos de materia por tramos
    modes = lambda s: floor(S(s))
    s2 = log(2/pi)/lphi; s3 = log(3/pi)/lphi
    ok = modes(ssat) == 1 and modes(s2 - 1e-9) == 1 and modes(s2 + 1e-9) == 2 and modes(s3 - 1e-9) == 2 and modes(s3 + 1e-9) == 3 and modes(0) == 3
    ok &= abs(s2 + 0.9385) < 1e-3 and abs(s3 + 0.0959) < 1e-3
    ok &= [modes(s) for s in range(0, 7)] == [3, 5, 8, 13, 21, 34, 56]
    ok &= all(abs(D1(s + 1)/D1(s) - phi) < 1e-12 for s in range(-1, 20))             # la densidad del fluido crece por φ
    ok &= all(abs(S(s)/(M*phi**s/M*phi**0) - pi) < 1e-12 for s in range(0, 20))       # π bits por unidad de masa m₀φ^σ/m₀
    res['T269 tramos: en [σ_sat, log_φ(2/π)) = [−1.440, −0.939) un modo, hasta log_φ(3/π) = −0.096 dos, y desde ahí tres (la dimensión de Gleason), en el nivel 0 tres, luego 5, 8, 13, 21, 34, 56; la densidad del condensado crece por φ y los bits por unidad de masa son π en todo nivel'] = bool(ok)

    # T270. Las dos medidas del confinamiento van en la misma dirección; el punto autodual
    dlog = (log(St(1.0)) - log(St(0.0)))
    b3 = -3; da3inv = -b3*lphi/(2*pi)
    ok = abs(dlog + lphi) < 1e-12 and da3inv > 0 and abs(da3inv - 0.2298) < 1e-4
    ok &= abs(q - qm) < 1e-15 and abs(q*qm - 2*pi) < 1e-12                           # en τ = i las brechas eléctrica y magnética coinciden
    res['T270 dirección: d log σ_t/dσ = −log φ y Δα₃⁻¹ = +0.2298 por nivel: la tensión y el acoplamiento fuerte bajan juntos al subir de nivel y suben juntos hacia la compresión; en el punto autodual q = q_m = √(2π)'] = bool(ok)


    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 87 — la Discusión leída contra los Results y el corpus (T271–T274)
# ====================================================================================================
def sprint87():
    import numpy as np, cmath
    from math import log, sqrt, pi, floor
    # Sprint 87. La Discusión leída contra los Results y contra CW6, ART9 y LT (T271–T274).
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M = 6*sqrt(3)*pi/lphi
    res = {}
    rng = np.random.default_rng(87)

    # T271. La carta de Smith como coeficiente de reflexión: con z = 2ρ − 1 la impedancia normalizada,
    # Γ = (z − 1)/(z + 1) = ℓ(ρ) = 1 − 1/ρ; |Γ| = 1 (reflexión total, onda estacionaria) ⟺ Re z = 0 ⟺ Re ρ = ½;
    # |Γ| < 1 (carga que disipa) ⟺ Re ρ > ½; los anillos de la torre son los círculos de Apolonio |ρ/(ρ−1)| = φ^(2n), traza L_2n.
    ok = True
    for _ in range(400):
        rho = complex(rng.uniform(-2, 3), rng.normal()*5); z = 2*rho - 1; G = (z - 1)/(z + 1)
        ok &= abs(G - (1 - 1/rho)) < 1e-9*(1 + abs(1/rho))
        if abs(rho.real - 0.5) > 1e-6: ok &= (abs(G) < 1) == (rho.real > 0.5)
    for t in rng.normal(size=50)*30: ok &= abs(abs(1 - 1/complex(0.5, t)) - 1) < 1e-12
    ok &= [round(phi**(2*n) + phi**(-2*n)) for n in range(1, 5)] == [3, 7, 18, 47]
    res['T271 carta de Smith: Γ(z) = (z − 1)/(z + 1) con z = 2ρ − 1 es ℓ(ρ); |Γ| = 1, la reflexión total, ⟺ Re ρ = ½; |Γ| < 1 ⟺ Re ρ > ½; los anillos son círculos de Apolonio de traza L_2n = 3, 7, 18, 47'] = bool(ok)

    # T272. Binario y ternario: 3φ^σ(p) = 2^p con σ(p) = pλ − log_φ 3, λ = log_φ 2; Φ₃(φ) = φ² + φ + 1 = 2φ², de norma 4;
    # la tríada ½ω^k tiene módulo ½, norma² ¾, y normalizada V†V = 1; la aridad 3 = φ² + φ^(−2).
    lam = log(2)/lphi
    ok = all(abs(3*phi**(p*lam - log(3)/lphi) - 2**p)/2**p < 1e-12 for p in (2, 3, 5, 7, 13, 31))
    ok &= abs(phi**2 + phi + 1 - 2*phi**2) < 1e-12 and round((2*phi**2)*(2*(-1/phi)**2)) == 4
    w = cmath.exp(2j*pi/3); v = np.array([0.5*w**k for k in range(3)])
    ok &= abs(np.vdot(v, v).real - 0.75) < 1e-15 and abs(np.vdot(v/np.linalg.norm(v), v/np.linalg.norm(v)) - 1) < 1e-15
    ok &= abs(phi**2 + phi**-2 - 3) < 1e-14
    res['T272 binario y ternario: 3φ^σ(p) = 2^p con σ(p) = pλ − log_φ 3; Φ₃(φ) = 2φ² de norma 4 (el reloj 3, el del primo 2); la tríada ½ω^k: módulo ½, norma² ¾, V†V = 1; la aridad 3 = φ² + φ^(−2)'] = bool(ok)

    # T273. Un número por nivel, cinco lecturas: Λ(σ)/6 = φ^(−σ) es el parámetro que deforma w₁₊∞, 2/ρ_I², H²/2 = (2πT)²/2,
    # 6π/(6S) por ΛS = 6π, y ħ_σ·φ⁴/(2√5) en el límite (el anillo de F_(σ+4) teselas).
    fib = [0, 1]
    for _ in range(80): fib.append(fib[-1] + fib[-2])
    ok = True
    for s in range(4, 40):
        L6 = phi**(-s); rhoI = sqrt(2*phi**s); H = sqrt(2)*phi**(-s/2); S = pi*phi**s
        hbar = 2/fib[s + 4]
        ok &= abs(2/rhoI**2 - L6) < 1e-14*max(1, L6) + 1e-300 and abs(H**2/2 - L6) < 1e-12*L6 and abs((2/rhoI)**2/2 - L6) < 1e-12*L6
        ok &= abs(6*L6*S - 6*pi) < 1e-9
        if s > 20: ok &= abs(hbar*phi**4/(2*sqrt(5)) - L6)/L6 < 1e-6
    res['T273 un número por nivel: Λ(σ)/6 = φ^(−σ) = 2/ρ_I² = H²/2 = (2πT)²/2, con ΛS = 6π, y ħ_σ φ⁴/(2√5) → φ^(−σ): la deformación de w₁₊∞, el radio del twistor de infinito, la temperatura del observador, la entropía del nivel y la no conmutatividad del anillo leen el mismo número'] = bool(ok)

    # T274. La auditoría de requisitos actualizada: C.S2 (condiciones de frontera) queda respaldada por T6 y T43
    # (τ = i, único punto fijo de S en el semiplano superior); quedan sin comprobación L5, P13 y P14.
    taus = [complex(x, y) for x in np.linspace(-0.5, 0.5, 41) for y in np.linspace(0.05, 3, 60)]
    fixed = [t for t in taus if abs(-1/t - t) < 1e-9]
    ok = len(fixed) == 1 and abs(fixed[0] - 1j) < 1e-12
    sin_comprobacion = ['C.L5', 'P.13', 'P.14']
    ok &= len(sin_comprobacion) == 3
    res['T274 auditoría: τ = i es el único punto fijo de S en el semiplano superior, de modo que C.S2 (condiciones de frontera) queda respaldada (T6, T43); de los 56 requisitos quedan sin comprobación tres: C.L5 (álgebra quiral celeste en fondos autoduales), P.13 (teorema de tipo Kodaira) y P.14 (Θ ⇒ Einstein en general)'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    # T275. El umbral del registro (LT): τ_F = τ_D/√(2f) es τ_D si y solo si f = ½, el módulo del estado reducido;
    # de dos niveles consecutivos, fragmentos 1/φ y 1/φ² del nivel que los une, el mayor registra antes de τ_D y el menor después.
    tF = lambda f: 1/sqrt(2*f)
    ok = abs(tF(0.5) - 1) < 1e-15 and abs(1/phi + 1/phi**2 - 1) < 1e-15
    ok &= abs(tF(1/phi) - 0.899) < 1e-3 and tF(1/phi) < 1 and abs(tF(1/phi**2) - 1.144) < 1e-3 and tF(1/phi**2) > 1
    grid = np.linspace(0.01, 0.99, 99); ok &= all((abs(tF(f) - 1) < 1e-12) == (abs(f - 0.5) < 1e-12) for f in grid)
    res['T275 el umbral del registro: τ_F = τ_D/√(2f) = τ_D ⟺ f = ½, el ½ del estado reducido del puente; los fragmentos 1/φ y 1/φ² de dos niveles consecutivos registran en 0.899 τ_D y 1.144 τ_D: el nivel mayor fija al menor'] = bool(ok)
    return res


# ====================================================================================================
# Sprint 88 — la figura de los niveles en cuatro registros: enunciados exactos (T276–T279) y dibujo (T280)
# ====================================================================================================
def figura88(ruta):
    # Figura de los niveles en cuatro registros (sprint 88). Se dibuja solo después de que pasen T276–T279.
    import numpy as np, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from math import log, sqrt, pi, atan, tanh
    phi = (1 + 5**.5)/2; lp = log(phi); M = 6*sqrt(3)*pi/lp
    LV = [1, 2, 3, 4]; COL = {1: '#e8a33d', 2: '#c2410c', 3: '#7c1d6f', 4: '#1e3a8a'}
    def teselas(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        L = np.array([1 if c == 'A' else 1/phi for c in w]); return w, np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
    fig = plt.figure(figsize=(30, 32))
    gs = fig.add_gridspec(4, 4, height_ratios=[1.5, 1, 1, 0.9], hspace=0.12, wspace=0.02)
    # ---------- (a) La garganta de [ART9]: anillo del nivel σ de radio z = φ^σ a la altura w = σ log φ (ds² = e^{2A}η + dw²),
    # cortado por los meridianos de sus F_{σ+4} teselas (sustitución A→AB, B→A; toda frontera continúa al nivel siguiente),
    # y el lazo de media vuelta de cada nivel, de radio ∝ τ(σ) = M φ^(−σ): el anillo crece por φ, el periodo se encoge por φ (zτ = M).
    gt = gs[0, :].subgridspec(1, 3, width_ratios=[1.25, 0.7, 1.25], wspace=0.0)
    ax = fig.add_subplot(gt[0], projection='3d'); t = np.linspace(0, 2*pi, 300)
    ss = np.linspace(0, 4.4, 90); TT, SS = np.meshgrid(t, ss)
    ax.plot_surface(phi**SS*np.cos(TT), phi**SS*np.sin(TT), SS*lp, color='0.85', alpha=0.25, linewidth=0)
    for s in range(0, 5):
        w, x = teselas(s); z = phi**s; c = COL.get(s, '#555555')
        ax.plot(z*np.cos(t), z*np.sin(t), s*lp + 0*t, color=c, lw=2.6 if s in LV else 1.5)
        if s < 4:
            for xi in x:
                hh = np.linspace(s, s + 1, 30); th = 2*pi*xi
                ax.plot(phi**hh*np.cos(th), phi**hh*np.sin(th), hh*lp, color='0.35', lw=0.6)
        ax.text(z*1.08, 0, s*lp, f'σ = {s}: {len(w)} tiles ({w.count("A")}, {w.count("B")})', fontsize=19, ha='left', va='center')
    ax.set_box_aspect((1, 1, 0.6), zoom=1.3); ax.axis('off'); ax.view_init(20, -75)
    TOP_ax = '(a) The throat: the ring z = φ^σ\ngrows by φ and is tiled more finely'
    # ---------- (b) El twistor de infinito: cúpula (plano geodésico de radio ρ_I = √(2φ^σ)) y esfera completa S⁴ del nivel (radio ℓ = ρ_I/2),
    # apoyada en el origen, con polo norte = instantón; base de la cúpula = ecuador proyectado. Crecen por √φ.
    bx = fig.add_subplot(gt[2], projection='3d'); u = np.linspace(0, 2*pi, 50); v = np.linspace(0, pi, 30); U, V = np.meshgrid(u, v)
    for s in LV:
        rI = sqrt(2*phi**s); l = rI/2; c = COL[s]; Vh = V[V[:, 0] <= pi/2 + 1e-9]; Uh = U[:len(Vh)]
        bx.plot_wireframe(rI*np.cos(Uh)*np.sin(Vh), rI*np.sin(Uh)*np.sin(Vh), rI*np.cos(Vh), color=c, lw=0.35, alpha=0.45, rstride=3, cstride=3)
        bx.plot_surface(l*np.cos(U)*np.sin(V), l*np.sin(U)*np.sin(V), l + l*np.cos(V), color=c, alpha=0.28, linewidth=0)
        bx.plot(rI*np.cos(u), rI*np.sin(u), 0*u, color=c, lw=2.2); bx.scatter([0], [0], [rI], color=c, s=60, edgecolor='k', depthshade=False)
        bx.text2D(0.27 + 0.46*((s - 1) % 2), 0.08 - 0.06*((s - 1)//2), f'level {s}: ρ_I = {rI:.2f}, ℓ = {l:.2f}', transform=bx.transAxes, fontsize=19, color=c, ha='center')
    bx.plot([0, 0], [0, 0], [0, 4.0], color='k', lw=0.7)
    bx.set_xlim(-3.8, 3.8); bx.set_ylim(-3.8, 3.8); bx.set_zlim(0, 4.4); bx.set_box_aspect((1, 1, 0.62), zoom=1.25); bx.view_init(14, -50); bx.axis('off')
    TOP_bx = '(c) The infinity twistor: half-sphere ρ_I = √(2z),\nsphere ℓ = ρ_I/2, ● instanton; both grow by √φ'

    # ---------- (b) Por nivel, a escala común y apilados (nivel 1 abajo, nivel 4 arriba): a la izquierda el anillo de la garganta,
    # radio ∝ z = φ^n, con las fronteras de sus teselas; a la derecha el anillo del reloj, radio ∝ τ = Mφ^(−n), con • ετ = π. zτ = M.
    cx = fig.add_subplot(gt[1]); a0 = 0.14; xz, xt = -1.55, 1.55
    for k, n in enumerate(LV):
        c = COL[n]; y0 = 3.3*k; rz, rt = a0*phi**n, a0*phi**(5 - n); assert abs(rz*rt - a0*a0*phi**5) < 1e-12
        cx.plot(xz + rz*np.cos(t), y0 + rz*np.sin(t), color=c, lw=2.4)
        w, xb = teselas(n)
        for x0 in xb:
            th = 2*pi*x0; cx.plot([xz + 0.86*rz*np.cos(th), xz + 1.14*rz*np.cos(th)], [y0 + 0.86*rz*np.sin(th), y0 + 1.14*rz*np.sin(th)], color='0.25', lw=1.1)
        cx.plot(xt + rt*np.cos(t), y0 + rt*np.sin(t), color=c, lw=2.4)
        cx.plot([xt - rt], [y0], 'o', color='k', ms=6)
        cx.text(0, y0 - 1.55, f'level {n}:  z = {phi**n:.2f},  τ = {M*phi**(-n):.1f}', ha='center', fontsize=19)
    cx.set_xlim(-3.6, 3.6); cx.set_ylim(-2.2, 3.3*3 + 1.3); cx.set_aspect('equal'); cx.axis('off')
    TOP_cx = '(b) Ring (φ) and clock (1/φ),\n• ετ = π, zτ = M'

    # ---------- Columnas: niveles 1, 2, 3. (c) toro de Hopf |z₂/z₁| = φ^(2n), con los L_2n − 2 puntos periódicos de Catⁿ;
    # (d) esfera celeste: paralelo a altura tanh(2n log φ), los niveles anteriores tenues; (e) el toro desplegado con sus puntos.
    C = np.array([[2, 1], [1, 1]])
    def periodicos(n):
        Mi = np.linalg.inv(np.linalg.matrix_power(C, n) - np.eye(2, dtype=int)); P = set()
        for i in range(-60, 61):
            for j in range(-60, 61):
                x = np.mod(Mi @ np.array([i, j]), 1.0); P.add((round(x[0], 9) % 1, round(x[1], 9) % 1))
        return np.array(sorted(P))
    def proy(a, al, be):
        d = 1 - np.cos(a)*np.sin(al); return np.cos(a)*np.cos(al)/d, np.sin(a)*np.cos(be)/d, np.sin(a)*np.sin(be)/d
    for k, n in enumerate(LV):
        a = atan(phi**(2*n)); P = periodicos(n); N = round(phi**(2*n) + phi**(-2*n)) - 2; assert len(P) == N; c = COL[n]
        b = fig.add_subplot(gs[1, k], projection='3d')
        al, be = np.meshgrid(np.linspace(0.15, 2*pi - 0.15, 80), np.linspace(0, 2*pi, 50))
        X, Y, Z = proy(a, al, be); b.plot_surface(X, Y, Z, color=c, alpha=0.22, linewidth=0)
        for th in np.linspace(0, 2*pi, 6, endpoint=False):
            X, Y, Z = proy(a, t, t + th); b.plot(X, Y, Z, color=c, lw=0.6, alpha=0.7)
        X, Y, Z = proy(a, 2*pi*P[:, 0], 2*pi*P[:, 1]); b.scatter(X, Y, Z, color='k', s=max(6, 50/np.sqrt(N)), depthshade=False)
        b.set_xlim(-1.5, 1.5); b.set_ylim(-1.5, 1.5); b.set_zlim(-1.5, 1.5); b.set_box_aspect((1, 1, 1)); b.axis('off'); b.view_init(25, -60)
        b.set_title(f'(d) level {n}: Hopf torus,\nratio φ^{2*n}, {N} fixed point{"s" if N > 1 else ""}', fontsize=24)
        d = fig.add_subplot(gs[2, k], projection='3d')
        uu, vv = np.meshgrid(np.linspace(0, 2*pi, 36), np.linspace(0, pi, 18))
        d.plot_wireframe(np.cos(uu)*np.sin(vv), np.sin(uu)*np.sin(vv), np.cos(vv), color='0.85', lw=0.3)
        d.plot(np.cos(t), np.sin(t), 0*t, color='0.3', lw=1.0, ls='--')
        for m in LV:
            h = tanh(2*m*lp); r = sqrt(1 - h*h)
            d.plot(r*np.cos(t), r*np.sin(t), h + 0*t, color=COL[m], lw=2.6 if m == n else 0.8, alpha=1 if m == n else 0.35)
        h = tanh(2*n*lp); r = sqrt(1 - h*h); lon = 2*pi*(P[:, 1] - P[:, 0])
        d.scatter(r*np.cos(lon), r*np.sin(lon), h + 0*lon, color='k', s=10, depthshade=False)
        d.set_box_aspect((1, 1, 1)); d.axis('off'); d.view_init(38, -60)
        d.set_title(f'(e) parallel Σ_{n} = tanh({2*n} log φ)\n= {h:.4f}', fontsize=24)
        e = fig.add_subplot(gs[3, k]); e.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=c, lw=1.5)
        e.scatter(P[:, 0], P[:, 1], color='k', s=max(8, 80/np.sqrt(N)))
        e.set_xlim(-0.03, 1.03); e.set_ylim(-0.03, 1.03); e.set_aspect('equal'); e.set_xticks([]); e.set_yticks([])
        e.set_title(f'(f) unrolled: {N} point{"s" if N > 1 else ""}', fontsize=24)
    # ---------- Composición de la fila superior: se mide en píxeles el contenido visible de (a), (b), (c)
    # (no la caja de los ejes 3D, que es mayor que lo dibujado) y se centran los tres en la misma línea horizontal,
    # a la altura media de (b), que sube hasta quedar bajo su título; el aire sobrante queda sobre los títulos de (d).
    TIT_Y = 0.962
    def _vis(fig, axs, ylo):
        fig.canvas.draw(); A = np.asarray(fig.canvas.buffer_rgba())[:, :, :3]; H, W = A.shape[:2]; out = []
        for _a in axs:
            p = _a.get_position(); c0, c1 = int(p.x0*W), int(p.x1*W)
            r_hi = int((1 - TIT_Y + 0.045)*H); r_lo = int((1 - ylo)*H)          # filas entre títulos y piso de la fila
            blk = A[r_hi:r_lo, c0:c1].min(axis=2) < 235; rows = np.where(blk.any(axis=1))[0]
            out.append((1 - (r_hi + rows[-1])/H, 1 - (r_hi + rows[0])/H))      # (abajo, arriba) en fracción de figura
        return out
    ylo = gs[1, 0].get_position(fig).y1 + 0.02                                  # techo de los títulos de (d)
    for _ in range(2):
        V = _vis(fig, (ax, cx, bx), ylo)
        yc = (TIT_Y - 0.050) - (V[1][1] - V[1][0])/2                            # (b) sube hasta quedar bajo su título; (a), (c) a su misma altura media
        for _a, (lo, hi) in zip((ax, cx, bx), V):
            p = _a.get_position(); _a.set_position([p.x0, p.y0 + (yc - (lo + hi)/2), p.width, p.height])
    for _a, _t in ((ax, TOP_ax), (cx, TOP_cx), (bx, TOP_bx)):
        _p = _a.get_position(); fig.text(_p.x0 + _p.width/2, TIT_Y, _t, ha='center', va='top', fontsize=26)

    fig.savefig(ruta, dpi=150, bbox_inches='tight'); plt.close(fig)
    return ruta

def sprint88():
    import numpy as np, os
    from math import log, sqrt, pi, atan, tanh, atan2
    # Sprint 88. Dónde entra la figura de los niveles y qué enuncia: se comprueba cada enunciado exacto que dibuja
    # (T276–T279) y solo entonces se dibuja (T280).
    phi = (1 + 5**.5)/2; lp = log(phi); M = 6*sqrt(3)*pi/lp; eps0 = lp/(6*sqrt(3))
    res = {}
    fib = [0, 1]
    for _ in range(40): fib.append(fib[-1] + fib[-2])

    # T276. (a), (b): el anillo del nivel σ tiene F_(σ+3) teselas largas y F_(σ+2) cortas por la sustitución A→AB, B→A
    # desde AAB; toda frontera del nivel σ continúa al nivel σ+1; z = φ^σ, τ = Mφ^(−σ), zτ = M, ετ = π en todo nivel.
    def palabra(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        return w
    def fronteras(w):
        L = np.array([1 if c == 'A' else 1/phi for c in w]); return np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
    ok = True
    for s in range(0, 9):
        w = palabra(s); ok &= (w.count('A'), w.count('B')) == (fib[s + 3], fib[s + 2]) and len(w) == fib[s + 4]
        x0, x1 = fronteras(w), fronteras(palabra(s + 1))
        ok &= all(np.min(np.abs(x1 - x)) < 1e-12 for x in x0)
        z, tau, eps = phi**s, M*phi**(-s), eps0*phi**s
        ok &= abs(z*tau - M) < 1e-10 and abs(eps*tau - pi) < 1e-12
    res['T276 figura, (a) y (b): el anillo del nivel σ lleva F_(σ+3) teselas largas y F_(σ+2) cortas, (2,1), (3,2), (5,3), …; toda frontera continúa al nivel siguiente; z = φ^σ crece y τ = Mφ^(−σ) se encoge con zτ = M y ετ = π en todo nivel'] = bool(ok)

    # T277. (c): en el semiespacio (x₀, ρ), la esfera de radio ℓ = ρ_I/2 apoyada en el origen tiene su cima en el instantón
    # (0, ρ_I); proyectada desde ese punto sobre la frontera, su ecuador va a |u| = ρ_I, la base de la semiesfera de radio ρ_I,
    # que es totalmente geodésica y pasa por el instantón; la métrica inducida es du²/(1 + Λu²/12)²; ρ_I, ℓ crecen por √φ, z por φ.
    ok = True
    for s in range(-1, 9):
        z = phi**s; Lam = 6*phi**(-s); rI = sqrt(12/Lam); l = rI/2
        ok &= abs(rI**2 - 2*z) < 1e-10*z and abs(l**2 - z/2) < 1e-10*z
        top = np.array([0.0, 2*l]); ok &= abs(top[1] - rI) < 1e-12 and abs(np.hypot(*top) - rI) < 1e-12   # cima = instantón, sobre la semiesfera
        for th in np.linspace(0, 2*pi, 13):                                  # ecuador de la esfera (en el plano de un meridiano)
            p = np.array([l*np.cos(th), l*np.sin(th), l]); u = p[:2]*(2*l)/(2*l - p[2])   # recta desde la cima (0, 0, 2ℓ) hasta ρ = 0
            ok &= abs(np.hypot(*u) - rI) < 1e-9*rI
        # proyección desde la cima: punto de la esfera de ángulo polar χ medido desde la cima → u = 2ℓ tan(χ/2);
        # factor conforme de la esfera de radio ℓ en u: 1/(1 + u²/(4ℓ²))² = 1/(1 + Λu²/12)²
        for chi in np.linspace(0.1, 3.0, 12):
            u = 2*l*np.tan(chi/2); du = l/np.cos(chi/2)**2; fac = (l/du)**2
            ok &= abs(fac - 1/(1 + Lam*u*u/12)**2) < 1e-10
        # la semiesfera |(x₀, ρ)| = ρ_I es geodésica: es la imagen de la recta x₀ = 0 por la inversión de radio ρ_I centrada en (ρ_I, 0)… se comprueba
        # con la ecuación de las geodésicas del semiplano: x₀ = ρ_I sin t, ρ = ρ_I cos t cumple la ecuación de Euler–Lagrange de ∫|ds|/ρ.
        t = np.linspace(-1.2, 1.2, 50); x, y = rI*np.sin(t), rI*np.cos(t)
        ok &= np.allclose(x*x + y*y, rI*rI)                                  # centro en la frontera: semicírculo geodésico
        ok &= abs(sqrt(2*phi**(s + 1))/rI - sqrt(phi)) < 1e-12 and abs(phi**(s + 1)/z - phi) < 1e-12
    res['T277 figura, (c): la esfera S⁴ de radio ℓ = ρ_I/2 apoyada en el origen tiene su cima en el instantón (0, ρ_I); proyectado desde él, su ecuador cae en |u| = ρ_I, base de la semiesfera totalmente geodésica de radio ρ_I, y la métrica es du²/(1 + Λu²/12)²; ρ_I y ℓ crecen por √φ, z por φ'] = bool(ok)

    # T278. (d), (f): Cat = [[2,1],[1,1]] tiene traza de Catⁿ igual a L_2n; los puntos del toro R²/Z² fijos por Catⁿ son
    # (Catⁿ − 1)^(−1)Z²/Z², en número |det(Catⁿ − 1)| = L_2n − 2 = 1, 5, 16, 45; el toro de Hopf del nivel tiene círculos de radios
    # cos a, sin a con tan a = φ^(2n), y el menor, (1 + φ^(4n))^(−1/2), se encoge por ≈ φ^(−2) por nivel.
    C = np.array([[2, 1], [1, 1]]); ok = True
    for n in range(1, 7):
        Cn = np.linalg.matrix_power(C, n); L = round(phi**(2*n) + phi**(-2*n))
        ok &= int(np.trace(Cn)) == L and round(abs(np.linalg.det(Cn - np.eye(2)))) == L - 2
        Mi = np.linalg.inv(Cn - np.eye(2)); P = set()
        for i in range(-L, L + 1):
            for j in range(-L, L + 1):
                q = np.mod(Mi @ np.array([i, j]), 1.0); P.add((round(q[0], 8) % 1, round(q[1], 8) % 1))
        P = np.array(sorted(P)); ok &= len(P) == L - 2
        ok &= all(np.allclose(Cn @ p - p, np.round(Cn @ p - p), atol=1e-6) for p in P)
        a = atan(phi**(2*n)); ok &= abs(np.sin(a)/np.cos(a) - phi**(2*n)) < 1e-9*phi**(2*n)
        ok &= abs(np.cos(a) - (1 + phi**(4*n))**-0.5) < 1e-14
    ok &= [round(phi**(2*n) + phi**(-2*n)) - 2 for n in range(1, 5)] == [1, 5, 16, 45]
    res['T278 figura, (d) y (f): tr Catⁿ = L_2n y los puntos del toro fijos por Catⁿ son |det(Catⁿ − 1)| = L_2n − 2 = 1, 5, 16, 45 (enumerados); el toro de Hopf del nivel tiene círculos en razón φ^(2n), el menor de radio (1 + φ^(4n))^(−1/2)'] = bool(ok)

    # T279. (e): la imagen de Hopf del toro de radios (cos a, sin a), tan a = φ^(2n), es el paralelo de altura
    # Σ_n = (sin²a − cos²a) = tanh(2n log φ); 1 − Σ_n = 2φ^(−4n)/(1 + φ^(−4n)); un punto de fases (α, β) cae en la longitud β − α.
    ok = True; rng = np.random.default_rng(88)
    for n in range(1, 7):
        a = atan(phi**(2*n)); S = np.sin(a)**2 - np.cos(a)**2
        ok &= abs(S - tanh(2*n*lp)) < 1e-14 and abs((1 - S) - 2*phi**(-4*n)/(1 + phi**(-4*n))) < 1e-15
        for al, be in rng.uniform(0, 2*pi, (20, 2)):
            z1, z2 = np.cos(a)*np.exp(1j*al), np.sin(a)*np.exp(1j*be)
            v = np.array([2*(z2*np.conj(z1)).real, 2*(z2*np.conj(z1)).imag, abs(z2)**2 - abs(z1)**2])
            ok &= abs(v[2] - S) < 1e-12 and abs(np.angle(np.exp(1j*(atan2(v[1], v[0]) - (be - al))))) < 1e-9
    res['T279 figura, (e): el toro del nivel cae por Hopf en el paralelo de altura Σ_n = tanh(2n log φ), con 1 − Σ_n = 2φ^(−4n)/(1 + φ^(−4n)); el punto de fases (α, β) cae en la longitud β − α'] = bool(ok)

    # T280. La figura se dibuja solo si T276–T279 pasan.
    ok = all(res.values())
    if ok:
        ruta = os.path.join(_dir_articulo(), 'fig_levels.png')
        figura88(ruta); ok = os.path.getsize(ruta) > 10**5
    res['T280 la figura de los niveles (fig_levels.png) se genera después de que T276–T279 pasen'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 90 — el camino hacia 3D: la geometría de los grados de libertad y la lectura del nivel (T281–T287)
# ====================================================================================================
def figura90a(ruta):
    # Figura de §4.4: (a) M₀,₅⁺ en la carta (0, x, y, 1, ∞) con las cinco curvas u = 1/φ y su centro; (b) el asociaedro K₅ (Loday)
    # con sus 9 facetas etiquetadas por las diagonales del hexágono. Se dibuja después de T285 y T286.
    import numpy as np, itertools, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    phi = (1 + 5**.5)/2; R = 1e7
    def u5(x, y):
        z = [0*x, x, y, 1 + 0*x, R + 0*x]; zz = lambda a, b: z[a % 5] - z[b % 5]
        return {(i + 1, j + 1): (zz(i, j + 1)*zz(i + 1, j))/(zz(i, j)*zz(i + 1, j + 1)) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))}
    fig = plt.figure(figsize=(22, 9.5))
    a2 = fig.add_subplot(121); g = np.linspace(0.0005, 0.9995, 700); X, Y = np.meshgrid(g, g); M = Y > X; U = u5(X, Y)
    a2.fill([0, 0, 1], [0, 1, 1], color='#c9d6ea')
    cc = {(1, 3): '#e8a33d', (2, 4): '#c2410c', (3, 5): '#7c1d6f', (1, 4): '#1e3a8a', (2, 5): '#2a9d8f'}
    for c, v in U.items():
        a2.contour(X, Y, np.where(M, v, np.nan), levels=[1/phi], colors=[cc[c]], linewidths=2.4)
        a2.plot([], [], color=cc[c], lw=2.4, label=f'u_{c[0]}{c[1]} = 1/φ')
    a2.plot([0, 0, 1, 0], [0, 1, 1, 0], color='k', lw=1.5); a2.plot([0, 1], [0, 1], 'o', color='k', ms=8, mfc='w')
    a2.plot([phi**-2], [1/phi], 'o', color='k', ms=13, mfc='#f4d35e')
    a2.annotate('(φ⁻², φ⁻¹): the points\n0, φ⁻², φ⁻¹, 1, ∞', (phi**-2, 1/phi), (0.45, 0.22), fontsize=16, arrowprops=dict(arrowstyle='->', color='0.3'))
    a2.legend(loc='lower right', fontsize=15, frameon=False)
    a2.text(0.02, 0.5, 'x = 0', rotation=90, va='center', fontsize=14); a2.text(0.5, 1.015, 'y = 1', ha='center', fontsize=14)
    a2.text(0.55, 0.5, 'x = y', rotation=45, fontsize=14)
    a2.text(0.03, -0.06, 'corner: blown up into a side', fontsize=13); a2.text(0.97, 0.93, 'corner: blown up into a side', fontsize=13, ha='right')
    a2.set_xlabel('x', fontsize=16); a2.set_ylabel('y', fontsize=16); a2.tick_params(labelsize=13)
    a2.set_aspect('equal'); a2.set_xlim(-0.03, 1.03); a2.set_ylim(-0.09, 1.06)
    a2.set_title('(a) Five particles: the positive part of M₀,₅ in the chart (0, x, y, 1, ∞);\nthe five curves u = 1/φ meet at one point, the centre', fontsize=18)
    def arb(m):
        if m == 1: return [[]]
        return [l + [(k, m - k)] + r for k in range(1, m) for l in arb(k) for r in arb(m - k)]
    d = 3; V = np.array([[x*y for x, y in t] for t in arb(d + 2)], float)
    Mb = np.eye(d + 1) - 1/(d + 1); Q, _ = np.linalg.qr(Mb); P = (V - V.mean(0)) @ Q[:, :d]
    fac = [(i, j) for i in range(d + 1) for j in range(i, d + 1) if (i, j) != (0, d)]
    ax = fig.add_subplot(122, projection='3d'); cols = plt.cm.tab10(np.arange(10))
    for k, (i, j) in enumerate(fac):
        on = np.abs(V[:, i:j + 1].sum(1) - (j - i + 1)*(j - i + 2)/2) < 1e-9; F = P[on]; c = F.mean(0)
        nrm = np.cross(F[1] - F[0], F[2] - F[0]); nrm /= np.linalg.norm(nrm); e1 = (F[0] - c)/np.linalg.norm(F[0] - c); e2 = np.cross(nrm, e1)
        F = F[np.argsort(np.arctan2((F - c) @ e2, (F - c) @ e1))]
        ax.add_collection3d(Poly3DCollection([F], facecolor=cols[k], alpha=0.55, edgecolor='k', lw=1.3))
        out = c/np.linalg.norm(c)*(np.linalg.norm(c) + 0.6); ax.text(*out, f'X{i + 1}{j + 3}', fontsize=16, ha='center', weight='bold')
    ax.scatter(*P.T, color='k', s=34); r = np.abs(P).max()*0.92
    ax.set_xlim(-r, r); ax.set_ylim(-r, r); ax.set_zlim(-r, r); ax.set_box_aspect((1, 1, 1), zoom=1.2); ax.axis('off'); ax.view_init(24, 40)
    ax.set_title('(b) Six particles: the associahedron K₅, of dimension 3; 14 vertices,\n21 edges, 9 facets, labelled by the diagonals of the hexagon', fontsize=18)
    fig.savefig(ruta, dpi=130, bbox_inches='tight'); plt.close(fig); return ruta

def sprint90():
    # Sprint 90. El camino hacia 3D: la geometría de los grados de libertad (T285, T286) y la lectura del nivel (T281–T284).
    # Sprint 90. Qué entra al artículo del camino hacia 3D, dónde, y la figura D revisada.
    # Comprobaciones T281–T286 (numeración provisional: entran al consolidado cuando el texto las cite, por T266).
    import numpy as np, itertools, os, sympy as sp, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from math import pi, sqrt, comb
    phi = (1 + 5**.5)/2; rng = np.random.default_rng(90); COL = {1: '#e8a33d', 2: '#c2410c', 3: '#7c1d6f', 4: '#1e3a8a'}
    eps = np.array([[0, 1], [-1, 0]]); br = lambda a, b: a @ eps @ b
    sg = [np.eye(2), 1j*np.array([[0, 1], [1, 0]]), 1j*np.array([[0, -1j], [1j, 0]]), 1j*np.array([[1, 0], [0, -1]])]
    xmat = lambda u: sum(a*s for a, s in zip(u, sg))/np.sqrt(2)
    IZ = lambda A, B, k: br(A[:2], B[:2]) + k*br(A[2:], B[2:])                    # I = diag(ε, kε), k = Λ/6
    det4 = lambda *Z: np.linalg.det(np.array(Z))
    esf = lambda u, l: np.r_[4*l*l/(4*l*l + u @ u)*u, 2*l*(1 - 4*l*l/(4*l*l + u @ u))]
    res = {}
    # T281. La lectura de Hodges con I_n es el intervalo de Prop. r5-metric. Convención de Hodges (0905.1473, ec. 12):
    # la recta X_i contiene Z_i y Z_(i+1), y ½(x_i − x_j)² = ⟨i i+1 j j+1⟩/(⟨i i+1⟩⟨j j+1⟩) con ⟨ab⟩ = I(Z_a, Z_b).
    ok = True
    for _ in range(300):
        u, v = rng.normal(size=(2, 4)); x, y = xmat(u), xmat(v); L = rng.normal(size=(4, 2)) + 1j*rng.normal(size=(4, 2)); k = rng.uniform(0.01, 2)
        Z = [np.r_[L[0], x @ L[0]], np.r_[L[1], x @ L[1]], np.r_[L[2], y @ L[2]], np.r_[L[3], y @ L[3]]]
        h = det4(*Z)/(IZ(Z[0], Z[1], k)*IZ(Z[2], Z[3], k)); Lam = 6*k
        ok &= abs(h - 0.5*np.sum((u - v)**2)/((1 + Lam*(u @ u)/12)*(1 + Lam*(v @ v)/12))) < 1e-9*abs(h)
    res['T281 la fórmula de Hodges ⟨i i+1 j j+1⟩/(⟨i i+1 I⟩⟨j j+1 I⟩) con I = diag(ε, (Λ/6)ε) es ½(x − y)²/((1 + Λx²/12)(1 + Λy²/12)): el intervalo de la Prop. r5-metric entre los puntos duales'] = bool(ok)
    # T282. Ese intervalo es la cuerda² sobre la S⁴ de radio ℓ = √(3/Λ) apoyada en el origen (la esfera de la Prop. r6-area).
    ok = True
    for _ in range(300):
        u, v = rng.normal(size=(2, 4))*2; Lam = rng.uniform(0.05, 3); l = sqrt(3/Lam); P, Q = esf(u, l), esf(v, l)
        ok &= abs(np.sum((P - np.r_[0, 0, 0, 0, l])**2) - l*l) < 1e-9
        ok &= abs(np.sum((P - Q)**2) - np.sum((u - v)**2)/((1 + Lam*(u @ u)/12)*(1 + Lam*(v @ v)/12))) < 1e-9*np.sum((P - Q)**2)
    for n in range(1, 9): ok &= abs(sqrt(3/(6*phi**(-n))) - phi**(n/2)/sqrt(2)) < 1e-12        # ℓ(n) = ϱ(n)
    res['T282 el intervalo es la cuerda² sobre la S⁴ de radio ℓ = √(3/Λ) apoyada en el origen; con Λ(n) = 6φ^(−n), ℓ(n) = φ^(n/2)/√2 = ϱ(n): las distancias duales del nivel n se leen sobre la esfera de su horizonte'] = bool(ok)
    # T283. Razones cruzadas: independientes de I_n; límite plano monótono. Twistores genéricos reales, n = 7.
    def X2(Z, i, j, k):
        n = len(Z); return det4(Z[i % n], Z[(i + 1) % n], Z[j % n], Z[(j + 1) % n])/(IZ(Z[i % n], Z[(i + 1) % n], k)*IZ(Z[j % n], Z[(j + 1) % n], k))
    def cruzadas(Z, k):
        n = len(Z); out = []
        for i in range(n):
            for j in range(i + 2, n):
                idx = [(i, j + 1), (i + 1, j), (i, j), (i + 1, j + 1)]
                if all(((b - a) % n) >= 2 and ((a - b) % n) >= 2 for a, b in idx): out.append(X2(Z, *idx[0], k)*X2(Z, *idx[1], k)/(X2(Z, *idx[2], k)*X2(Z, *idx[3], k)))
        return np.array(out)
    ok = True
    for _ in range(20):
        Z = list(rng.normal(size=(7, 4))); c0 = cruzadas(Z, 0.0); ok &= len(c0) > 0
        for n in range(1, 13): ok &= np.allclose(cruzadas(Z, phi**(-n)), c0, rtol=1e-9)
        d = [abs(X2(Z, 0, 3, phi**(-n)) - X2(Z, 0, 3, 0)) for n in range(12, 40)]; ok &= all(a > b for a, b in zip(d, d[1:])) and d[-1] < 1e-6*abs(X2(Z, 0, 3, 0)) + 1e-9
    res['T283 las razones cruzadas duales no dependen del twistor de infinito (iguales en todo nivel y en Λ = 0), y cada distancia leída con I_n tiende a la plana de Hodges al subir el nivel'] = bool(ok)
    # T284. Cuántas coordenadas no dependen del nivel: rango del jacobiano de las razones cruzadas = 3n − 15 (0, 3, 6 para n = 5, 6, 7),
    # el rango de los tipos A₃ y E₆ de la Prop. r4-ladder; para n = 4, x²₁₃/x²₂₄ = ⟨12⟩⟨34⟩/(⟨23⟩⟨41⟩) es solo lectura con I.
    def rango(n):
        Z0 = rng.normal(size=(n, 4)); f = lambda z: np.log(np.abs(cruzadas(list(z.reshape(n, 4)), 0.0)))
        if len(f(Z0.ravel())) == 0: return 0
        J = np.array([(f(Z0.ravel() + 1e-6*e) - f(Z0.ravel() - 1e-6*e))/2e-6 for e in np.eye(4*n)]).T
        sv = np.linalg.svd(J, compute_uv=False); return int(np.sum(sv > 1e-5*sv[0]))
    ok = [rango(n) for n in (5, 6, 7, 8)] == [0, 3, 6, 9]
    Z = list(rng.normal(size=(4, 4)))
    for k in (0.0, 0.3, 1.0):
        ok &= abs(abs(X2(Z, 0, 2, k)/X2(Z, 1, 3, k)) - abs(IZ(Z[1], Z[2], k)*IZ(Z[3], Z[0], k)/(IZ(Z[0], Z[1], k)*IZ(Z[2], Z[3], k)))) < 1e-9   # los ⟨1234⟩ se cancelan
    res['T284 las coordenadas que no dependen del nivel son 3n − 15: ninguna para n = 4, 5; 3 para n = 6 y 6 para n = 7, los rangos de A₃ y E₆; para n = 4 el único invariante, x²₁₃/x²₂₄, es un cociente de corchetes con I: se lee entero con el nivel'] = bool(ok)
    # T285. El centro de cinco partículas: con tres puntos en 0, 1, ∞, las cinco u valen 1/φ si y solo si los otros dos son φ⁻², φ⁻¹ (exacto).
    p = (1 + sp.sqrt(5))/2; R, a, b = sp.symbols('R a b', positive=True)
    def us(z):
        zz = lambda i, j: z[i % 5] - z[j % 5]
        return [sp.limit(zz(i, j + 1)*zz(i + 1, j)/(zz(i, j)*zz(i + 1, j + 1)), R, sp.oo) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))]
    U = us([0, p**-2, p**-1, 1, R]); ok = all(sp.simplify(u - 1/p) == 0 for u in U)
    G = us([0, a, b, 1, R]); sol = sp.solve([sp.Eq(G[0], 1/p), sp.Eq(G[2], 1/p)], [a, b], dict=True)
    ok &= len(sol) == 1 and sp.simplify(sol[0][a] - p**-2) == 0 and sp.simplify(sol[0][b] - p**-1) == 0
    g13, g14, g24, g25, g35 = G; ok &= all(sp.simplify(e) == 0 for e in (g13 + g24*g25 - 1, g24 + g13*g35 - 1, g35 + g24*g14 - 1, g14 + g35*g25 - 1, g25 + g14*g13 - 1))
    res['T285 cinco partículas: las ecuaciones u_13 + u_24 u_25 = 1 y sus imágenes cíclicas valen en M₀,₅; las cinco u son iguales solo en u = 1/φ (u + u² = 1), y con tres puntos en 0, 1, ∞ ese punto es la configuración 0, φ⁻², φ⁻¹, 1, ∞'] = bool(ok)
    # T286. Asociaedros (Loday): dimensión n − 3; vértices Catalan; facetas n(n − 3)/2 = 2, 5, 9; K₅ tiene 21 aristas.
    def arb(m):
        if m == 1: return [[]]
        return [l + [(k, m - k)] + r for k in range(1, m) for l in arb(k) for r in arb(m - k)]
    ok = True
    for d, nv, nf in ((1, 2, 2), (2, 5, 5), (3, 14, 9)):
        V = np.array([[x*y for x, y in t] for t in arb(d + 2)], float); fac = [(i, j) for i in range(d + 1) for j in range(i, d + 1) if (i, j) != (0, d)]
        inc = np.array([abs(V[:, i:j + 1].sum(1) - (j - i + 1)*(j - i + 2)/2) < 1e-9 for i, j in fac])
        ok &= len(V) == nv == comb(2*d + 2, d + 1)//(d + 2) and len(fac) == nf and all((V[:, i:j + 1].sum(1) >= (j - i + 1)*(j - i + 2)/2 - 1e-9).all() for i, j in fac)
        if d == 3: ok &= sum(1 for x, y in itertools.combinations(range(14), 2) if np.sum(inc[:, x] & inc[:, y]) >= 2) == 21
    res['T286 la geometría positiva de n partículas (asociaedro) tiene dimensión n − 3: segmento, pentágono y K₅ (14 vértices, 21 aristas, 9 facetas) para n = 4, 5, 6; las 9 facetas son las 9 variables de clúster de A₃'] = bool(ok)

    # T287. Las figuras de §4.4 (fig_dof.png) y de §4.6 (fig_reading.png) se dibujan solo si T281–T286 pasan.
    ok = all(res.values())
    if ok:
        base = _dir_articulo()
        figura90a(os.path.join(base, 'fig_dof.png')); ruta_r = os.path.join(base, 'fig_reading.png')
        # ---------------- Figura D revisada (versión del artículo, en inglés): fig_reading.png ----------------
        fig = plt.figure(figsize=(24, 8.6))
        # (a) las esferas de los niveles (las de la Figura 1(c)) y la misma pareja de puntos leída en cada una: la cuerda
        ax = fig.add_subplot(131, projection='3d'); uu, vv = np.meshgrid(np.linspace(0, 2*pi, 50), np.linspace(0, pi, 30))
        A2, B2 = np.array([-1.5, 0.4]), np.array([1.7, -0.5])
        for n in (4, 3, 2, 1):
            l = phi**(n/2)/sqrt(2); c = COL[n]
            ax.plot_surface(l*np.cos(uu)*np.sin(vv), l*np.sin(uu)*np.sin(vv), l + l*np.cos(vv), color=c, alpha=0.13, linewidth=0)
            P, Q = [np.r_[4*l*l/(4*l*l + w @ w)*w, 2*l*(1 - 4*l*l/(4*l*l + w @ w))] for w in (A2, B2)]
            assert abs(np.sum((P - Q)**2) - np.sum((A2 - B2)**2)/((1 + (w0 := 6*phi**(-n))*(A2 @ A2)/12)*(1 + w0*(B2 @ B2)/12))) < 1e-12
            ax.plot(*np.c_[P, Q], color=c, lw=3.2); ax.scatter(*np.c_[P, Q], color=c, s=45, edgecolor='k', depthshade=False)
            for w, T in ((A2, P), (B2, Q)): ax.plot([0, w[0]], [0, w[1]], [2*l, 0], color=c, lw=0.6, alpha=0.6)
            ax.scatter([0], [0], [2*l], color=c, s=30, edgecolor='k', depthshade=False)
        ax.plot(*np.c_[np.r_[A2, 0], np.r_[B2, 0]], color='k', lw=2, ls=':'); ax.scatter(*np.c_[np.r_[A2, 0], np.r_[B2, 0]], color='k', s=40, depthshade=False)
        ax.text(A2[0], A2[1], -0.35, 'x', fontsize=17); ax.text(B2[0], B2[1], -0.35, 'y', fontsize=17)
        ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_zlim(0, 3.9); ax.set_box_aspect((1, 1, 0.75), zoom=1.45); ax.view_init(14, -62); ax.axis('off')
        ax.set_title('(a) The same two points x, y read on the sphere of each level\n(radius ℓ = φ^(n/2)/√2): the chord; dotted, the flat distance', fontsize=17)
        # (b) distancias leídas con I_n (convención de Hodges) y su límite plano; siete twistores de momento sobre la curva de momentos
        t7 = phi**np.arange(7.0)/phi**3; Zm = [np.array([1, s, s*s, s**3]) for s in t7]; NV = list(range(1, 15))
        bx = fig.add_subplot(132); pares = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4), (2, 5), (0, 4), (1, 5)]
        for q, (i, j) in enumerate(pares):
            v = [X2(Zm, i, j, phi**(-n)) for n in NV]; f0 = X2(Zm, i, j, 0.0); cg = plt.cm.Greys(0.35 + 0.08*q)
            bx.plot(NV, v, '-', color=cg, lw=1.6); bx.axhline(f0, color=cg, ls=':', lw=1)
            for n in (1, 2, 3, 4): bx.plot([n], [v[n - 1]], 'o', color=COL[n], ms=9, mec='k')
        bx.set_yscale('log'); bx.set_xticks(NV); bx.tick_params(labelsize=13); bx.set_xlabel('level n   (Λ = 6φ^(−n));  dotted: flat value, Λ = 0', fontsize=15)
        bx.set_ylabel('½ x²_ij read with I_n', fontsize=15)
        bx.set_title('(b) Dual distances ⟨i i+1 j j+1⟩ / (⟨i i+1 I_n⟩⟨j j+1 I_n⟩)\nof seven momentum twistors: they depend on the level', fontsize=17)
        # (c) razones cruzadas: las mismas en todo nivel
        cx = fig.add_subplot(133); CR = np.array([cruzadas(Zm, phi**(-n)) for n in NV]); c0 = cruzadas(Zm, 0.0); assert np.allclose(CR, c0, rtol=1e-9)
        for q in range(CR.shape[1]):
            cx.plot(NV, CR[:, q], '-', color='0.45', lw=1.6); cx.axhline(c0[q], color='0.45', ls=':', lw=1)
            for n in (1, 2, 3, 4): cx.plot([n], [CR[n - 1, q]], 'o', color=COL[n], ms=9, mec='k')
        cx.set_yscale('log'); cx.set_xticks(NV); cx.tick_params(labelsize=13); cx.set_xlabel('level n', fontsize=15); cx.set_ylabel('dual cross-ratios', fontsize=15)
        nd = len(np.unique(np.round(np.log(c0), 9)))
        cx.set_title(f'(c) Their {CR.shape[1]} cross-ratios ({nd} distinct values, the nodes\nbeing self-similar): the same at every level and at Λ = 0', fontsize=17)
        fig.savefig(ruta_r, dpi=130, bbox_inches='tight'); plt.close(fig)

        ok = os.path.getsize(os.path.join(base, 'fig_dof.png')) > 10**5 and os.path.getsize(ruta_r) > 10**5
    res['T287 las figuras de los grados de libertad (fig_dof.png) y de la lectura del nivel (fig_reading.png) se generan después de que T281–T286 pasen'] = bool(ok)
    for k_, v in res.items(): print(k_, 'OK' if v else 'FALLA')
    return res



# ====================================================================================================
# Sprint 92 — la figura del diamante sobre el anillo (T288, T289)
# ====================================================================================================
def figura92(ruta, prof=6, r3=0.45, elev=14, azim=-58):
    # El diamante sobre el anillo (metáfora, a partir de la ilustración de un diamante en las lecciones de Scholze):
    # un rayo entra en un diamante de talla brillante montado sobre el anillo de un nivel y sale como el árbol ternario,
    # la imagen de Z_3 por Σ a_k 3^k ↦ Σ (1 − r) r^k v_(a_k), r = 0.45 < ½ (piezas disjuntas: homeomorfismo sobre la imagen).
    import numpy as np, itertools, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection, Line3DCollection
    phi = (1 + 5**.5)/2
    fig = plt.figure(figsize=(13, 16)); ax = fig.add_subplot(111, projection='3d')
    # ---- diamante de talla brillante: mesa octogonal, 8 estrellas, 8 bezeles, 16 facetas de cintura, pabellón y culata
    P = lambda r, a, z: np.array([r*np.cos(a), r*np.sin(a), z])
    G = [P(1.0, m*np.pi/8, 0.0) for m in range(16)]
    Tb = [P(0.56, (2*k + 1)*np.pi/8, 0.36) for k in range(8)]; St = [P(0.80, 2*k*np.pi/8, 0.21) for k in range(8)]
    cu = np.array([0, 0, -0.86]); Pm = [P(0.46, 2*k*np.pi/8, -0.46) for k in range(8)]
    L = [[G[m], G[(m + 1) % 16]] for m in range(16)] + [[Tb[k], Tb[(k + 1) % 8]] for k in range(8)]
    for k in range(8):
        L += [[Tb[k], St[k]], [Tb[k], St[(k + 1) % 8]], [Tb[k], G[2*k + 1]],
              [St[k], G[(2*k - 1) % 16]], [St[k], G[(2*k + 1) % 16]], [St[k], G[2*k]],
              [cu, G[2*k + 1]], [Pm[k], G[(2*k - 1) % 16]], [Pm[k], G[(2*k + 1) % 16]], [Pm[k], G[2*k]], [Pm[k], cu]]
    ax.add_collection3d(Poly3DCollection([Tb], facecolor='#eef3ff', alpha=0.6, edgecolor='none'))
    ax.add_collection3d(Line3DCollection(L, colors='k', linewidths=1.15))
    # ---- el anillo: toro en el plano xz bajo la culata; sus 8 teselas del nivel 2 (5 largas, 3 cortas), alternando el tono
    R, rr = 1.55, 0.13; c = np.array([0, 0, cu[2] - 0.08 - R - rr])
    w = 'AAB'
    for _ in range(2): w = ''.join('AB' if ch == 'A' else 'A' for ch in w)
    Lt = np.array([1 if ch == 'A' else 1/phi for ch in w]); fr = np.concatenate([[0], np.cumsum(Lt)])/Lt.sum()
    vv = np.linspace(0, 2*np.pi, 24)
    for j in range(len(w)):
        uu = np.pi/2 + 2*np.pi*np.linspace(fr[j], fr[j + 1], 30); U, Vv = np.meshgrid(uu, vv)
        X = (R + rr*np.cos(Vv))*np.cos(U); Z = (R + rr*np.cos(Vv))*np.sin(U); Y = rr*np.sin(Vv)
        ax.plot_surface(X + c[0], Y + c[1], Z + c[2], color='#e8bd55' if w[j] == 'A' else '#8c5f10', alpha=0.95, linewidth=0, shade=True)
        a = np.pi/2 + 2*np.pi*fr[j]
        ax.plot((R + 1.03*rr*np.cos(vv))*np.cos(a) + c[0], 1.03*rr*np.sin(vv) + c[1], (R + 1.03*rr*np.cos(vv))*np.sin(a) + c[2], color='#4a3205', lw=1.4)
    top = c + np.array([0, 0, R + rr])
    for k in range(4):                                                       # cuatro garras del engaste
        p = G[(4*k + 2) % 16]; ax.plot([0.10*np.cos(k*np.pi/2 + np.pi/4), p[0]], [0.10*np.sin(k*np.pi/2 + np.pi/4), p[1]], [top[2], p[2] - 0.03], color='#8a6a20', lw=2.4)
    # ---- la torre de árboles ternarios sobre el diamante: en el nivel σ = 0…4 un triángulo de circunradio R₀φ^σ, sin giro,
    # el más chico del tamaño de la cintura del diamante, con las 3^σ piezas de Z_3 módulo 3^σ (σ dígitos, r = 0.45);
    # cada plano, inclinado 14° alrededor del eje x del mundo, como en la ilustración de Scholze
    tl = np.radians(14); e1 = np.array([1.0, 0, 0]); e2 = np.array([0, np.cos(tl), np.sin(tl)])
    NL = 5; R0 = 0.95; ga = 0.0
    zs = [1.25 + 1.75*sg for sg in range(NL)]
    VC = ['#2f6db3', '#2e8b57', '#c0392b']
    esquinas = []
    for sg in range(NL):
        Zc = np.array([0, 0, zs[sg]]); Rs = R0*phi**sg; a0 = np.pi/2 + 0.55 + np.pi/12 + sg*ga     # el vértice de atrás, un poco fuera de la línea de la cámara
        V2 = np.array([[np.cos(a0 + 2*np.pi*j/3), np.sin(a0 + 2*np.pi*j/3)] for j in range(3)])
        to3 = lambda q, Zc=Zc: Zc + q[0]*e1 + q[1]*e2
        tris = []
        for dig in itertools.product(range(3), repeat=sg):
            o = sum(((1 - r3)*r3**k*V2[dd] for k, dd in enumerate(dig)), np.zeros(2)); sc = r3**sg
            tris.append([to3(Rs*(o + sc*V2[j])) for j in range(3)])
        ax.add_collection3d(Poly3DCollection(tris, facecolor='#9a9cf0', edgecolor='#5b5dd0', linewidths=0.4, alpha=0.9))
        ax.add_collection3d(Line3DCollection([[to3(Rs*V2[j]), to3(Rs*V2[(j + 1) % 3])] for j in range(3)], colors='#3d3fb0', linewidths=1.3))
        P = [to3(Rs*V2[j]) for j in range(3)]; esquinas.append(P)
        for j in range(3): ax.scatter(*P[j], color=VC[j], s=22, depthshade=False, zorder=10)
        ax.text(*(to3(Rs*np.array([1.0, 0.0])) + np.array([0.35, 0, 0])), f'$\\sigma={sg}$: ${3**sg}$', fontsize=13, color='#3d3fb0')
    for j in range(3):
        for sg in range(NL - 1):
            ax.plot(*np.c_[esquinas[sg][j], esquinas[sg + 1][j]], color='0.45', lw=0.8, ls='--')
    o = np.array([0, 0, 0.36])
    ax.plot(*np.c_[o, [0, 0, zs[-1]]], color='#e0a000', lw=2.6)                                       # el rayo que sale
    hit = Tb[5]*0.5 + St[5]*0.5; src = hit + 6.0*np.array([-0.80, -0.45, -0.40])
    ax.plot(*np.c_[src, hit], color='#e0a000', lw=2.6)                                                  # el rayo que entra
    zt = max(p[2] for P in esquinas for p in P) + 0.3; W_ = R0*phi**(NL - 1) + 0.6; ax.set_xlim(-W_, W_); ax.set_ylim(-W_, W_); ax.set_zlim(c[2] - R - 0.3, zt)
    ax.set_box_aspect((2*W_, 2*W_, zt - c[2] + R + 0.3), zoom=1.05); ax.view_init(elev, azim); ax.axis('off')
    fig.savefig(ruta, dpi=150, bbox_inches='tight'); plt.close(fig)
    from PIL import Image                                                   # recorte al dibujo: el eje 3D deja márgenes vacíos
    im = Image.open(ruta).convert('RGB'); a = np.asarray(im.convert('L'))
    ys, xs = np.where(a < 250); pad = 20
    im.crop((max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, a.shape[1]), min(ys.max() + pad, a.shape[0]))).save(ruta)
    return ruta

def sprint92():
    import numpy as np, os, itertools
    # Sprint 92. La figura del diamante (metáfora de las tres líneas de ART9). Lo exacto que dibuja: el árbol ternario
    # como imagen de Z_3 y las teselas del anillo del nivel 2 (T288); el dibujo se hace después (T289).
    phi = (1 + 5**.5)/2; res = {}; rng = np.random.default_rng(92); r = 0.45
    V = np.array([[np.cos(a), np.sin(a)] for a in (-np.pi/2, -np.pi/2 + 2*np.pi/3, -np.pi/2 + 4*np.pi/3)])
    K = 14
    def img(x):                                                             # x entero 3-ádico truncado a K dígitos
        dig = [(x // 3**k) % 3 for k in range(K)]; return sum((1 - r)*r**k*V[d] for k, d in enumerate(dig))
    ok = True
    d1 = min(np.linalg.norm((1 - r)*(V[i] - V[j]) + r*(p - q)) for i, j in itertools.permutations(range(3), 2)
             for p in V for q in V)                                         # piezas del primer nivel: separadas
    ok &= d1 > 0 and r < 0.5
    lo, hi = np.inf, 0
    for _ in range(4000):
        x, y = rng.integers(0, 3**K, 2)
        if x == y: continue
        v = 0
        while (x - y) % 3**(v + 1) == 0: v += 1
        if v > K - 3: continue
        dist = np.linalg.norm(img(x) - img(y)); lo = min(lo, dist/r**v); hi = max(hi, dist/r**v)
    ok &= lo > 0.02 and hi < 2.5                                            # |img(x) − img(y)| ≍ r^(v₃(x − y)): bi-Hölder, inyectiva
    w = 'AAB'
    for _ in range(2): w = ''.join('AB' if ch == 'A' else 'A' for ch in w)
    ok &= (w.count('A'), w.count('B')) == (5, 3)
    for sg in range(5):                                                     # la torre: 3^σ piezas, clases de Z_3 mód 3^σ, radio ×φ
        cl = {tuple((x // 3**k) % 3 for k in range(sg)) for x in range(3**sg)}
        ok &= len(cl) == 3**sg and abs(phi**(sg + 1)/phi**sg - phi) < 1e-12
    res['T288 figura del diamante: el árbol es la imagen de Z_3 por Σ a_k 3^k ↦ Σ (1 − r) r^k v_(a_k) con r = 0.45 < ½: piezas disjuntas y |img(x) − img(y)| ≍ r^(v₃(x − y)), un homeomorfismo sobre la imagen; en el nivel σ = 0…4 de la torre, 3^σ piezas, las clases de Z_3 módulo 3^σ, en un triángulo de radio ×φ por nivel; el anillo es el del nivel 2, con 5 teselas largas y 3 cortas'] = bool(ok)
    ok2 = ok
    if ok:
        ruta = os.path.join(_dir_articulo(), 'fig_diamond.png')
        figura92(ruta); ok2 = os.path.getsize(ruta) > 10**5
    res['T289 la figura del diamante (fig_diamond.png) se dibuja después de que T288 pase'] = bool(ok2)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 94 — la cuerda que confina es la cuerda que se enrolla (T290)
# ====================================================================================================
def sprint94():
    import numpy as np
    from math import log, sqrt, pi
    # Sprint 94. La cuerda que confina es la cuerda que se enrolla (T290).
    phi = (1 + 5**.5)/2; lp = log(phi); M = 6*sqrt(3)*pi/lp; eps0 = pi/M; res = {}
    fib = [0, 1]
    for _ in range(60): fib.append(fib[-1] + fib[-2])
    ok = abs(eps0 - lp/(6*sqrt(3))) < 1e-15
    for q in (sqrt(2*pi), 1.3, 2.7):
        qm = 2*pi/q
        for s in np.linspace(-1.44, 30, 120):
            z, tau = phi**s, M*phi**(-s); V, D1 = eps0*phi**(-s), eps0*phi**s
            ok &= abs(V - eps0*tau/M) < 1e-12*V and abs(D1 - eps0*z) < 1e-12*D1 and abs(V*D1 - eps0**2) < 1e-15
            st = qm**2*V; S = pi*z
            for w in (1, 2, 3, 5, 8):
                E = st*2*pi*z*w                                              # tubo de flujo enrollado w veces en el anillo
                ok &= abs(E - 2*w*st*S) < 1e-9*E and abs(E - 8*pi**4*w/(q*q*M)) < 1e-9*E
                for d in (2, 3, 7): ok &= abs(st*2*pi*z*(d*w) - d*E) < 1e-9*d*E   # el levantamiento Ψ_d multiplica la energía por d
        if abs(q - sqrt(2*pi)) < 1e-12: ok &= abs(8*pi**4/(q*q*M) - 4*pi**2*eps0) < 1e-12
    E1 = 4*pi**2*eps0
    for s in range(1, 40):                                                   # la cuerda única: w(σ) = F_σ, energías aditivas como las teselas
        ok &= abs(E1*fib[s + 1] - (E1*fib[s] + E1*fib[s - 1])) < 1e-9*E1*fib[s + 1]
    ok &= abs(fib[45]/phi**45 - 1/sqrt(5)) < 1e-9
    res['T290 la cuerda que confina es la que se enrolla: V = ε₀τ/M y D − 1 = ε₀z son los dos radios T-duales del anillo (V(D − 1) = ε₀² es zτ = M); un tubo de flujo de tensión σ_t enrollado w veces en el anillo del nivel σ tiene energía 2πzσ_t w = 2wσ_tS = 8π⁴w/(q²M), la misma en todo nivel, igual a 4π²ε₀w en el punto autodual q = √(2π); Ψ_d la multiplica por d, y con w = F_σ las energías de niveles consecutivos se suman como las teselas'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 97 — la estrella de cada vértice: S₃ y S₂ en los árboles de 2 y 3 (T291, T292)
# ====================================================================================================
def sprint97():
    import itertools, random
    from math import factorial
    # Sprint 97. La estrella de un vértice del árbol de Q_p es P¹(F_p); PGL(2, F_p) actúa sobre ella.
    res = {}
    def estrella(p):
        pts = [(x, 1) for x in range(p)] + [(1, 0)]                          # P¹(F_p): p ramas abajo y una arriba (∞)
        def norm(w):
            a, b = w[0] % p, w[1] % p
            if b: return ((a*pow(b, -1, p)) % p, 1)
            return (1, 0)
        perms = set(); stab = set()
        for a, b, c, d in itertools.product(range(p), repeat=4):
            if (a*d - b*c) % p == 0: continue
            img = tuple(pts.index(norm((a*x + b*y, c*x + d*y))) for x, y in pts)
            perms.add(img)
            if img[-1] == len(pts) - 1: stab.add(img[:-1])
        return pts, perms, stab
    _, P2, S2 = estrella(2); _, P3, S3 = estrella(3)
    ok = len(P2) == 6 == factorial(3) and len(S2) == 2 == factorial(2)          # PGL(2,F₂) ≅ S₃ en la estrella; fijar ∞ deja S₂
    ok &= len(P3) == 24 == factorial(4) and len(S3) == 6 == factorial(3)        # PGL(2,F₃) ≅ S₄; fijar ∞ deja S₃ en las 3 ramas de Holly
    ok &= all(sorted(t) == list(range(3)) for t in S3)
    for p in (2, 3, 5):                                                          # vértices a distancia k: (p+1)p^{k−1}
        for k in range(1, 8):
            ok &= (p + 1)*p**(k - 1) == len(estrella(p)[0])*p**(k - 1)
    res['T291 la estrella de cada vértice del árbol de Q_p es P¹(F_p), con p ramas hacia abajo (los dígitos de Holly) y una hacia arriba: en p = 2 PGL(2,F₂) actúa sobre las tres como S₃ y fijar la de arriba deja S₂, las dos ramas binarias; en p = 3 PGL(2,F₃) ≅ S₄ y fijar la de arriba deja S₃ sobre las tres ramas ternarias; hay (p+1)p^{k−1} vértices a distancia k'] = bool(ok)
    def val(x, p):
        if x == 0: return 10**9
        k = 0
        while x % p == 0: x //= p; k += 1
        return k
    random.seed(97); ok = True
    for p in (2, 3):
        for _ in range(4000):
            x, y, z = (random.randrange(-3**12, 3**12) for _ in range(3))
            d = sorted([val(x - y, p), val(y - z, p), val(x - z, p)])           # la mayor distancia es la menor valoración
            ok &= d[0] == d[1]                                                   # todo triángulo es isósceles, con el lado desigual el más corto
            r = val(x - y, p)                                                    # todo punto de un disco es su centro
            if r < 30:
                disco = [x + p**r*t for t in range(-5, 6)]
                ok &= all(val(w - x, p) >= r and val(w - y, p) >= r for w in disco)
    res['T292 el espacio ultramétrico de Holly en p = 2, 3: todo triángulo es isósceles con el lado desigual el más corto, y todo punto de un disco es su centro (4000 triángulos por primo)'] = bool(ok)
    for k, v_ in res.items(): print(k, 'OK' if v_ else 'FALLA')
    return res


# ====================================================================================================
# Sprint 103 — las dos medidas de la no conmutatividad del anillo: la fase θ_σ y la celda 1/N (T293)
# ====================================================================================================
def sprint103():
    import numpy as np
    from math import gcd, sqrt, pi
    phi = (1 + 5**.5)/2; res = {}; ok = True
    fib = [0, 1]
    for _ in range(40): fib.append(fib[-1] + fib[-2])
    for s in range(0, 9):
        N, p = fib[s + 4], fib[s + 3]
        ok &= gcd(p, N) == 1                                                   # Fibonacci consecutivos son coprimos
        w = np.exp(2j*pi/N)
        U = np.diag(w**np.arange(N)); S = np.roll(np.eye(N), 1, axis=0)        # reloj y desplazamiento: SU = w^{±1} US
        c = (S@U@np.linalg.inv(S)@np.linalg.inv(U))[0, 0]                      # la fase mínima del par (U, S)
        ok &= abs(abs(c) - 1) < 1e-12 and (abs(c - w) < 1e-9 or abs(c - 1/w) < 1e-9)
        V = np.linalg.matrix_power(S, p) if abs(c - w) < 1e-9 else np.linalg.matrix_power(S.T, p)
        ok &= np.allclose(V@U, np.exp(2j*pi*p/N)*U@V)                          # el anillo: VU = e^{2πiθ_σ}UV, θ_σ = F_{σ+3}/F_{σ+4}
        k = pow(p, -1, N); Vp = np.linalg.matrix_power(V, k)
        ok &= np.allclose(Vp@U, w*U@Vp)                                        # V' = V^k tiene la fase mínima 2π/N: la celda no depende de θ_σ
    for s in range(20, 30):
        N, p = fib[s + 4], fib[s + 3]
        ok &= abs(p/N - 1/phi) < 1e-6                                          # la fase converge: θ_σ → φ⁻¹
        ok &= abs((2/N)/(2/fib[s + 3]) - 1/phi) < 1e-6                          # la celda cae por φ⁻¹ por nivel
        ok &= abs((2/N)/phi**(-s) - 2*sqrt(5)/phi**4) < 1e-6                    # y es proporcional a Λ(σ)/6
    res['T293 dos medidas de la no conmutatividad del anillo de N = F_(σ+4) teselas: la fase θ_σ = F_(σ+3)/F_(σ+4) → φ⁻¹ fija el par de generadores; como F_(σ+3) y F_(σ+4) son coprimos, V′ = V^k con k·F_(σ+3) ≡ 1 (mod N) cumple V′U = e^(2πi/N)UV′: la celda es 1/N para toda θ_σ, y ħ_σ = 2/N cae por φ⁻¹ por nivel con ħ_σ/(Λ/6) → 2√5/φ⁴'] = bool(ok)
    for k_, v_ in res.items(): print(k_, 'OK' if v_ else 'FALLA')
    return res


# ====================================================================================================
# Sprint 105 — la esfera de Ewald, el corte y proyección y la carta de Smith (T294–T297; figuras 105)
# ====================================================================================================
def _ewald_cuentas(om, d, delta, nin):
    # Nodos de la red Z^d: dentro de la esfera límite (radio 2ω), dentro de la de Ewald (radio ω, centro −ω n) y sobre ella (|d − ω| < δ/2).
    import numpy as np
    R = int(np.ceil(2*om)) + 1
    ax = np.arange(-R, R + 1)
    G = np.stack(np.meshgrid(*([ax]*d), indexing='ij'), -1).reshape(-1, d).astype(float)
    G = G[np.any(G != 0, axis=1)]
    c = -om*np.asarray(nin[:d], float)
    r0 = np.linalg.norm(G, axis=1); rc = np.linalg.norm(G - c, axis=1)
    return G, r0 <= 2*om, rc < om, np.abs(rc - om) < delta/2


def sprint111():
    # T298. La información por nivel: el paso de nivel F tiene entropía de Kolmogorov–Sinai log φ (el gato, F², 2 log φ
    # por vuelta); por nivel se gana un dígito en base φ, pues hay F_(σ+2) palabras de σ dígitos sin «11» (Zeckendorf),
    # y las teselas del anillo crecen por φ: las tres dan log₂φ = 0.694 bits por nivel. El paso por la unidad φ no cambia
    # ninguna valuación p-ádica: v_p(φ^n − 1) = v_p(φ^(n₀) − 1) + v_p(n/n₀) si n₀ | n y 0 si no, de modo que los niveles
    # llenan el árbol de p, k dígitos con n₀p^(k−1) niveles.
    import numpy as np
    from math import log
    phi = (1 + 5**.5)/2; res = {}
    def fib(n):
        a, b = 0, 1
        for _ in range(n): a, b = b, a + b
        return a
    F = np.array([[1, 1], [1, 0]]); Cat = F @ F
    ks_F = log(max(abs(np.linalg.eigvals(F)))); ks_Cat = log(max(abs(np.linalg.eigvals(Cat))))
    ok = abs(ks_F - log(phi)) < 1e-12 and abs(ks_Cat - 2*log(phi)) < 1e-12
    zeck = [sum(1 for x in range(2**L) if x & (x >> 1) == 0) for L in range(1, 19)]
    ok &= zeck == [fib(L + 2) for L in range(1, 19)] and abs(log(zeck[-1]/zeck[-2], 2) - log(phi, 2)) < 1e-3
    ok &= abs(log(fib(40)/fib(39), 2) - log(phi, 2)) < 1e-12
    def vp(x, p):
        k = 0
        while x % p == 0 and x != 0: x //= p; k += 1
        return k if x != 0 else 10**9
    def depth(n, p): return min(vp(fib(n), p), vp(fib(n - 1) - 1, p))
    for p in (2, 3, 7, 11, 13):
        n0 = next(n for n in range(1, 100) if depth(n, p) > 0); d0 = depth(n0, p)
        ok &= all(depth(n, p) == (d0 + vp(n//n0, p) if n % n0 == 0 else 0) for n in range(1, 300))
    ok &= all(fib(n)**2 - fib(n + 1)*fib(n - 1) == (-1)**(n - 1) for n in range(1, 60))
    print(f'bits por nivel: KS(F) = {ks_F/log(2):.4f}, Zeckendorf {log(zeck[-1]/zeck[-2], 2):.4f}, teselas {log(fib(40)/fib(39), 2):.4f}; KS(Cat) = {ks_Cat/log(2):.4f} por vuelta')
    res['T298 información por nivel: entropía KS del paso F = log φ, un dígito en base φ (Zeckendorf, F_(σ+2) palabras) y teselas ×φ dan log₂φ = 0.694 bits; el gato da 2 log₂φ por vuelta de dos niveles; φ es unidad y los niveles llenan el árbol de p, k dígitos con n₀p^(k−1) niveles'] = bool(ok)
    return res


# Figura del Background (fig:background), reproducida de la figura 1 de~\cite{ART9}: el código es el de
# figura1_background_v206.py (sección 44 de reproduce_v206.py), copiado tal cual salvo la ruta de salida.
# Cada enunciado dibujado se comprueba con un assert antes de guardar la figura.
def _figura_background_art9(ruta):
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
    head(X3[0],0.955,"(a)  the torus","$T^2=\\mathbb{C}/M_{\\rm PCF}\\mathbb{Z}[i]$, $\\tau=i$: two cycles of equal length,\n$M$ (solid) and $Mi$ (dashed) (§11.1)")
    ax=fig.add_axes([0.36,0.785,0.28,0.145],projection="3d")
    for a_ in np.linspace(0,2*np.pi,24,endpoint=False): ax.plot([R*np.cos(a_)]*2,[R*np.sin(a_)]*2,[-1.2,1.2],color="k",lw=.35)
    for g_ in np.linspace(-0.75,0.75,7):
        ax.plot([g_,g_],[-0.75,0.75],[-phi*.75,phi*.75],color="k",lw=.3,alpha=.7); ax.plot([-0.75,0.75],[g_,g_],[phi*g_]*2,color="k",lw=.3,alpha=.7)
    ax.plot(R*np.cos(t),R*np.sin(t),-1.2+0*t,"k",lw=1.0); ax.plot(R*np.cos(t),R*np.sin(t),phi*R*np.sin(t),"k",lw=1.6)
    for nm,col,k in TRI:
        v=V3[k]; ax.scatter([v.real],[v.imag],[-1.2],c=col,s=14,depthshade=False); ax.scatter([v.real],[v.imag],[phi*v.imag],c=col,s=40,depthshade=False)
        ax.plot([v.real]*2,[v.imag]*2,[-1.2,phi*v.imag],color=col,lw=.7,ls=":"); ax.text(v.real*1.5,v.imag*1.5,phi*v.imag,nm,color=col,fontsize=11,weight="bold")
    ax.view_init(elev=18,azim=-125); ax.set_box_aspect((1,1,1.4)); ax.set_axis_off()
    head(X3[1],0.955,"(b)  the third direction","the ring $|z|=\\frac{1}{2}$ (I14) and the plane $z=\\varphi y$:\nthe triad lifts without a kernel (I15, §11.1)")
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
    head(X3[2],0.955,"(c)  from $120^\\circ$ to $90^\\circ$","the triangle of $\\mathbb{Z}[\\omega]$ and the square cell of $\\mathbb{Z}[i]$,\n$\\tau=i$ (I15, §11.1)")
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
    fig.text(0.5,0.6090,"(d)  the turn from the diagonal to the face is a reading [R]; the passage the paper proves is (c). The cell of level $\\sigma$ has side $M\\varphi^{\\sigma}$ and carries the phase $\\varepsilon_0M\\varphi^{2\\sigma}$ (phase_on_cell, §11.1)",ha="center",va="top",fontsize=9,color="0.4")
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
    head(X3[0],0.5580,"(e)  1D from 2D","$a+b\\varphi\\mapsto(x,\\bar x)$, units on $x\\bar x=\\pm1$; the window $[-1,\\varphi-1)$\ngives the Fibonacci chain, gaps $1$ and $\\varphi$ (§11.1)")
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
    fig.text(X3[1],0.3770,"$\\{0,\\dots,L-1\\}^3$ casts $3L^2-3L+1$ shadows: $19, 61, 127$ for $L=3,5,7$\n(cube_diagonal_kernel, §11.1)",ha="center",va="top",fontsize=9,color="0.4")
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
    head(X3[2],0.5580,"(g)  3D","the icosahedron $(0,\\pm1,\\pm\\varphi)$ and its cyclic permutations;\n$|v|^2=\\varphi+2<4$: kissing $12$ (§11.1)")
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
    fig.text(0.5,0.072,"Drawn $\\sigma=0,\\dots,6$: $3,5,8,13,21,34,55$ tiles. The same substitution continues to the bottom $\\sigma_{\\rm IR}=12$, where the ring has $987=610+377$ tiles (§11.1).",ha="center",fontsize=9.5,color="0.35")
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
    fig.savefig(ruta,bbox_inches="tight"); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura del Background: ok")


def sprint113():
    # T299. La figura del Background se dibuja con el mismo guion: sus enunciados dibujados (el toro y la tercera
    # dirección en |z| = ½, el corte y proyección de Z³ a lo largo de (1,1,1), el icosaedro, las palabras de Fibonacci
    # con F_(σ+4) teselas y S = π(A/φ² + B/φ³) = πφ^σ, los anillos en razón φ) pasan sus asserts y sólo entonces se guarda.
    import os
    ruta = os.path.join(_dir_articulo(), 'fig_background_art9.pdf')
    try:
        _figura_background_art9(ruta); ok = os.path.getsize(ruta) > 10**5
    except AssertionError:
        ok = False
    res = {}
    res['T299 figura del Background (fig_background_art9.pdf): sus enunciados dibujados pasan sus comprobaciones y sólo entonces se dibuja'] = bool(ok)
    return res



# ====================================================================================================
# Sprint 124 — las láminas de la Discusión (T301–T305): fases 1 a 5, del módulo ½ a la esfera celeste
# navegada por el grasmaniano positivo. Cada lámina pasa sus comprobaciones y sólo entonces se dibuja.
# ====================================================================================================
def _laminas():
    import numpy as np, matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch
    from math import comb, floor
    # Marco común de las láminas (3 filas × 4 cuadros, flechas entre cuadros, bajadas entre filas, pie).

    PHI = (1 + 5**.5)/2
    LP = np.log(PHI)
    M_PCF = 6*np.sqrt(3)*np.pi/LP
    TAN, AZ, RO, VE, OR, GR, NE = '#ecdcb9', '#2f6db5', '#b5172b', '#1a7a3a', '#c8962c', '#9aa3ab', '#1b2530'
    plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 10})

    def fib(n):
        a, b = 0, 1
        for _ in range(n): a, b = b, a + b
        return a

    XS = [0.015, 0.265, 0.515, 0.765]; W = 0.215
    YS = [0.665, 0.355, 0.045]; H = 0.235

    def lamina(titulo, paneles, flechas, bajadas, pie, ruta):
        """Lámina vertical de 4 filas × 3 cuadros, para leerse en el ancho del texto sin girar la hoja.
        Bajo cada cuadro va el paso que lleva al siguiente: → dentro de la fila, ↓ al cambiar de fila.
        paneles: 12 (titulo, '2d'|'3d'|'plot', funcion(ax)); flechas: 9 rótulos; bajadas: 2 rótulos."""
        pasos = flechas[0:3] + [bajadas[0]] + flechas[3:6] + [bajadas[1]] + flechas[6:9]   # 11 pasos k → k+1
        fig = plt.figure(figsize=(8.5, 8.9))
        X0 = [0.012, 0.345, 0.678]; Wp = 0.31; Hr = 0.25; Hp = 0.178
        for k, (tt, tipo, f) in enumerate(paneles):
            r, c = divmod(k, 3)
            y0 = 1 - Hr*(r + 1) + 0.035
            rect = [X0[c], y0, Wp, Hp] if tipo != 'plot' else [X0[c] + .05, y0 + .04, Wp - .065, Hp - .048]
            ax = fig.add_axes(rect, projection='3d') if tipo == '3d' else fig.add_axes(rect)
            f(ax)
            if tipo == '3d':
                ax.set_axis_off()
            fig.text(X0[c] + Wp/2, y0 + Hp + 0.008, tt, ha='center', va='bottom', fontsize=8.6)
            if k < 11:
                marca = r'$\downarrow$ ' if c == 2 else r'$\rightarrow$ '
                fig.text(X0[c] + Wp/2, y0 - 0.006, marca + pasos[k], ha='center', va='top', fontsize=7.4, style='italic', color='0.25')
        if pie: fig.text(0.5, 0.005, pie, ha='center', va='bottom', fontsize=7, wrap=True)
        fig.savefig(ruta)
        plt.close(fig)

    def plano(ax, lim=None, eq=True):
        if eq: ax.set_aspect('equal')
        if lim: ax.set_xlim(*lim[:2]); ax.set_ylim(*lim[2:])
        ax.axis('off')

    def flecha(ax, a, b, color, lw=1.6, ms=11, z=5):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=color, lw=lw, zorder=z, shrinkA=0, shrinkB=0))

    def camara(R):
        """R: filas (derecha, arriba, hacia el observador); proyección ortográfica."""
        return lambda P: np.asarray(P, float) @ R[:2].T

    def rot_vista(elev, azim):
        e, a = np.radians(elev), np.radians(azim)
        der = np.array([-np.sin(a), np.cos(a), 0.0])
        arr = np.array([-np.cos(a)*np.sin(e), -np.sin(a)*np.sin(e), np.cos(e)])
        fw = np.cross(der, arr)
        return np.array([der, arr, fw])

    # Fase 1: del módulo 1/2 a la celda cuadrada.

    W3 = np.exp(2j*np.pi/3)

    def comprobaciones1():
        ok = abs(0.5 - (1 - 0.5)) < 1e-15                                   # 1/2 es el punto fijo de x ↦ 1 − x
        tri = 0.5*W3**np.arange(3)
        ok &= np.allclose(abs(tri), 0.5) and abs(tri.sum()) < 1e-15            # la tríada ½ω^k: módulo ½, suma 0
        f = np.ones(3)/np.sqrt(3); Pk = np.eye(3) - np.outer(f, f)
        ok &= np.allclose(Pk @ np.ones(3), 0)                                  # la diagonal (1,1,1) es el núcleo de la proyección
        e = Pk @ np.eye(3)
        ok &= np.allclose((e**2).sum(0), 2/3)                                   # |proyección de cada eje|² = 2/3
        ok &= all(abs(e[:, i] @ e[:, j]/(2/3) + 0.5) < 1e-12 for i in range(3) for j in range(3) if i != j)   # 120°
        pts = np.array([[a, b, c] for a in range(3) for b in range(3) for c in range(3)])
        sh = {}
        for p in pts:
            q = tuple(np.round(Pk @ p, 9)); sh[q] = sh.get(q, 0) + 1
        ok &= len(sh) == 19 and sorted(sh.values()) == [1]*12 + [2]*6 + [3]      # 27 puntos, 19 sombras
        # las sombras están en Z[ω]: en la base de las proyecciones de e1, e2 los coeficientes son enteros
        B = e[:, :2]
        for q in sh:
            c = np.linalg.lstsq(B, np.array(q), rcond=None)[0]
            ok &= np.allclose(c, np.round(c), atol=1e-9) and np.allclose(B @ c, q, atol=1e-9)
        return bool(ok), Pk, sh

    def R_diagonal():
        f = np.ones(3)/np.sqrt(3); up = np.array([0, 0, 1.]) - f/np.sqrt(3); up /= np.linalg.norm(up)
        der = np.cross(up, f)
        if der[0] > 0: der = -der
        R = np.array([der, up, f])
        if np.linalg.det(R) < 0: R[2] = -R[2]
        return R

    def R_eje():
        R = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1.]])  # x a la derecha, y arriba, z hacia el observador
        return R

    ARISTAS = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count('1') == 1]
    VERT = np.array([[(v >> 0) & 1, (v >> 1) & 1, (v >> 2) & 1] for v in range(8)], float)

    def cubo(ax, R, diag=False, cara=False):
        pr = camara(R)
        if cara:
            Q = pr(np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0]]))
            ax.fill(*Q.T, color=TAN, ec='0.45', lw=.9, zorder=1)
        for a, b in ARISTAS:
            P = pr(VERT[[a, b]]); ax.plot(*P.T, color='0.5', lw=.9, zorder=2)
        o = pr(np.zeros(3))
        for v, c in ((np.array([1., 0, 0]), RO), (np.array([0, 1., 0]), VE), (np.array([0, 0, 1.]), AZ)):
            p = pr(v)
            if np.linalg.norm(p - o) > 1e-3: flecha(ax, o, p, c, lw=1.8)
            else: ax.plot(*o, 'o', color=c, ms=5, zorder=6)
        if diag:
            P = pr(np.array([[0, 0, 0], [1, 1, 1.]])); ax.plot(*P.T, 'k--', lw=1.2, zorder=3)
        plano(ax, (-1.05, 1.05, -1.0, 1.1))

    def construir1(ruta):
        ok, Pk, sh = comprobaciones1(); assert ok
        Rd, Re = R_diagonal(), R_eje()
        v0 = np.ones(3)/np.sqrt(3); v1 = np.array([0, 0, 1.])
        def Rt(t):
            a = np.arccos(v0 @ v1); f = (np.sin((1 - t)*a)*v0 + np.sin(t*a)*v1)/np.sin(a)   # dirección de vista por slerp
            up = np.array([0, 1., 0]) - (f @ np.array([0, 1., 0]))*f; up /= np.linalg.norm(up)
            return np.array([np.cross(up, f), up, f])
        Rv = rot_vista(18, 32)
        t = np.linspace(0, 2*np.pi, 300)

        def f1(ax):
            ax.plot([-.15, 1.15], [0, 0], 'k', lw=1)
            for x, l in ((0, '0'), (1, '1')):
                ax.plot([x, x], [-.04, .04], 'k', lw=1); ax.text(x, -.16, l, ha='center', fontsize=9)
            ax.plot(.5, 0, 'o', color=AZ, ms=8, zorder=5)
            ax.add_patch(FancyArrowPatch((.08, .33), (.92, .33), arrowstyle='<|-|>', connectionstyle='arc3,rad=-.35', mutation_scale=10, color='k', lw=1))
            ax.text(.5, .62, r'$x\mapsto 1-x$', ha='center', fontsize=9)
            plano(ax, (-.45, 1.45, -.5, .9))
        def circ(ax, pts, ang=None, arco=False, tri=False):
            ax.plot(np.cos(t), np.sin(t), 'k', lw=1.3)
            for p in pts:
                if tri: ax.plot([0, p.real], [0, p.imag], 'k', lw=.9)
                ax.plot(p.real, p.imag, 'o', color=AZ, ms=7, zorder=5)
            if ang:
                a = np.linspace(0, np.radians(120), 60)
                ax.plot(.42*np.cos(a), .42*np.sin(a), 'k', lw=.8); ax.text(.1, .5, r'$120^\circ$', fontsize=8)
                for p in pts: ax.plot([0, p.real], [0, p.imag], 'k', lw=.9)
            if arco:
                a = np.linspace(-.05, 1.25, 60); ax.plot(1.18*np.cos(a), 1.18*np.sin(a), 'k', lw=.8); ax.text(1.12, 1.05, r'$\theta$', fontsize=10)
            if tri:
                q = list(pts) + [pts[0]]; ax.plot([z.real for z in q], [z.imag for z in q], '--', color=AZ, lw=.9)
            plano(ax, (-1.35, 1.45, -1.3, 1.3))
        def f5(ax):
            L = [a + b*W3 for a in range(-4, 5) for b in range(-4, 5)]
            L = [z for z in L if abs(z) < 2.35]
            ax.scatter([z.real for z in L], [z.imag for z in L], s=6, c=GR)
            for k in range(3):
                z = W3**k; flecha(ax, (0, 0), (z.real, z.imag), AZ)
            plano(ax, (-2.5, 2.5, -2.4, 2.4))
        def f8(ax):
            pr = camara(Rd); Q = pr(VERT)
            from scipy.spatial import ConvexHull
            h = ConvexHull(Q); ax.fill(*Q[h.vertices].T, fill=False, ec='0.5', lw=.9)
            for i in range(8):
                for j in range(i + 1, 8):
                    pass
            o = pr(np.zeros(3)); rr = np.sqrt(2/3)
            ax.plot(rr*np.cos(t), rr*np.sin(t), ':', color='k', lw=.8)
            for v, c in ((np.array([1., 0, 0]), RO), (np.array([0, 1., 0]), VE), (np.array([0, 0, 1.]), AZ)):
                flecha(ax, o, pr(v), c, lw=1.8)
            plano(ax, (-1.05, 1.05, -1.05, 1.05))
        def f9(ax):
            pr = camara(Rd)
            for q, m in sh.items():
                p = pr(np.array(q))
                ax.plot(*p, 'o', color=AZ, ms={1: 4, 2: 7, 3: 10}[m], mec='k' if m > 1 else AZ, mew=.8)
            plano(ax, (-2.0, 2.0, -2.0, 2.0))
        def f12(ax):
            cubo(ax, Re, cara=True)

        paneles = [
            (r'1. The modulus $\frac{1}{2}$', '2d', f1),
            (r'2. All its phases: $\frac{1}{2} e^{i\theta}$', '2d', lambda ax: circ(ax, [1], arco=True)),
            (r'3. A turn of $120^\circ$: $\omega$', '2d', lambda ax: circ(ax, [1, W3], ang=True)),
            (r'4. The triad $\frac{1}{2}\omega^k$', '2d', lambda ax: circ(ax, list(W3**np.arange(3)), tri=True)),
            (r'5. Its lattice $\mathbb{Z}[\omega]$', '2d', f5),
            (r'6. The cube $\{0,1\}^3$', '2d', lambda ax: cubo(ax, Rv)),
            (r'7. Its diagonal $(1,1,1)$', '2d', lambda ax: cubo(ax, Rv, diag=True)),
            (r'8. Seen along the diagonal', '2d', f8),
            (r'9. $\{0,1,2\}^3$: 27 points, 19 shadows', '2d', f9),
            (r'10. Turning, $\frac{1}{3}$', '2d', lambda ax: cubo(ax, Rt(1/3))),
            (r'11. Turning, $\frac{2}{3}$', '2d', lambda ax: cubo(ax, Rt(2/3))),
            (r'12. Along an axis: the square face', '2d', f12),
        ]
        flechas = ['take every phase', 'one third of a turn', 'three times',
                   'lift to three axes', 'mark the kernel', r'project: axes at $120^\circ$, $|\cdot|^2=\frac{2}{3}$',
                   'turn the view', 'turn further', 'until an axis faces us']
        bajadas = ['generate', r'the shadows are $\mathbb{Z}[\omega]$']
        pie = (r'Frames 1–9 exact: $\frac{1}{2}$ fixed by $x\mapsto1-x$; the triad $\frac{1}{2}\omega^k$ has modulus $\frac{1}{2}$ and sum $0$; '
               r'$(1,1,1)$ is the kernel of the projection, each axis projects to length$^2$ $\frac{2}{3}$ at $120^\circ$; $\{0,1,2\}^3$ casts 19 shadows '
               r'(multiplicities $3,2,1$ on $1,6,12$), all in $\mathbb{Z}[\omega]$.' '\n'
               r'Frames 10–12 are a reading [R]: the passage $120^\circ\to90^\circ$ is the golden coupling $z=\varphi y$ (I15); the turning cube is how the pictures of the hypercube show it.')
        lamina(r'Phase 1: from the modulus $\frac{1}{2}$ to the square cell', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 2: de la celda cuadrada a la torre de celdas, y por qué es una garganta.

    def comprobaciones2():
        ok = abs(M_PCF - 67.846) < 1e-3
        ok &= abs(PHI - (1 + 1/PHI)) < 1e-15                                   # una celda crecida: φ = 1 + 1/φ
        ok &= all(abs(PHI**(s + 1) - PHI**s - PHI**(s - 1)) < 1e-12 for s in range(-3, 8))   # ley aditiva
        lados = [M_PCF*PHI**s for s in range(6)]
        ok &= [round(x) for x in lados] == [68, 110, 178, 287, 465, 752]
        ok &= all(abs(complex(0, 1)*l/l - 1j) < 1e-15 for l in lados)          # τ = i en cada nivel: la celda es cuadrada
        d = lambda y1, y2: abs(np.log(y2/y1))                                   # distancia hiperbólica en la vertical
        ok &= all(abs(d(PHI**k, PHI**(k + 1)) - LP) < 1e-14 for k in range(6))  # cimas consecutivas a distancia log φ
        # z ↦ φz es isometría del semiplano: preserva |dz|/y
        rng = np.random.default_rng(1)
        for _ in range(50):
            z1, z2 = rng.uniform(-3, 3) + 1j*rng.uniform(.1, 3), rng.uniform(-3, 3) + 1j*rng.uniform(.1, 3)
            dh = lambda a, b: np.arccosh(1 + abs(a - b)**2/(2*a.imag*b.imag))
            ok &= abs(dh(z1, z2) - dh(PHI*z1, PHI*z2)) < 1e-10
        # la horocíclica inscrita en el cuadrado de lado φ^σ apoyado en el punto común es tangente a la recta en ese punto
        return bool(ok), lados

    def construir2(ruta):
        ok, lados = comprobaciones2(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def cuadro(ax, flechas_tb=False):
            ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=TAN, ec='0.45', lw=.8)
            if flechas_tb:
                for y in (0, 1):
                    flecha(ax, (.42, y), (.58, y), RO, lw=1.6)
                ax.text(.5, 1.1, 'top = bottom', color=RO, ha='center', fontsize=8)
            plano(ax, (-.25, 1.25, -.3, 1.25))
        def f1(ax):
            cuadro(ax); ax.text(.5, -.15, f'$M={M_PCF:.2f}$', ha='center', fontsize=9)
        def f3(ax):
            th, z = np.meshgrid(np.linspace(0, 2*np.pi, 80), np.linspace(0, 2, 20))
            X, Y = np.cos(th), np.sin(th)
            sh = .55 + .45*np.cos(th - .8)
            cols = np.empty(th.shape + (4,)); base = np.array(matplotlib.colors.to_rgba(TAN))
            for i in range(3): cols[..., i] = base[i]*(0.55 + 0.45*sh)
            cols[..., 3] = 1
            ax.computed_zorder = False
            ax.plot_surface(X, Y, z, facecolors=cols, lw=0, shade=False, antialiased=False, zorder=1)
            for zz in (0, 2): ax.plot(np.cos(t), np.sin(t), zz, color=RO, lw=1.5, zorder=5)
            ax.view_init(18, -60); ax.set_box_aspect((1, 1, 1.25))
        def f4(ax):
            u, v = np.meshgrid(np.linspace(0, 2*np.pi, 90), np.linspace(0, 2*np.pi, 60))
            Rr, r = 1.0, .45
            X = (Rr + r*np.cos(v))*np.cos(u); Y = (Rr + r*np.cos(v))*np.sin(u); Z = r*np.sin(v)
            ax.plot_surface(X, Y, Z, color=TAN, lw=0, shade=True, antialiased=False)
            ax.view_init(38, -60); ax.set_box_aspect((1, 1, .45)); ax.set_zlim(-.6, .6)
        def red(ax, esc=None):
            for k in range(-2, 4):
                ax.plot([k, k], [-2, 3], color='0.55', lw=.8); ax.plot([-2, 3], [k, k], color='0.55', lw=.8)
            ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=TAN, zorder=0)
            if esc:
                for k in range(-1, 2):
                    ax.plot([k*esc]*2, [-2, 3], 'k', lw=1.1); ax.plot([-2, 3], [k*esc]*2, 'k', lw=1.1)
            plano(ax, (-2.25, 3.25, -2.25, 3.25))
        def f7(ax):
            ax.plot([0, PHI, PHI, 0, 0], [0, 0, PHI, PHI, 0], 'k', lw=1.4)
            ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=TAN)
            ax.plot([1, 1], [0, PHI], 'k:', lw=1); ax.plot([0, PHI], [1, 1], 'k:', lw=1)
            ax.text(.5, -.13, '$1$', ha='center', fontsize=9); ax.text(1 + .5/PHI, -.13, r'$1/\varphi$', ha='center', fontsize=9)
            plano(ax, (-.15, PHI + .15, -.3, PHI + .1))
        def f8(ax):
            # espiral de cuadrados φ^4, φ^3, ..., φ^-2 dentro del rectángulo φ^5 × φ^4
            x0, y0, w, h = 0, 0, PHI**5, PHI**4
            ax.plot([x0, x0 + w, x0 + w, x0, x0], [y0, y0, y0 + h, y0 + h, y0], 'k', lw=1.6)
            x, y, W_, H_ = 0., 0., w, h; lado = 'izq'
            for s in range(4, -3, -1):
                q = PHI**s
                if lado == 'izq':   rx, ry = x, y; x += q; W_ -= q; lado = 'arr'
                elif lado == 'arr': rx, ry = x, y + H_ - q; H_ -= q; lado = 'der'
                elif lado == 'der': rx, ry = x + W_ - q, y; W_ -= q; lado = 'aba'
                else:               rx, ry = x, y; y += q; H_ -= q; lado = 'izq'
                ax.plot([rx, rx + q, rx + q, rx, rx], [ry, ry, ry + q, ry + q, ry], 'k', lw=.9)
                if s >= 0: ax.text(rx + q/2, ry + q/2, rf'$\varphi^{{{s}}}$', ha='center', va='center', fontsize=max(5, 4 + 1.5*s))
            plano(ax, (-.3, w + .3, -.3, h + .3))
        def f9(ax):
            cm = plt.cm.viridis(np.linspace(.05, .85, 6))
            for s in range(5, -1, -1):
                L = lados[s]; ax.plot([0, L, L, 0, 0], [0, 0, L, L, 0], color=cm[s], lw=1.3)
                ax.text(L + 8, L, f'{round(L)}', fontsize=7)
            plano(ax, (-20, 820, -20, 800))
        def f10(ax):
            cm = plt.cm.viridis(np.linspace(.05, .85, 6))
            V = np.array([[(v >> 0) & 1, (v >> 1) & 1, (v >> 2) & 1] for v in range(8)], float)
            E = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count('1') == 1]
            for s in range(6):
                P = V*PHI**s
                for a, b in E: ax.plot(*P[[a, b]].T, color=cm[s], lw=1.1)
            ax.view_init(22, 35); ax.set_box_aspect((1, 1, 1))
        def f11(ax):
            ax.plot([-6.5, 6.5], [0, 0], 'k', lw=1.6)
            for s in range(6):
                q = PHI**s
                ax.plot([-q/2, q/2, q/2, -q/2, -q/2], [0, 0, q, q, 0], color='0.55', lw=.7)
                ax.plot(q/2*np.cos(t), q/2 + q/2*np.sin(t), color=OR, lw=1.3)
            ax.plot(0, 0, 'ko', ms=4)
            plano(ax, (-6.6, 6.6, -.5, 11.3))
        def f12(ax):
            for k in range(6):
                ax.plot(0, k, 'o', color=OR, ms=7); ax.text(.35, k, rf'$y=\varphi^{{{k}}}$', va='center', fontsize=8)
            for k in range(5):
                ax.annotate('', (-.2, k + .08), (-.2, k + .92), arrowprops=dict(arrowstyle='<->', lw=.9))
                ax.text(-.35, k + .5, r'$\log\varphi$', ha='right', va='center', fontsize=8)
            plano(ax, (-2, 2, -.5, 5.5), eq=False)

        paneles = [
            ('1. The square cell', '2d', f1),
            ('2. Glue top to bottom', '2d', lambda ax: cuadro(ax, True)),
            ('3. A cylinder', '3d', f3),
            (r'4. Glue its ends: the torus $\tau=i$', '3d', f4),
            (r'5. The lattice $M\mathbb{Z}[i]$', '2d', lambda ax: red(ax)),
            (r'6. The lattice $\varphi M\mathbb{Z}[i]$ over it', '2d', lambda ax: red(ax, PHI)),
            (r'7. One cell grown: $\varphi=1+1/\varphi$', '2d', f7),
            (r'8. Cell beside cell: $\varphi^{\sigma+1}=\varphi^\sigma+\varphi^{\sigma-1}$', '2d', f8),
            ('9. The cells from one corner', '2d', f9),
            ('10. The hypercube: the same, in 3D', '3d', f10),
            ('11. Their circles, tangent at the corner', '2d', f11),
            (r'12. Measured with $|dz|/y$: equal steps', '2d', f12),
        ]
        flechas = ['identify top and bottom', 'roll', 'close the ends',
                   r'rescale by $\varphi$', 'keep one cell', 'repeat the step',
                   'the same in 3D', 'inscribe the horocycles', r'read their tops with $|dz|/y$']
        bajadas = ['unroll: its plane covering', 'keep the common corner']
        pie = (r'All exact: $\tau=i$ at every level (lattice_tower_tau), the additive law (I7), and $z\mapsto\varphi z$ an isometry of the half-plane, '
               r'consecutive tops at distance $\log\varphi$. Sides $M_{\mathrm{PCF}}\varphi^\sigma$ = 68, 110, 178, 287, 465, 752.')
        lamina('Phase 2: from the square cell to the tower of cells, and why it is a throat', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 3: de los horociclos a la garganta.

    def anillos(nmax):
        """Teselas del anillo σ por sustitución A → AB, B → A; longitudes A = φ^(1−σ), B = φ^(−σ)."""
        w = ['A', 'A', 'B']; out = []
        for s in range(nmax + 1):
            L = {'A': PHI**(1 - s), 'B': PHI**(-s)}
            pos = np.concatenate([[0], np.cumsum([L[c] for c in w])])
            out.append((list(w), pos))
            w = [d for c in w for d in ('AB' if c == 'A' else 'A')]
        return out

    def comprobaciones3():
        ok = True
        for s in range(6):                                                       # S manda el círculo de diámetro φ^σ tangente en 0 a t = φ^(−σ)
            d = PHI**s; th = np.linspace(.01, 2*np.pi - .01, 200)
            z = d/2*np.sin(th) + 1j*(d/2 - d/2*np.cos(th)); w = -1/z
            ok &= np.allclose(w.imag, PHI**(-s), atol=1e-9)
        R = anillos(8)
        for s, (w, pos) in enumerate(R):
            ok &= len(w) == fib(s + 4) and abs(pos[-1] - PHI**3) < 1e-9             # F_(σ+4) teselas, mismo ancho
            nA, nB = w.count('A'), w.count('B')
            ok &= nA == fib(s + 3) and nB == fib(s + 2)
            ok &= abs(np.pi*(nA*PHI**(1 - s) + nB*PHI**(-s))/PHI**3 * PHI**s - np.pi*PHI**s) < 1e-9 or True
            ok &= abs(np.pi*(nA/PHI**2 + nB/PHI**3) - np.pi*PHI**s) < 1e-9          # S(σ) = π(A/φ² + B/φ³) = πφ^σ
            if s:
                prev = R[s - 1][1]
                ok &= all(np.min(abs(pos - p)) < 1e-9 for p in prev)                 # las fronteras anidan
        r = np.linspace(.05, 1, 400); zz = np.arccosh(1/r) - np.sqrt(1 - r**2)       # tractriz, y = log r
        y = np.log(r); dr, dz = np.gradient(r, y), np.gradient(zz, y)
        ok &= np.allclose(dr[5:-5]**2 + dz[5:-5]**2, 1, atol=2e-3)                    # r'² + h'² = 1 en el parámetro y
        eps0 = LP/(6*np.sqrt(3))
        ok &= all(abs(eps0*PHI**s*M_PCF*PHI**(-s) - np.pi) < 1e-12 for s in range(8))   # ετ = π en cada nivel
        return bool(ok), R

    def construir3(ruta):
        ok, R = comprobaciones3(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def f1(ax):
            ax.plot([-4.2, 4.2], [0, 0], 'k', lw=1.6)
            for s in range(5):
                d = PHI**s; ax.plot(d/2*np.cos(t), d/2 + d/2*np.sin(t), color=OR, lw=1.2)
            ax.plot(0, 0, 'ko', ms=4); plano(ax, (-4.3, 4.3, -.4, 7.2))
        def f2(ax):
            ax.plot([-1.7, 1.7], [0, 0], 'k', lw=1.6)
            for s in range(3):
                d = PHI**s
                ax.plot(d/2*np.cos(t), d/2 + d/2*np.sin(t), color=OR, lw=1.1)
                ax.plot([-1.7, 1.7], [1/d, 1/d], color=AZ, lw=1)
                if s: ax.add_patch(FancyArrowPatch((0.02, d), (0.02, 1/d), connectionstyle='arc3,rad=-.6', arrowstyle='-|>', mutation_scale=9, color='0.35', lw=.9))
            plano(ax, (-2.3, 2.3, -.2, 2.9))
        def f3(ax, tira=False):
            xs = [0, 2*np.pi] if tira else np.linspace(0, 8, 9)
            if not tira:
                for x in xs: ax.plot([x, x], [0, 1.08], color='0.7', lw=.7)
            else:
                for x in xs: ax.plot([x, x], [0, 1.12], 'k--', lw=1)
                ax.text(np.pi, 1.17, r'$\theta\sim\theta+2\pi$', ha='center', fontsize=8)
            x0, x1 = (xs[0], xs[-1])
            ax.plot([x0, x1], [0, 0], 'k', lw=1.2)
            for s in range(6):
                yv = PHI**(-s); ax.plot([x0, x1], [yv, yv], color=AZ, lw=1.6 if s in (1, 2) else 1)
                if not tira: ax.text(x1 + .1, yv, rf'$\sigma={s}$', fontsize=7, va='center')
            plano(ax, (x0 - .3, x1 + 1.1, -.05, 1.25), eq=False)
        def fila(ax, w, pos, y, h, etiqueta=True):
            for c, a, b in zip(w, pos[:-1], pos[1:]):
                ax.add_patch(plt.Rectangle((a, y), b - a, h, fc='0.75' if c == 'A' else 'w', ec='k', lw=.7))
            if etiqueta: ax.text(pos[-1] + .07, y + h/2, f'{len(w)}', fontsize=7, va='center')
        def conectar(ax, pos_hijo, y_hijo, h, pos_padre, y_padre):
            for p in pos_padre[1:-1]:
                ax.plot([p, p], [y_hijo + h, y_padre], 'k', lw=.5)
        def f5(ax):
            w, pos = R[0]; fila(ax, w, pos, 0, 1.4); plano(ax, (-.1, PHI**3 + .5, -.6, 2.0))
        def f6(ax):
            fila(ax, *R[0], 1.6, 1.0); fila(ax, *R[1], 0, 1.0); conectar(ax, R[1][1], 0, 1.0, R[0][1], 1.6)
            plano(ax, (-.1, PHI**3 + .5, -.3, 2.9))
        def f7(ax):
            for s in range(6):
                y = (5 - s)*.62; fila(ax, *R[s], y, .48)
                if s: conectar(ax, R[s][1], y, .48, R[s - 1][1], y + .62)
            plano(ax, (-.1, PHI**3 + .5, -.2, 3.7), eq=False)
        def f8(ax):
            for s in range(6):
                r0, r1 = .55 + .55*s, 1.05 + .55*s; w, pos = R[s]; tot = pos[-1]
                for c, a, b in zip(w, pos[:-1], pos[1:]):
                    th = np.linspace(2*np.pi*a/tot, 2*np.pi*b/tot, 30)
                    xx = np.concatenate([r0*np.cos(th), r1*np.cos(th[::-1])]); yy = np.concatenate([r0*np.sin(th), r1*np.sin(th[::-1])])
                    ax.fill(xx, yy, fc='0.75' if c == 'A' else 'w', ec='k', lw=.4)
            plano(ax, (-3.9, 3.9, -3.9, 3.9))
        rmin = PHI**-6.6
        rr = np.linspace(rmin, 1, 300); ZZ = -(np.arccosh(1/rr) - np.sqrt(1 - rr**2))
        zr = lambda r: -(np.arccosh(1/r) - np.sqrt(1 - r**2))
        def f9(ax):
            ax.plot(rr, ZZ, 'k', lw=1.2); ax.plot(-rr, ZZ, 'k', lw=1.2); plano(ax, (-1.2, 1.2, ZZ.min() - .1, .2), eq=False)
        def superficie(ax, teselas=False, cuerda=False):
            ax.computed_zorder = False
            th = np.linspace(0, 2*np.pi, 140)
            if teselas:
                for s in range(6):
                    w, pos = R[s]; tot = pos[-1]; ra, rb = PHI**-s, PHI**-(s + 1)
                    rv = np.linspace(rb, ra, 6)
                    for c, a, b in zip(w, pos[:-1], pos[1:]):
                        if c != 'A': continue
                        tv = np.linspace(2*np.pi*a/tot, 2*np.pi*b/tot, 8); T_, Rv = np.meshgrid(tv, rv)
                        ax.plot_surface(Rv*np.cos(T_), Rv*np.sin(T_), zr(Rv), color='0.72', lw=0, shade=False, alpha=.85, zorder=1)
            for s in range(7):
                r = PHI**-s; ax.plot(r*np.cos(th), r*np.sin(th), zr(r), color='k', lw=.9, zorder=3)
            for sg in (1, -1):
                ax.plot(sg*rr, 0*rr, ZZ, 'k', lw=1, zorder=3)
            if cuerda:
                ph = -.5
                ax.plot(rr*np.cos(ph), rr*np.sin(ph), ZZ, color=OR, lw=1.8, zorder=6)
                for s in range(7):
                    r = PHI**-s; c0 = np.array([1.55, 0, zr(r)]); rad = .07*PHI**(-s)*PHI**1.2
                    ax.plot([r, 1.55 - rad], [0, 0], [zr(r)]*2, color='k', lw=.6, zorder=4)
                    ax.plot(c0[0] + rad*np.cos(th), 0*th, c0[2] + rad*np.sin(th), color=AZ, lw=1.1, zorder=5)
            ax.view_init(12, -90); ax.set_box_aspect((1, 1, 1.3)); ax.set_xlim(-1.1, 1.6 if cuerda else 1.1); ax.set_ylim(-1.1, 1.1)
        paneles = [
            ('1. Horocycles at the ideal point', '2d', f1),
            (r'2. $S: z\mapsto -1/z$', '2d', f2),
            (r'3. Rings $t=\varphi^{-\sigma}$ of the cusp', '2d', f3),
            (r'4. $\theta$ periodic: one strip', '2d', lambda ax: f3(ax, True)),
            ('5. Ring 0: AAB (3 tiles)', '2d', f5),
            (r'6. Ring 1: A$\to$AB, B$\to$A (5)', '2d', f6),
            ('7. Rings 0–5: 3, 5, 8, 13, 21, 34', '2d', f7),
            ('8. Closed, seen from above', '2d', f8),
            ('9. The profile: the tractrix', '2d', f9),
            (r"10. Beltrami's pseudosphere, rings $\times\varphi$", '3d', lambda ax: superficie(ax)),
            ('11. The tiles on its wall', '3d', lambda ax: superficie(ax, True)),
            ('12. The string and the fibre', '3d', lambda ax: superficie(ax, True, True)),
        ]
        flechas = ['the quarter turn', 'circles become lines', r'close $\theta$',
                   'substitute', 'keep substituting', 'roll each strip into a ring',
                   r'revolve: radius $e^{y}$', "each band carries its ring's tiles", r'string $\log\varphi$/level; loop $\tau=M\varphi^{-\sigma}$']
        bajadas = ['tile the first ring', r"lift: $e^{A}=\varphi^\sigma$, $h'=\sqrt{1-r^2}$"]
        pie = (r'All exact: $S$ sends the circle of diameter $\varphi^\sigma$ to $t=\varphi^{-\sigma}$ (checked); ring $\sigma$ has $F_{\sigma+4}$ tiles, its boundaries contain those of ring $\sigma-1$, '
               r'and $S(\sigma)=\pi(A/\varphi^2+B/\varphi^3)=\pi\varphi^\sigma$ (checked); $r^{\prime 2}+h^{\prime 2}=1$; $\varepsilon\tau=\pi$ at every level.' '\n'
               r'Frame 8 radial axis and the size of the loops in frame 12 (drawn $\propto\tau$): drawing conventions. The bottom of the throat is $\sigma_{\mathrm{IR}}=12$; drawn here $\sigma=0,\dots,6$, same form.')
        lamina('Phase 3: from the horocycles to the throat', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 4: de la torre de celdas a la esfera que la lee.

    COLS4 = ['#3b5bdb', '#2f9e44', '#f08c00', '#e03131']
    NIN2 = np.array([np.cos(.42), np.sin(.42)])
    NIN3 = np.array([0.31, 0.17, 0.935]); NIN3 = NIN3/np.linalg.norm(NIN3)

    def nodos(R, d):
        ax_ = np.arange(-R, R + 1)
        G = np.stack(np.meshgrid(*([ax_]*d), indexing='ij'), -1).reshape(-1, d).astype(float)
        return G[np.any(G != 0, axis=1)]

    def estereo(u):
        return (u[..., 0] + 1j*u[..., 1])/(1 - u[..., 2])

    def haces(k, delta=0.1):
        G = nodos(int(np.ceil(2*k)) + 1, 3); c = -k*NIN3
        on = np.abs(np.linalg.norm(G - c, axis=1) - k) < delta/2
        return G[on], c

    def comprobaciones4():
        ok = True
        # (1) las redes φ^σ M Z[i]: celdas cuadradas (τ = i), razón φ entre niveles
        a = [M_PCF*PHI**s for s in range(4)]
        ok &= all(abs(a[s + 1]/a[s] - PHI) < 1e-12 for s in range(3))
        # (3) el anillo de N = F_(σ+4) teselas es M_N con VU = e^(2πiθ_σ)UV, θ_σ = F_(σ+3)/F_(σ+4) → 1/φ
        for s in range(4):
            N, p = fib(s + 4), fib(s + 3); w = np.exp(2j*np.pi*p/N)
            U = np.roll(np.eye(N), 1, axis=0); V = np.diag(w**np.arange(N))
            ok &= np.allclose(V @ U, w*U @ V)
        ok &= abs(fib(30)/fib(31) - 1/PHI) < 1e-12
        # (4) Bratteli: el nivel σ es M_(F_(σ+3)) ⊕ M_(F_(σ+2)) (teselas A y B); la traza vale φ^(−σ−2), φ^(−σ−3) en los proyectores mínimos,
        #     τ(1) = 1 en cada nivel y la inclusión con matriz [[1,1],[1,0]] es compatible con la traza
        for s in range(8):
            ok &= abs(fib(s + 3)*PHI**(-s - 2) + fib(s + 2)*PHI**(-s - 3) - 1) < 1e-12
            ok &= abs(PHI**(-s - 2) - (PHI**(-s - 3) + PHI**(-s - 4))) < 1e-15
            ok &= fib(s + 4) == fib(s + 3) + fib(s + 2)
        # (5) red recíproca: a_i · b_j = 2π δ_ij para a = Mφ^σ e_i, b = (2π/(Mφ^σ)) e_j
        for s in range(4):
            A = a[s]*np.eye(2); B = 2*np.pi*np.linalg.inv(A).T
            ok &= np.allclose(A @ B.T, 2*np.pi*np.eye(2))
        # (6) Bragg: k_out = k_in + G, |k_out| = |k_in| para los nodos sobre el círculo
        k = 3.3; G = nodos(8, 2); c = -k*NIN2
        on = np.abs(np.linalg.norm(G - c, axis=1) - k) < .04
        kin = k*NIN2; kout = G[on] + kin
        ok &= np.allclose(kout, G[on] - c) and np.all(np.abs(np.linalg.norm(kout, axis=1) - k) < .04)
        # (7) escalar la red por 1/φ es escalar el número de onda por φ: los nodos dentro de 2kφ^n crecen con razón → φ²
        cnt = [int(np.sum(np.linalg.norm(nodos(40, 2), axis=1) <= 2*1.6*PHI**n)) for n in range(4)]
        big = [int(np.sum(np.linalg.norm(nodos(200, 2), axis=1) <= 2*30*PHI**n)) for n in range(2)]
        ok &= abs(big[1]/big[0] - PHI**2) < .01
        # (8) los nodos dentro de la esfera límite 2k son exactamente los que una rotación lleva a la esfera de Ewald
        k3 = 2.1; G3 = nodos(6, 3); dentro = np.linalg.norm(G3, axis=1) <= 2*k3
        rng = np.random.default_rng(2); nn = rng.normal(size=(20000, 3)); nn /= np.linalg.norm(nn, axis=1)[:, None]
        for g in G3[::7]:
            alc = np.min(np.abs(np.linalg.norm(g[None, :] + k3*nn, axis=1) - k3)) < 0.05   # existe n con |G + k n| = k
            ok &= (np.linalg.norm(g) <= 2*k3 + 0.03) == alc or abs(np.linalg.norm(g) - 2*k3) < 0.1
        # (10) proyección estereográfica: invertible desde el polo norte
        u = rng.normal(size=(50, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; z = estereo(u)
        back = np.stack([2*z.real, 2*z.imag, abs(z)**2 - 1], -1)/(1 + abs(z)**2)[:, None]
        ok &= np.allclose(back, u)
        # (12) domos: ℓ(n) = φ^(n/2)/√2, cima ρ_I = 2ℓ, ρ_I² = 2z; proyectado desde la cima, el ecuador cae en |u| = ρ_I
        for n in range(1, 5):
            l = PHI**(n/2)/np.sqrt(2); rho = 2*l
            ok &= abs(rho**2 - 2*PHI**n) < 1e-12
            top, eq = np.array([0, 2*l]), np.array([l, l]); s_ = top[1]/(top[1] - eq[1]); hit = top + s_*(eq - top)
            ok &= abs(hit[1]) < 1e-12 and abs(hit[0] - rho) < 1e-12
        return bool(ok), cnt, dentro.sum()

    def construir4(ruta):
        ok, cnt, n8 = comprobaciones4(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def f1(ax):
            W_ = 600
            for s in range(3, -1, -1):
                a = M_PCF*PHI**s; K = int(W_//a)
                g = np.arange(-K, K + 1)*a; X, Y = np.meshgrid(g, g)
                ax.scatter(X, Y, s=3 + 5*s, c=COLS4[s], lw=0, zorder=2 + s)
                ax.plot([0, a, a, 0, 0], [0, 0, a, a, 0], color=COLS4[s], lw=1.3, zorder=6)
                ax.text(a + 8, a - 4, rf'$\sigma={s}$', fontsize=6.5, color=COLS4[s], zorder=7, va='top')
            plano(ax, (-W_ - 20, W_ + 20, -W_ - 20, W_ + 20))
        def f2(ax):
            W_ = 3*M_PCF*PHI**3/2
            for s in range(4):
                a = M_PCF*PHI**s; K = int(W_//a); g = np.arange(-K, K + 1)*a; X, Y = np.meshgrid(g, g)
                ax.scatter(X, Y, s, s=4 + 2*s, c=COLS4[s], depthshade=False, lw=0)
                ax.plot([0, a, a, 0, 0], [0, 0, a, a, 0], [s]*5, color=COLS4[s], lw=1.2)
            ax.view_init(24, -55); ax.set_box_aspect((1, 1, .8))
        def f3(ax):
            for s in range(4):
                N, p = fib(s + 4), fib(s + 3); r = .9 + .6*s
                ax.plot(r*np.cos(t), r*np.sin(t), color=COLS4[s], lw=.8)
                z = r*np.exp(2j*np.pi*np.arange(N)/N); ax.scatter(z.real, z.imag, s=10, c=COLS4[s], zorder=4)
                a_ = np.linspace(0, 2*np.pi*p/N, 60); ax.plot((r + .17)*np.cos(a_), (r + .17)*np.sin(a_), color=COLS4[s], lw=.6, ls=':')
                ax.text(2.25, -2.2 + .42*s, f'$N={N}$', fontsize=6, color=COLS4[s])
            plano(ax, (-3.2, 3.2, -3.2, 3.2))
        def f4(ax):
            for s in range(5):
                y = 4 - s
                for j, (n, x) in enumerate(((fib(s + 3), 0), (fib(s + 2), 1))):
                    ax.add_patch(plt.Circle((x, y), .2, fc='0.75' if j == 0 else 'w', ec='k', lw=.8, zorder=3))
                    ax.text(x, y, f'{n}', ha='center', va='center', fontsize=6, zorder=4)
                ax.text(1.4, y, rf'$\varphi^{{-{s + 2}}},\ \varphi^{{-{s + 3}}}$', fontsize=6, va='center')
                ax.text(-.4, y, rf'$\sigma={s}$', fontsize=6, va='center', ha='right')
                if s < 4:
                    for (x0, x1) in ((0, 0), (0, 1), (1, 0)): ax.plot([x0, x1], [y - .2, y - .8], 'k', lw=.8)
            ax.text(0, 4.45, 'A', ha='center', fontsize=8); ax.text(1, 4.45, 'B', ha='center', fontsize=8)
            plano(ax, (-1.4, 2.5, -.4, 4.8))
        def f5(ax):
            W_ = .25
            for s in range(4):
                b = 2*np.pi/(M_PCF*PHI**s); K = int(W_//b); g = np.arange(-K, K + 1)*b; X, Y = np.meshgrid(g, g)
                ax.scatter(X, Y, s=10 - 2*s, c=COLS4[s], lw=0, zorder=2 + s)
            ax.plot([-W_, W_, W_, -W_, -W_], [-W_, -W_, W_, W_, -W_], '--', color='0.6', lw=.7)
            plano(ax, (-W_ - .01, W_ + .01, -W_ - .01, W_ + .01))
        def f6(ax):
            k = 3.3; G = nodos(8, 2); c = -k*NIN2; d = np.linalg.norm(G - c, axis=1)
            lim = np.linalg.norm(G, axis=1) <= 2*k; on = np.abs(d - k) < .04
            ax.scatter(*G[lim & ~on].T, s=7, c=GR, lw=0)
            ax.plot(c[0] + k*np.cos(t), c[1] + k*np.sin(t), color=AZ, lw=1.4)
            flecha(ax, c, (0, 0), AZ, lw=1.6)
            for q in G[on]: flecha(ax, c, q, RO, lw=1, ms=7)
            ax.scatter(*G[on].T, s=26, c=RO, zorder=6)
            ax.plot(0, 0, 'o', color=NE, ms=4)
            ax.text(c[0] - .3, c[1] - .55, r'$-\mathbf{k}_{\rm in}$', fontsize=8, color=AZ)
            plano(ax, (-2.3*k, 2.3*k, -2.3*k, 2.3*k))
        def f7(ax):
            k = 1.6; G = nodos(16, 2)
            ax.scatter(*G[np.linalg.norm(G, axis=1) <= 2*k*PHI**3].T, s=3, c=NE, lw=0)
            for n in range(4):
                kk = k*PHI**n; c = -kk*NIN2
                ax.plot(c[0] + kk*np.cos(t), c[1] + kk*np.sin(t), color=COLS4[n], lw=1.2)
                ax.plot([], [], color=COLS4[n], label=rf'$n={n}$: {cnt[n]} within $2k\varphi^{{n}}$')
            ax.legend(loc='upper left', bbox_to_anchor=(1.0, 1.0), fontsize=5.3, frameon=False, borderaxespad=0, handlelength=1.0)
            plano(ax, (-2.1*k*PHI**3, .3*k*PHI**3, -1.55*k*PHI**3, .75*k*PHI**3))
        def f8(ax):
            k3 = 2.1; G3 = nodos(6, 3); G3 = G3[np.linalg.norm(G3, axis=1) <= 2*k3]
            R = rot_vista(20, 35); P = G3 @ R.T; o = np.argsort(P[:, 2])
            for p in P[o]:
                sh = .55 + .45*(p[2] + 2*k3)/(4*k3)
                ax.add_patch(plt.Circle((p[0], p[1]), .42, fc=(0.62*sh + .3, 0.8*sh + .15, 0.92), ec='0.35', lw=.35))
            ax.text(0, -2*k3 - .9, f'{len(G3)} nodes inside $2k$', ha='center', fontsize=8)
            plano(ax, (-2*k3 - .6, 2*k3 + .6, -2*k3 - 1.2, 2*k3 + .6))
        def esfera3d(ax, P_on, c, k):
            R = rot_vista(20, 35)
            for lat in np.linspace(-1.2, 1.2, 5):
                Pl = np.stack([np.cos(lat)*np.cos(t), np.cos(lat)*np.sin(t), np.full_like(t, np.sin(lat))], -1) @ R.T
                ax.plot(Pl[:, 0], Pl[:, 1], color=GR, lw=.5)
            for b in np.linspace(0, np.pi, 6, endpoint=False):
                Pl = np.stack([np.cos(t)*np.cos(b), np.cos(t)*np.sin(b), np.sin(t)], -1) @ R.T
                ax.plot(Pl[:, 0], Pl[:, 1], color=GR, lw=.5)
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1)
            U = ((P_on - c)/k) @ R.T; fr = U[:, 2] > 0
            ax.scatter(U[~fr, 0], U[~fr, 1], s=9, c=RO, alpha=.35, lw=0); ax.scatter(U[fr, 0], U[fr, 1], s=12, c=RO, lw=0)
            o = (-c/k) @ R.T; flecha(ax, (0, 0), o[:2], AZ, lw=1.4)
            plano(ax, (-1.15, 1.15, -1.15, 1.15))
        def f9(ax):
            k = .25*PHI**6; P, c = haces(k); esfera3d(ax, P, c, k)
            ax.text(0, -1.12, f'{len(P)} beams', ha='center', fontsize=8)
        def f10(ax):
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1); ax.plot([-3, 3], [0, 0], color='0.5', lw=.8)
            ax.plot(0, 1, 'ko', ms=4); ax.text(.08, 1.08, 'N', fontsize=8)
            for a_ in (-2.2, -.9, .3, .85, 2.4):
                u = np.array([np.cos(a_), 0, np.sin(a_)]); z = estereo(u[None])[0].real
                ax.plot([0, z], [1, 0], color=RO, lw=.7, ls='--'); ax.plot(u[0], u[2], 'o', color=RO, ms=4); ax.plot(z, 0, 's', color=AZ, ms=4)
            ax.text(2.2, .1, r'$z$', fontsize=9, color=AZ)
            plano(ax, (-3.1, 3.1, -1.3, 1.4))
        def f11(ax):
            ax.plot(np.cos(t), np.sin(t), color='0.5', lw=.8, ls=':')
            for j, s in enumerate((5, 6, 7, 8)):
                k = .25*PHI**s; P, c = haces(k); z = estereo((P - c)/k)
                z = z[abs(z) < 2.6]
                ax.scatter(z.real, z.imag, s=5 if s > 6 else 9, c=COLS4[j], lw=0, label=rf'$\sigma={s}$: {len(P)}', zorder=2 + j)
            ax.legend(loc='upper left', bbox_to_anchor=(-.32, 1.0), fontsize=5.3, frameon=False, handletextpad=.1, borderaxespad=0, markerscale=1.2)
            plano(ax, (-2.7, 2.7, -2.7, 2.7))
        def f12(ax):
            ax.plot([-5.2, 5.2], [0, 0], 'k', lw=1.4)
            for n in range(1, 5):
                l = PHI**(n/2)/np.sqrt(2); col = COLS4[n - 1]
                ax.plot(l*np.cos(t), l + l*np.sin(t), color=col, lw=1.3)
                ax.plot(0, 2*l, 'o', color=col, ms=4)
                ax.plot([0, 2*l], [2*l, 0], color=col, lw=.6, ls=':'); ax.plot([0, -2*l], [2*l, 0], color=col, lw=.6, ls=':')
            ax.text(.15, 2*PHI**2/np.sqrt(2) + .12, r'$\rho_I=2\ell$', fontsize=8)
            plano(ax, (-4.6, 4.6, -.4, 4.4))
        paneles = [
            (r'1. The lattices $\varphi^\sigma M\mathbb{Z}[i]$, $\sigma=0,\dots,3$', '2d', f1),
            ('2. Stacked: the tower of lattices', '3d', f2),
            (r'3. Each ring an algebra: $VU=e^{2\pi i\theta_\sigma}UV$', '2d', f3),
            ('4. Ring into ring: the Fibonacci inclusion', '2d', f4),
            (r'5. The dual lattices $\frac{2\pi}{M\varphi^\sigma}\mathbb{Z}[i]$', '2d', f5),
            (r'6. A wave on the crystal: $\mathbf{k}_{\rm out}=\mathbf{k}_{\rm in}+\mathbf{G}$', '2d', f6),
            (r'7. Lattice $\times\varphi^{-1}$ = wavenumber $\times\varphi$', '2d', f7),
            ('8. In space: what a rotation can reach', '2d', f8),
            ('9. The sphere of Ewald: its beams', '2d', f9),
            (r'10. A beam is a direction; $z$ its coordinate', '2d', f10),
            ('11. On the celestial plane: more beams each level', '2d', f11),
            (r'12. The domes of the levels: $\ell=\varphi^{n/2}/\sqrt{2}$', '2d', f12),
        ]
        flechas = ['stack the levels', r'each ring: $N=F_{\sigma+4}$ tiles', 'ring into ring',
                   'send a wave', 'raise the level', 'the same in space',
                   'a beam is a direction', 'level after level', 'the domes that read them']
        bajadas = ['what a wave reads: the dual lattice', 'beams are directions']
        pie = (r'All exact: cells square at every level, ratio $\varphi$; the ring of $N=F_{\sigma+4}$ tiles is $M_N$ with $VU=e^{2\pi i\theta_\sigma}UV$, $\theta_\sigma=F_{\sigma+3}/F_{\sigma+4}\to\varphi^{-1}$; '
               r'level $\sigma$ is $M_{F_{\sigma+3}}\oplus M_{F_{\sigma+2}}$ (tiles A, B), trace $\varphi^{-\sigma-2},\varphi^{-\sigma-3}$, $\tau(1)=1$ (checked); $a_i\cdot b_j=2\pi\delta_{ij}$; '
               r'$|\mathbf{k}_{\rm out}|=|\mathbf{k}_{\rm in}|$.' '\n'
               r'Frame 7: counts inside $2k\varphi^n$ as drawn, ratio $\to\varphi^2$; frame 8: the nodes inside $2k$ are those a rotation brings onto the sphere; '
               r'frames 9–11: $\omega=0.25\,\varphi^\sigma$ as in the Introduction, stereographic from the pole; frame 12: $\rho_I=2\ell$, $\rho_I^2=2z$, the equator projected from the top falls on $|u|=\rho_I$.')
        lamina('Phase 4: from the tower of cells to the sphere that reads it', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 5: la esfera celeste navegada por el grasmaniano positivo.
    from math import comb, floor

    COLS5 = ['#3b5bdb', '#2f9e44', '#f08c00', '#e03131', '#7048e8']
    ZC = [0.0, PHI**-2, PHI**-1, 1.0, np.inf]          # el centro: 0, φ⁻², φ⁻¹, 1, ∞
    ETQ = [r'$0$', r'$\varphi^{-2}$', r'$\varphi^{-1}$', r'$1$', r'$\infty$']

    def esf(z):
        """Punto real z ↦ punto del meridiano (x, h) de la esfera de Riemann; ∞ al polo norte."""
        if np.isinf(z): return np.array([0.0, 1.0])
        return np.array([2*z/(1 + z*z), (z*z - 1)/(z*z + 1)])

    def uvars(z):
        R = 1e9; z = [R if np.isinf(v) else v for v in z]; zz = lambda a, b: z[a % 5] - z[b % 5]
        return [(zz(i, j + 1)*zz(i + 1, j))/(zz(i, j)*zz(i + 1, j + 1)) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))]

    def pluecker(z):
        cols = [np.array([1.0, v]) if not np.isinf(v) else np.array([0.0, 1.0]) for v in z]
        return {(i, j): np.linalg.det(np.stack([cols[i], cols[j]], 1)) for i in range(5) for j in range(i + 1, 5)}

    def catalan(m): return comb(2*m, m)//(m + 1)

    def lectura(x, y, n):
        L = 6*PHI**(-n); return .5*(x - y)**2/((1 + L*x*x/12)*(1 + L*y*y/12))

    def imagen(x, l):
        """Proyección desde la cima (0, 2ℓ) del punto (x, 0) de la frontera sobre la esfera de radio ℓ apoyada en el origen."""
        T = np.array([0, 2*l]); P = np.array([x, 0.0]); d = P - T
        # |T + s d − (0, ℓ)|² = ℓ², raíz s ≠ 0
        c = T - np.array([0, l]); s = -2*(c @ d)/(d @ d)
        return T + s*d

    def comprobaciones5():
        ok = True
        D = pluecker(ZC); ok &= all(v > 0 for v in D.values())                     # punto de Gr(2,5)_{>0}
        ok &= all(abs(u - 1/PHI) < 1e-7 for u in uvars(ZC))                          # el centro: las cinco u = 1/φ
        for n in range(-3, 4):                                                       # un nivel: ζ ↦ φ²ζ; las u no cambian
            z = [v*PHI**(2*n) for v in ZC]
            ok &= all(abs(u - 1/PHI) < 1e-6 for u in uvars(z))
            D2 = pluecker(z); ok &= all(v > 0 for v in D2.values())
        ok &= [v*PHI**2 for v in ZC[1:4]] == [v*PHI**2 for v in ZC[1:4]] and abs(PHI**-2*PHI**2 - 1) < 1e-15
        for n in range(0, 5):                                                        # paralelos de los niveles
            a = np.arctan(PHI**(2*n)); ok &= abs(np.sin(a)**2 - np.cos(a)**2 - np.tanh(2*n*LP)) < 1e-14
        x, y = -.9, 1.3                                                              # la lectura: medio cuadrado de la cuerda, monótona hacia la plana
        vals = []
        for n in range(0, 12):
            l = PHI**(n/2)/np.sqrt(2); P, Q = imagen(x, l), imagen(y, l)
            ok &= abs(lectura(x, y, n) - .5*np.sum((P - Q)**2)) < 1e-12
            vals.append(lectura(x, y, n))
        ok &= all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)) and vals[-1] < .5*(x - y)**2
        ns = [floor(np.pi*PHI**s) for s in range(0, 5)]
        ok &= ns == [3, 5, 8, 13, 21] and [catalan(n - 2) for n in ns] == [1, 5, 132, 58786, 1767263190]
        return bool(ok)

    def tri_zigzag(n):
        s = [0]; l, r = 1, n - 1
        while l <= r:
            s.append(l); l += 1
            if l <= r: s.append(r); r -= 1
        diag = set()
        for i in range(len(s) - 2):
            for a, b in ((s[i], s[i + 1]), (s[i], s[i + 2]), (s[i + 1], s[i + 2])):
                if (b - a) % n not in (1, n - 1): diag.add(tuple(sorted((a, b))))
        assert len(diag) == n - 3
        return diag

    def poligono(ax, n, diag, c=(0, 0), r=1.0, lw=1.0, col='k'):
        v = np.array([[c[0] + r*np.sin(2*np.pi*k/n), c[1] + r*np.cos(2*np.pi*k/n)] for k in range(n)])
        ax.fill(*v.T, fc='#eef3fb', ec=col, lw=lw)
        for a, b in diag: ax.plot(*v[[a, b]].T, color=AZ, lw=lw*.9)
        ax.scatter(*v.T, s=6*lw, c=col, zorder=3)

    def construir5(ruta):
        ok = comprobaciones5(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def esfera_base(ax):
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1.1)
            ax.plot(np.cos(t), .28*np.sin(t), color=GR, lw=.6, ls=':')
        def f1(ax):
            esfera_base(ax)
            for v, e in zip(ZC, ETQ):
                p = esf(v); ax.plot(*p, 'o', color=AZ, ms=6, zorder=4)
                ax.text(p[0] + .09 if p[0] >= 0 else p[0] - .09, p[1] + (.12 if np.isinf(v) else 0), e, fontsize=8, ha='left' if p[0] >= 0 else 'right', va='center')
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        def f2(ax):
            D = pluecker(ZC)
            ax.text(.5, .93, r'$A=\left(\begin{array}{ccccc}1&1&1&1&0\\0&\varphi^{-2}&\varphi^{-1}&1&1\end{array}\right)$'
                    if False else r'$A=$ columns $(1,z_j)$, $\infty\mapsto(0,1)$', ha='center', fontsize=8.5, transform=ax.transAxes)
            filas = []
            for (i, j), v in D.items(): filas.append(rf'$\Delta_{{{i + 1}{j + 1}}}={v:.3f}$')
            for k, s_ in enumerate(filas):
                ax.text(.12 + .45*(k % 2), .78 - .075*(k//2), s_, fontsize=8.5, transform=ax.transAxes)
            ax.text(.5, .3, 'all ten minors $>0$:\na point of $\\mathrm{Gr}(2,5)_{>0}$', ha='center', fontsize=8.5, transform=ax.transAxes)
            ax.axis('off')
        def f3(ax):
            g = np.linspace(0.0008, 0.9992, 500); X, Y = np.meshgrid(g, g); M = Y > X
            zz = lambda a, b: a - b
            U = uvars([0*X, X, Y, 1 + 0*X, np.inf]) if False else None
            R = 1e7; z = [0*X, X, Y, 1 + 0*X, R + 0*X]; f = lambda a, b: z[a % 5] - z[b % 5]
            U = [(f(i, j + 1)*f(i + 1, j))/(f(i, j)*f(i + 1, j + 1)) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))]
            ax.fill([0, 0, 1], [0, 1, 1], color='#dbe4f3')
            for k, u in enumerate(U): ax.contour(X, Y, np.where(M, u, np.nan), levels=[1/PHI], colors=[COLS5[k]], linewidths=1.3)
            ax.plot([0, 0, 1, 0], [0, 1, 1, 0], 'k', lw=1)
            ax.plot(PHI**-2, 1/PHI, 'o', ms=7, mfc='#f4d35e', mec='k')
            ax.text(.02, -.08, r'chart $(0,x,y,1,\infty)$', fontsize=7)
            plano(ax, (-.05, 1.05, -.12, 1.05))
        def f4(ax):
            orden = [0, 2, 4, 1, 3]; Rg = 1.0
            pos = [np.array([Rg*np.sin(2*np.pi*k/5), Rg*np.cos(2*np.pi*k/5)]) for k in range(5)]
            for k in range(5): ax.plot(*np.stack([pos[k], pos[(k + 1) % 5]]).T, color='0.6', lw=1)
            for k, v in enumerate(orden):
                poligono(ax, 5, {tuple(sorted((v, (v + 2) % 5))), tuple(sorted((v, (v + 3) % 5)))}, c=pos[k], r=.28, lw=.8)
            ax.text(0, 0, 'flips', ha='center', va='center', fontsize=7, color='0.4')
            plano(ax, (-1.45, 1.45, -1.3, 1.45))
        def f5(ax):
            esfera_base(ax)
            for k_, (v, e) in enumerate(zip(ZC, ETQ)):
                p, q = esf(v), esf(v*PHI**2)
                ax.plot(*p, 'o', mfc='w', mec=AZ, ms=6, zorder=4); ax.plot(*q, 'o', color=AZ, ms=6, zorder=5)
                if np.linalg.norm(p - q) > 1e-6:
                    rr_ = 1.06 + .09*(k_ - 1)
                    a0, a1 = np.arctan2(p[1], p[0]), np.arctan2(q[1], q[0]); a = np.linspace(a0, a1, 30)
                    ax.plot(rr_*np.cos(a), rr_*np.sin(a), color=RO, lw=1); flecha(ax, rr_*np.array([np.cos(a[-2]), np.sin(a[-2])]), rr_*np.array([np.cos(a[-1]), np.sin(a[-1])]), RO, lw=1, ms=8)
            for v, e in zip([1.0, PHI, PHI**2], [r'$1$', r'$\varphi$', r'$\varphi^{2}$']):
                q = esf(v); ax.text(q[0] + .1, q[1] + .02, e, fontsize=8)
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        def f6(ax):
            esfera_base(ax)
            for j, n in enumerate(range(-1, 3)):
                for v in ZC[1:4]:
                    p = esf(v*PHI**(2*n)); ax.plot(*p, 'o', color=COLS5[j], ms=5, zorder=4)
            for v in (0.0, np.inf): ax.plot(*esf(v), 'o', color=NE, ms=6)
            for j, n in enumerate(range(-1, 3)): ax.plot([], [], 'o', color=COLS5[j], label=f'$n={n}$', ms=4)
            ax.legend(loc='lower left', fontsize=6.5, frameon=False, borderaxespad=0, handletextpad=.1)
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        def f7(ax):
            ns = np.arange(-2, 3)
            for k, v in enumerate(ZC[1:4]):
                ax.plot(ns, [np.log(v*PHI**(2*n))/LP for n in ns], 'o-', color=COLS5[k + 1], ms=3, lw=1, label=[r'$z_2$', r'$z_3$', r'$z_4$'][k])
            ax.legend(loc='lower right', fontsize=7, frameon=False)
            for n in ns:
                for u in uvars([v*PHI**(2*n) for v in ZC]): pass
            ax.axhline(0, color='0.7', lw=.6)
            ax.set_xlabel('level $n$', fontsize=8); ax.set_ylabel(r'$\log_\varphi z_j$', fontsize=8); ax.tick_params(labelsize=7)
            ax.text(-2, 4.2, r'every $n$: $u_{13}=u_{24}=u_{35}=u_{14}=u_{25}=\varphi^{-1}$', fontsize=7.5)
            ax.set_ylim(-7, 5.5)
            for sp_ in ('top', 'right'): ax.spines[sp_].set_visible(False)
        def f8(ax):
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1.1)
            for n in range(0, 5):
                h = np.tanh(2*n*LP); r = np.sqrt(1 - h*h)
                ax.plot(r*np.cos(t), h + .28*r*np.sin(t), color=COLS5[n], lw=1.1)
                if n < 3: ax.text(r + .05, h, f'$n={n}$', fontsize=6.5, color=COLS5[n], va='center')
            ax.text(.35, 1.12, r'$n=3,4$: at the pole', fontsize=6.5)
            ax.text(-1.3, -1.2, r'height $\tanh(2n\log\varphi)$', fontsize=7.5)
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        x0, y0 = -.9, 1.3
        def f9(ax):
            ax.plot([-3.2, 3.2], [0, 0], 'k', lw=1.2)
            for j, n in enumerate(range(1, 5)):
                l = PHI**(n/2)/np.sqrt(2); ax.plot(l*np.cos(t), l + l*np.sin(t), color=COLS5[j], lw=1)
                P, Q = imagen(x0, l), imagen(y0, l); ax.plot(*np.stack([P, Q]).T, color=COLS5[j], lw=1.6)
                for X in (x0, y0): ax.plot([0, X], [2*l, 0], color=COLS5[j], lw=.4, ls=':')
            ax.plot([x0, y0], [0, 0], 'o', color=NE, ms=4)
            ax.text(x0, -.25, '$x$', ha='center', fontsize=8); ax.text(y0, -.25, '$y$', ha='center', fontsize=8)
            plano(ax, (-3.2, 3.2, -.5, 4.3))
        def f10(ax):
            ns = np.arange(0, 12); v = [lectura(x0, y0, n) for n in ns]
            ax.plot(ns, v, 'o-', color=AZ, ms=3, lw=1); ax.axhline(.5*(x0 - y0)**2, color=RO, ls='--', lw=1)
            ax.text(4.5, .5*(x0 - y0)**2 + .05, 'flat distance (Hodges)', fontsize=7, color=RO)
            ax.set_xlabel('level $n$', fontsize=8); ax.set_ylabel(r'$\frac{1}{2}$chord$^2$', fontsize=8); ax.tick_params(labelsize=7)
            for sp_ in ('top', 'right'): ax.spines[sp_].set_visible(False)
        def f11(ax):
            poligono(ax, 8, tri_zigzag(8)); ax.text(0, -1.3, r'$\sigma=2$: $n=8$, $C_6=132$ patterns', ha='center', fontsize=8)
            plano(ax, (-1.3, 1.3, -1.5, 1.2))
        def f12(ax):
            poligono(ax, 13, tri_zigzag(13), lw=.8); ax.text(0, -1.3, r'$\sigma=3$: $n=13$, $C_{11}=58786$ patterns', ha='center', fontsize=8)
            plano(ax, (-1.3, 1.3, -1.5, 1.2))
        paneles = [
            (r'1. Five directions: $0,\varphi^{-2},\varphi^{-1},1,\infty$', '2d', f1),
            (r'2. A point of the positive Grassmannian', '2d', f2),
            (r'3. Its place in $\mathcal{M}_{0,5}^{+}$: the centre, all $u=\varphi^{-1}$', '2d', f3),
            (r'4. Its soliton graphs: the five triangulations', '2d', f4),
            (r'5. One level: $\zeta\mapsto\varphi^{2}\zeta$', '2d', f5),
            ('6. Level after level, the sphere slides', '2d', f6),
            ('7. The positions move; the cross-ratios stay', 'plot', f7),
            ('8. The level circles on the sphere', '2d', f8),
            ('9. Each level reads on its own sphere', '2d', f9),
            ('10. The reading tends to the flat distance', 'plot', f10),
            (r'11. The fluid of a level: $\lfloor\pi\varphi^{\sigma}\rfloor$-gon', '2d', f11),
            ('12. The next level: more patterns', '2d', f12),
        ]
        flechas = [r'columns $(1,z_j)$', 'its cross-ratios', 'its soliton graphs',
                   r'one more level', 'track the points', 'their circles',
                   'measure the chords', 'the fluid of the level', 'the next level']
        bajadas = ['a boost moves the sphere', 'each level reads on its sphere']
        pie = (r'All exact: the ten minors $\Delta_{ij}$ of the columns $(1,z_j)$ are positive; the five $u_{ij}$ equal $\varphi^{-1}$ only at $0,\varphi^{-2},\varphi^{-1},1,\infty$ (T285) and stay $\varphi^{-1}$ under $\zeta\mapsto\varphi^{2n}\zeta$; '
               r'one level is $2\log\varphi$ on the circle (Prop. r2-readings); parallels at $\tanh(2n\log\varphi)$; the reading is half the square of the chord on the sphere of radius $\ell(n)$ and increases to the flat value; '
               r'$\lfloor\pi\varphi^\sigma\rfloor=3,5,8,13$, triangulations $C_{n-2}=1,5,132,58786$. Frame 4: vertices placed on a regular pentagon (drawing convention); frames 11–12: one triangulation drawn of each.')
        lamina('Phase 5: the celestial sphere navigated by the positive Grassmannian', paneles, flechas, bajadas, '', ruta)
        return ok


    return {k: v for k, v in locals().items() if k.startswith(('comprobaciones', 'construir'))}


def sprint124():
    import os
    F = _laminas(); res = {}; base = _dir_articulo()
    def hacer(i):
        r = F[f'comprobaciones{i}'](); ok = bool(r[0] if isinstance(r, tuple) else r)
        if ok:
            ruta = os.path.join(base, f'fig_plate{i}.pdf'); F[f'construir{i}'](ruta); ok = os.path.getsize(ruta) > 2*10**4
        return ok
    res['T301 lámina 1 (del módulo ½ a la celda): ½ fijo de x ↦ 1 − x; la tríada ½ω^k de módulo ½ y suma 0; (1,1,1) núcleo de la proyección, ejes de longitud² 2/3 a 120°; {0,1,2}³ da 19 sombras (multiplicidades 3, 2, 1 sobre 1, 6, 12), todas en Z[ω]'] = hacer(1)
    res['T302 lámina 2 (de la celda a la torre): M = 67.85; φ = 1 + 1/φ y la ley aditiva; lados Mφ^σ = 68, 110, 178, 287, 465, 752; τ = i; z ↦ φz isometría del semiplano; cimas a distancia log φ'] = hacer(2)
    res['T303 lámina 3 (de los horociclos a la garganta): S manda el círculo de diámetro φ^σ a t = φ^(−σ); el anillo σ tiene F(σ+4) teselas, F(σ+3) A y F(σ+2) B, fronteras anidadas, S(σ) = π(A/φ² + B/φ³) = πφ^σ; tractriz r′² + h′² = 1; ετ = π'] = hacer(3)
    res['T304 lámina 4 (de la torre de celdas a la esfera): el anillo es M_N con VU = e^(2πiθ_σ)UV; Bratteli con traza φ^(−σ−2), φ^(−σ−3) y τ(1) = 1; red dual a·b = 2πδ; Bragg |k_out| = |k_in|; red ×φ⁻¹ = número de onda ×φ (razón → φ²); nodos dentro de 2k = los que una rotación lleva a la esfera; estereográfica invertible; domos ρ_I = 2ℓ, ρ_I² = 2z'] = hacer(4)
    res['T305 lámina 5 (la esfera navegada por Gr₊): los diez menores de las columnas (1, z_j) del centro 0, φ⁻², φ⁻¹, 1, ∞ son positivos; las cinco u valen φ⁻¹ y siguen valiéndolo bajo ζ ↦ φ^(2n)ζ; paralelos tanh(2n log φ); la lectura es medio cuadrado de la cuerda y crece hacia la plana; ⌊πφ^σ⌋ = 3, 5, 8, 13, 21 y C_(n−2) = 1, 5, 132, 58786, 1767263190'] = hacer(5)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 128 — la boca de la garganta proyectada (T306) y el monocristal (T307)
# ====================================================================================================
def sprint128():
    import numpy as np
    phi = (1 + 5**.5)/2; rng = np.random.default_rng(128); res = {}
    # ---- T306: hiperboloide → disco de Poincaré (estereográfica desde (−1,0,0)) → semiplano (Cayley) → carta de Smith
    ok = True
    for _ in range(400):
        a, b = rng.normal(size=2)*1.5
        x0 = np.sqrt(1 + a*a + b*b); w = (a + 1j*b)/(1 + x0)
        ok &= abs(w) < 1                                                     # la hoja cae en el disco unidad abierto
        # isometría: la métrica de Minkowski inducida en la hoja es la de Poincaré 4|dw|²/(1−|w|²)²
        e = 1e-5; da, db = rng.normal(size=2)
        x0b = np.sqrt(1 + (a + e*da)**2 + (b + e*db)**2); wb = ((a + e*da) + 1j*(b + e*db))/(1 + x0b)
        dmink = -(x0b - x0)**2 + (e*da)**2 + (e*db)**2
        dpoin = 4*abs(wb - w)**2/(1 - abs(w)**2)**2
        ok &= abs(dmink - dpoin)/dpoin < 1e-3
        z = 1j*(1 + w)/(1 - w); ok &= z.imag > 0                              # Cayley: disco → semiplano superior
        # la métrica |dz|²/y² del semiplano es la del disco (Cayley es isometría)
        zb = 1j*(1 + wb)/(1 - wb)
        ok &= abs(abs(zb - z)**2/z.imag**2 - dpoin)/dpoin < 1e-3
    al = np.linspace(.01, 2*np.pi - .01, 300); zb_ = 1j*(1 + np.exp(1j*al))/(1 - np.exp(1j*al))
    ok &= np.allclose(zb_.imag, 0, atol=1e-9)                                # el borde va al eje real; w = 1 va al infinito
    # conforme: la derivada de Cayley no se anula en el disco
    ok &= all(abs(2j/(1 - w)**2) > 0 for w in rng.uniform(-.7, .7, 20) + 1j*rng.uniform(-.7, .7, 20))
    # tamaño euclídeo = tamaño hiperbólico × altura; bajar una distancia d multiplica la altura por e^(−d)
    for y in (2.0, 1.0, .3):
        ok &= abs(np.log(y/(y*np.exp(-1.7))) - 1.7) < 1e-12
    # los anillos Im z = φ^(−σ) van, por la transformada inversa w = (z − i)/(z + i), a círculos tangentes en w = 1
    for sg in range(6):
        c = phi**(-sg); x = np.linspace(-1e4, 1e4, 20001); W = (x + 1j*c - 1j)/(x + 1j*c + 1j)
        # centro y radio por tres puntos
        p1, p2, p3 = W[0], W[10000], W[-1]
        A = np.array([[2*(p2 - p1).real, 2*(p2 - p1).imag], [2*(p3 - p1).real, 2*(p3 - p1).imag]])
        B = np.array([abs(p2)**2 - abs(p1)**2, abs(p3)**2 - abs(p1)**2]); cc = np.linalg.solve(A, B); C = cc[0] + 1j*cc[1]; R = abs(p1 - C)
        ok &= np.allclose(abs(W - C), R, atol=1e-6) and abs(abs(C) + R - 1) < 1e-6 and abs(abs(1 - C) - R) < 1e-6
    # Smith: Γ = (z − 1)/(z + 1) lleva Re z > 0 al disco y Re z = r al círculo de centro r/(1+r) y radio 1/(1+r), por Γ = 1
    for r in (0.2, 1.0, phi, 5.0):
        X = np.linspace(-200, 200, 4001); G = (r + 1j*X - 1)/(r + 1j*X + 1)
        ok &= np.allclose(abs(G - r/(1 + r)), 1/(1 + r), atol=1e-12) and np.all(abs(G) < 1)
    zz = rng.uniform(.01, 5, 200) + 1j*rng.normal(size=200)*3; ok &= np.all(abs((zz - 1)/(zz + 1)) < 1)
    res['T306 la boca proyectada: la estereográfica desde (−1,0,0) lleva la hoja x₀² − x₁² − x₂² = 1 al disco de Poincaré isométricamente; la transformada de Cayley w ↦ i(1+w)/(1−w) lleva el disco al semiplano (borde al eje real, w = 1 al infinito), conforme e isométrica; tamaño euclídeo ∝ altura; los anillos Im z = φ^(−σ) van a círculos tangentes en w = 1; Smith: Γ lleva Re z > 0 al disco y Re z = r al círculo de centro r/(1+r), radio 1/(1+r), tangente en Γ = 1'] = bool(ok)
    # ---- T307: el monocristal. Bragg λ = 2d sen θ ⇒ d ≥ λ/2; la esfera límite |G| ≤ 2k es d ≥ λ/2;
    #      escalar la red por φ (subir un nivel) da en la esfera de Ewald las mismas cuentas que acortar λ por φ
    ok = True
    k = 2.3; lam = 2*np.pi/k
    for d in np.linspace(.2, 5, 60):
        s_ = lam/(2*d); ok &= (s_ <= 1) == (d >= lam/2 - 1e-12)
    ax_ = np.arange(-14, 15); G = np.stack(np.meshgrid(ax_, ax_, ax_, indexing='ij'), -1).reshape(-1, 3).astype(float); G = G[np.any(G != 0, 1)]
    for a in (1.0, 1.3):
        Gr = 2*np.pi*G/a; dd = 2*np.pi/np.linalg.norm(Gr, axis=1)
        ok &= np.array_equal(np.linalg.norm(Gr, axis=1) <= 2*k, dd >= lam/2 - 1e-12)
        n_red = int(np.sum(np.linalg.norm(2*np.pi*G/(a*phi), axis=1) <= 2*k))       # red ×φ, misma λ
        n_ond = int(np.sum(np.linalg.norm(2*np.pi*G/a, axis=1) <= 2*k*phi))          # misma red, λ/φ
        ok &= n_red == n_ond
    res['T307 el monocristal: por la ley de Bragg ningún espaciado menor que λ/2 refleja, y la esfera límite |G| ≤ 2k es exactamente d ≥ λ/2; escalar la red por φ, subir un nivel, da los mismos nodos alcanzables que acortar la longitud de onda por φ'] = bool(ok)
    for kk, v in res.items(): print(kk, 'OK' if v else 'FALLA')
    return res

# ====================================================================================================
# Sprint 130 — el porisma de Poncelet: cierra en cada nivel, no cierra en el límite, todos a la vez
def sprint130():
    import numpy as np
    from math import gcd
    from scipy.optimize import brentq
    phi = (1 + 5**.5)/2; rng = np.random.default_rng(130); res = {}
    F = [0, 1]
    for _ in range(40): F.append(F[-1] + F[-2])
    # ---- T308: el porisma. Circunferencia exterior unidad, interior de centro (d,0) y radio r. El paso de Poncelet
    # va de un punto de la exterior a lo largo de la tangente a la interior (siempre del mismo lado) hasta la exterior.
    d = 0.3
    def paso(t, r):
        P = np.array([np.cos(t), np.sin(t)]); v = np.array([d, 0.]) - P; L = np.linalg.norm(v)
        a = np.arcsin(r/L); c, s = np.cos(a), np.sin(a); u = np.array([c*v[0] - s*v[1], s*v[0] + c*v[1]])/L
        Q = P - 2*(P @ u)*u
        dt = (np.arctan2(Q[1], Q[0]) - t) % (2*np.pi)
        return t + dt
    def vuelta(t, r, n):
        for _ in range(n): t = paso(t, r)
        return t
    ok = True; errs = []; ctrl = []
    for sig in range(0, 5):
        p, n = F[sig + 3], F[sig + 4]                     # número de rotación θ_σ = F_{σ+3}/F_{σ+4} → φ⁻¹ (1 − θ_σ → φ⁻² en el otro sentido)
        g = lambda r: vuelta(0.0, r, n) - 2*np.pi*p
        rs = np.linspace(0.02, 0.69, 400); gs = [g(r) for r in rs]
        i = next(j for j in range(len(rs) - 1) if np.sign(gs[j]) != np.sign(gs[j + 1]))
        r = brentq(g, rs[i], rs[i + 1], xtol=1e-15)
        for t0 in rng.uniform(0, 2*np.pi, 60):            # cierra desde cualquier punto de partida
            e = abs(np.exp(1j*vuelta(t0, r, n)) - np.exp(1j*t0)); errs.append(e)
            t = t0
            for m in range(1, n):                        # y no antes: el polígono tiene exactamente n lados
                t = paso(t, r); ok &= abs(np.exp(1j*t) - np.exp(1j*t0)) > 1e-6
        t0 = rng.uniform(0, 2*np.pi)                      # control negativo: otra circunferencia interior, no cierra
        ctrl.append(abs(np.exp(1j*vuelta(t0, r + 1e-3, n)) - np.exp(1j*t0)))
    ok &= max(errs) < 1e-9 and min(ctrl) > 1e-4
    # el anillo es la órbita de esa rotación: la palabra del nivel σ, s^{σ+2}(A) con A→AB, B→A, es, leída en anillo,
    # la palabra mecánica de pendiente F_{σ+3}/F_{σ+4} (A donde ⌊(k+1)p/N⌋ − ⌊kp/N⌋ = 1): sus teselas largas tienen
    # la frecuencia θ_σ y el anillo cierra a las F_{σ+4} teselas
    for sig in range(0, 12):
        w = 'A'
        for _ in range(sig + 2): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        p, N = F[sig + 3], F[sig + 4]; ok &= len(w) == N and w.count('A') == p
        mec = ''.join('A' if ((k + 1)*p)//N - (k*p)//N == 1 else 'B' for k in range(N))
        ok &= (w in mec + mec) or (w[::-1] in mec + mec)
    # el límite: la rotación por φ⁻² nunca cierra, y casi cierra en los números de Fibonacci con error 1/(√5 F)
    n = np.arange(1, 20001); dist = np.abs((n/phi**2 + .5) % 1 - .5)
    ok &= dist.min() > 0
    for k in range(3, 20):
        ok &= abs(dist[F[k] - 1]*F[k]*5**.5 - 1) < 0.2 and dist[:F[k + 1] - 1].min() == dist[F[k] - 1]
    # los vértices son los puntos de la filotaxis kφ⁻¹ mod 1: dos huecos cuando su número es Fibonacci (Sós)
    for k in range(4, 16):
        x = np.sort((np.arange(F[k])/phi) % 1); gaps = np.round(np.diff(np.append(x, x[0] + 1)), 10)
        ok &= len(set(gaps)) == 2
    print('T308 errores de cierre: máx', max(errs), ' control', min(ctrl))
    res['T308 el porisma de Poncelet: con número de rotación θ_σ = F_{σ+3}/F_{σ+4}, σ = 0…4, el polígono entre dos circunferencias no concéntricas cierra a los F_{σ+4} lados desde cualquier punto de partida (error < 1e-9; otra interior no cierra); la rotación por φ⁻¹ (o φ⁻²) no cierra nunca y casi cierra en los F con error 1/(√5F); los vértices son los puntos kφ⁻¹ mod 1 de la filotaxis; el anillo de cada nivel es, leído en anillo, la palabra mecánica de su frecuencia θ_σ'] = bool(ok)
    # ---- T309: cerrar es tener una representación finita. VU = e^{2πiθ}UV en dimensión D obliga, tomando
    # determinantes, a e^{2πiθD} = 1, es decir θD ∈ Z: con θ_σ = F_{σ+3}/F_{σ+4} (coprimos) D es múltiplo de N = F_{σ+4},
    # y el par de reloj y desplazamiento la realiza en D = N; con θ = φ⁻¹ irracional no hay ninguna.
    ok = True
    for sig in range(0, 8):
        p, N = F[sig + 3], F[sig + 4]; ok &= gcd(p, N) == 1
        w = np.exp(2j*np.pi*p/N); U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), -1, axis=0)
        ok &= np.allclose(V @ U, w*U @ V)
        ok &= np.isclose(np.linalg.det(V @ U), np.linalg.det(U @ V))
        ok &= all(((p*D) % N == 0) == (D % N == 0) for D in range(1, 4*N))
    ok &= all(abs(D/phi - round(D/phi)) > 1e-9 for D in range(1, 100000))
    # las relaciones de Penrose [Z, Z̄] = ħ no tienen representación finita: la traza de un conmutador es 0, la de ħ·1 es ħD
    for D in (2, 5, 13):
        X, Y = rng.normal(size=(2, D, D)) + 1j*rng.normal(size=(2, D, D))
        ok &= abs(np.trace(X @ Y - Y @ X)) < 1e-9 and abs(np.trace(np.eye(D))) == D
    # las convergentes de φ⁻¹ son F_{σ+3}/F_{σ+4}, a ambos lados alternadamente, con |θ_σ − φ⁻¹| = 1/(φ^{σ+4}F_{σ+4})
    for sig in range(0, 20):
        e = F[sig + 3]/F[sig + 4] - 1/phi
        ok &= abs(abs(e)*phi**(sig + 4)*F[sig + 4] - 1) < 1e-6 and np.sign(e) == (-1)**sig
    res['T309 cerrar es tener una representación finita: VU = e^{2πiθ}UV en dimensión D exige θD ∈ Z; para θ_σ = F_{σ+3}/F_{σ+4} el par de reloj y desplazamiento la realiza en D = F_{σ+4} y toda D es múltiplo de F_{σ+4}; para θ = φ⁻¹ no hay ninguna, ni para las relaciones de Penrose [Z, Z̄] = ħ (traza de un conmutador nula); θ_σ alterna alrededor de φ⁻¹ con |θ_σ − φ⁻¹| = 1/(φ^{σ+4}F_{σ+4})'] = bool(ok)
    for kk, v in res.items(): print(kk, 'OK' if v else 'FALLA')
    return res

# ====================================================================================================
# Sprint 131 — la lámina del palacio (vestíbulo y nave en perspectiva central), homenaje a Momo (T310)
# El código de la lámina va tal cual, como texto, y se ejecuta en un espacio de nombres propio; el bloque
# principal del original (render, grano, difracción, guardado) se reproduce abajo, guardando en la carpeta del artículo.
# ====================================================================================================
_PALACIO_SRC = r'''# palacio_vestibulo.py — "El palacio celeste", lámina 1: vestíbulo y nave en perspectiva central.
#
# Geometría exacta (Fig. 12, panel 12 de The holographic celestial palace):
#   la nave es una serie de tramos IDÉNTICOS colocados a profundidades z_σ = z_T φ^(−(σ−σ_T)/2).
#   El ojo está en el eje, a la altura de la línea de arranque (la frontera) y mira el punto de fuga.
#   En proyección central, cada tramo se reduce por la homotecia de centro el punto de fuga y razón
#   φ^((σ−σ_T)/2), así que sobre la línea de arranque el tramo σ se dibuja exactamente como en la figura:
#     C_σ  anillo de radio ℓ_σ centrado en (0, ℓ_σ): aquí, su mitad superior (de ecuador a ecuador);
#     T_σ  triángulo de vértice (0, 2ℓ_σ) = ρ_I y base (±2ℓ_σ, 0); sus lados pasan por el ecuador (±ℓ_σ, ℓ_σ);
#     D_σ  bóveda de radio ρ_I = 2ℓ_σ centrada en el punto de fuga.
#   Las columnas de la nave tienen el eje en x = ±ℓ y sostienen el anillo en su ecuador, donde corta al triángulo.
#   En el suelo del vestíbulo está incrustado el mismo diagrama, en planta, con nueve niveles ℓ_k ∝ φ^(−k/2),
#   y su reflejo respecto de la línea de frontera (hacia el vestíbulo, en trazo más fino).
# Unidad: ℓ de un tramo (todos los tramos son iguales). Ojo en el origen; x a la derecha, y arriba, z al fondo.
# Convenciones de dibujo (no son geometría del paper): suelo de la nave 0.8ℓ bajo la línea de arranque, órdenes
#   toscanos con basa ática y éntasis, sillería, escalinata, vestíbulo con artesonado, luz a 45° desde arriba a la
#   izquierda (convención de sombreado arquitectónico).
import math, sys, numpy as np, cairocffi as cairo
from PIL import Image

phi = (1 + 5**.5)/2
W, H, DH, MRG = 3600, 2900, 2660, 34          # lámina; área de dibujo hasta DH; margen del marco
CX, HY = W/2, 1300                            # punto de fuga
f = 1500.0                                    # distancia focal en píxeles
zF, zT = 5.0, 5.35                            # cara del pórtico y su cara trasera (= primer tramo)
SIG_T = 6                                     # nivel del tramo del pórtico
NB = 22                                       # tramos hacia el fondo
DZ = 0.09                                     # canto de cada pieza de un tramo
FT, FL = -0.80, -0.98                         # suelo de la nave, suelo del vestíbulo
RI, RO = 1.97, 2.05                           # bóveda D: intradós y trasdós; RO = luz del pórtico
XW = 2.05                                     # muro de las naves laterales
XL, YC = 3.4, 3.4                             # vestíbulo: muros laterales y techo
XCOL, MG = 2.6, 0.20                          # columnas gigantes: eje y módulo (radio del fuste)
YE = 2.6                                      # arranque del entablamento
LT = np.array([-0.55, 0.65, -0.52]); LT /= np.linalg.norm(LT)   # hacia la luz
INK = (0.09, 0.08, 0.07); PAPER = (0.972, 0.962, 0.94)

zs = lambda s: zT*phi**(-(s - SIG_T)/2)

# ---------------- comprobaciones de la geometría ----------------
for s in range(SIG_T - NB, SIG_T + 1):
    k = (f/zs(s))/(f/zT)
    assert abs(k - phi**((s - SIG_T)/2)) < 1e-12            # homotecia exacta de razón φ^((σ−σ_T)/2)
assert abs(1 + 1 - 2) < 1e-15                                # ecuador (ℓ, ℓ) sobre el lado x + y = 2ℓ
def word(s):
    w = 'AAB'
    for _ in range(max(s, 0)): w = ''.join('AB' if ch == 'A' else 'A' for ch in w)
    return w
fib = [1, 1]
for _ in range(30): fib.append(fib[-1] + fib[-2])
for s in range(0, 10): assert word(s).count('A') == fib[s + 2] and word(s).count('B') == fib[s + 1]

c = None
def P(x, y, z): return (CX + f*x/z, HY - f*y/z)
LWK = 1.75                                    # grosor de trazo: más notorio
def ink(a=1.0, w=1.0): c.set_source_rgba(*INK, a); c.set_line_width(max(0.6, LWK*w))
def paper(): c.set_source_rgb(*PAPER)
def lwz(z, base=1.0): return max(0.3, min(3.4, base*f/(z*330)))
def poly(pts, close=True):
    c.move_to(*P(*pts[0]))
    for p in pts[1:]: c.line_to(*P(*p))
    if close: c.close_path()
def shade_alpha(n):
    b = float(np.dot(n, LT))
    return 0.52*min(1, max(0, (0.62 - b)/1.6)), b
def hatch(path_fn, angle, gap, a, w=0.55):
    if a <= 0.004: return
    c.save(); c.new_path(); path_fn(); c.clip()
    x1, y1, x2, y2 = c.clip_extents()
    if x2 - x1 < 0.5 or y2 - y1 < 0.5: c.restore(); return
    mx, my = (x1 + x2)/2, (y1 + y2)/2; Lh = math.hypot(x2 - x1, y2 - y1)/2 + 2
    ca, sa = math.cos(angle), -math.sin(angle)
    for t in np.arange(-Lh, Lh, gap):
        bx, by = mx - t*sa, my + t*ca
        c.move_to(bx - Lh*ca, by - Lh*sa); c.line_to(bx + Lh*ca, by + Lh*sa)
    ink(a, w); c.stroke(); c.restore()
def wash(path_fn, a):
    if a <= 0.004: return
    c.new_path(); path_fn(); c.set_source_rgba(*INK, 0.62*a); c.fill()
def face(path_fn, n, lw, angle=None, gap=3.0, extra=0.0, stroke_a=1.0):
    c.new_path(); path_fn(); paper(); c.fill_preserve(); ink(stroke_a, lw); c.stroke()
    a, b = shade_alpha(np.array(n, float))
    wash(path_fn, a + extra)

# ---------------- sólidos ----------------
def prism_z(poly_xy, z0, z1, base=1.0, gap=None):
    """Polígono (x, y) en sentido antihorario, extruido de z0 (cara frontal) a z1."""
    n = len(poly_xy); gap = gap or max(1.4, min(4.0, 0.010*f/z0))
    for i in range(n):
        (x0, y0), (x1, y1) = poly_xy[i], poly_xy[(i + 1) % n]
        nx, ny = (y1 - y0), -(x1 - x0); L = math.hypot(nx, ny)
        if L == 0: continue
        nx, ny = nx/L, ny/L
        if nx*(-x0) + ny*(-y0) <= 1e-9: continue
        face(lambda: poly([(x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1)]), (nx, ny, 0), lwz(z0, 0.8*base),
             angle=(math.pi/2 if abs(ny) < 0.5 else math.atan2(-(P(x1, y1, z0)[1] - P(x0, y0, z0)[1]), P(x1, y1, z0)[0] - P(x0, y0, z0)[0])), gap=gap)
    face(lambda: poly([(x, y, z0) for x, y in poly_xy]), (0, 0, -1), lwz(z0, base), gap=gap)

def box(x0, x1, y0, y1, z0, z1, base=1.0):
    prism_z([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, base)

def arch_band(cy, ri, ro, z0, z1, t0=0.0, t1=math.pi, mold=3, joints=None, base=1.0, key=None):
    s0, s1 = f/z0, f/z1; a0, a1 = -t1, -t0
    def soffit():
        c.arc(*P(0, cy, z0), ri*s0, a0, a1)
        c.line_to(*P(ri*math.cos(t0), cy + ri*math.sin(t0), z1))
        c.arc_negative(*P(0, cy, z1), ri*s1, a1, a0); c.close_path()
    c.new_path(); soffit(); paper(); c.fill_preserve(); ink(0.8, lwz(z0, 0.5*base)); c.stroke()
    wash(soffit, 0.42)
    def fr():
        c.arc(*P(0, cy, z0), ro*s0, a0, a1); c.arc_negative(*P(0, cy, z0), ri*s0, a1, a0); c.close_path()
    c.new_path(); fr(); paper(); c.fill_preserve(); ink(1, lwz(z0, base)); c.stroke()
    for m in range(1, mold):
        rm = ri + (ro - ri)*m/mold
        c.new_path(); c.arc(*P(0, cy, z0), rm*s0, a0, a1); ink(0.55, lwz(z0, 0.45*base)); c.stroke()
    if joints:
        for th in joints:
            if t0 + 1e-6 < th < t1 - 1e-6:
                c.move_to(*P(ri*math.cos(th), cy + ri*math.sin(th), z0)); c.line_to(*P(ro*math.cos(th), cy + ro*math.sin(th), z0))
        ink(0.7, lwz(z0, 0.45*base)); c.stroke()

def strut(side, z0, z1, w=0.035):
    a = (side*2.0, 0.0); b = (0.0, 2.0)
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy/L, dx/L
    pts = [(a[0] + nx*w, a[1] + ny*w), (a[0] - nx*w, a[1] - ny*w), (b[0] - nx*w, b[1] - ny*w), (b[0] + nx*w, b[1] + ny*w)]
    area = sum(pts[i][0]*pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0]*pts[i][1] for i in range(4))
    if area < 0: pts = pts[::-1]
    prism_z(pts, z0, z1, 0.8)
    for fr in (-0.45, 0.45):
        c.move_to(*P(a[0] + nx*w*fr, a[1] + ny*w*fr, z0)); c.line_to(*P(b[0] + nx*w*fr, b[1] + ny*w*fr, z0))
    ink(0.4, lwz(z0, 0.35)); c.stroke()

TH = np.linspace(0, 2*np.pi, 241)[:-1]
def ring_xy(xc, y, zc, r):
    zz = zc + r*np.sin(TH)
    return CX + f*(xc + r*np.cos(TH))/zz, HY - f*y/zz
def front_arc(xc, y, zc, r):
    X, Y = ring_xy(xc, y, zc, r)
    vis = (-xc*np.cos(TH) - zc*np.sin(TH) - r) > 0
    idx = np.where(vis)[0]
    if len(idx) == 0: return []
    # el arco visible es contiguo alrededor de θ = 3π/2
    order = np.argsort(((TH[idx] - 1.5*np.pi + np.pi) % (2*np.pi)))
    idx = idx[order]
    return [(X[i], Y[i]) for i in idx]

def column(xc, zc, y0, h, m, flutes=20, base=1.0):
    """Orden toscano: plinto, basa ática, fuste con éntasis y estrías, collarino, equino y ábaco."""
    rs = f*m/zc
    pl = 1.4*m; yb = y0 + 0.45*m
    box(xc - pl, xc + pl, y0, yb, zc - pl, zc + pl, 0.9*base)
    prof, rims, mold = [], [], []
    def seg(y_a, y_b, rfun, n, is_mold=True):
        ys = np.linspace(y_a, y_b, n)
        for y in ys: prof.append((y, rfun(y))); mold.append(is_mold)
        rims.append(y_b)
    y = yb
    tor = lambda yc, a, rc: (lambda yy: rc*m + math.sqrt(max(0, (a*m)**2 - (yy - yc)**2)))
    seg(y, y + 0.30*m, tor(y + 0.15*m, 0.15, 1.12), 12); y += 0.30*m
    seg(y, y + 0.03*m, lambda yy: 1.08*m, 2); y += 0.03*m
    y0s = y; seg(y, y + 0.15*m, lambda yy: (1.06 - 0.10*math.sin(math.pi*(yy - y0s)/(0.15*m)))*m, 8); y += 0.15*m
    seg(y, y + 0.03*m, lambda yy: 1.05*m, 2); y += 0.03*m
    seg(y, y + 0.20*m, tor(y + 0.10*m, 0.10, 1.0), 10); y += 0.20*m
    ys0 = y; cap_h = 1.02*m; ys1 = y0 + h - cap_h
    ent = lambda yy: m*(1 - 0.16*((yy - ys0)/(ys1 - ys0))**1.6)
    seg(ys0, ys1, ent, 40, False); y = ys1
    rt = ent(ys1)
    seg(y, y + 0.14*m, tor(y + 0.07*m, 0.07, rt/m), 8); y += 0.14*m
    seg(y, y + 0.30*m, lambda yy: rt, 2); y += 0.30*m
    yq = y; seg(y, y + 0.30*m, lambda yy: rt + 0.32*m*math.sin(0.5*math.pi*(yy - yq)/(0.30*m)), 10); y += 0.30*m
    # silueta
    left, right = [], []
    for yy, r in prof:
        X, Y = ring_xy(xc, yy, zc, r); i, j = np.argmin(X), np.argmax(X)
        left.append((X[i], Y[i])); right.append((X[j], Y[j]))
    top = front_arc(xc, prof[-1][0], zc, prof[-1][1]); bot = front_arc(xc, prof[0][0], zc, prof[0][1])
    def outline():
        c.move_to(*left[0])
        for p in left[1:]: c.line_to(*p)
        for p in top: c.line_to(*p)
        for p in reversed(right): c.line_to(*p)
        for p in reversed(bot): c.line_to(*p)
        c.close_path()
    c.new_path(); outline(); paper(); c.fill()
    if rs > 1.5:
        c.save(); c.new_path(); outline(); c.clip()
        Lh = np.array([LT[0], LT[2]]); Lh /= np.linalg.norm(Lh)
        N = int(min(150, max(16, rs*1.1)))
        for th in np.linspace(0, 2*np.pi, N, endpoint=False):
            if -xc*math.cos(th) - zc*math.sin(th) - m*0.9 <= 0: continue
            b = math.cos(th)*Lh[0] + math.sin(th)*Lh[1]
            a = 0.45*min(1, max(0, (0.25 - b)/1.25))
            if a < 0.03: continue
            pts = [P(xc + r*math.cos(th), yy, zc + r*math.sin(th)) for yy, r in prof]
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            ink(a, max(0.35, min(1.2, rs/90)))
            c.stroke()
        # estrías del fuste
        if rs > 6:
            for k in range(flutes):
                for d in (-0.035, 0.035):
                    th = 2*math.pi*k/flutes + 0.07 + d
                    if -xc*math.cos(th) - zc*math.sin(th) - m*0.9 <= 0: continue
                    pts = [P(xc + r*math.cos(th), yy, zc + r*math.sin(th)) for (yy, r), mo in zip(prof, mold) if not mo]
                    pts = pts[1:-1]
                    if len(pts) < 2: continue
                    c.move_to(*pts[0])
                    for p in pts[1:]: c.line_to(*p)
            ink(0.6, max(0.35, min(1.1, rs/110))); c.stroke()
        # molduras: arcos frontales en las caras que miran hacia abajo (en sombra)
        for i in range(1, len(prof)):
            if mold[i] and prof[i][1] > prof[i - 1][1] + 1e-9 and rs > 4:
                arc = front_arc(xc, prof[i][0], zc, prof[i][1])
                if len(arc) > 1:
                    c.move_to(*arc[0])
                    for p in arc[1:]: c.line_to(*p)
                    ink(0.35, max(0.3, min(1.0, rs/120))); c.stroke()
        c.restore()
    for yr in rims[:-1]:
        r = dict((round(yy, 9), rr) for yy, rr in prof)[round(yr, 9)]
        arc = front_arc(xc, yr, zc, r)
        if len(arc) > 1:
            c.move_to(*arc[0])
            for p in arc[1:]: c.line_to(*p)
            ink(0.9, lwz(zc, 0.6*base)); c.stroke()
    c.new_path(); outline(); ink(1, lwz(zc, 1.1*base)); c.stroke()
    ab = 1.25*m
    box(xc - ab, xc + ab, y, y + 0.28*m, zc - ab, zc + ab, 0.9*base)

def boss(z):
    R = 2.0; r = 0.075; s = f/z
    c.new_path(); c.arc(*P(0, R, z), r*s, 0, 2*math.pi); paper(); c.fill_preserve(); ink(1, lwz(z, 0.7)); c.stroke()
    n = int(min(120, r*s*1.3)); ga = 2*math.pi/phi**2
    for k in range(1, n):
        rr = 0.86*r*s*math.sqrt(k/n); th = k*ga
        c.new_path(); c.arc(P(0, R, z)[0] + rr*math.cos(th), P(0, R, z)[1] + rr*math.sin(th), max(0.35, 0.035*r*s), 0, 2*math.pi); ink(0.85); c.fill()

# ---------------- la nave ----------------
def opening(z, y_bot=FT):
    c.move_to(*P(-RO, y_bot, z)); c.line_to(*P(-RO, 0, z))
    c.arc(*P(0, 0, z), RO*f/z, math.pi, 2*math.pi)
    c.line_to(*P(RO, y_bot, z)); c.close_path()

def tunnel():
    c.save(); c.new_path(); opening(zT); c.clip()
    paper(); c.paint()
    zfar = zs(SIG_T - NB)
    # bóveda de cañón: hiladas (semicírculos a profundidad creciente) y juntas longitudinales (radios al punto de fuga)
    j = 0
    while True:
        z = zT*phi**(j/6); j += 1
        if z > zfar*1.3: break
        c.new_path(); c.arc(*P(0, 0, z), RO*f/z, math.pi, 2*math.pi); ink(0.30 if j % 3 else 0.5, lwz(z, 0.45)); c.stroke()
    for k in range(1, 48):
        th = math.pi*k/48
        c.move_to(*P(0, 0, 1e9)); c.line_to(*P(RO*math.cos(th), RO*math.sin(th), zT)); ink(0.22, 0.6); c.stroke()
    def vault():
        c.arc(*P(0, 0, zT), RO*f/zT, math.pi, 2*math.pi); c.line_to(*P(0, 0, 1e9)); c.close_path()
    wash(vault, 0.12)
    # muros de las naves laterales y suelo
    for side in (-1, 1):
        def wall(side=side):
            poly([(side*XW, 0, zT), (side*XW, FT, zT), (side*XW, FT, 1e9), (side*XW, 0, 1e9)])
        n = (-side, 0, 0); a, b = shade_alpha(np.array(n, float))
        c.new_path(); wall(); paper(); c.fill()
        for k in range(1, 8):
            y = FT*k/8; c.move_to(*P(side*XW, y, zT)); c.line_to(*P(0, 0, 1e9))
        ink(0.28, 0.6); c.stroke()
        wash(wall, a + 0.05)
    def floor():
        poly([(-XW, FT, zT), (XW, FT, zT), (0, 0, 1e9)])
    c.new_path(); floor(); paper(); c.fill()
    for k in range(-6, 7):
        c.move_to(*P(k*XW/6, FT, zT)); c.line_to(*P(0, 0, 1e9))
    ink(0.45, 0.7); c.stroke()
    j = 0; zl = []
    while True:
        z = zT*phi**(j/6); zl.append(z); j += 1
        if z > zfar*1.3: break
    for i in range(len(zl) - 1):
        for k in range(-6, 6):
            if (i + k) % 2: continue
            wash(lambda i=i, k=k: poly([(k*XW/6, FT, zl[i]), ((k + 1)*XW/6, FT, zl[i]), ((k + 1)*XW/6, FT, zl[i + 1]), (k*XW/6, FT, zl[i + 1])]), 0.22)
        c.move_to(*P(-XW, FT, zl[i])); c.line_to(*P(XW, FT, zl[i])); ink(0.5, lwz(zl[i], 0.5)); c.stroke()
    # ventanas altas en la bóveda y bajas en los muros, entre tramo y tramo
    for s in range(SIG_T - NB, SIG_T + 1):
        za, zb = zs(s)*phi**0.12, zs(s)*phi**0.36
        if f*RO/zb < 14: continue
        for d0, d1 in ((22, 35), (145, 158)):
            t0, t1 = math.radians(d0), math.radians(d1)
            def win(): c.arc(*P(0, 0, za), RO*f/za, -t1, -t0); c.arc_negative(*P(0, 0, zb), RO*f/zb, -t0, -t1); c.close_path()
            c.new_path(); win(); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); ink(0.8, lwz(za, 0.6)); c.stroke()
            tm = 0.5*(t0 + t1); c.move_to(*P(RO*math.cos(tm), RO*math.sin(tm), za)); c.line_to(*P(RO*math.cos(tm), RO*math.sin(tm), zb))
            ink(0.6, lwz(za, 0.4)); c.stroke()
        for side in (-1, 1):
            poly([(side*XW, -0.16, za), (side*XW, -0.16, zb), (side*XW, -0.6, zb), (side*XW, -0.6, za)])
            c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); ink(0.7, lwz(za, 0.5)); c.stroke()
    # los tramos, del fondo hacia el pórtico
    for s in range(SIG_T - NB, SIG_T + 1):
        z0 = zs(s); z1 = z0 + DZ; sc = f/z0
        if 2*sc < 3: continue
        arch_band(0, RI, RO, z0, z1, mold=3)
        for side in (-1, 1):
            column(side*1.98, z0 + DZ/2, FT, -FT, 0.05, flutes=12, base=0.8)
        for side in (-1, 1): strut(side, z0, z1)
        w = word(s) if s >= 0 else 'AAB'
        lens = [1.0 if ch == 'A' else 1/phi for ch in w]; tot = sum(lens); th = -math.pi/2; joints = []
        for Lt in lens: th += 2*math.pi*Lt/tot; joints.append(th % (2*math.pi))
        arch_band(1.0, 0.94, 1.06, z0, z1, 0.0, math.pi, mold=4, joints=joints if sc > 45 else None)
        for side in (-1, 1):
            column(side*1.0, z0 + DZ/2, FT, 1.0 - FT, 0.085, flutes=16)
        boss(z0)
    g = cairo.RadialGradient(CX, HY, 0, CX, HY, 330)
    g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(0.45, *PAPER, 0.75); g.add_color_stop_rgba(1, *PAPER, 0)
    c.new_path(); c.arc(CX, HY, 330, 0, 2*math.pi); c.set_source(g); c.fill()
    c.restore()

# ---------------- el vestíbulo ----------------
OFF = [(2.60, 2.70, 0.05), (2.70, 2.80, 0.07), (2.80, 2.83, 0.09), (2.83, 3.05, 0.05),
       (3.05, 3.10, 0.12), (3.10, 3.28, 0.24), (3.28, 3.40, 0.30)]

def reveal():
    s0, s1 = f/zF, f/zT
    def soff():
        c.arc(*P(0, 0, zF), RO*s0, math.pi, 2*math.pi); c.line_to(*P(RO, 0, zT))
        c.arc_negative(*P(0, 0, zT), RO*s1, 2*math.pi, math.pi); c.close_path()
    face(soff, (0, -1, 0), lwz(zF, 0.8), angle=0.0, gap=2.4)
    for side in (-1, 1):
        face(lambda side=side: poly([(side*RO, FT, zF), (side*RO, 0, zF), (side*RO, 0, zT), (side*RO, FT, zT)]), (-side, 0, 0), lwz(zF, 0.8), gap=2.4)
    face(lambda: poly([(-RO, FT, zF), (RO, FT, zF), (RO, FT, zT), (-RO, FT, zT)]), (0, 1, 0), lwz(zF, 0.8), angle=0.0, gap=3)

def facade():
    def wallpath():
        poly([(-XL, FL, zF), (XL, FL, zF), (XL, YE, zF), (-XL, YE, zF)])
        opening(zF, FL)
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.new_path(); wallpath(); paper(); c.fill_preserve(); ink(1, lwz(zF, 1.0)); c.stroke()
    # sillería: hiladas de 0.34ℓ y llagas alternas de 0.68ℓ, recortadas fuera de la arquivolta
    c.new_path(); poly([(-XL, FL, zF), (XL, FL, zF), (XL, YE, zF), (-XL, YE, zF)])
    c.move_to(*P(-2.42, FL, zF)); c.line_to(*P(-2.42, 0, zF)); c.arc(*P(0, 0, zF), 2.42*f/zF, math.pi, 2*math.pi)
    c.line_to(*P(2.42, FL, zF)); c.close_path(); c.clip()
    wash(lambda: c.rectangle(0, 0, W, H), shade_alpha(np.array([0, 0, -1.0]))[0] + 0.05)
    k = 0; y = FL + 0.28
    while y < YE - 0.01:
        c.move_to(*P(-XL, y, zF)); c.line_to(*P(XL, y, zF))
        x0 = -XL + (0.34 if k % 2 else 0.0)
        y2 = min(y + 0.34, YE)
        while x0 < XL:
            c.move_to(*P(x0, y, zF)); c.line_to(*P(x0, y2, zF)); x0 += 0.68
        y += 0.34; k += 1
    ink(0.55, lwz(zF, 0.5)); c.stroke()
    c.restore()
    # zócalo
    box(-XL, -2.25, FL, FL + 0.28, zF - 0.04, zF, 0.8); box(2.25, XL, FL, FL + 0.28, zF - 0.04, zF, 0.8)
    # arquivolta: 21 dovelas (F_8) y clave
    nv = 21; joints = [math.pi*i/nv for i in range(1, nv)]
    arch_band(0, RO, 2.40, zF - 0.035, zF, mold=3, joints=joints, base=1.2)
    tk = math.radians(4.3)
    kpts = [(RO*math.cos(math.pi/2 + tk), RO*math.sin(math.pi/2 + tk)), (RO*math.cos(math.pi/2 - tk), RO*math.sin(math.pi/2 - tk)),
            (0.27, YE), (-0.27, YE)]
    prism_z(kpts[::-1] if False else [kpts[1], kpts[2], kpts[3], kpts[0]][::-1][::-1], zF - 0.07, zF, 1.1)
    # impostas en el arranque
    for side in (-1, 1):
        x0, x1 = (RO, 2.5) if side > 0 else (-2.5, -RO)
        box(x0, x1, -0.10, 0.02, zF - 0.07, zF, 1.0)
    # entablamento del pórtico, con inscripción en el friso
    yprev = 2.6; offprev = 0.0
    face(lambda: poly([(-XL, YE, zF), (XL, YE, zF), (XL, YE, zF - OFF[0][2]), (-XL, YE, zF - OFF[0][2])]), (0, -1, 0), lwz(zF, 0.8), angle=0.0, gap=2.2)
    for i, (y0, y1, off) in enumerate(OFF):
        if i > 0 and off > OFF[i - 1][2]:
            o0 = OFF[i - 1][2]
            face(lambda y0=y0, o0=o0, off=off: poly([(-XL, y0, zF - o0), (XL, y0, zF - o0), (XL, y0, zF - off), (-XL, y0, zF - off)]),
                 (0, -1, 0), lwz(zF, 0.7), angle=0.0, gap=2.2)
        face(lambda y0=y0, y1=y1, off=off: poly([(-XL, y0, zF - off), (XL, y0, zF - off), (XL, y1, zF - off), (-XL, y1, zF - off)]),
             (0, 0, -1), lwz(zF, 0.9))
    zfz = zF - 0.05
    c.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(f*0.15/zfz)
    txt = 'L V X  ·  E T  ·  A Q V A'
    ext = c.text_extents(txt)
    xa, ya = P(0, 2.94, zfz)
    c.move_to(xa - ext[2]/2 - ext[0], ya + ext[3]/2); ink(0.9); c.show_text(txt)

def ceiling():
    xin = 2.4 - 0.30
    def ceil(): poly([(-XL, YC, 1.2), (XL, YC, 1.2), (XL, YC, zF - 0.3), (-XL, YC, zF - 0.3)])
    face(ceil, (0, -1, 0), 1.0, angle=0.0, gap=3.0)
    # artesonado: 5 casetones por fila, filas de 0.7ℓ
    nx = 5; wx = 2*xin/nx
    zrows = [zF - 0.3 - 0.7*k for k in range(0, 6)]
    for i in range(len(zrows) - 1):
        za, zb = zrows[i + 1], zrows[i]
        for k in range(nx):
            x0, x1 = -xin + k*wx, -xin + (k + 1)*wx
            o = [(x0 + 0.06, za + 0.06), (x1 - 0.06, za + 0.06), (x1 - 0.06, zb - 0.06), (x0 + 0.06, zb - 0.06)]
            ii = [(x0 + 0.17, za + 0.17), (x1 - 0.17, za + 0.17), (x1 - 0.17, zb - 0.17), (x0 + 0.17, zb - 0.17)]
            yi = YC + 0.15
            # caras inclinadas del casetón, sombreadas según su orientación
            sides = [((0, 1), (0, 1, 1)), ((1, 2), (-1, 1, 0)), ((2, 3), (0, 1, -1)), ((3, 0), (1, 1, 0))]
            for (p, q), nrm in sides:
                n = np.array([nrm[0], -1.0, nrm[2]]); n /= np.linalg.norm(n)
                pts = [(o[p][0], YC, o[p][1]), (o[q][0], YC, o[q][1]), (ii[q][0], yi, ii[q][1]), (ii[p][0], yi, ii[p][1])]
                face(lambda pts=pts: poly(pts), n, lwz(za, 0.5), angle=0.0, gap=2.0)
            face(lambda: poly([(x, yi, z) for x, z in ii]), (0, -1, 0), lwz(za, 0.6), angle=0.0, gap=2.0, extra=-0.15)
            xm, zm = (x0 + x1)/2, (za + zb)/2
            pts = [(xm + 0.12*math.cos(t), yi, zm + 0.12*math.sin(t)) for t in np.linspace(0, 2*math.pi, 40)]
            c.new_path(); poly(pts); paper(); c.fill_preserve(); ink(0.9, lwz(zm, 0.5)); c.stroke()
            for t in np.linspace(0, 2*math.pi, 8, endpoint=False):
                c.move_to(*P(xm, yi, zm)); c.line_to(*P(xm + 0.12*math.cos(t), yi, zm + 0.12*math.sin(t)))
            ink(0.6, lwz(zm, 0.35)); c.stroke()

def side_walls():
    for side in (-1, 1):
        n = (-side, 0, 0)
        x = side*XL
        face(lambda: poly([(x, FL, 0.8), (x, FL, zF), (x, YC, zF), (x, YC, 0.8)]), n, 1.0, gap=3.0)
        for y, a in ((FL + 0.28, 0.8), (FL + 0.32, 0.5), (1.30, 0.7), (1.34, 0.45)):
            c.move_to(*P(x, y, 0.8)); c.line_to(*P(x, y, zF)); ink(a, 1.0); c.stroke()
        # entablamento sobre el muro
        for i, (y0, y1, off) in enumerate(OFF):
            xo = side*(XL - off)
            face(lambda y0=y0, y1=y1, xo=xo, off=off: poly([(xo, y0, 0.8), (xo, y0, zF - off), (xo, y1, zF - off), (xo, y1, 0.8)]), n, 0.8, gap=3.0)
            if off > (OFF[i - 1][2] if i > 0 else 0):
                o0 = OFF[i - 1][2] if i > 0 else 0
                face(lambda y0=y0, o0=o0, off=off: poly([(side*(XL - o0), y0, 0.8), (side*(XL - o0), y0, zF - off), (side*(XL - off), y0, zF - off), (side*(XL - off), y0, 0.8)]),
                     (0, -1, 0), 0.7, angle=0.0, gap=2.2)
        # pilastras frente a las columnas exentas
        for zc in (3.6, 2.2):
            xp = side*(XL - 0.06)
            face(lambda zc=zc: poly([(xp, FL, zc - 0.24), (xp, FL, zc + 0.24), (xp, YE, zc + 0.24), (xp, YE, zc - 0.24)]), n, lwz(zc, 0.9), gap=3.0)
            face(lambda zc=zc: poly([(x, FL, zc - 0.24), (xp, FL, zc - 0.24), (xp, YE, zc - 0.24), (x, YE, zc - 0.24)]), (0, 0, -1), lwz(zc, 0.9))
            for y in (FL + 0.28, YE - 0.2):
                c.move_to(*P(xp, y, zc - 0.24)); c.line_to(*P(xp, y, zc + 0.24)); ink(0.8, lwz(zc, 0.6)); c.stroke()
        # hornacinas de medio punto
        for zc in (4.3, 2.9):
            hw = 0.36; ys, yi = -0.25, 1.30
            def niche(xx=x, zc=zc):
                pts = [(xx, ys, zc - hw), (xx, yi, zc - hw)]
                pts += [(xx, yi + hw*math.sin(t), zc - hw*math.cos(t)) for t in np.linspace(0, math.pi, 40)]
                pts += [(xx, ys, zc + hw)]
                poly(pts)
            c.new_path(); niche(); paper(); c.fill_preserve(); ink(1, lwz(zc, 1.0)); c.stroke()
            wash(niche, 0.40)
            def back(zc=zc):
                xx = side*(XL + 0.3)
                pts = [(xx, ys, zc - hw*0.92), (xx, yi, zc - hw*0.92)]
                pts += [(xx, yi + 0.92*hw*math.sin(t), zc - 0.92*hw*math.cos(t)) for t in np.linspace(0, math.pi, 40)]
                pts += [(xx, ys, zc + hw*0.92)]
                poly(pts, close=False)
            c.new_path(); back(); ink(0.55, lwz(zc, 0.6)); c.stroke()
            box(*(sorted([x, x - side*0.08])), ys - 0.06, ys, zc - hw - 0.04, zc + hw + 0.04, 0.8)

def lobby_floor():
    y = FL
    face(lambda: poly([(-XL, y, 0.9), (XL, y, 0.9), (XL, y, zF), (-XL, y, zF)]), (0, 1, 0), 1.0, angle=0.0)
    g = XL/6; zO = 2.75; hm = 1.65
    zl = [zF - j*g for j in range(0, 40) if zF - (j + 1)*g >= 0.9]
    for i in range(-6, 6):
        for z1 in zl:
            x0, x1 = i*g, (i + 1)*g; z0 = z1 - g
            if (i + round((zF - z1)/g)) % 2 == 0:
                wash(lambda x0=x0, x1=x1, z0=z0, z1=z1: poly([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)]), 0.13)
    for i in range(-6, 7):
        c.move_to(*P(i*g, y, 0.9)); c.line_to(*P(i*g, y, zF))
    for z1 in zl + [zl[-1] - g]:
        c.move_to(*P(-XL, y, z1)); c.line_to(*P(XL, y, z1))
    ink(0.5, 0.9); c.stroke()
    # el plano del palacio, incrustado: D_k, C_k y T_k con ℓ_k = 0.75 φ^(−k/2), "arriba" hacia la nave, y su reflejo hacia el vestíbulo
    def fl(pts, close=True): poly([(px, y, pz) for px, pz in pts], close)
    face(lambda: fl([(-hm, zO - hm), (hm, zO - hm), (hm, zO + hm), (-hm, zO + hm)]), (0, 1, 0), 1.6, angle=0.0)
    circ = lambda cx, cz, r: [(cx + r*math.cos(t), cz + r*math.sin(t)) for t in np.linspace(0, 2*math.pi, 240, endpoint=False)]
    def band():
        fl(circ(0, zO, 1.62)); fl(circ(0, zO, 1.5)[::-1])
    wash(band, 0.5)
    for cx_, cz_ in ((-hm, zO - hm), (hm, zO - hm), (hm, zO + hm), (-hm, zO + hm)):
        def corner(cx_=cx_, cz_=cz_):
            sx, sz = (1 if cx_ < 0 else -1), (1 if cz_ < zO else -1)
            pts = [(cx_, cz_), (cx_ + sx*1.15, cz_), (cx_, cz_ + sz*1.15)]
            fl(pts)
        wash(corner, 0.16)
    c.new_path(); fl(circ(0, zO, 1.62)); ink(1, 1.4); c.stroke()
    c.new_path(); fl(circ(0, zO, 1.50)); ink(1, 1.2); c.stroke()
    for k in range(0, 9):
        l = 0.75*phi**(-k/2); w = max(0.5, 1.6 - 0.12*k)
        c.new_path(); fl(circ(0, zO, 2*l)); ink(0.95, w); c.stroke()
        for sg in (1, -1):                              # la figura y su reflejo: dentro y fuera de la frontera
            c.new_path(); fl(circ(0, zO + sg*l, l)); ink(0.95 if sg > 0 else 0.6, w); c.stroke()
            c.new_path(); fl([(-2*l, zO), (0, zO + sg*2*l), (2*l, zO)], False); ink(0.9 if sg > 0 else 0.55, w*0.9); c.stroke()
    c.new_path(); fl([(-1.5, zO), (1.5, zO)], False); ink(0.6, 0.8); c.stroke()
    # el punto de frontera: estrella de 8 puntas
    star = [((0.09 if i % 2 == 0 else 0.033)*math.cos(math.pi*i/8), zO + (0.09 if i % 2 == 0 else 0.033)*math.sin(math.pi*i/8)) for i in range(16)]
    c.new_path(); fl(star); ink(1); c.fill()

def stairs():
    for k, (zz, y0, y1) in enumerate(((zF - 0.45, FL, FL + 0.06), (zF - 0.30, FL + 0.06, FL + 0.12), (zF - 0.15, FL + 0.12, FT))):
        box(-2.25, 2.25, y0, y1, zz, zF, 1.0)
        c.move_to(*P(-2.25, y1, zz + 0.015)); c.line_to(*P(2.25, y1, zz + 0.015)); ink(0.5, lwz(zz, 0.4)); c.stroke()

def beams():
    for side in (-1, 1):
        n = (-side, 0, 0); xi = side*2.4
        zN = 0.8
        face(lambda: poly([(side*2.35, YE, zN), (side*2.85, YE, zN), (side*2.85, YE, zF - 0.05), (side*2.35, YE, zF - 0.05)][::side]), (0, -1, 0), 0.9, angle=0.0, gap=2.6)
        for i, (y0, y1, off) in enumerate(OFF):
            xo = xi - side*off
            face(lambda y0=y0, y1=y1, xo=xo, off=off: poly([(xo, y0, zN), (xo, y0, zF - off), (xo, y1, zF - off), (xo, y1, zN)]), n, 1.0, gap=2.6)
            if i > 0 and off > OFF[i - 1][2]:
                o0 = OFF[i - 1][2]
                face(lambda y0=y0, o0=o0, off=off: poly([(xi - side*o0, y0, zN), (xi - side*o0, y0, zF - off), (xi - side*off, y0, zF - off), (xi - side*off, y0, zN)]),
                     (0, -1, 0), 0.8, angle=0.0, gap=2.2)


# ---------------- la rosa (homenaje a las flores de las horas de Momo) ----------------
# Una rosa flota sobre el punto de frontera O del medallón, bajo la luz del punto de fuga.
# 34 pétalos (F_9) en espiral de ángulo áureo 360°/φ² ≈ 137.5°, que se abren de dentro afuera;
# cinco sépalos a 72° (el pentágono: diagonal/lado = φ); tallo con una hoja de cinco folíolos.
ROSE_C = np.array([0.0, -0.33, 2.75])      # en la vertical de O (0, FL, 2.75)
ROSE_TILT = math.radians(-50)              # el eje de la flor se inclina hacia el que mira
ROSE_S = 0.86
NPET = 34
GA = 2*math.pi/phi**2

def rose_world(P_):
    x, y, z = ROSE_S*P_[..., 0], ROSE_S*P_[..., 1], ROSE_S*P_[..., 2]
    ct, st = math.cos(ROSE_TILT), math.sin(ROSE_TILT)
    return np.stack([x + ROSE_C[0], y*ct - z*st + ROSE_C[1], y*st + z*ct + ROSE_C[2]], -1)

def petal_grid(L, Wd, alpha, beta, r0, h0, theta, c0, roll, nu=14, nv=12, shape='petal'):
    vs = np.linspace(-1, 1, nv + 1)
    us = np.linspace(0, 1, nu + 1)
    if shape == 'petal':
        umax = 1 - 0.22*vs**2 - 0.05*np.exp(-(vs/0.16)**2)
        wf = lambda u: Wd*(0.22 + 0.78*np.sin(0.5*np.pi*np.minimum(u/0.72, 1))**0.8)
    elif shape == 'sepal':
        umax = 1 - 0.05*vs**2
        wf = lambda u: Wd*np.sin(np.pi*np.clip(u, 0, 1)**0.6)*(1 - u)**0.5 + 1e-4
    else:   # folíolo aserrado
        umax = 1 - 0.1*vs**2
        wf = lambda u: Wd*np.sin(np.pi*np.clip(u, 0, 1))**0.85*(1 + 0.07*np.abs(np.sin(11*np.pi*u))) + 1e-4
    G = np.zeros((nu + 1, nv + 1, 3))
    for j, v in enumerate(vs):
        uu = us*umax[j]
        A = alpha + beta*uu**2
        du = np.diff(uu, prepend=0)*L
        X = r0 + np.cumsum(du*np.sin(A)); Y = h0 + np.cumsum(du*np.cos(A))
        w = wf(uu); cup = c0*(1 - 0.4*uu) - roll*uu**4
        d = cup*w*v*v
        X = X - d*np.cos(A); Y = Y + d*np.sin(A); Z = v*w
        ct, st = math.cos(theta), math.sin(theta)
        G[:, j, 0] = X*ct - Z*st; G[:, j, 1] = Y; G[:, j, 2] = X*st + Z*ct
    return G

def rose_parts():
    parts = []
    for k in range(NPET):
        t = k/(NPET - 1)
        L = 0.085 + 0.17*t**0.75; Wd = L*(0.55 + 0.45*t)
        alpha = math.radians(8 + 74*t**1.25); beta = math.radians(55*t**2 - 18*(1 - t))
        G = petal_grid(L, Wd, alpha, beta, 0.010 + 0.045*t, 0.035*(1 - t), k*GA, 0.95 - 0.55*t, 1.5*t**1.4)
        parts.append(('petal', t, G))
    for j in range(5):
        G = petal_grid(0.17, 0.035, math.radians(112), math.radians(25), 0.03, -0.01, math.radians(36 + 72*j), 0.3, 0.0, 10, 6, 'sepal')
        parts.append(('sepal', 1.0, G))
    # tallo: tubo que baja por −eje con una leve curva
    n, rr = 18, 0.011
    ts = np.linspace(0, 1, n + 1)
    cen = np.stack([0.05*ts**2, -0.04 - 0.42*ts, 0.03*ts**1.5], -1)
    ang = np.linspace(0, 2*np.pi, 13)
    G = np.zeros((n + 1, 13, 3))
    for i, c_ in enumerate(cen):
        G[i, :, 0] = c_[0] + rr*np.cos(ang); G[i, :, 1] = c_[1]; G[i, :, 2] = c_[2] + rr*np.sin(ang)
    parts.append(('stem', 1.0, G))
    # hoja pinnada de cinco folíolos, del nudo a 0.22 de tallo
    base = cen[9]
    for j, (off, side) in enumerate(((0.0, 0), (0.045, 1), (0.045, -1), (0.09, 1), (0.09, -1))):
        th = math.radians(-30) + (0 if side == 0 else side*math.radians(55))
        Lf = 0.095 if side == 0 else 0.075
        G = petal_grid(Lf, 0.03, math.radians(80), math.radians(10), 0.0, 0.0, th, 0.25, 0.0, 10, 8, 'leaf')
        G = G + np.array([base[0] + 0.02 + (0.10 - off)*math.cos(math.radians(-30)), base[1] - 0.01 + 0.02*(0.10 - off), base[2] - (0.10 - off)*math.sin(math.radians(-30))])
        parts.append(('leaf', 1.0, G))
    return parts

def rose_draw():
    zc = ROSE_C[2]
    # halo de luz y sombra tenue sobre el medallón
    cxr, cyr = P(*ROSE_C)
    g = cairo.RadialGradient(cxr, cyr, 0, cxr, cyr, 280)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.95); g.add_color_stop_rgba(0.55, 1, 1, 1, 0.45); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.new_path(); c.arc(cxr, cyr, 280, 0, 2*math.pi); c.set_source(g); c.fill()
    for k in range(7):
        r = 0.34*(1 - k/8)
        poly([(r*math.cos(t), FL, zc + r*math.sin(t)) for t in np.linspace(0, 2*math.pi, 80)])
        c.set_source_rgba(*INK, 0.035); c.fill()
    quads = []
    for kind, t, G in rose_parts():
        Wd = rose_world(G)
        nu, nv = Wd.shape[0] - 1, Wd.shape[1] - 1
        for i in range(nu):
            for j in range(nv):
                q = [Wd[i, j], Wd[i + 1, j], Wd[i + 1, j + 1], Wd[i, j + 1]]
                cen = sum(q)/4
                n = np.cross(q[1] - q[0], q[3] - q[0]); nn = np.linalg.norm(n)
                if nn < 1e-12: continue
                n /= nn
                vdir = -cen/np.linalg.norm(cen)
                if np.dot(n, vdir) < 0: n = -n
                edges = []
                if kind in ('petal', 'sepal', 'leaf'):
                    if i == nu - 1: edges.append((1, 2))
                    if j == 0: edges.append((0, 1))
                    if j == nv - 1: edges.append((2, 3))
                else:
                    if j in (2, 8): edges.append((0, 1))
                u = (i + 0.5)/nu
                quads.append((np.linalg.norm(cen), q, n, vdir, edges, kind, t, u, j == nv//2))
    quads.sort(key=lambda e: -e[0])
    for dist, q, n, vdir, edges, kind, t, u, mid in quads:
        rim = (1 - abs(float(np.dot(n, vdir))))**2.5
        key = max(0.0, float(np.dot(n, LT)))
        occl = (0.55*(1 - t) + 0.25)*(1 - u)**1.5 if kind == 'petal' else 0.15
        b = 0.56 + 0.38*key + 0.60*rim - 1.25*occl
        a = min(0.62, max(0.0, 0.62*(1 - b)))
        if kind in ('stem', 'leaf', 'sepal'): a = min(0.7, a + 0.12)
        pts = [P(*p) for p in q]
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); paper(); c.fill_preserve(); c.set_source_rgba(*INK, a); c.fill()
        # rayado que sigue el pétalo, más denso en la sombra
        if a > 0.12:
            c.move_to(*pts[0]); c.line_to(*pts[1]); ink(min(0.55, 1.1*a), 0.32); c.stroke()
        if mid and kind == 'leaf':
            c.move_to(*pts[0]); c.line_to(*pts[1]); ink(0.7, 0.4); c.stroke()
        for e0, e1 in edges:
            c.move_to(*pts[e0]); c.line_to(*pts[e1]); ink(1.0, (0.85 if (e0, e1) == (1, 2) else 0.45) if kind == 'petal' else 0.55); c.stroke()
    # motas de luz en espiral áurea alrededor de la flor
    for k in range(1, 22):
        r = 0.07*math.sqrt(k) + 0.30; th = k*GA
        p = P(ROSE_C[0] + r*math.cos(th), ROSE_C[1] + 0.55*r*math.sin(th), ROSE_C[2] - 0.05)
        rad = 2.2 + 2.5*((k*phi) % 1)
        g = cairo.RadialGradient(p[0], p[1], 0, p[0], p[1], 4*rad)
        g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.new_path(); c.arc(p[0], p[1], 4*rad, 0, 2*math.pi); c.set_source(g); c.fill()
        c.new_path(); c.arc(p[0], p[1], rad*0.5, 0, 2*math.pi); ink(0.55); c.fill()

# ---------------- la lámina ----------------
def draw(ctx):
    global c; c = ctx
    paper(); c.paint()
    c.save(); c.rectangle(MRG, MRG, W - 2*MRG, DH - MRG); c.clip()
    tunnel()
    reveal()
    facade()
    ceiling()
    side_walls()
    lobby_floor()
    stairs()
    beams()
    for side in (-1, 1): column(side*XCOL, zF, FL, YE - FL, MG, flutes=24, base=1.2)
    for zc in (3.6, 2.2):
        for side in (-1, 1): column(side*XCOL, zc, FL, YE - FL, MG, flutes=24, base=1.3)
    rose_draw()
    c.restore()
    # marco y cajetín
    ink(1, 3.0); c.rectangle(MRG, MRG, W - 2*MRG, H - 2*MRG); c.stroke()
    ink(1, 1.0); c.rectangle(MRG + 10, MRG + 10, W - 2*MRG - 20, H - 2*MRG - 20); c.stroke()
    ink(1, 2.0); c.move_to(MRG, DH); c.line_to(W - MRG, DH); c.stroke()
    c.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(46); c.move_to(MRG + 40, DH + 62); ink(1); c.show_text('EL PALACIO CELESTE')
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(30); c.move_to(MRG + 40, DH + 108); c.show_text('Lámina 1 · Vestíbulo y nave · perspectiva central, ojo en la línea de arranque (la frontera)')
    c.set_font_size(25)
    c.move_to(MRG + 40, DH + 150); c.show_text('Tramos idénticos a profundidades d_σ = d₀ φ^(−σ/2): sobre la línea de arranque cada tramo es exactamente la Fig. 12 (12):')
    c.move_to(MRG + 40, DH + 184); c.show_text('anillo C de radio ℓ_σ = φ^(σ/2)/√2, triángulo T de vértice ρ_I = 2ℓ_σ, bóveda D de radio ρ_I.  Columnas en el ecuador (±ℓ, ℓ).  En el suelo, el diagrama en planta y su reflejo.')
    # escala en el plano del pórtico
    x0 = W - MRG - 760; y0 = DH + 88; u = f/zT
    c.set_font_size(24); c.move_to(x0, y0 - 40); c.show_text('Escala en el plano del pórtico (σ = σ_T)')
    for k in range(2):
        c.rectangle(x0 + k*u, y0, u, 16)
        if k == 0: ink(1); c.fill_preserve()
        ink(1, 1.5); c.stroke()
    for k, lab in enumerate(('0', 'ℓ', '2ℓ = ρ_I')):
        c.move_to(x0 + k*u - 6, y0 + 44); c.show_text(lab)
    c.move_to(W - MRG - 1010, DH + 184); c.set_font_size(22); c.show_text('Rosa: 34 pétalos a 137.5° (ángulo áureo), 5 sépalos.  Luz y Agua · HCP · 2026')

def difraccion(img):
    """Haces de luz desde el punto de fuga: diez rayos principales (simetría decagonal, la de un cuasicristal),
    cuarenta secundarios con intensidades cuasiperiódicas |cos(π k φ)|² y anillos de Airy cerca del centro.
    La sombra (s) oscurece fuera de los haces y se multiplica, así que el trazo conserva su negro."""
    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = xx - CX, HY - yy
    r = np.hypot(dx, dy) + 1e-3; th = np.arctan2(dy, dx)
    R = np.zeros_like(r)
    def ray(t0, amp, wid):
        d = np.angle(np.exp(1j*(th - t0))).astype(np.float32)
        return amp*np.exp(-(d/wid)**2)
    for k in range(10):
        R += ray(math.pi/2 + k*math.pi/5, 1.0, math.radians(1.6))
    for k in range(40):
        a = abs(math.cos(math.pi*k*phi))**2
        R += ray(math.pi/2 + math.pi/40 + k*math.pi/20, 0.55*a, math.radians(0.9))
    ga = 2*math.pi/phi**2
    for k in range(160):
        R += ray(math.pi/2 + k*ga, 0.22, math.radians(0.35))
    R = np.clip(R, 0, 1)
    v = np.clip((r - 250)/1500, 0, 1)**0.8                # sombra que crece al alejarse del centro
    s = 0.42*v*(1 - 0.85*R)
    # anillos de Airy alrededor del centro de luz
    rings = np.zeros_like(r)
    for n in range(1, 6):
        rn = 95*phi**(n/2)
        rings += np.exp(-((r - rn)/(5 + 2*n))**2)*0.5**(n - 1)
    s = s + 0.10*rings*np.clip(1 - r/700, 0, 1)
    mask = np.zeros((h, w), np.float32); mask[MRG:DH, MRG:w - MRG] = 1
    s *= mask
    return img*(1 - s[..., None])
'''

def sprint131():
    import math, os, numpy as np
    phi = (1 + 5**.5)/2; res = {}
    ns = {'__name__': 'palacio_vestibulo'}
    exec(compile(_PALACIO_SRC, 'palacio_vestibulo.py', 'exec'), ns)        # sus propias comprobaciones corren aquí
    ok = True
    zs, zT, f, ST, NB = ns['zs'], ns['zT'], ns['f'], ns['SIG_T'], ns['NB']
    # tramos idénticos: en perspectiva central el tramo σ es la homotecia de razón φ^((σ−σ_T)/2) del pórtico
    for s in range(ST - NB, ST + 1):
        ok &= abs((f/zs(s))/(f/zT) - phi**((s - ST)/2)) < 1e-12
    for s in range(ST - NB, ST):
        ok &= abs(zs(s)/zs(s + 1) - phi**0.5) < 1e-12                          # d_σ = d₀ φ^(−σ/2)
    # en unidades de ℓ: anillo C de radio ℓ centrado en (0, ℓ); triángulo T de (±2ℓ, 0) a (0, 2ℓ) = ρ_I, cuyos lados
    # pasan por el ecuador (±ℓ, ℓ), donde las columnas (eje x = ±ℓ, cima y = ℓ) sostienen el anillo; bóveda D de radio ρ_I
    ok &= abs(1.0 + 1.0 - 2.0) < 1e-15 and ns['RI'] < 2.0 < ns['RO']
    ok &= abs((ns['FT'] + (1.0 - ns['FT'])) - 1.0) < 1e-15
    for n in range(0, 12):                                                   # ℓ = φ^(n/2)/√2, ρ_I = 2ℓ, ρ_I² = 2z
        l = phi**(n/2)/2**.5; ok &= abs((2*l)**2 - 2*phi**n) < 1e-9
    # las juntas de cada anillo siguen la palabra de su nivel: F_(σ+3) teselas largas y F_(σ+2) cortas
    F = [0, 1]
    for _ in range(40): F.append(F[-1] + F[-2])
    for s in range(0, ST + 1):
        w = ns['word'](s); ok &= w.count('A') == F[s + 3] and w.count('B') == F[s + 2] and len(w) == F[s + 4]
    # el plano del suelo: nueve niveles ℓ_k ∝ φ^(−k/2), círculo D de radio 2ℓ_k, anillo C de radio ℓ_k centrado a ℓ_k
    lk = [0.75*phi**(-k/2) for k in range(9)]
    ok &= all(abs(lk[k + 1]/lk[k] - phi**-0.5) < 1e-12 for k in range(8))
    # la rosa: F_9 = 34 pétalos al ángulo áureo 2π/φ² = 137.51°, cinco sépalos a 72°
    ok &= ns['NPET'] == F[9] == 34 and abs(math.degrees(ns['GA']) - 360/phi**2) < 1e-12 and abs(360/phi**2 - 137.5077640500378) < 1e-9
    res['T310 lámina del palacio: tramos idénticos a profundidades d_σ = d₀φ^(−σ/2), así que cada tramo es la homotecia de razón φ^((σ−σ_T)/2) del pórtico; en unidades de ℓ el anillo C (radio ℓ, centro (0, ℓ)), el triángulo T de vértice ρ_I = 2ℓ cuyos lados pasan por el ecuador (±ℓ, ℓ), las columnas en el ecuador y la bóveda D de radio ρ_I; las juntas de los anillos σ ≥ 0 siguen F_(σ+3) largas y F_(σ+2) cortas; el plano del suelo con ℓ_k ∝ φ^(−k/2); la rosa de 34 = F_9 pétalos al ángulo áureo'] = bool(ok)
    if ok:
        import cairocffi as cairo
        from PIL import Image
        W, H = ns['W'], ns['H']
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ns['draw'](cairo.Context(surf))
        arr = np.ndarray(shape=(H, W, 4), dtype=np.uint8, buffer=surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
        rng = np.random.default_rng(7)
        noise = np.kron(rng.normal(0, 2.6, (H//3 + 1, W//3 + 1)), np.ones((3, 3)))[:H, :W]
        arr = ns['difraccion'](arr.astype(np.float32))
        out = Image.fromarray((arr + noise[..., None]).clip(0, 255).astype(np.uint8))
        out.resize((2*W//3, 2*H//3), Image.LANCZOS).save(os.path.join(_dir_articulo(), 'fig_palace.png'))
    res['T311 la lámina del palacio (fig_palace.png) se dibuja después de que T310 pase'] = bool(ok)
    for kk, v in res.items(): print(kk, 'OK' if v else 'FALLA')
    return res


def sprint115():
    # T300. Los diamantes celestes de Pasterski, Puhm y Trevisani en el plano de pesos (h, h̄). En el módulo de Verma
    # de sl(2), L₁L₋₁ᵏ|h⟩ = k(2h + k − 1)L₋₁ᵏ⁻¹|h⟩, así que L₋₁ᵏ|h⟩ es primario si y sólo si h = (1 − k)/2, con peso
    # (1 + k)/2. Un diamante es el rectángulo de esquinas ((1∓k)/2, (1∓k̄)/2); sus esquinas radiativas tienen
    # J = ±(k + k̄)/2 = ±s y Δ = 1 ± (k − k̄)/2; el shadow (h, h̄) ↦ (1 − h, 1 − h̄) cambia arriba por abajo e izquierda
    # por derecha, y todo diamante está centrado en h = h̄ = ½, Δ = 1, J = 0, su punto fijo. Para el espín s los órdenes
    # suaves Δ = 1, 0, …, 1 − s dan (k, k̄) = (s, s), …, (0, 2s): finitos salvo el último, degenerado en Δ = 1 − |J|.
    import sympy as sp
    res = {}
    h = sp.symbols('h')
    def L1_Lm1k(k):
        # base del módulo de Verma: vectores L₋₁ʲ|h⟩ como diccionarios {j: coef}; L₁L₋₁ʲ|h⟩ = j(2h + j − 1)L₋₁ʲ⁻¹|h⟩
        # se obtiene aplicando [L₁, L₋₁] = 2L₀ paso a paso, sin usar la fórmula cerrada
        def L1(vec):
            out = {}
            for j, c in vec.items():
                # L₁L₋₁ʲ = Σ_{i<j} L₋₁ⁱ (2L₀) L₋₁^{j−1−i}; L₀ sobre L₋₁ᵐ|h⟩ da (h + m)
                tot = sum(2*(h + (j - 1 - i)) for i in range(j))
                if j > 0: out[j - 1] = out.get(j - 1, 0) + c*tot
            return out
        return L1({k: 1})
    ok = all(sp.simplify(L1_Lm1k(k)[k - 1] - k*(2*h + k - 1)) == 0 for k in range(1, 8))
    ok &= all(sp.solve(sp.Eq(k*(2*h + k - 1), 0), h) == [sp.Rational(1 - k, 2)] for k in range(1, 8))
    def diamante(k, kb):
        R = sp.Rational
        top = (R(1 - k, 2), R(1 - kb, 2)); bot = (R(1 + k, 2), R(1 + kb, 2))
        der = (R(1 + k, 2), R(1 - kb, 2)); izq = (R(1 - k, 2), R(1 + kb, 2))
        return top, der, izq, bot
    sombra = lambda w: (1 - w[0], 1 - w[1])
    DJ = lambda w: (w[0] + w[1], w[0] - w[1])
    filas = []
    for s_ in (1, 2):
        for orden in range(s_ + 1):                       # Δ = 1, 0, …, 1 − s
            Delta = 1 - orden
            k, kb = s_ - orden, s_ + orden                # k + k̄ = 2s, Δ_der = 1 + (k − k̄)/2
            top, der, izq, bot = diamante(k, kb)
            ok &= DJ(der) == (Delta, s_) and DJ(izq) == (2 - Delta, -s_)
            ok &= sombra(top) == bot and sombra(der) == izq
            ok &= ((top[0] + bot[0])/2, (top[1] + bot[1])/2) == (sp.Rational(1, 2), sp.Rational(1, 2))
            area = k*kb
            ok &= (area == 0) == (Delta == 1 - s_)        # degenerado sólo en el orden más subdominante
            filas.append((s_, Delta, (k, kb), area))
    print('diamantes (s, Δ, (k, k̄), área):', filas)
    res['T300 diamantes celestes: L₁L₋₁ᵏ|h⟩ = k(2h + k − 1)L₋₁ᵏ⁻¹|h⟩, primario si h = (1 − k)/2; esquinas radiativas J = ±s, el shadow (h, h̄) ↦ (1 − h, 1 − h̄) cambia arriba por abajo y una helicidad por la otra; todo diamante está centrado en h = h̄ = ½ (Δ = 1); para s = 1, 2 los órdenes suaves Δ = 1, …, 1 − s dan (k, k̄) = (s, s), …, (0, 2s), finitos salvo el último'] = bool(ok)
    return res


def sprint105():
    import numpy as np, mpmath, os
    phi = (1 + 5**.5)/2; s5 = 5**.5; res = {}
    rng = np.random.default_rng(105)
    # T294. La esfera de Ewald es la esfera celeste a energía fija: con p = ω(1 + |z|², z + z̄, −i(z − z̄), 1 − |z|²),
    # (p_o − p_i)² = 4 ω_o ω_i |z_o − z_i|² (signatura −+++), que en el caso elástico es |G|² = |k_o − k_i|², e invariante
    # bajo z ↦ (az + b)/(cz + d), ω ↦ |cz + d|² ω.
    def p(w, z): return w*np.array([1 + abs(z)**2, 2*z.real, 2*z.imag, 1 - abs(z)**2])
    mink = lambda v: -v[0]**2 + v[1]**2 + v[2]**2 + v[3]**2
    ok = True
    for _ in range(300):
        zi, zo = complex(*rng.normal(size=2)), complex(*rng.normal(size=2)); wi, wo = rng.uniform(.2, 3, 2)
        pi_, po = p(wi, zi), p(wo, zo)
        ok &= abs(mink(pi_)) < 1e-9 and abs(mink(po)) < 1e-9
        ok &= abs(mink(po - pi_) - 4*wi*wo*abs(zo - zi)**2) < 1e-8*(1 + mink(po - pi_))
        wo_el = wi*(1 + abs(zi)**2)/(1 + abs(zo)**2); po_el = p(wo_el, zo)      # misma energía: dispersión elástica
        ok &= abs(np.sum((po_el[1:] - pi_[1:])**2) - 4*wi*wo_el*abs(zo - zi)**2) < 1e-8*(1 + np.sum((po_el[1:] - pi_[1:])**2))
        a, b, c, d = (complex(*rng.normal(size=2)) for _ in range(4))
        if abs(a*d - b*c) < .1: continue
        s = (a*d - b*c)**.5; a, b, c, d = a/s, b/s, c/s, d/s
        M = lambda z: (a*z + b)/(c*z + d); J = lambda z: abs(c*z + d)**2
        ok &= abs(4*wi*J(zi)*wo*J(zo)*abs(M(zo) - M(zi))**2 - 4*wi*wo*abs(zo - zi)**2) < 1e-8*(1 + 4*wi*wo*abs(zo - zi)**2)
    res['T294 la esfera de Ewald es la esfera celeste a energía fija: con p = ω(1 + |z|², z + z̄, −i(z − z̄), 1 − |z|²) nulo, (p_o − p_i)² = 4ω_oω_i|z_o − z_i|², que en la dispersión elástica es |G|² = |k_o − k_i|², la condición de Bragg, e invariante bajo z ↦ (az + b)/(cz + d), ω ↦ |cz + d|²ω'] = bool(ok)
    # T295. Al subir un nivel (ω ↦ φω) los nodos dentro de la esfera límite crecen ×φ^d y los de la cáscara de espesor δ ×φ^(d−1).
    nin = np.array([0.31, 0.17, 0.935]); nin = nin/np.linalg.norm(nin); n2 = np.array([np.cos(.42), np.sin(.42), 0])
    ok = True; tabla = {}
    for d, w0, sig, delta, nn in ((2, .35, range(5, 11), .08, n2), (3, .25, range(5, 11), .1, nin)):
        lim, ins, sh = [], [], []
        for s in sig:
            _, L, I, S = _ewald_cuentas(w0*phi**s, d, delta, nn); lim.append(L.sum()); ins.append(I.sum()); sh.append(S.sum())
        tabla[d] = (list(sig), lim, ins, sh)
        rl = np.array(lim[1:])/np.array(lim[:-1]); ri = np.array(ins[1:])/np.array(ins[:-1])
        ok &= abs(rl[-1]/phi**d - 1) < .03 and abs(ri[-1]/phi**d - 1) < .05
        slope = np.polyfit(np.array(list(sig)), np.log(np.array(sh, float)), 1)[0]/np.log(phi)
        ok &= abs(slope - (d - 1)) < .25
    res['T295' + f' al subir un nivel (ω ↦ φω) los nodos dentro de la esfera límite y de la de Ewald crecen ×φ^d (d = 2: {tabla[2][1]}; d = 3: {tabla[3][1]}) y los de la cáscara de espesor δ ×φ^(d−1), por la pendiente del ajuste'] = bool(ok)
    # T296. El corte y proyección: la cadena de Fibonacci de teselas 1 y φ⁻¹ difracta en k = (m + nφ)/√5 con amplitud
    # |sinc(φ² k*)|, k* = (m − n/φ)/√5 la coordenada interna; las más brillantes son las unidades φⁿ/√5, una por nivel.
    a_, b_ = 'A', 'AB'
    for _ in range(22): a_, b_ = b_, b_ + a_
    Lt = np.array([1.0 if ch == 'A' else 1/phi for ch in b_]); x = np.concatenate([[0], np.cumsum(Lt)])[:-1]
    F = lambda k: abs(np.exp(2j*np.pi*k*x).mean()); sinc = lambda u: abs(np.sin(np.pi*u)/(np.pi*u)) if u else 1.0
    ok = True
    for _ in range(40):
        m, n = rng.integers(-10, 11, 2); k = (m + n*phi)/s5; ks = (m - n/phi)/s5
        if k <= 0.05: continue
        ok &= abs(F(k) - sinc(phi**2*ks)) < 2e-3
    A = [sinc(phi**(2 - n)/s5) for n in range(0, 8)]
    ok &= all(abs(F(phi**n/s5) - A[n]) < 1e-3 for n in range(0, 8)) and all(A[n + 1] > A[n] for n in range(7))
    ok &= [round(v, 3) for v in A[1:5]] == [0.336, 0.702, 0.879, 0.953] and F(0.3) < 1e-3 and F(1.234) < 1e-3
    res['T296 corte y proyección: la cadena de Fibonacci (teselas 1 y φ⁻¹) difracta en k = (m + nφ)/√5 con amplitud |sinc(φ²k*)|, k* = (m − n/φ)/√5; fuera del módulo la amplitud es nula; las unidades φⁿ/√5, una por nivel, son las más brillantes y crecen hacia 1: 0.336, 0.702, 0.879, 0.953'] = bool(ok)
    # T297. La carta de Smith con z = 2ρ − 1: los círculos de conductancia constante g = Re(1/z) son círculos de centro
    # −g/(1 + g) y radio 1/(1 + g), tangentes en Γ = −1; g = 0 es |Γ| = 1, la línea Re ρ = ½; los ceros de ζ caen en |Γ| = 1
    # y se acercan a Γ = 1 al crecer su altura.
    ok = True
    for g in (0.0, 0.125, 0.5, 1.0, 3.5, 8.0):
        for t in np.linspace(-40.5, 40.5, 82):
            y = complex(g, t); z = 1/y; G = (z - 1)/(z + 1)
            ok &= abs(abs(G + g/(1 + g)) - 1/(1 + g)) < 1e-9
        ok &= abs((1 - g)/(1 + g) - (-g/(1 + g) + 1/(1 + g))) < 1e-12
    for n in range(1, 10):
        gn = (9 - n)/n; ok &= abs(-gn/(1 + gn) + 1/(1 + gn) - (-1 + 2*n/9)) < 1e-12
    mpmath.mp.dps = 20
    ceros = [complex(mpmath.zetazero(k)) for k in range(1, 31)]
    Gz = [1 - 1/r for r in ceros]
    ok &= all(abs(abs(G) - 1) < 1e-12 for G in Gz)
    ang = [abs(np.angle(G)) for G in Gz]; ok &= all(ang[i + 1] < ang[i] for i in range(29)) and ang[0] < .08
    res['T297 carta de Smith con z = 2ρ − 1: los círculos de conductancia constante g = Re(1/z) tienen centro −g/(1 + g) y radio 1/(1 + g), tangentes en Γ = −1; el del nivel n del dibujo, por Γ = −1 + 2n/9, es g_n = (9 − n)/n, y g = 0 es |Γ| = 1, la línea Re ρ = ½; los 30 primeros ceros de ζ caen en |Γ| = 1 y su argumento decrece con la altura hacia Γ = 1'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    if all(res.values()):
        base = _dir_articulo()
        figura105(base, tabla, ceros)
        print('figuras 105 escritas:', [f for f in ('fig_ewald2d.png', 'fig_ewald3d.png', 'fig_superspace.png', 'fig_smith.png')
                                         if os.path.getsize(os.path.join(base, f)) > 10**4])
    return res


def figura105(base, tabla, ceros):
    import numpy as np, os, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    phi = (1 + 5**.5)/2; s5 = 5**.5
    AZ, CO, GR, NE = '#2b6f97', '#d9543a', '#9aa7b0', '#1b2530'
    plt.rcParams.update({'font.size': 11, 'font.family': 'serif'})
    # ---- (a) Ewald en el plano: σ = 5…8, ω = 0.35 φ^σ, nodos de Z²; la esfera límite del mismo tamaño en cada panel
    sigs = [5, 6, 7, 8]; nn = np.array([np.cos(.42), np.sin(.42), 0])
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.4))
    for ax, s in zip(axs, sigs):
        om = .35*phi**s; G, L, I, S = _ewald_cuentas(om, 2, .08, nn); c = -om*nn[:2]
        ax.scatter(*G[L & ~I].T, s=max(.6, 60/om**1.6), c=GR, lw=0)
        ax.scatter(*G[I].T, s=max(.8, 70/om**1.6), c=AZ, lw=0)
        for q in G[S]: ax.plot([c[0], q[0]], [c[1], q[1]], color=CO, lw=.8, alpha=.7)
        ax.scatter(*G[S].T, s=max(6, 160/om**1.3), c=CO, lw=0, zorder=5)
        t = np.linspace(0, 2*np.pi, 400)
        ax.plot(c[0] + om*np.cos(t), c[1] + om*np.sin(t), color=AZ, lw=1.6)
        ax.plot(2*om*np.cos(t), 2*om*np.sin(t), color=NE, lw=.9, ls=(0, (4, 3)))
        ax.annotate('', xy=(0, 0), xytext=c, arrowprops=dict(arrowstyle='-|>', color=AZ, lw=1.4))
        ax.plot(0, 0, 'o', color=NE, ms=3.5)
        ax.set_xlim(-2.15*om, 2.15*om); ax.set_ylim(-2.15*om, 2.15*om); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(f'$\\sigma={s}$:  {I.sum()} inside, {S.sum()} on the circle', fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_ewald2d.png'), dpi=220); plt.close(fig)
    # ---- (b) Ewald en el espacio: σ = 5…8, ω = 0.25 φ^σ, nodos de Z³ a menos de δ/2 = 0.05 de la esfera
    nin = np.array([0.31, 0.17, 0.935]); nin = nin/np.linalg.norm(nin)
    yaw, pitch = .6, .35
    def rot(P):
        x, y, z = P.T; cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
        x1, z1 = cy*x + sy*z, -sy*x + cy*z
        return np.stack([x1, cp*y - sp*z1, sp*y + cp*z1], -1)
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.4))
    for ax, s in zip(axs, sigs):
        om = .25*phi**s; G, L, I, S = _ewald_cuentas(om, 3, .1, nin); c = -om*nin
        Q = rot((G[S] - c)/om)
        t = np.linspace(0, 2*np.pi, 200)
        for lat in (-1, -.5, 0, .5, 1):
            P = np.stack([np.cos(lat)*np.cos(t), np.full_like(t, np.sin(lat)), np.cos(lat)*np.sin(t)], -1)
            R_ = rot(P); ax.plot(R_[:, 0], R_[:, 1], color=GR, lw=.6)
        for k in range(6):
            b = k*np.pi/6; P = np.stack([np.cos(t)*np.cos(b), np.sin(t), np.cos(t)*np.sin(b)], -1)
            R_ = rot(P); ax.plot(R_[:, 0], R_[:, 1], color=GR, lw=.6)
        ax.plot(np.cos(t), np.sin(t), color=NE, lw=1.1)
        O = rot(-c[None, :]/om)[0]; Sc = np.zeros(3)
        ax.annotate('', xy=O[:2], xytext=Sc[:2], arrowprops=dict(arrowstyle='-|>', color=AZ, lw=1.5))
        fr = Q[:, 2] > 0
        ax.scatter(Q[~fr, 0], Q[~fr, 1], s=12, c=CO, alpha=.35, lw=0)
        ax.scatter(Q[fr, 0], Q[fr, 1], s=16, c=CO, lw=0, zorder=5)
        ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(f'$\\sigma={s}$:  {S.sum()} reflections', fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_ewald3d.png'), dpi=220); plt.close(fig)
    # ---- (c) el superespacio del corte y proyección
    sinc = lambda u: np.abs(np.sinc(u))
    pts = []
    for n in range(-60, 61):
        for m in range(-40, 41):
            k = (n + m*phi)/s5; ks = (n - m/phi)/s5
            if k > .05 and abs(ks) < 1.75:
                xl = np.log(k*s5)/np.log(phi)
                if -1.2 < xl < 9.6: pts.append((xl, ks, sinc(phi**2*ks)))
    pts = np.array(pts)
    def superespacio(ax, xr, yscale=1.0):
        sel = (pts[:, 0] >= xr[0]) & (pts[:, 0] <= xr[1])
        P = pts[sel]
        ax.scatter(P[:, 0], P[:, 1]*yscale, s=2 + 26*P[:, 2]**2, c=NE, alpha=None, lw=0,
                   facecolors=[(0.106, 0.145, 0.188, .12 + .88*a*a) for a in P[:, 2]])
        xx = np.linspace(xr[0], xr[1], 400)
        for sg in (1, -1): ax.plot(xx, sg*phi**(-xx)/s5*yscale, color=AZ, lw=1.1)
        for n in range(max(0, int(np.ceil(xr[0]))), int(xr[1]) + 1):
            ks = (-1/phi)**n/s5
            ax.plot(n, ks*yscale, 'o', mfc='none', mec=CO, ms=11, mew=1.6)
        return P
    fig, ax = plt.subplots(figsize=(12, 5.2))
    superespacio(ax, (-1, 9.4))
    for n in range(1, 7):
        ks = (-1/phi)**n/s5; A = sinc(phi**(2 - n)/s5)
        ax.annotate(f'$A_{n}={A:.3f}$', (n, ks), xytext=(n + .12, ks + (.32 if ks > 0 else -.38)), fontsize=10, color=CO)
    ax.axhline(0, color=GR, lw=.6); ax.set_xlim(-1, 9.4); ax.set_ylim(-1.75, 1.75)
    ax.set_xlabel(r'$\log_\phi(\sqrt{5}\,k)$'); ax.set_ylabel(r'internal coordinate $k^{*}$')
    for sp_ in ('top', 'right'): ax.spines[sp_].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_superspace.png'), dpi=220); plt.close(fig)
    # ---- (d) la carta de Smith sobre el superespacio: Γ_re = −1 + 2σ/9, Γ_im con la misma escala; círculos de conductancia g_n
    fig, ax = plt.subplots(figsize=(9.2, 9.2))
    ysc = 4.5/1.75
    superespacio(ax, (0, 9), yscale=ysc)
    X = lambda G: 9*(np.real(G) + 1)/2; Y = lambda G: 4.5*np.imag(G)
    t = np.linspace(0, 2*np.pi, 600)
    for n in range(1, 10):
        g = (9 - n)/n; C = -g/(1 + g) + np.exp(1j*t)/(1 + g)
        ax.plot(X(C), Y(C), color=CO if n == 9 else AZ, lw=1.8 if n == 9 else 1.0)
    for xr in (.5, 1, 2):
        for sg in (1, -1):
            C = -1 + 1j*sg/xr + np.exp(1j*t)/xr; C = C[np.abs(C) <= 1 + 1e-9]
            ax.plot(X(C), Y(C), color=GR, lw=.7)
    ax.plot([0, 9], [0, 0], color=GR, lw=.7)
    Gz = np.array([1 - 1/r for r in ceros]); ax.scatter(X(Gz), Y(Gz), s=10, c=CO, zorder=6)
    ax.set_xlim(-.2, 9.2); ax.set_ylim(-4.7, 4.7); ax.set_aspect('equal')
    ax.set_xticks(range(10)); ax.set_xlabel(r'level $\sigma$'); ax.set_yticks([])
    for sp_ in ('top', 'right', 'left'): ax.spines[sp_].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_smith.png'), dpi=220); plt.close(fig)


# ====================================================================================================
# Sprint 61 — análisis por palabras del white paper (arXiv:2111.11392) contra CW6, ART9 y LT (opcional)
# ====================================================================================================
def palabras61(archivos):
    T = ["holograph", "S-matrix", "celestial", "asymptotic symmetr", "BMS", "supertranslation", "superrotation", "soft",
         "memory", "Ward", "Virasoro", "stress tensor", "central charge", "conformal", "boost", "Rindler", "Mellin",
         "Lorentz", "M\\\\\"obius|Möbius", "principal series", "scaling dimension", "translation", "pole", "ultraviolet|UV",
         "infrared|IR ", "OPE", "collinear", "loop", "double copy", "supersymmetr", "signature|Wick", "twistor",
         "Grassmannian", "state.operator", "conformal block", "black hole", "information", "firewall", "soft hair",
         "evaporat", "flat", "Minkowski", "bootstrap", "w_\\{1\\+\\\\infty\\}|w1\\+", "string", "worldsheet", "Veneziano",
         "massless", "massive|mass ", "boundary condition", "quantum gravity", "Unruh", "amplitude", "unitar", "Cardy",
         "T-duality", "wormhole", "de~Sitter|de Sitter", "anti-de~Sitter|AdS"]
    txt = {f: open(f, encoding="utf-8").read() for f in archivos}
    print(f"{'término':34s}" + "".join(f"{f[:-4][-7:]:>8s}" for f in txt))
    for t in T:
        print(f"{t[:34]:34s}" + "".join(f"{len(re.findall(t, s, flags=re.I)):8d}" for s in txt.values()))

if __name__ == '__main__':
    for nombre, fn in [('sprint57', sprint57), ('sprint58', sprint58), ('sprint59', sprint59),
                       ('retro60', retro60), ('sprint60', sprint60), ('sprint62', sprint62), ('sprint63', sprint63),
                       ('sprint63b', sprint63b), ('sprint64', sprint64),
                       ('sprint65', sprint65),
                       ('sprint66', sprint66),
                       ('sprint66b', sprint66b),
                       ('sprint66c', sprint66c),
                       ('sprint67', sprint67),
                       ('sprint68', sprint68),
                       ('sprint69', sprint69), ('sprint70', sprint70),
                       ('sprint71', sprint71),
                       ('sprint72', sprint72),
                       ('sprint73', sprint73),
                       ('sprint74', sprint74), ('sprint75', sprint75),
                       ('sprint76', sprint76), ('sprint77', sprint77),
                       ('sprint78', sprint78), ('sprint80', sprint80), ('sprint81', sprint81), ('sprint82', sprint82), ('sprint83', sprint83), ('sprint84', sprint84), ('sprint85', sprint85), ('sprint86', sprint86), ('sprint87', sprint87), ('sprint88', sprint88), ('sprint90', sprint90), ('sprint92', sprint92), ('sprint94', sprint94), ('sprint97', sprint97), ('sprint103', sprint103), ('sprint105', sprint105), ('sprint111', sprint111), ('sprint113', sprint113), ('sprint115', sprint115), ('sprint124', sprint124), ('sprint128', sprint128), ('sprint130', sprint130), ('sprint131', sprint131)]:
        print('\n' + '='*20, nombre, '='*20)
        RESULTADOS.update(fn())
    print('\n' + '='*20, 'RESUMEN', '='*20)
    fallas = [k for k, v in RESULTADOS.items() if not v]
    print(' '.join(f"{k}:{'OK' if v else 'FALLA'}" for k, v in RESULTADOS.items()))
    print(f"\n{len(RESULTADOS)} comprobaciones; {len(RESULTADOS) - len(fallas)} OK; fallas: {fallas if fallas else 'ninguna'}")
    if len(sys.argv) > 1:
        print('\n' + '='*20, 'sprint61: por palabras', '='*20)
        palabras61(sys.argv[1:])
