r"""Sprint 63 — el hueco blando: superrotaciones, supertraslaciones, w_{1+∞}, factor subdominante, memoria (T51–T57).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint63`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T51():
    """T51 — sprint63."""
    assert value("T51"), statement("T51")

def test_T52():
    """T52 — sprint63."""
    assert value("T52"), statement("T52")

def test_T53():
    """T53 — sprint63."""
    assert value("T53"), statement("T53")

def test_T54():
    """T54 — sprint63."""
    assert value("T54"), statement("T54")

def test_T55():
    """T55 — sprint63."""
    assert value("T55"), statement("T55")

def test_T56():
    """T56 — sprint63."""
    assert value("T56"), statement("T56")

def test_T57():
    """T57 — sprint63."""
    assert value("T57"), statement("T57")
