# Handoff: the ART9 cosmological-constant note (deposited as received)

- **Received bytes**: `Constante cosmológica lo que se cerró de lo abierto en ART9.md`, 284 lines, deposited here verbatim below the rule; the source stays outside the tree at `~/Downloads/261216-superposition/`.
- **sha256**: `a279a9f34fbd02f4cdad21fcac7a9435a59c1f5b24e4988695aba6e7e0e82f78` (re-measured at deposit, equals the value recorded in 08-sp-clock's `20261216_MRG-002_incoming_author_provenance_merge_plan.md` §0.2).
- **Deposit**: 2026-12-18, by the 09-hcp session, under the operator's ruling of the same day (§6 Q3 of that MRG-002): *functionally covered in 09-hcp, nothing to carry into 08* — the note's own line 5 names its destination («Este documento es el traspaso a HCP»), and this repository is it.

## What the ruling found covered (functional, not typographic)

Every claim of the note already lives in `main.tex`, landed by the author's own round in `9fe99f7` (2026-12-17); the line numbers below are the delivered file's, as cited in the ruling: `main.tex:1728–1756` (L2 sign control, L3, L4a), `:1771–1775` (L1 route 2 → w = −1), `:2857` (L1 route 1), `:1706` (Λk norm), `:1784` (H2), `:3076–3088` (F8-by-overdetermination). The nine checks the note reports (`verifica_lambda.py`, 9/9 OK) run in this repository as **T312–T331** (`reproduce_hcp_v1.py:6305` and the pytest suite, 356 green at deposit time). 08-sp-clock keeps only its LT-side rows (G5(iii)/D7/C5).

## Flags that travel with this handoff (open rows for the author)

1. **§4.5 / §4.6 pointer mismatch** — the author flagged it in the note's own table (every row's last column points at §4.5 or §4.6); the delivered manuscript's section numbering is the authority and the pointers are his to settle.
2. **L4 as candidate** — the note line 69 states «L4 es candidata para un sprint de HCP»; recorded here as a candidate, never as a landed claim.

## `verifica_lambda.py` is NOT shipped as a file

The script exists only as the quoted listing inside this note (its run block at line 147 onward). Family precedent: the suites recompute it — the corresponding checks are T312–T331 in this repository's pytest suite, which is the live form. No `.py` file is deposited alongside this note.

---

# Constante cosmológica: lo que se cerró de lo abierto en ART9

Dec 15, 2026 · @Jorge Armando Gonzalez Garcia

De lo que ART9 deja abierto sobre la constante cosmológica, en este chat quedaron cerrados tres puntos (L1–L3), uno quedó delimitado (L5) y uno quedó como candidato (L4). Además, la lectura (F8), que cada nivel es un parche de de Sitter, quedó colocada por sobredeterminación. Lo que queda abierto es la deuda única (L5), la lectura de masas y curvatura (L6) y la retroacción (L7). Este documento es el traspaso a HCP; nada de esto se ha escrito todavía en el documento de sprints de HCP.

## Sprint: lectura de los sprints previos

**Fuentes leídas** (pestañas del documento de sprints de este proyecto):

- «Sprint: Newton a LT, Λ a HCP»: el reparto N1–N8 y L1–L7, y las comprobaciones C1–C5.
- «Sprint: cierre de Newton con HCP»: HCP T209–T213, T257, T259 y las comprobaciones H1–H3.
- «Sprint: N7 y N8»: el a₁ de la S⁴ del nivel. Su ruta a la gravedad inducida la sustituyó después la anomalía, y su lectura con k = H se corrigió como falsa dicotomía.
- «Sprint: retroducción de los dos abiertos»: el nivel fija Λ, y el parche tiene Killing verdadero.
- LT integrado (15 dic.): Proposición couplings (iii), §5.1 (colocación de F8) y §5.3 (contraste con seguridad asintótica).

### 1. Descripción

**Matemática.**

- ART9 (F8): Λ(σ) = 6φ^(−σ) = 3H(σ)², con Λ(0) = 3/G\_N = 6 y Λ₅ = −6.
- HCP T211: el twistor de infinito del nivel, I\_σ = diag((Λ/6)ε, ε), tiene Pf(I\_σ) = Λ(σ)/6 = φ^(−σ).
- HCP T210: la forma euclídea de su intervalo es una métrica de Einstein; HCP T212: el estabilizador de Θ\_σ es sp(4), de dimensión 10.
- LT, Proposición couplings (iii): a lo largo de la escala k = TS, Λ(σ)k(σ) = 6ε₀.
- LT, enunciado importado 7: Λ(0) = |Λ₅| solo en d = 4.

