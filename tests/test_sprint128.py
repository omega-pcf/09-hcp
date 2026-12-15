r"""Sprint 128 — la boca de la garganta proyectada (T306) y el monocristal (T307).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint128`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T306():
    """T306 — sprint128."""
    assert value("T306"), statement("T306")

def test_T307():
    """T307 — sprint128."""
    assert value("T307"), statement("T307")
