r"""Sprint 64 — álgebra de las corrientes con c = 3 y Veneziano de CW6 en la base de niveles (T60–T68).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint64`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T60():
    """T60 — sprint64."""
    assert value("T60"), statement("T60")

def test_T61():
    """T61 — sprint64."""
    assert value("T61"), statement("T61")

def test_T62():
    """T62 — sprint64."""
    assert value("T62"), statement("T62")

def test_T63():
    """T63 — sprint64."""
    assert value("T63"), statement("T63")

def test_T64():
    """T64 — sprint64."""
    assert value("T64"), statement("T64")

def test_T65():
    """T65 — sprint64."""
    assert value("T65"), statement("T65")

def test_T66():
    """T66 — sprint64."""
    assert value("T66"), statement("T66")

def test_T67():
    """T67 — sprint64."""
    assert value("T67"), statement("T67")

def test_T68():
    """T68 — sprint64."""
    assert value("T68"), statement("T68")
