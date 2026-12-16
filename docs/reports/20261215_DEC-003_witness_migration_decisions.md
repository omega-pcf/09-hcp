# Open decisions: the `\tier` → `\witness` migration of this manuscript

| Field | Value |
|---|---|
| id | DEC-003 |
| Title | What the 137 delivered `\tier` marks become under the witness contract |
| Status | ruled — rows 1 and 2 applied in `MRG-003`; row 3 needs no ruling |
| Date | 2026-12-15 |
| Version | 1.0 |

Scope: the second open item of `SCF-001` §7 ("the 137 `\tier` marks
become `\witness` marks; the census and `docs/generated/witness-inventory.md`
fill with real rows"). The migration is staged, not started: the
contract and the family's own record make three questions the author's,
and each row below carries the evidence and a proposal. Nothing in
`main.tex`'s witness layer has been touched — the conversion
deliberately left it (`MRG-001` zones).

## The delivered state, measured

137 marks: **68 `\tier{P}`, 42 `\tier{R}`, 25 `\tier{L}`, 2
`\tier{N}`**; 0 `\testref`, 0 `\witness`, 6 `\Lean` sites; no ids
anywhere. The manuscript prints its own four-class gloss at lines
636–638: *P proved, in the article or in the cited source; N checked
numerically; L taken from the literature, with its source; R a reading,
an identification of a mathematical object with a physical one* — plus
the import clause at line 638 (a statement imported from `CW6`/`ART9`
tagged P *is proved there*).

## Rows

| # | Question | Finding and evidence | Proposal | Ruled |
|---|---|---|---|---|
| 1 | **The 67 `L` and `R` marks.** May they become `\witness{L}` / `\witness{R}`? | No under the contract as it stands: `docs/witness-decisions.md` **WD-07** rules the alphabet *frozen at `P` and `N`, expanding only through the family gate* (measured sites, used **and documented in all seven repositories**), and `witness-contract` §6.1 says the set is *`P` and `N`, with `\testref` — nothing else*. No repository prints `\witness{L}` or `\witness{R}`. The family's own precedent for exactly this migration is `02-odd-zeta`'s `FTI-001` map: **L and R retired by the author**, R to prose (`a reading` inserted at the sites whose sentence lacked the word, the rest left as prose). | Retire both classes to prose on the `02` route: the 25 `L` sites keep their source clause in the sentence (most already carry `with its source`-style attribution), the 42 `R` sites keep the word *reading* where the sentence has it and gain it where it does not — the per-site list is the wave's brief, one row per site that needs wording, exactly as `FTI-001` did. Alternative: keep the marks as `\tier` while the family converges (06/07/08 still carry `\tier`), which leaves this repository on two devices. | ☐ |
| 2 | **The gloss block (lines 628–638).** What does the legend say once the alphabet is `P`/`N`? | The delivered gloss defines four classes in the manuscript's own words; the contract defines two (`§6.2`: P = a certificate of a formalization carried under the claim printed beside it, N = a numerical check under a declared environment). The words cannot both stay: a printed legend that says *P proved in the article* over a mark whose contract asserts a formal certificate is a contradiction the reader can see. | Rewrite the block to the contract's two classes (the `02` migration did the same to its eight-level block, `FTI-001` §3.3), moving the import clause (`CW6`/`ART9` proved *there*) into the P gloss where it belongs. Exact wording is the author's; the wave applies it verbatim. | ☐ |
| 3 | **The meaning of the 68 `P` marks.** Does *proved in the article or in the cited source* equal the contract's `P`? | Contract §6.2 defines the formal class: `A` is a formalization `S_f = (φ, π)` and `c` is elaboration plus kernel check — the mark denotes a certificate. This repository has no Lean suite of its own (the delivered script is Python-numeric, `SCF-001` §5), so a `P` that means *proved in the article* asserts a paper proof, not a certificate; a `P` on an imported `CW6`/`ART9` statement does assert one (those repositories formalise it). The two uses share one letter today. | Confirm which reading the 68 sites carry. If both are wanted, the contract's gate for a second label applies (WD-07) — or the paper-proof sites become prose and only the imported, formalised statements keep `P`. The per-site split is mechanical once the ruling is one sentence; the wave does not guess it. | ☐ |

## Ruled

- **Row 1 — the author's message of 2026-12-15**: *retire L and R to
  prose as we did in the others (the precedent); the alphabet freezes at
  P and N and the standard macros are used.* Applied in `MRG-003`: all
  67 `L`/`R` marks retired to prose on the `FTI-001` route, 70 marks
  converted, 0 `\tier{` left.
- **Row 2 — gloss**: rewritten to two classes with the manuscript's own
  definitions of `P` and `N` kept verbatim (the exact text is in
  `MRG-003` §gloss); the subsection is now *Units and marks*.
- **Row 3 — the meaning of `P`**: needs no ruling — the delivered
  definition (*proved, in the article or in the cited source*) was kept
  as the author's own words. Follow-through 2026-12-15 (the author's
  A6): the gloss now also defines the idiom *proved in Lean* for the
  imported statements (certificate + kernel + exactness, contract §6.2
  in this article's voice, `cef61ce`), and a family-wide audit of the
  idiom across every witness repository is running; its per-repo rows
  land as their own report.

## Notes

- Row 1 is the gate on rows 2 and 3: the alphabet decides how much of
  the gloss survives.
- The migration itself, once ruled, is the wave of `SCF-001` §7.2: the
  macro block is taken from `05-kkgt` (the canonical `\witness[ids]{X}`
  with the `\ifvmode` own-line branch, the `\cite` guard in the ids and
  the T1 `\brk@us`), the sites convert, and `witness:inventory` fills
  with real rows — its census today reads *0 witness marks over one
  tracked source*.
- `06`, `07` and `08` still print `\tier` (08: 30 P, 11 N, 7 L, 17 R),
  so a family-wide convergence question exists beyond this repository;
  it is not decided here.
