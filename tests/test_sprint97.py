r"""Sprint 97 — la estrella de cada vértice: S₃ y S₂ en los árboles de 2 y 3 (T291, T292).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint97`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T291():
    """T291 — sprint97."""
    assert value("T291"), statement("T291")

def test_T292():
    """T292 — sprint97."""
    assert value("T292"), statement("T292")
