r"""Sprint 87 — la Discusión leída contra los Results y el corpus (T271–T274).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint87`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T271():
    """T271 — sprint87."""
    assert value("T271"), statement("T271")

def test_T272():
    """T272 — sprint87."""
    assert value("T272"), statement("T272")

def test_T273():
    """T273 — sprint87."""
    assert value("T273"), statement("T273")

def test_T274():
    """T274 — sprint87."""
    assert value("T274"), statement("T274")

def test_T275():
    """T275 — sprint87."""
    assert value("T275"), statement("T275")
