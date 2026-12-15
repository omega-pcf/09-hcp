r"""sprint111.

Each test asserts the value of one delivered check of `hcp.consolidado.sprint111`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T298():
    """T298 — sprint111."""
    assert value("T298"), statement("T298")
