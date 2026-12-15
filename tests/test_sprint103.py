r"""Sprint 103 — las dos medidas de la no conmutatividad del anillo: la fase θ_σ y la celda 1/N (T293).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint103`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T293():
    """T293 — sprint103."""
    assert value("T293"), statement("T293")
