r"""sprint92.

Each test asserts the value of one delivered check of `hcp.consolidado.sprint92`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T288():
    """T288 — sprint92."""
    assert value("T288"), statement("T288")

def test_T289():
    """T289 — sprint92."""
    assert value("T289"), statement("T289")
