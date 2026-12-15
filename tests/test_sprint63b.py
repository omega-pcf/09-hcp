r"""Sprint 63 (sección 7) — las corrientes 2D ya están en CW6 §3: tres bosones libres, c = 3 (T58–T59).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint63b`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T58():
    """T58 — sprint63b."""
    assert value("T58"), statement("T58")

def test_T59():
    """T59 — sprint63b."""
    assert value("T59"), statement("T59")
