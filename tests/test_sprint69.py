r"""Sprint 69 — cierre: intensidades medidas, lo no paraxial, la forma real (4,2) (T134–T138).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint69`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T134():
    """T134 — sprint69."""
    assert value("T134"), statement("T134")

def test_T135():
    """T135 — sprint69."""
    assert value("T135"), statement("T135")

def test_T136():
    """T136 — sprint69."""
    assert value("T136"), statement("T136")

def test_T137():
    """T137 — sprint69."""
    assert value("T137"), statement("T137")

def test_T138():
    """T138 — sprint69."""
    assert value("T138"), statement("T138")
