"""Where the round's files live (import root: ``tests/src``, declared by
``pythonpath`` in ``pyproject.toml``).

Three functions, no computation and no assertion:

* ``dir_articulo()`` — the directory of the manuscript, the delivered
  script's ``_dir_articulo`` with its two fall-throughs (the delivery
  name of the manuscript, ``../articulo``) collapsed into the one rule
  that still describes this repository: walk up from this file until a
  directory holds ``main.tex``.  Both tex sites of the delivered script
  now go through it, which is SCF-001 §7.3's repoint;
* ``dir_figuras()`` — where the figures are written: ``$HCP_FIGURES_DIR``
  when the caller sets it (``tests/conftest.py`` points it at a scratch
  directory so a test run leaves the tree clean), the manuscript's
  directory otherwise, which is where the delivered script wrote them;
* ``SALIDA`` — ``salida_consolidado.txt``, the previous run's summary
  the two coverage checks read, at the repository root where the
  delivered script looked for it.
"""
from __future__ import annotations

import os
from pathlib import Path

__all__ = ["MAIN_TEX", "REPO_ROOT", "SALIDA", "dir_articulo", "dir_figuras"]


def _find_repo_root() -> Path:
    """The nearest ancestor of this file (or of the cwd) holding ``main.tex``."""
    here = Path(__file__).resolve()
    for candidate in (here, *here.parents):
        if (candidate / "main.tex").is_file():
            return candidate
    return Path.cwd()


REPO_ROOT: Path = _find_repo_root()
MAIN_TEX: Path = REPO_ROOT / "main.tex"
SALIDA: Path = REPO_ROOT / "salida_consolidado.txt"


def dir_articulo() -> str:
    """Directory of the manuscript — and, as delivered, of its figures."""
    return str(REPO_ROOT)


def dir_figuras() -> str:
    """Directory the figures are written to.

    ``$HCP_FIGURES_DIR`` wins when it is set (created if missing, so a
    scratch path works); otherwise the manuscript's directory, which is
    the delivered behaviour and what ``reproduce_hcp_v1.py`` still does.
    """
    override = os.environ.get("HCP_FIGURES_DIR")
    if override:
        os.makedirs(override, exist_ok=True)
        return override
    return dir_articulo()