**Física.**

- ART9 toma (F8) como lectura y (F10) predice w = −1, en tensión con DESI.
- ART9 dice que la relación M–G y el nivel del observador son una sola deuda.
- LT deja fuera tres preguntas del lado cosmológico: el número de celdas, qué materia genera la acumulación y si la retroacción cambia Λ(0) = |Λ₅|.

### 2. Demirregularidades

**Matemática.**

- Λ(σ) sale por dos vías que solo comparten el índice σ: la entropía de Gibbons–Hawking y el Pfaffiano del twistor de infinito.
- El estabilizador de Θ\_σ conserva el Pfaffiano; un paso de nivel lo multiplica por φ^(−1), así que no es un pegado palaciego.
- En la escala de LT, Λ no corre como en seguridad asintótica: Λk es constante en todo nivel.

**Física.**

- La temperatura del parche, de la que depende leer cada nivel como parche, aparece por tres vías: Bisognano–Wichmann en CW6, el corte plano en LT (E1) y el periodo de la S⁴ en HCP (T259).
- La deuda M–G aparece en LT en un solo lugar: el nivel σ\_P leído con m₀ = M es 93.737.

### 3. Abducción

**Matemática.** Si dos construcciones independientes dan la misma Λ(σ) en cada nivel, y la que conserva Θ\_σ no puede cambiar de nivel, entonces Λ es la del nivel y no varía dentro del parche.

**Física.** Si la escala de un nivel es k = TS y Λk es constante, la constante cosmológica de un nivel no es una función de corrimiento que haya que fijar por elección. Es la cara conjugada de la escala, y (F8) se apoya en condiciones del objeto, no en un ajuste.

### 4. Retroducción, contra LT, ART9 y HCP

**Matemática.**

- L1 exige que I\_σ se construya desde el álgebra pegada (HCP, sprint 76, A95–A98) sin tomar Λ de ART9 como dato; así lo da el sprint 76. Si no fuera así, la segunda vía sería circular.
- L2 exige la convención x² = −t² + |x|²; con la de Penrose, x·x = t² − |x|², es la misma fórmula que T209. La primera versión de C2 mezcló las dos convenciones y falló.
- L3: Pf(AᵀIA) = det(A)·Pf(I), y el estabilizador tiene det = 1. Congruente con T212.

**Física.**

- L3 frente a ART9 (F10): ART9 supone w = −1 y HCP lo deriva dentro de un parche. El contraste con DESI no cambia: es de datos.
- (F8) frente a LT §5.1: las tres condiciones (E1, el flujo modular de CW6, Λ(0) = |Λ₅| solo en d = 4) no presuponen la lectura.
- L5 frente a LT: LT dice que la escala depende del número de celdas y no lo fija. Congruente.

### 5. Delimitación

- Entran en HCP como resultado L1, L2 y L3, con la colocación de (F8) y la norma Λk = 6ε₀.
- L4 es candidata para un sprint de HCP.
- L5–L7 siguen abiertos; L5 queda delimitado a un solo número.

## Lo cerrado

| Punto | Qué dejó abierto ART9 | Qué queda | Tier | Comprobación | Lugar en HCP |
| --- | --- | --- | --- | --- | --- |
| L1 | (F8): Λ(σ) = 6φ^(−σ) en cada nivel | Dos vías independientes dan la misma Λ(σ) | \[P\]; \[L\] para Gibbons–Hawking | C1 | §4.5, twistor de infinito |
| L2 | La rotación de (F8): de la S⁴ euclídea a dS₄ con la misma Λ | La forma lorentziana del intervalo es de Einstein con Λ; levanta el \[R\] del sprint 82 de HCP | \[P\] | H1, C2 | §4.5, tras T210 |
| L3 | (F10): w = −1, supuesto | Un pegado que conserva Θ\_σ no cambia el Pfaffiano: Λ constante en el parche, w = −1 derivado | \[P\] | C3 | §4.5, con T212 y P4 |
| (F8) | Cada nivel es un parche de de Sitter, como lectura | Lectura colocada por sobredeterminación con tres condiciones | \[R\] colocada | E1 de LT, D7, H2 | §4.6, el nivel y la temperatura |
| Λ en la escala | Sin relación entre Λ y la escala de energía | Λ(σ)k(σ) = 6ε₀ en todo nivel: Λ no corre como en seguridad asintótica | \[P\] | G5(iii) | §4.6 |

