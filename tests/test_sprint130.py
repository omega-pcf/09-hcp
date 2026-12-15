r"""Sprint 130 — el porisma de Poncelet: cierra en cada nivel, no cierra en el límite, todos a la vez.

Each test asserts the value of one delivered check of `hcp.consolidado.sprint130`: the boolean the sprint computed, with the sprint's own tolerance inside it, never its printed line. The token in the test name is the id the manuscript cites (\testref{T147}, `tests T147`) and the id T266's coverage check reads.
"""

from hcp.harness import statement, value

def test_T308():
    """T308 — sprint130."""
    assert value("T308"), statement("T308")

def test_T309():
    """T309 — sprint130."""
    assert value("T309"), statement("T309")
