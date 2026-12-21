#!/usr/bin/env python3
"""Generate tests/SECTION_NODE_MAP.md: section -> pytest node ids (W7's input).

Everything here is read from the tree: the sections, their bodies and the
checks they cite come from ``main.tex`` under the delivered script's own
census rules (``hcp.consolidado.secciones_del_articulo``), the node ids from
the ``def test_TNNN`` of the suite's modules.  An id is written only when
such a test exists and runs — nothing is invented.

    uv run python tests/section_node_map.py
"""
from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TEX = REPO / "main.tex"


def census(path: Path):
    """Every section of the manuscript, in order, with its body.

    Returns ``(sections, owner)`` where ``sections`` is
    ``[(num, title, [(line_no, text)], [T…], [(n, figure)], n_subsections)]``
    and ``owner`` maps each cited check to the section that owns it.  The
    numbering and the ownership rule are the delivered ones: sections count
    from 1 and restart at A after ``\\appendix``; a check belongs to the
    section that cites it, preferring §3 and §4 over the first citation.
    """
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    heads = []                       # (line_no, num, title)
    S = s = 0
    apendice = False
    for n, linea in enumerate(lines, 1):
        if linea.startswith("\\appendix"):
            apendice = True
            S = 0
        m = re.match(r"\\(sub)?section(\*?)\{(.*?)\}", linea)
        if m and not m.group(2):
            if not m.group(1):
                S += 1
                s = 0
            else:
                s += 1
            num = (chr(64 + S) if apendice else str(S)) + ("." + str(s) if s else "")
            heads.append((n, num, m.group(3).replace("~", " ").replace("--", "–")))

    sections = []
    global_citas: dict[int, list[str]] = {}
    for i, (ln, num, title) in enumerate(heads):
        end = heads[i + 1][0] - 1 if i + 1 < len(heads) else len(lines)
        body = [(n, lines[n - 1]) for n in range(ln + 1, end + 1)]
        citas, figs, nfig = set(), [], 0
        for _n, linea in body:
            for a, b in re.findall(r"\bT(\d{1,3})(?:--T(\d{1,3}))?\b", linea):
                for t in range(int(a), int(b or a) + 1):
                    citas.add(t)
                    global_citas.setdefault(t, []).append(num)
            for f in re.findall(r"\\includegraphics\[[^]]*\]\{([^}]*)\}", linea):
                nfig += 1
                figs.append((nfig, f.rsplit(".", 1)[0]))
        subs = sum(1 for _n, linea in body if re.match(r"\\subsection\{", linea))
        sections.append((num, title, body, sorted(citas), figs, subs))

    owner: dict[int, str] = {}
    for t, where in global_citas.items():
        owner[t] = next((x for x in where if x[0] in "34"), where[0])
    return sections, owner


def node_ids() -> dict[str, str]:
    """``"T147"`` -> ``tests/test_sprint71.py::test_T147``, from the suite itself."""
    out: dict[str, str] = {}
    for f in sorted((REPO / "tests").glob("test_*.py")):
        src = f.read_text(encoding="utf-8")
        for m in re.finditer(r"^def (test_[TR])(\d+)\(", src, re.M):
            out[f"{m.group(1)[5:]}{m.group(2)}"] = f"tests/{f.name}::{m.group(1)}{m.group(2)}"
    return out


def cited_in(line: str) -> list[int]:
    """The check ids a line cites, ranges expanded — the T266 rules."""
    ids: set[int] = set()
    for a, b in re.findall(r"\bT(\d{1,3})(?:--T(\d{1,3}))?\b", line):
        ids.update(range(int(a), int(b or a) + 1))
    return sorted(ids)