**L1. Dos vías a la constante de un nivel.** Gibbons–Hawking, con G\_N = ½ y la entropía del nivel:

```latex
S(\sigma)=\frac{3\pi}{G_N\Lambda(\sigma)}=\pi\varphi^{\sigma}\ \Longrightarrow\ \Lambda(\sigma)=6\varphi^{-\sigma},\qquad \Lambda(0)=\frac{3}{G_N}=6
```

Y el twistor de infinito del nivel (HCP T211):

```latex
I_\sigma=\mathrm{diag}\Bigl(\tfrac{\Lambda}{6}\,\epsilon,\ \epsilon\Bigr),\qquad \mathrm{Pf}(I_\sigma)=\frac{\Lambda(\sigma)}{6}=\varphi^{-\sigma}
```

Las dos vías solo comparten el índice σ, siempre que I\_σ se construya desde el álgebra pegada y no desde la Λ de ART9.

**L2. La rotación de (F8).** La forma euclídea (HCP T210) y la lorentziana son de Einstein con la misma Λ, con x² = −t² + |x|²:

```latex
g=\frac{\eta}{\bigl(1+\Lambda x^2/12\bigr)^2}\ \Longrightarrow\ R_{ab}=\Lambda\,g_{ab}
```

Con 1 − Λx²/12 sale −Λ, que es AdS: el signo del denominador fija la signatura de la constante.

**L3. w = −1 dentro de un parche.** Para toda A del estabilizador de Θ\_σ, de dimensión 10 y det A = 1:

```latex
\mathrm{Pf}(A^{\mathsf T}I_\sigma A)=\det(A)\,\mathrm{Pf}(I_\sigma)=\mathrm{Pf}(I_\sigma)
```

Un paso de nivel multiplica el Pfaffiano por φ^(−1) y exigiría det A = φ^(−1): no es un pegado que conserve Θ. Por tanto Λ es constante en el parche. El contraste de (F10) con DESI no cambia: es de datos.

**(F8) colocada por sobredeterminación** (LT, §5.1). Tres condiciones sobre el objeto convergen en la lectura, y ninguna la presupone:

1. el boost de un parche mueve la escala como los niveles (LT §4.1, resultado E1);
2. el flujo modular del parche es el flujo de los niveles (CW6, Bisognano–Wichmann);
3. la constante del parche del nivel 0 iguala la de la garganta solo en cuatro dimensiones (D7).

La temperatura del parche tiene además una tercera vía, el periodo de la S⁴ del nivel, β = 2πℓ con ℓ² = 3/Λ (HCP T259, H2).

**Λ en la escala k** (LT, Proposición couplings (iii)). Con k(σ) = TS(σ) y λ = Λ/k²:

```latex
\frac{d\lambda}{d\ln k}=-3\lambda,\qquad \Lambda(\sigma)\,k(\sigma)=6\varepsilon_0,\qquad H(\sigma)^2\,k(\sigma)=2\varepsilon_0
```

Es la norma de ART9 que une las dos escalas de un nivel. En seguridad asintótica Λ\_k es constante en el régimen clásico y crece como k² cerca del punto fijo; en la torre lo constante es Λk, y la tasa de Hubble es la cara conjugada de la escala, no una escala que se elige.

## Lo que queda candidato o abierto

| Punto | Qué es | Estado | Lo que falta exactamente |
| --- | --- | --- | --- |
| L4 | El exponente que elige d = 4 (ART9: la torre desciende con Λ^(1/2), suponiendo que la tensión conserva su ley en d dimensiones) | Candidata | Retroducción de que sp(4) ≅ so(5), de dimensión 10 (la misma que so(1,4), L4a), y la correspondencia de twistores, que es de cuatro dimensiones, fijan ese exponente sin el supuesto de ART9. D7 es otra condición que también da d = 4 y no cierra L4. |
| L5 | Nivel del observador (583.79), número de celdas y relación M–G: una sola deuda | Abierto, delimitado | Derivar log\_φ(M\_Pl/M) = 93.737. LT muestra que ese número solo entra en la unidad de las masas: σ\_P leído con m₀ = M es exactamente 93.737, y leído en ℓ no contiene dato (C5). |
| L6 | Por qué las masas se leen en el fondo y la curvatura en el nivel del observador | Abierto | Depende de L5. |
| L7 | Tamaño de la constante tras el estallido, con la retroacción de los modos acumulados | Abierto | Saber si la retroacción cambia Λ(0) = |

