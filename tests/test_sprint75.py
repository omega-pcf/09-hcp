r"""Sprint 75 — los abiertos que quedan: resultado único, U(g), memoria de color, ruido de Dareau (T199–T205).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint75`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T199():
    """T199 — sprint75."""
    assert value("T199"), statement("T199")

def test_T200():
    """T200 — sprint75."""
    assert value("T200"), statement("T200")

def test_T201():
    """T201 — sprint75."""
    assert value("T201"), statement("T201")

def test_T202():
    """T202 — sprint75."""
    assert value("T202"), statement("T202")

def test_T203():
    """T203 — sprint75."""
    assert value("T203"), statement("T203")

def test_T204():
    """T204 — sprint75."""
    assert value("T204"), statement("T204")

def test_T205():
    """T205 — sprint75."""
    assert value("T205"), statement("T205")
