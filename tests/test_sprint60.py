r"""Sprint 60 — preguntas abiertas de la holografía celeste (T38–T43).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint60`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T38():
    """T38 — sprint60."""
    assert value("T38"), statement("T38")

def test_T39():
    """T39 — sprint60."""
    assert value("T39"), statement("T39")

def test_T40():
    """T40 — sprint60."""
    assert value("T40"), statement("T40")

def test_T41():
    """T41 — sprint60."""
    assert value("T41"), statement("T41")

def test_T42():
    """T42 — sprint60."""
    assert value("T42"), statement("T42")

def test_T43():
    """T43 — sprint60."""
    assert value("T43"), statement("T43")