Las tres preguntas que LT declara no tratadas (§5.2) son L5, la materia que genera la acumulación y L7. La segunda no tiene número propio en el reparto L1–L7 y queda abierta igual.

## Código de verificación

Un solo script, `verifica_lambda.py`, reúne las comprobaciones de los sprints previos (C1–C5, H1–H2) y las del script de LT que tocan Λ (G5 (iii), D7). Corre en unos 25 s con numpy, scipy y sympy, y da 9 resultados, todos OK.

```python
#!/usr/bin/env python3
"""
Constante cosmológica: verificación de lo que se cerró de lo abierto en ART9 (lado de Λ)
Ejecutar:  python3 verifica_lambda.py        (requiere numpy, scipy, sympy; semilla fija)
Identificadores: L1–L5 (punto que verifica); C1–C5 («Newton a LT, Λ a HCP»);
H1–H2 («cierre de Newton con HCP»); G5, D7 (script de LT).
"""
import numpy as np
import sympy as sp
from math import log, sqrt, pi
from scipy.linalg import expm

RES = []
def rec(rid, txt, ok):
    RES.append((rid, bool(ok)))
    print(f"  {rid}: {txt}  ->  {'OK' if ok else 'FALLA'}")

phi = (1 + 5 ** 0.5) / 2
P = sp.GoldenRatio
s = sp.symbols('sigma', real=True)
eps0s = sp.log(P) / (6 * sp.sqrt(3))

print("\nL1. Λ(σ) = 6φ^(−σ) por dos vías independientes")
L = sp.Symbol('L', positive=True)
# vía 1: Gibbons–Hawking, S = 3π/(GΛ), con G = ½ y S(σ) = πφ^σ
Lgh = sp.solve(sp.Eq(3 * sp.pi / (sp.Rational(1, 2) * L), sp.pi * P ** s), L)[0]
# vía 2: el twistor de infinito del nivel, I_σ = diag((Λ/6)ε, ε), Pf(I_σ) = φ^(−σ)
E2 = sp.Matrix([[0, 1], [-1, 0]])
I = sp.diag(P ** (-s) * E2, E2)
pf = lambda M: M[0, 1] * M[2, 3] - M[0, 2] * M[1, 3] + M[0, 3] * M[1, 2]
rec("C1", "Gibbons–Hawking con G = ½ da Λ = 6φ^(−σ); Pf(I_σ) = φ^(−σ) = Λ/6; Λ(0) = 3/G_N = 6",
    sp.simplify(Lgh - 6 * P ** (-s)) == 0 and sp.simplify(pf(I) - P ** (-s)) == 0
    and sp.simplify(pf(I) ** 2 - I.det()) == 0 and Lgh.subs(s, 0) == 6)

print("\nL2. La rotación de (F8): la forma lorentziana del intervalo da R_ab = Λ g_ab")
X = sp.symbols('t x y z', real=True)
lam = sp.symbols('Lambda', positive=True)
def ricci_ratio(sign_t, sign_conf):
    x2 = sign_t * X[0] ** 2 + X[1] ** 2 + X[2] ** 2 + X[3] ** 2
    Om = 1 / (1 + sign_conf * lam * x2 / 12)
    g = sp.diag(sign_t * Om ** 2, Om ** 2, Om ** 2, Om ** 2); gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                               for d in range(4)) / 2) for c in range(4)] for b in range(4)] for a in range(4)]
    Ric = lambda b, c: sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                                       + sum(Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a] for d in range(4))
                                       for a in range(4)))
    return [sp.simplify(Ric(i, i) / g[i, i]) for i in (0, 1)], sp.simplify(Ric(0, 1))
rE, oE = ricci_ratio(+1, +1)      # euclídea (HCP T210): S⁴
rL, oL = ricci_ratio(-1, +1)      # lorentziana, x² = −t² + |x|²: dS₄
rA, _ = ricci_ratio(-1, -1)       # control: con 1 − Λx²/12 sale AdS
print(f"      euclídea R_ii/g_ii = {rE}; lorentziana = {rL}; control con signo opuesto = {rA}")
rec("H1", "forma euclídea η/(1 + Λu²/12)²: R_ab = Λ g_ab (S⁴ del nivel)", rE == [lam, lam] and oE == 0)
rec("C2", "forma lorentziana η/(1 + Λx²/12)² con x² = −t² + |x|²: R_ab = Λ g_ab (dS₄); con 1 − Λx²/12, −Λ (AdS)",
    rL == [lam, lam] and oL == 0 and rA == [-lam, -lam])

print("\nL3. Un pegado que conserva Θ_σ fija el Pfaffiano: Λ constante en el parche, w = −1")
Ez = np.array([[0, 1], [-1, 0]]); Z = np.zeros((2, 2))
pfn = lambda M: M[0, 1] * M[2, 3] - M[0, 2] * M[1, 3] + M[0, 3] * M[1, 2]
okC3 = True
for sig in (0.0, 1.0, 2.0, 5.3):
    I0 = np.block([[phi ** (-sig) * Ez, Z], [Z, Ez]])
    R = np.array([(np.eye(16)[k].reshape(4, 4).T @ I0 + I0 @ np.eye(16)[k].reshape(4, 4)).ravel() for k in range(16)]).T
    rk = np.linalg.matrix_rank(R); ns = np.linalg.svd(R)[2][rk:]
    rng = np.random.default_rng(3)
    As = [expm(0.3 * (rng.normal(size=len(ns)) @ ns).reshape(4, 4)) for _ in range(20)]
    okC3 &= len(ns) == 10 and all(abs(pfn(A.T @ I0 @ A) - pfn(I0)) < 1e-9 and abs(np.linalg.det(A) - 1) < 1e-9 for A in As)
# un cambio de nivel multiplica el Pfaffiano por φ^(−1): exige det = φ^(−1), fuera del estabilizador
okC3 &= abs(pfn(np.block([[phi ** -1 * Ez, Z], [Z, Ez]])) / pfn(np.block([[Ez, Z], [Z, Ez]])) - 1 / phi) < 1e-12
rec("C3", "el estabilizador de Θ_σ tiene dimensión 10 (sp(4)) y det = 1 en todo nivel; Pf(AᵀIA) = det(A) Pf(I) = Pf(I); un paso de nivel exige det = φ^(−1)", okC3)

print("\nL1–L3 en LT: Λ en la escala k (Proposición couplings (iii))")
ks = eps0s * P ** s; Lams = 6 * P ** (-s); lams = Lams / ks ** 2
dlnk = sp.diff(sp.log(ks), s)
okG5 = (sp.simplify(sp.diff(sp.log(lams), s) / dlnk + 3) == 0
        and sp.simplify(Lams * ks - 6 * eps0s) == 0
        and sp.simplify((Lams / 3) * ks - 2 * eps0s) == 0)
rec("G5(iii)", "dλ/dln k = −3λ; Λ(σ)k(σ) = 6ε0 y H(σ)²k(σ) = 2ε0 en todo nivel (la norma de ART9 que une las dos escalas de un nivel)", okG5)

print("\n(F8) colocada por sobredeterminación: la tercera condición, Λ(0) = |Λ5| solo en d = 4")
d = sp.symbols('d', positive=True, integer=True)
sols = [v for v in sp.solve(sp.Eq(d * (d - 1) / 2, 3 / sp.Rational(1, 2)), d) if v > 0]
rec("D7", "|Λ5| = d(d−1)/2 = 6 = Λ(0) = 3/G_N solo para d = 4", sols == [4])

print("\nTemperatura del parche por el periodo de la S⁴ del nivel (HCP T259)")
Lp = sp.symbols('Lambda', positive=True); ell = sp.sqrt(3 / Lp); H = 1 / ell; rhoI = 2 * ell
rec("H2", "β = 2π/H = 2πℓ = πρ_I con ℓ² = 3/Λ", sp.simplify(2 * sp.pi / H - 2 * sp.pi * ell) == 0
    and sp.simplify(2 * sp.pi / H - sp.pi * rhoI) == 0)

print("\nL4 (candidata): dimensión de sp(4) frente a so(1,4)")
rec("L4a", "dim sp(4) = 4·(4+1)/2 = 10 = dim so(1,4) = 5·4/2: el estabilizador de Θ tiene la dimensión del grupo de dS₄",
    4 * 5 // 2 == 10 and 5 * 4 // 2 == 10)

print("\nL5. La deuda única: dónde aparece y que ninguna vía la fija")
M = 313.84e-3; MPl = 1.220890e19; Mp = 6 * sqrt(3) * pi / log(phi)
a = log(MPl / M) / log(phi); b = log(Mp / sqrt(2)) / log(phi)
sP = log(sqrt(2) / (log(phi) / (6 * sqrt(3)))) / log(phi); dnorm = log(Mp ** 2 / pi) / log(phi)
print(f"      log_φ(M_Pl/M) = {a:.3f} ; log_φ(M_PCF/√2) = {b:.3f} ; suma = {a+b:.2f}")
print(f"      σ_P = {sP:.3f} ; en u: {sP + a + b:.2f} ; con m0 = M: {sP + a + b - dnorm:.3f}")
rec("C5", "corrimiento ℓ → u: 101.78 = 93.737 + 8.044; σ_P leído con m0 = M es 93.737: la deuda solo entra en la unidad de las masas",
    abs(a - 93.737) < 0.002 and abs(b - 8.044) < 0.002 and abs((a + b) - 101.78) < 0.01
    and abs(sP + a + b - dnorm - a) < 0.002)

print("\n" + "=" * 80)
n_ok = sum(ok for _, ok in RES)
print(f"Resultados: {len(RES)} ; OK: {n_ok} ; fallas: {len(RES) - n_ok}")
```

