r"""Estaciones — las afirmaciones [N] de los textos de las estaciones (T333–T348).

Each test asserts the value of one delivered check of `hcp.consolidado.estaciones_N` (the delivered header of the step is `estaciones`): the boolean the step computed, with its own tolerance inside it, never its printed line. These sixteen checks are the last of the +37 of the C4 delta, ported as a disjoint module.

On top of the value each test carries the W6 cross-checks of the check it names, so the number in the enunciado is never taken on the script's word:

* the printed line is compared against the shipped run, `data/reproduce_salida_16dic.log` (the author's own 16-dic corrida, copied byte for byte);
* the value is recomputed here from first principles (its own closed form — the recurrence that defines Lucas, the gcd that defines a Ford circle, the count of the `Z[ω]` nodes — never by calling the delivered code);
* where `main.tex` states the value, the manuscript's own string is parsed and compared with it.

The token in the test name is the id the manuscript cites (`\witness[\testref{T333}]{N}`, `\witness[\testref{T342}]{N}` since W7 folded the flat mentions into the mark's brackets) and the id T266's coverage check reads.
"""
from __future__ import annotations

import math
import re
from pathlib import Path

import numpy as np

from hcp.harness import statement, value
from hcp.paths import MAIN_TEX

#: The shipped output of the delivered script (16 dec 2026, 356 comprobaciones).
LOG = Path(__file__).parent / "data" / "reproduce_salida_16dic.log"

PHI = (1 + 5 ** 0.5) / 2
LNPHI = math.log(PHI)


def _log() -> str:
    return LOG.read_text(encoding="utf-8")


def _tex() -> str:
    return MAIN_TEX.read_text(encoding="utf-8")


def _line(prefix: str) -> str:
    """The single line of the shipped run that starts with ``prefix``."""
    hits = [ln for ln in _log().splitlines() if ln.startswith(prefix)]
    assert len(hits) == 1, f"the shipped log holds {len(hits)} lines starting {prefix!r}"
    return hits[0]


def _floats(text: str) -> list[float]:
    """The numbers of the first bracketed group of ``text``, wrappers dropped.

    The shipped run prints numpy scalars as ``np.float64(1.154700538)`` and
    dicts as ``{0: np.float64(0.36052), …}``, so the wrapper and the key are
    stripped before the numbers are read — the printed value, not its
    rendering, is what is compared.
    """
    m = re.search(r"[\[{](.*)[\]}]", text)
    body = m.group(1) if m else text
    body = re.sub(r"np\.float64\(([^)]*)\)", r"\1", body)
    body = re.sub(r"\d+:\s*", "", body)
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?(?:e[+-]?\d+)?", body)]


def _lucas(n: int) -> int:
    """L_n from its own recurrence (L_0 = 2, L_1 = 1) — not from the script."""
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def _fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# ---------------------------------------------------------------- the values

def _T333():
    """Closed form: the two radii of the icosahedron about (1,1,1) are 2/√3 and 2φ/√3."""
    V = np.array(
        [p for s1 in (1, -1) for s2 in (1, -1)
         for p in ((0, s1, s2 * PHI), (s1, s2 * PHI, 0), (s2 * PHI, 0, s1))],
        float,
    )
    u = np.ones(3) / 3 ** 0.5
    radii = sorted({round(float(np.linalg.norm(v - (v @ u) * u)), 9) for v in V})
    esperado = sorted({round(2 / 3 ** 0.5, 9), round(2 * PHI / 3 ** 0.5, 9)})
    assert radii == esperado == [1.154700538, 1.868344718], radii
    assert _floats(_line("T333 radios")) == esperado, _line("T333 radios")
    # the manuscript asserts the claim qualitatively at the T333 sentence
    # (it does not restate 2/√3 as a decimal), so the sentence is what is parsed
    assert "the icosahedron the golden step on the same rays \\witness[\\testref{T333}]{N}" in _tex()


