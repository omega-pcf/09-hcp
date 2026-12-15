r"""Sprint 77 — ecuaciones del Background de «The holographic celestial palace» (T215–T222).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint77`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T215():
    """T215 — sprint77."""
    assert value("T215"), statement("T215")

def test_T216():
    """T216 — sprint77."""
    assert value("T216"), statement("T216")

def test_T217():
    """T217 — sprint77."""
    assert value("T217"), statement("T217")

def test_T218():
    """T218 — sprint77."""
    assert value("T218"), statement("T218")

def test_T219():
    """T219 — sprint77."""
    assert value("T219"), statement("T219")

def test_T220():
    """T220 — sprint77."""
    assert value("T220"), statement("T220")

def test_T221():
    """T221 — sprint77."""
    assert value("T221"), statement("T221")

def test_T222():
    """T222 — sprint77."""
    assert value("T222"), statement("T222")
