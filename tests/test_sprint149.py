r"""Sprint 149 — las treinta figuras del artículo v2 (T332).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint149`: the boolean the sprint computed, with its own tolerance inside it, never its printed line. T332 is the one check this sprint returns (it comes from `_fig_diamante_celeste`, drawn inside the sprint's `chdir` into `figuras_v2/`).

The two tests below are the W6 cross-checks of the figure side of the round, and they read two different things on purpose: `main.tex` says which figures the article uses, `hcp.consolidado.DIBUJA_FIGURA` says which of them this script draws and with which function, and the run itself says they were written. The delivered criterion is the script's own — a figure counts when its file exists and passes 20 000 bytes — recomputed here rather than read off the script's printed line.

The token in the test name is the id the manuscript cites (`(test T332)`) and the id T266's coverage check reads.
"""
from __future__ import annotations

import re
from pathlib import Path

from hcp import consolidado
from hcp.harness import statement, value
from hcp.paths import MAIN_TEX, dir_figuras

#: The shipped output of the delivered script (16 dec 2026, 356 comprobaciones).
LOG = Path(__file__).parent / "data" / "reproduce_salida_16dic.log"

#: The delivered criterion: an article figure counts above 20 kB.
MIN_BYTES = 2 * 10 ** 4


def _tex() -> str:
    return MAIN_TEX.read_text(encoding="utf-8")


def _includgraphics() -> set[str]:
    """The figures ``main.tex`` includes, without their extension."""
    return {m.rsplit(".", 1)[0]
            for m in re.findall(r"\\includegraphics\[[^\]]*\]\{([^}]*)\}", _tex())}


def _out() -> Path:
    return Path(dir_figuras()) / "figuras_v2"


def test_T332():
    """T332 — sprint149 (diamante_celeste.png) + las treinta figuras del artículo."""
    assert value("T332"), statement("T332")

    # the shipped run printed this check's own statement
    assert statement("T332") in LOG.read_text(encoding="utf-8")
    assert "(test T332)" in _tex()

    # main.tex includes 30 figures; DIBUJA_FIGURA draws exactly those 30
    incl = _includgraphics()
    dibuja = set(consolidado.DIBUJA_FIGURA)
    assert len(incl) == 30, sorted(incl)
    assert dibuja == incl, (sorted(dibuja - incl), sorted(incl - dibuja))

    # and this run wrote every one of them, above the delivered 20 kB criterion
    faltan = [f for f in sorted(dibuja)
              if not ((_out() / f"{f}.png").is_file()
                      and (_out() / f"{f}.png").stat().st_size > MIN_BYTES)]
    assert not faltan, f"missing or under {MIN_BYTES} bytes: {faltan}"
