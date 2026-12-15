r"""sprint83.

Each test asserts the value of one delivered check of `hcp.consolidado.sprint83`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T260():
    """T260 — sprint83."""
    assert value("T260"), statement("T260")

def test_T261():
    """T261 — sprint83."""
    assert value("T261"), statement("T261")

def test_T262():
    """T262 — sprint83."""
    assert value("T262"), statement("T262")

def test_T263():
    """T263 — sprint83."""
    assert value("T263"), statement("T263")
