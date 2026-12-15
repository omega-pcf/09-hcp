r"""Sprint 78 — faltantes del artículo: Ward e instantones, Eguchi–Hanson, GUE y la torre, equivalencia y superposición (T223–T230).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint78`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T223():
    """T223 — sprint78."""
    assert value("T223"), statement("T223")

def test_T224():
    """T224 — sprint78."""
    assert value("T224"), statement("T224")

def test_T225():
    """T225 — sprint78."""
    assert value("T225"), statement("T225")

def test_T226():
    """T226 — sprint78."""
    assert value("T226"), statement("T226")

def test_T227():
    """T227 — sprint78."""
    assert value("T227"), statement("T227")

def test_T228():
    """T228 — sprint78."""
    assert value("T228"), statement("T228")

def test_T229():
    """T229 — sprint78."""
    assert value("T229"), statement("T229")

def test_T230():
    """T230 — sprint78."""
    assert value("T230"), statement("T230")
