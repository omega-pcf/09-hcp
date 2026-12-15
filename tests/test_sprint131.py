r"""sprint131.

Each test asserts the value of one delivered check of `hcp.consolidado.sprint131`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T310():
    """T310 — sprint131."""
    assert value("T310"), statement("T310")

def test_T311():
    """T311 — sprint131."""
    assert value("T311"), statement("T311")