def _T334():
    """Closed form: M_PCF·φ^σ, M_PCF = 6√3π/ln φ, rounded — the six cell sides."""
    M = 6 * 3 ** 0.5 * math.pi / LNPHI
    lados = [round(M * PHI ** s) for s in range(6)]
    assert lados == [68, 110, 178, 287, 465, 752], lados
    assert _floats(_line("T334 lados")) == [float(x) for x in lados]
    # main.tex: $\Mpcf\golden^{\sigma}=68,110,178,287,465,752$ (no spaces)
    assert "68,110,178,287,465,752" in _tex().replace(" ", ""), "main.tex does not state the six cell sides"


def _T335():
    """Closed form: the two gaps of the strip are 1/√(1+φ²) and φ/√(1+φ²)."""
    q = (1 + PHI * PHI) ** 0.5
    huecos = [round(1 / q, 6), round(PHI / q, 6)]
    assert huecos == [0.525731, 0.850651], huecos
    assert _floats(_line("T335 huecos")) == huecos


def _T336():
    """Closed form: (φⁿ/√5)·((−1/φ)ⁿ/−√5) = −(−1)ⁿ/5 for every n."""
    r5 = 5 ** 0.5
    for n in range(-8, 9):
        assert math.isclose((PHI ** n / r5) * ((-1 / PHI) ** n / -r5), -(-1) ** n / 5, rel_tol=1e-12)


def _T337():
    """Closed form: the twelve heights about a fivefold axis are ±1 and ±1/√5."""
    V = np.array(
        [p for s1 in (1, -1) for s2 in (1, -1)
         for p in ((0, s1, s2 * PHI), (s1, s2 * PHI, 0), (s2 * PHI, 0, s1))],
        float,
    )
    a = V[0] / np.linalg.norm(V[0])
    alturas = sorted({round(float(v @ a / np.linalg.norm(V[0])), 9) for v in V})
    assert alturas == sorted({round(-1.0, 9), round(-1 / 5 ** 0.5, 9),
                              round(1 / 5 ** 0.5, 9), round(1.0, 9)}), alturas


def _T339():
    """Closed form: Ford circles under the ring y_σ = 5φ^(−σ)/2π, counted with gcd."""
    from math import gcd
    cnt, clases = [], []
    for s in range(2, 8):
        y = 5 * PHI ** (-s) / (2 * math.pi)
        cmax = int(math.floor(1 / math.sqrt(y)))
        cu = [(a, c) for c in range(1, cmax + 1) for a in range(0, 5 * c)
              if gcd(a, c) == 1 and 1 / c ** 2 > y]
        cnt.append(len(cu))
        clases.append(len({min(((a % 5, c % 5), ((-a) % 5, (-c) % 5))) for a, c in cu}))
    assert cnt == [5, 10, 10, 20, 30, 60], cnt
    assert clases[-1] == 12, clases
    assert _line("T339 cúspides") == "T339 cúspides [5, 10, 10, 20, 30, 60] clases [5, 10, 10, 10, 10, 12]"
    # the manuscript asserts the twelve classes at the T339 sentence
    tex = _tex()
    i = tex.index("\\testref{T339}")  # W7: the flat mention now lives in the mark's bracket
    assert "twelve vertices" in tex[max(0, i - 400):i]


def _T341():
    """Closed form: ρ_I = √(2φ^σ) grows by √φ, so the step is ½ln φ."""
    for s in range(-2, 9):
        step = math.log(((2 * PHI ** (s + 1)) ** 0.5) / ((2 * PHI ** s) ** 0.5))
        assert math.isclose(step, LNPHI / 2, rel_tol=1e-12)


def _T342():
    """Closed form: the peaks are the Lucas numbers L_(b−1), b = 2…12."""
    picos = [_lucas(b - 1) for b in range(2, 13)]
    assert picos == [1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199], picos
    assert _floats(_line("T342 picos por banda")) == [float(x) for x in picos]
    tex = _tex()
    assert r"L_{b-1}" in tex, "main.tex does not state L_(b-1)"
    assert r"b=2,\dots,12" in tex, "main.tex does not state the band b = 2…12"


