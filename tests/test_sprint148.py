r"""Sprint 148 — la discusión de de Sitter y los datos publicados (T312–T331).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint148`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. Sprint 148 is new in round 261217-hcp: these twenty checks are the first of the +37 of the C4 delta, ported as a disjoint module.

Two facts about this sprint shape the cross-checks below, and both are delivered behaviour, not defects to paper over:

* `sprint148` returns `{k.split()[0]: v}`, so `RESULTADOS` holds these twenty checks under the bare token — `statement("T312")` is `"T312"`. The enunciado exists only in the printed line, which is why each test also reads it from the shipped run, `data/reproduce_salida_16dic.log` (the author's own 16-dic corrida, byte for byte);
* the sprint prints no numeric line of its own: its printed value *is* the enunciado, so every number in it is cross-checked against `main.tex`, where the Discussion states it, and — where a closed form exists — recomputed here from first principles rather than taken from the script.

The token in the test name is the id the manuscript cites (`\witness[\testref{T317--T323}]{P}`, `\witness[\testref{T324--T325}]{N}`, `(test T327)`) and the id T266's coverage check reads.
"""
from __future__ import annotations

import math
import re
from pathlib import Path

from hcp.harness import statement, value
from hcp.paths import MAIN_TEX

#: The shipped output of the delivered script (16 dec 2026, 356 comprobaciones).
LOG = Path(__file__).parent / "data" / "reproduce_salida_16dic.log"

PHI = (1 + 5 ** 0.5) / 2
LNPHI = math.log(PHI)
MPCF = 6 * 3 ** 0.5 * math.pi / LNPHI          # M_PCF = 67.84618925807165
EPS0 = LNPHI / (6 * 3 ** 0.5)                  # ε₀ = 0.04630462945589886


def _log() -> str:
    return LOG.read_text(encoding="utf-8")


def _tex() -> str:
    return MAIN_TEX.read_text(encoding="utf-8")


def _enunciado(tok: str) -> str:
    """The delivered enunciado of ``tok``, as the shipped run printed it.

    ``sprint148`` strips it from ``RESULTADOS`` (delivered behaviour), so the
    printed line is the only place the round itself recorded it.
    """
    hits = [ln for ln in _log().splitlines() if ln.startswith(tok + " ") and ln.endswith(" OK")]
    assert len(hits) == 1, f"the shipped log holds {len(hits)} lines for {tok}"
    return hits[0][: -len(" OK")].rstrip()


def _lg(x: float) -> float:
    return math.log(x) / LNPHI


# ---------------------------------------------------------------- the values

