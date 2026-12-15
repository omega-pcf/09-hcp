r"""Retroducción contra Lifetime y contra ART9 (R1–R8), con las correcciones ya aplicadas.

Each test asserts the value of one delivered check of `hcp.consolidado.retro60`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_R1():
    """R1 — retro60."""
    assert value("R1"), statement("R1")

def test_R2():
    """R2 — retro60."""
    assert value("R2"), statement("R2")

def test_R3():
    """R3 — retro60."""
    assert value("R3"), statement("R3")

def test_R4():
    """R4 — retro60."""
    assert value("R4"), statement("R4")

def test_R5():
    """R5 — retro60."""
    assert value("R5"), statement("R5")

def test_R6():
    """R6 — retro60."""
    assert value("R6"), statement("R6")

def test_R7():
    """R7 — retro60."""
    assert value("R7"), statement("R7")

def test_R8():
    """R8 — retro60."""
    assert value("R8"), statement("R8")