**Salida** (corrida del 15 de diciembre de 2026):

```text
L1. Λ(σ) = 6φ^(−σ) por dos vías independientes
  C1: Gibbons–Hawking con G = ½ da Λ = 6φ^(−σ); Pf(I_σ) = φ^(−σ) = Λ/6; Λ(0) = 3/G_N = 6  ->  OK

L2. La rotación de (F8): la forma lorentziana del intervalo da R_ab = Λ g_ab
      euclídea R_ii/g_ii = [Lambda, Lambda]; lorentziana = [Lambda, Lambda]; control con signo opuesto = [-Lambda, -Lambda]
  H1: forma euclídea η/(1 + Λu²/12)²: R_ab = Λ g_ab (S⁴ del nivel)  ->  OK
  C2: forma lorentziana η/(1 + Λx²/12)² con x² = −t² + |x|²: R_ab = Λ g_ab (dS₄); con 1 − Λx²/12, −Λ (AdS)  ->  OK

L3. Un pegado que conserva Θ_σ fija el Pfaffiano: Λ constante en el parche, w = −1
  C3: el estabilizador de Θ_σ tiene dimensión 10 (sp(4)) y det = 1 en todo nivel; Pf(AᵀIA) = det(A) Pf(I) = Pf(I); un paso de nivel exige det = φ^(−1)  ->  OK

L1–L3 en LT: Λ en la escala k (Proposición couplings (iii))
  G5(iii): dλ/dln k = −3λ; Λ(σ)k(σ) = 6ε0 y H(σ)²k(σ) = 2ε0 en todo nivel (la norma de ART9 que une las dos escalas de un nivel)  ->  OK

(F8) colocada por sobredeterminación: la tercera condición, Λ(0) = |Λ5| solo en d = 4
  D7: |Λ5| = d(d−1)/2 = 6 = Λ(0) = 3/G_N solo para d = 4  ->  OK

Temperatura del parche por el periodo de la S⁴ del nivel (HCP T259)
  H2: β = 2π/H = 2πℓ = πρ_I con ℓ² = 3/Λ  ->  OK

L4 (candidata): dimensión de sp(4) frente a so(1,4)
  L4a: dim sp(4) = 4·(4+1)/2 = 10 = dim so(1,4) = 5·4/2: el estabilizador de Θ tiene la dimensión del grupo de dS₄  ->  OK

L5. La deuda única: dónde aparece y que ninguna vía la fija
      log_φ(M_Pl/M) = 93.737 ; log_φ(M_PCF/√2) = 8.044 ; suma = 101.78
      σ_P = 7.105 ; en u: 108.89 ; con m0 = M: 93.737
  C5: corrimiento ℓ → u: 101.78 = 93.737 + 8.044; σ_P leído con m0 = M es 93.737: la deuda solo entra en la unidad de las masas  ->  OK

================================================================================
Resultados: 9 ; OK: 9 ; fallas: 0
```