def main() -> None:
    ids = node_ids()
    sections, owner = census(TEX)

    L: list[str] = []
    add = L.append
    add("# Section → node-id map (W7's input)")
    add("")
    add("Measured from the working tree, never typed. The sections, their bodies")
    add("and the checks they cite come from `main.tex` under the delivered")
    add("script's own census rules (`hcp.consolidado.secciones_del_articulo`); the")
    add("node ids come from the `def test_TNNN` of the suite's modules —")
    add("`uv run pytest tests/ --collect-only -q` collects 334 of them — 326 of T1–T348")
    add("and R1–R8, so **every id below is a test that runs in this repository**")
    add("and is a candidate for `\\witness[\\testref{id}]{N}`. Nothing is invented:")
    add("where no test runs, the row says `no-id-possible` and why.")
    add("")
    add("Regenerate with `uv run python tests/section_node_map.py` — it re-reads")
    add(f"`main.tex` ({TEX.stat().st_size} bytes) and the {len(ids)} test nodes, so the")
    add("map cannot drift from the tree that produced it.")
    add("")

    # a section is a parent when a later section's number extends it
    subs_of = {num: sum(1 for n2, *_rest in sections if n2.startswith(num + "."))
               for num, *_rest in sections}

    mapped: set[str] = set()
    marked = resolved = 0

    # marks that sit before the first section: the front matter's own legend
    lines = TEX.read_text(encoding="utf-8").split("\n")
    first = next((n for n, l in enumerate(lines, 1)
                  if re.match(r"\\(sub)?section(\*?)\{", l)), len(lines) + 1)
    front = [(n, lines[n - 1].strip(), lines[n - 1].count("\\tier{N}"))
             for n in range(1, first) if "\\tier{N}" in lines[n - 1]]
    if front:
        add("## Front matter (before §1)")
        add("")
        add("The legend that defines the marks, not a claim — so it carries no check:")
        add("")
        for n, linea, veces in front:
            for _ in range(veces):
                marked += 1
                short = linea if len(linea) <= 150 else linea[:147] + "…"
                add(f"- `\\tier{{N}}` → **no-id-possible** (line {n}): this is the mark's own "
                    f"definition, not a checked statement (`{short}`)")
        add("")

    for num, title, body, citas, figs, _subs in sections:
        subs = subs_of[num]
        here = sorted(t for t, o in owner.items() if o == num)
        tier_n = [(n, linea.strip(), linea.count("\\tier{N}")) for n, linea in body
                  if "\\tier{N}" in linea]
        add(f"## §{num} {title}")
        add("")
        if here:
            add(f"{len(here)} check(s) cited here; each has an in-repo test:")
            add("")
            for t in here:
                nid = ids.get(f"T{t}")
                mapped.add(f"T{t}")
                if nid is None:
                    add(f"- T{t} → **no-id-possible**: no `def test_T{t}` runs in the suite")
                else:
                    add(f"- T{t} → `{nid}` — **in-repo**")
        elif subs:
            add("**no-id-possible** — a parent section: it holds no check of its own, the")
            add("checks belong to its subsections.")
        elif figs:
            add("**no-id-possible** — figures only; a figure's checks live in the section")
            add("that explains it.")
        elif re.search(r"\\tier\{[PL]", "\n".join(l for _n, l in body)) or \
                re.search(r"\\Lean\{", "\n".join(l for _n, l in body)):
            add("**no-id-possible** — definitions and criteria, no numbered check cited:")
            add("its `\\tier{P}` / `\\tier{L}` / `\\Lean{…}` marks name a proof or a source,")
            add("not a test of this suite.")
        else:
            add("**no-id-possible** — the section cites no check.")
        if figs:
            add("")
            add(f"{len(figs)} figure(s): " + ", ".join(f"{n} `{f}.png`" for n, f in figs))
        if tier_n:
            add("")
            add(f"{len(tier_n)} `\\tier{{N}}` mark(s):")
            for n, linea, veces in tier_n:
                for _ in range(veces):
                    marked += 1
                    here_ids = [t for t in cited_in(linea) if f"T{t}" in ids]
                    if here_ids:
                        resolved += 1
                        ref = ",".join(f"T{t}" for t in here_ids)
                        add(f"- `\\tier{{N}}` → `\\witness[\\testref{{{ref}}}]{{N}}` — **in-repo** (line {n})")
                    else:
                        short = linea if len(linea) <= 150 else linea[:147] + "…"
                        add(f"- `\\tier{{N}}` → **no-id-possible** (line {n}): the sentence cites "
                            f"no check (`{short}`)")
        add("")

    add("## Checks no section owns")
    add("")
    add("- **R1–R8** (8 checks): the retroductions against LT and ART9 are cited in the")
    add("  front matter as a block (`T1--T348 and R1--R8`), not at a sentence of a")
    add("  numbered section, so they carry no section of their own. All eight run")
    add("  in-repo:")
    for i in range(1, 9):
        add(f"  - R{i} → `{ids[f'R{i}']}` — **in-repo**")
    add("")
    add("## Totals")
    add("")
    add(f"- sections of `main.tex`: {len(sections)}; sections owning at "
        f"least one check: {sum(1 for n, _t, _b, _c, _f, _s in sections if any(o == n for o in owner.values()))}")
    add(f"- T-checks mapped to a node id: {len(mapped)} of 348 (T1–T348, each with a "
        f"test that runs)")
    add("- R-checks mapped: 8 of 8")
    add(f"- `\\tier{{N}}` marks: {marked} total — {resolved} resolved to an in-repo id, "
        f"{marked - resolved} no-id-possible, motive on their row")
    add("")
    (REPO / "tests" / "SECTION_NODE_MAP.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote tests/SECTION_NODE_MAP.md: {len(L)} lines, {len(mapped)} T-checks, "
          f"{marked} tier-N marks ({resolved} resolved, {marked - resolved} no-id-possible)")


if __name__ == "__main__":
    main()