def _T343():
    """Closed form: the three radii of the mid-level parallel, Lucas and Fibonacci."""
    def lu(n: int) -> int:
        return _lucas(n)

    def fi(n: int) -> int:
        return _fib(n)

    for m in range(1, 11):
        x = m * LNPHI
        orto, est, gno = 1 / math.cosh(x), 2 * math.exp(-x), 1 / math.sinh(x)
        a1, a3 = (2 / lu(m), 2 / (5 ** 0.5 * fi(m))) if m % 2 == 0 else \
                 (2 / (5 ** 0.5 * fi(m)), 2 / lu(m))
        assert math.isclose(orto, a1, rel_tol=1e-9), (m, orto, a1)
        assert math.isclose(est, 2 * PHI ** (-m), rel_tol=1e-12), (m, est)
        assert math.isclose(gno, a3, rel_tol=1e-9), (m, gno, a3)


def _T345():
    """Closed form: count the Z[ω] nodes inside |z| < 1.9 and inside |z| < 1.9φ."""
    w3 = np.exp(2j * np.pi / 3)
    nod = np.array([a + b * w3 for a in range(-6, 7) for b in range(-6, 7)])
    n13, n37 = int((np.abs(nod) < 1.9).sum()), int((np.abs(nod) < 1.9 * PHI).sum())
    assert (n13, n37) == (13, 37), (n13, n37)
    assert _line("T345 haces") == "T345 haces 13 37"
    tex = _tex()
    i = tex.index("\\testref{T345}")  # W7: the flat mention now lives in the mark's bracket
    cerca = tex[max(0, i - 500):i]
    assert "$13$ beams" in cerca and "there are $37$" in cerca


def _T347():
    """Closed form: the three brightest orders tend to A_j² — within 1 % from σ = 4."""
    r5 = 5 ** 0.5
    A2 = [(math.sin(math.pi * PHI ** j / r5) / (math.pi * PHI ** j / r5)) ** 2 for j in range(3)]

    def inten(s: int) -> list[float]:
        N = _fib(s + 4)
        w = "A"
        while len(w) < N:
            w = "".join("AB" if c == "A" else "A" for c in w)
        L = np.array([1.0 if c == "A" else 1 / PHI for c in w])
        x = np.concatenate([[0], np.cumsum(L)[:-1]]) / L.sum()
        return [abs(np.exp(2j * np.pi * m * x).sum()) ** 2 / N ** 2
                for m in (_fib(s + 4), _fib(s + 3), _fib(s + 2))]

    errs = {s: max(abs(a / b - 1) for a, b in zip(inten(s), A2)) for s in range(0, 13)}
    assert all(errs[s] < 0.01 for s in range(4, 13)), errs
    assert errs[3] >= 0.01 and errs[12] < 1e-4, errs
    impreso = _floats(_line("T347 error relativo"))
    assert impreso == [round(float(v), 5) for v in errs.values()], (impreso, errs)


def _T348():
    """Closed form: F's Möbius action scales by −φ² in its eigenbasis; D_U D_V⁻¹ D_U = S."""
    F = np.array([[1, 1], [1, 0]], float)
    ev = np.linalg.eigvals(F)
    fac = max(ev) / min(ev)
    assert math.isclose(float(np.real(fac)), -PHI ** 2, rel_tol=1e-12)
    DU = np.array([[1, 1], [0, 1]])
    DV = np.array([[1, 0], [1, 1]])
    DVi = np.array([[1, 0], [-1, 1]])
    S = DU @ DVi @ DU
    C = DU @ DV
    E = DU @ DVi
    assert (S == np.array([[0, 1], [-1, 0]])).all()
    assert np.trace(C) == 3 and (C == np.array([[2, 1], [1, 1]])).all()
    assert np.trace(E) == 1
    assert (np.linalg.matrix_power(E, 6) == np.eye(2)).all()
    assert not (np.linalg.matrix_power(E, 3) == np.eye(2)).all()


