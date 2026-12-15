r"""Sprint 86 — el confinamiento en la condensación y la emergencia (T267–T270).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint86`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T267():
    """T267 — sprint86."""
    assert value("T267"), statement("T267")

def test_T268():
    """T268 — sprint86."""
    assert value("T268"), statement("T268")

def test_T269():
    """T269 — sprint86."""
    assert value("T269"), statement("T269")

def test_T270():
    """T270 — sprint86."""
    assert value("T270"), statement("T270")
