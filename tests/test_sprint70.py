r"""Sprint 70 — unificación: las ocho comprobaciones de conmutación del diagrama (T139–T146).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint70`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T139():
    """T139 — sprint70."""
    assert value("T139"), statement("T139")

def test_T140():
    """T140 — sprint70."""
    assert value("T140"), statement("T140")

def test_T141():
    """T141 — sprint70."""
    assert value("T141"), statement("T141")

def test_T142():
    """T142 — sprint70."""
    assert value("T142"), statement("T142")

def test_T143():
    """T143 — sprint70."""
    assert value("T143"), statement("T143")

def test_T144():
    """T144 — sprint70."""
    assert value("T144"), statement("T144")

def test_T145():
    """T145 — sprint70."""
    assert value("T145"), statement("T145")

def test_T146():
    """T146 — sprint70."""
    assert value("T146"), statement("T146")
