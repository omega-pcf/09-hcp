r"""Sprint 76 — la métrica desde el álgebra pegada: Penrose §C6 y Parte D frente a CW6 §4 y ART9 (T206–T214).

Each test asserts the value of one delivered check of `hcp.consolidado.sprint76`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T206():
    """T206 — sprint76."""
    assert value("T206"), statement("T206")

def test_T207():
    """T207 — sprint76."""
    assert value("T207"), statement("T207")

def test_T208():
    """T208 — sprint76."""
    assert value("T208"), statement("T208")

def test_T209():
    """T209 — sprint76."""
    assert value("T209"), statement("T209")

def test_T210():
    """T210 — sprint76."""
    assert value("T210"), statement("T210")

def test_T211():
    """T211 — sprint76."""
    assert value("T211"), statement("T211")

def test_T212():
    """T212 — sprint76."""
    assert value("T212"), statement("T212")

def test_T213():
    """T213 — sprint76."""
    assert value("T213"), statement("T213")

def test_T214():
    """T214 — sprint76."""
    assert value("T214"), statement("T214")
