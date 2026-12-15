r"""Sprint 66, pasos 4 y 5 — retroducción contra HPPS, ART9, F1 y CW6 (T104–T110).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint66c`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T104():
    """T104 — sprint66c."""
    assert value("T104"), statement("T104")

def test_T105():
    """T105 — sprint66c."""
    assert value("T105"), statement("T105")

def test_T106():
    """T106 — sprint66c."""
    assert value("T106"), statement("T106")

def test_T107():
    """T107 — sprint66c."""
    assert value("T107"), statement("T107")

def test_T108():
    """T108 — sprint66c."""
    assert value("T108"), statement("T108")

def test_T109():
    """T109 — sprint66c."""
    assert value("T109"), statement("T109")

def test_T110():
    """T110 — sprint66c."""
    assert value("T110"), statement("T110")
