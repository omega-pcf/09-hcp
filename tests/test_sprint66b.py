r"""Sprint 66, pasos 2 y 3 — anillos y primos, fibra p-ádica, carta de Smith = base de Hopf, árbol de SL(2,Z) (T96–T103).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint66b`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T96():
    """T96 — sprint66b."""
    assert value("T96"), statement("T96")

def test_T97():
    """T97 — sprint66b."""
    assert value("T97"), statement("T97")

def test_T98():
    """T98 — sprint66b."""
    assert value("T98"), statement("T98")

def test_T99():
    """T99 — sprint66b."""
    assert value("T99"), statement("T99")

def test_T100():
    """T100 — sprint66b."""
    assert value("T100"), statement("T100")

def test_T101():
    """T101 — sprint66b."""
    assert value("T101"), statement("T101")

def test_T102():
    """T102 — sprint66b."""
    assert value("T102"), statement("T102")

def test_T103():
    """T103 — sprint66b."""
    assert value("T103"), statement("T103")