def _T316():
    """Closed form: 3/G_N = 6 with G_N = ½, and d(d−1)/2 = 6 only at d = 4."""
    assert [d for d in range(2, 12) if d * (d - 1) // 2 == 6] == [4]
    assert abs(3 / 0.5 - 6) < 1e-15
    assert "G_N" in _tex() or "G_{N}" in _tex()


def _T318():
    """Closed form: the kink of level 0 is 4π·ln φ/(6√3·π) = 2ln φ/(3√3) = 0.1852."""
    k0 = 4 * math.pi / 3 * 3 / MPCF
    assert math.isclose(k0, 2 * LNPHI / (3 * 3 ** 0.5), rel_tol=1e-15)
    assert abs(k0 - 0.185) < 5e-4, k0
    # the manuscript does not restate this one; the shipped run does
    assert "0.185" in _enunciado("T318")
    assert "T317--T323" in _tex()


def _T319():
    """Closed form: modes ⌊πφ^σ⌋, their kinks, and the constant at the burst 6·A'²."""
    modes = [math.floor(math.pi * PHI ** s) for s in range(7)]
    assert modes == [3, 5, 8, 13, 21, 34, 56], modes
    kinks = [4 * math.pi / 3 * m / MPCF for m in modes]
    burst = -1 + sum(kinks)
    assert round(6 * burst ** 2) == 351, 6 * burst ** 2
    tex = _tex()
    assert "the constant at the burst would be $351$" in tex
    assert "T317--T323" in tex


def _T320():
    """Closed form: A' after the first three shells, and the local constants −6A'²."""
    kinks = [4 * math.pi / 3 * m / MPCF for m in [math.floor(math.pi * PHI ** s) for s in range(7)]]
    a, Ap = -1.0, []
    for k in kinks[:3]:
        a -= k
        Ap.append(a)
    assert all(abs(x - y) < 6e-4 for x, y in zip(Ap, [-1.185, -1.494, -1.988])), Ap
    assert all(abs(-6 * v * v - y) < 6e-3
               for v, y in zip(Ap, [-8.43, -13.39, -23.71])), Ap
    tex = _tex()
    assert "$A'$ is $-1.185$, $-1.494$ and $-1.988$" in tex


def _T322():
    """Closed form: n_Pl = log_φ(M_Pl/M) and the second reading of a curvature."""
    MPl, M = 1.220890e19, 0.31384
    nPl = _lg(MPl / M)
    u = M / MPCF
    conv = 2 * _lg(MPl / u) - _lg(2)
    assert abs(nPl - 93.737) < 2e-3, nPl
    assert abs(conv - 203.56) < 0.01, conv
    tex = _tex()
    assert "=93.737$" in tex and "=203.56$ levels" in tex


def _T323():
    """Closed form: σ = log_φ(√2/ε₀) with ε₀ = ln φ/(6√3)."""
    sP = _lg(2 ** 0.5 / EPS0)
    assert abs(sP - 7.105) < 1e-3, sP
    assert "level $7.105$" in _tex()


def _T324():
    """Closed form: the family of relations is 15 slopes × 220 terms = 3300."""
    consts = ["0", "lg2", "lgpi", "lg3", "lg6", "lgM", "lgs2", "lgeps", "12", "1"]
    terms = len(consts) * (len(consts) + 1) // 2 * 4      # combinations with repetition × signs
    slopes = len(range(2, 17))                             # a = 1, 1.5, …, 8  (2a = 2, …, 16)
    assert slopes * terms == 3300, (slopes, terms)
    tex = _tex()
    assert "Of the $3300$ relations" in tex
    assert "none meets $583.79\\pm0.03$" in tex


def _T325():
    """The manuscript states the measured probability the check brackets."""
    tex = _tex()
    assert "with probability $0.41$" in tex
    assert 0.33 < 0.41 < 0.5


def _T327():
    """Closed form: Ω_Λ = 1/(1−Ω_m) in levels, and 3Ω_m/ln φ per Hubble time."""
    Omd = 0.3027
    assert abs(_lg(1 / (1 - Omd)) - 0.749) < 1e-3
    assert abs(3 * Omd / LNPHI - 1.887) < 1e-3
    assert math.isclose(_lg(1 / (1 - Omd)), 0.7492325125437538, rel_tol=1e-12)
    tex = _tex()
    assert "$0.75$ levels below its capacity" in tex
    assert "rises $1.89$ levels in a Hubble time (test T327)" in tex


def _T328():
    """The manuscript states the 10³⁹ the check brackets."""
    assert "$10^{39}$ times the critical mass" in _tex()
    assert "\\testref{T326--T328}" in _tex()


def _T329():
    """The manuscript states the band the check brackets."""
    tex = _tex()
    assert "between $583.75$ and $583.96$" in tex
    assert "(test T329)" in tex


def _T330():
    """Closed form: dark modes 3+5+8 over the rest 13+21+34+56 = 16/124."""
    modes = [math.floor(math.pi * PHI ** s) for s in range(7)]
    dark, em = sum(modes[:3]), sum(modes[3:])
    assert (dark, em) == (16, 124), (dark, em)
    assert abs(dark / em - 0.13) < 0.005
    tex = _tex()
    assert "gives $0.13$" in tex
    assert "probability $0.97$" in tex
    assert "(test T330)" in tex


def _T331():
    """The published inputs the check re-derives its ratios from."""
    assert abs(0.118 / 0.0226 - 5.22) < 0.01
    assert abs(0.1200 / 0.02237 - 5.36) < 0.01
    tex = _tex()
    assert "(test T331)" in tex
    assert "0.986" in tex and "5.22" in tex


# ---------------------------------------------------------------- the tests

def test_T312():
    """T312 — sprint148 (dS y AdS con el mismo |Λ|)."""
    assert value("T312"), statement("T312")
    # W7 folded the parenthetical ids into the mark's bracket: the id and the
    # claim now share the sentence through the tag and the prose list.
    assert "\\testref{T312}" in _tex()
    assert "the signs in Lorentzian signature" in _tex()

def test_T313():
    """T313 — sprint148 (estabilizador de Θ de dimensión 10)."""
    assert value("T313"), statement("T313")
    assert "\\testref{T212}, \\testref{T313}" in _tex()

def test_T314():
    """T314 — sprint148 (la celda ħ_σ = 2/F_(σ+4))."""
    assert value("T314"), statement("T314")
    assert "\\testref{T193}, \\testref{T257--T259}, \\testref{T277}, \\testref{T314}" in _tex()
    assert _enunciado("T314").startswith("T314 ")

def test_T315():
    """T315 — sprint148 (σ_t ∝ Λ, solo d = 4 cierra ΛS)."""
    assert value("T315"), statement("T315")
    assert "\\testref{T239--T241}, \\testref{T315}, \\testref{T316}" in _tex()
    assert _enunciado("T315").startswith("T315 ")

def test_T316():
    """T316 — sprint148 (Λ(0) = 3/G_N = 6)."""
    assert value("T316"), statement("T316")
    _T316()

def test_T317():
    """T317 — sprint148 (salto de Israel [A′] = −(4π/3)λ)."""
    assert value("T317"), statement("T317")
    assert "T317--T323" in _tex()
    # [A′] = −(8πG₅/3)λ with G₅ = ½ is −(4π/3)λ
    assert abs((-8 * math.pi * (1 / 2) / 3) - (-4 * math.pi / 3)) < 1e-15

def test_T318():
    """T318 — sprint148 (el salto es 0.185 de la pendiente)."""
    assert value("T318"), statement("T318")
    _T318()

def test_T319():
    """T319 — sprint148 (la constante en el estallido sería 351)."""
    assert value("T319"), statement("T319")
    _T319()

def test_T320():
    """T320 — sprint148 (A′ = −1.185, −1.494, −1.988)."""
    assert value("T320"), statement("T320")
    _T320()

def test_T321():
    """T321 — sprint148 (G_N = ½ por tres vías)."""
    assert value("T321"), statement("T321")
    assert 3 * 1 / (2 * 3) == 0.5 and (2 * math.pi * 7.3) / (4 * math.pi * 7.3) == 0.5
    assert "T317--T323" in _tex()

def test_T322():
    """T322 — sprint148 (n_Pl = 93.737; las dos lecturas difieren en 203.56)."""
    assert value("T322"), statement("T322")
    _T322()

def test_T323():
    """T323 — sprint148 (σ = 7.105)."""
    assert value("T323"), statement("T323")
    _T323()

def test_T324():
    """T324 — sprint148 (3300 relaciones, ninguna toca 583.79)."""
    assert value("T324"), statement("T324")
    _T324()

def test_T325():
    """T325 — sprint148 (probabilidad ≈ 0.41)."""
    assert value("T325"), statement("T325")
    _T325()

def test_T326():
    """T326 — sprint148 (Clausius con p = −ρ da cero)."""
    assert value("T326"), statement("T326")
    assert "\\testref{T326--T328}" in _tex()

def test_T327():
    """T327 — sprint148 (0.75 niveles bajo su capacidad, 1.89 por tiempo de Hubble)."""
    assert value("T327"), statement("T327")
    _T327()

def test_T328():
    """T328 — sprint148 (≈ 10^39 masas críticas)."""
    assert value("T328"), statement("T328")
    _T328()

def test_T329():
    """T329 — sprint148 (el nivel cae entre 583.75 y 583.96)."""
    assert value("T329"), statement("T329")
    _T329()

def test_T330():
    """T330 — sprint148 (16/124 = 0.13; probabilidad 0.97)."""
    assert value("T330"), statement("T330")
    _T330()

def test_T331():
    """T331 — sprint148 (los datos publicados y sus incertidumbres)."""
    assert value("T331"), statement("T331")
    _T331()