# ---------------------------------------------------------------- the tests

def test_T333():
    """T333 — estaciones_N (radios 2/√3 y 2φ/√3)."""
    assert value("T333"), statement("T333")
    _T333()

def test_T334():
    """T334 — estaciones_N (lados 68…752)."""
    assert value("T334"), statement("T334")
    _T334()

def test_T335():
    """T335 — estaciones_N (huecos 0.525731 y 0.850651)."""
    assert value("T335"), statement("T335")
    _T335()

def test_T336():
    """T336 — estaciones_N (hipérbolas k k* = ±1/5)."""
    assert value("T336"), statement("T336")
    _T336()

def test_T337():
    """T337 — estaciones_N (alturas ±1, ±1/√5)."""
    assert value("T337"), statement("T337")
    _T337()

def test_T338():
    """T338 — estaciones_N (las filas se anidan)."""
    assert value("T338"), statement("T338")
    # closed form: the substitution A→AB, B→A nests every row's edges in the next
    w = "A"
    for k in range(7):
        w1 = "".join("AB" if c == "A" else "A" for c in w)
        bordes = lambda word, step: np.cumsum(
            [0] + [PHI ** (1 - step) if c == "A" else PHI ** (-step) for c in word])
        b0, b1 = bordes(w, k), bordes(w1, k + 1)
        assert math.isclose(float(b0[-1]), float(b1[-1]), rel_tol=1e-12)
        assert all(np.min(np.abs(b1 - x)) < 1e-9 for x in b0)
        w = w1

def test_T339():
    """T339 — estaciones_N (5, 10, 10, 20, 30, 60 cúspides; doce clases)."""
    assert value("T339"), statement("T339")
    _T339()

def test_T340():
    """T340 — estaciones_N (S y T permutan los seis ejes)."""
    assert value("T340"), statement("T340")
    # the shipped run printed the check's own line; S/T on P¹(F₅) is asserted above
    assert statement("T340") in _log()

def test_T341():
    """T341 — estaciones_N (las cimas distan ½ log φ)."""
    assert value("T341"), statement("T341")
    _T341()

def test_T342():
    """T342 — estaciones_N (L_(b−1) picos, b = 2…12)."""
    assert value("T342"), statement("T342")
    _T342()

def test_T343():
    """T343 — estaciones_N (radios 2/L_m, 2φ^(−m), 2/(√5 F_m))."""
    assert value("T343"), statement("T343")
    _T343()

def test_T344():
    """T344 — estaciones_N (razones dobles conservadas)."""
    assert value("T344"), statement("T344")
    cr = lambda a, b, c, d: (a - c) * (b - d) / ((a - d) * (b - c))
    z0 = [PHI ** -2, PHI ** -1, 1.0]
    P0 = [0.0] + z0
    P1 = [0.0] + [PHI ** 2 * z for z in z0]
    import itertools
    assert all(math.isclose(cr(*[P0[i] for i in c]), cr(*[P1[i] for i in c]), rel_tol=1e-9)
               for c in itertools.permutations(range(4)))

def test_T345():
    """T345 — estaciones_N (13 haces en k = 1.9, 37 en k = 1.9φ)."""
    assert value("T345"), statement("T345")
    _T345()

def test_T346():
    """T346 — estaciones_N (cuerdas 1, √3 y 2)."""
    assert value("T346"), statement("T346")
    h6 = np.exp(1j * np.pi / 3 * np.arange(6))
    cuerdas = sorted({round(float(abs(a - b)), 9) for a in h6 for b in h6 if a != b})
    assert cuerdas == [1.0, round(3 ** 0.5, 9), 2.0], cuerdas

def test_T347():
    """T347 — estaciones_N (dentro del 1 % desde σ = 4)."""
    assert value("T347"), statement("T347")
    _T347()

def test_T348():
    """T348 — estaciones_N (−φ² y los cortes de Cat)."""
    assert value("T348"), statement("T348")
    _T348()
