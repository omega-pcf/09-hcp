r"""sprint84.

Each test asserts the value of one delivered check of `hcp.consolidado.sprint84`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T264():
    """T264 — sprint84."""
    assert value("T264"), statement("T264")

def test_T265():
    """T265 — sprint84."""
    assert value("T265"), statement("T265")
