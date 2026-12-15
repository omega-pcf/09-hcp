"""The lookups a test uses over one canonical run (no asserts, no prints).

The suite asserts values, never stdout: ``value(token)`` is the boolean
the delivered check computed, with the delivered tolerance inside it,
and ``statement(token)`` is the check's own enunciado, used as the
assertion's failure message.  Nothing here decides whether a check
passes — that is the test's job, one assertion per T-number.
"""
from __future__ import annotations

from hcp.runner import results

__all__ = ["index", "statement", "tokens", "value"]


def index() -> dict[str, str]:
    """``T147`` → the key ``RESULTADOS`` holds it under.

    Most sprints return bare tokens; a few return the delivered key with
    its statement attached (``'T300 diamantes celestes: …'``), and some
    are built by string concatenation at the site — the first
    whitespace-separated token is the check's identity in every case,
    which is also how the delivered summary and T263's audit read them.
    """
    return {key.split()[0]: key for key in results()}


def value(token: str) -> object:
    """The computed value of check ``token`` (its delivered truth value)."""
    key = index().get(token)
    if key is None:
        raise KeyError(
            f"no check {token!r} in the run of {len(results())} — "
            "the suite and the delivered script disagree"
        )
    return results()[key]


def statement(token: str) -> str:
    """The enunciado of check ``token``, as the delivered key writes it."""
    key = index().get(token)
    if key is None:
        return f"{token}: no statement (check absent from the run)"
    return key


def tokens() -> list[str]:
    """Every check of the run, in the order the sprints produced them."""
    return [key.split()[0] for key in results()]
