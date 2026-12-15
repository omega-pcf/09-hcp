r"""Sprint 62 — sector blando y memoria en la torre (T44–T50).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint62`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T44():
    """T44 — sprint62."""
    assert value("T44"), statement("T44")

def test_T45():
    """T45 — sprint62."""
    assert value("T45"), statement("T45")

def test_T46():
    """T46 — sprint62."""
    assert value("T46"), statement("T46")

def test_T47():
    """T47 — sprint62."""
    assert value("T47"), statement("T47")

def test_T48():
    """T48 — sprint62."""
    assert value("T48"), statement("T48")

def test_T49():
    """T49 — sprint62."""
    assert value("T49"), statement("T49")

def test_T50():
    """T50 — sprint62."""
    assert value("T50"), statement("T50")
