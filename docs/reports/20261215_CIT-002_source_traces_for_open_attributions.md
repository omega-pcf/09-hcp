# CIT-002 — source traces for the three open attributions

| Field | Value |
|---|---|
| id | CIT-002 |
| Title | Where the Δ = 0 / Δ = −1 clause and the two unattributed claims get their sources |
| Status | pending — three rulings for the authors |
| Date | 2026-12-15 |
| Version | 1.0 |

Scope: the two traces the operator ordered on 2026-12-15 — the deep
search for the source of `main.tex`'s *subleading graviton poles at
Δ = 0 and Δ = −1* clause (`DEC-001` row 1), and the localization of the
sources behind the two claims whose `L` marks were retired with no
citation anywhere in their paragraphs (`MRG-003`'s unresolved rows).
Every quote below was fetched from the source named beside it; nothing
is asserted from memory. No file was edited by these traces.

## 1. The Δ = 0 / Δ = −1 clause (`DEC-001` row 1)

**What the manuscript says** (line ~996): *…and for gravitons the
subleading ones give poles at $\Delta=0$ and $\Delta=-1$~\cite{PPR2021}.*
The white paper does not state it (full-PDF pass, `DEC-001`); neither
does `PRS2017` (gauge theory only), Donnay–Puhm–Strominger JHEP 01
(2019) 184 (whole-document scan) or `PRSY2019` (whole-document scan).
The claim itself is standard. Candidates, each fetched:

| # | Source | Verbatim (what it states) | In the 177? |
|---|---|---|---|
| 1 | **McLoughlin, Puhm, Raclariu**, *The SAGEX review … Chapter 11: Soft Theorems and Celestial Amplitudes*, J. Phys. A 55 (2022) 443012, DOI `10.1088/1751-8121/ac9a40`, arXiv:2203.13022 — **best single source** | §5.2.2, p. 29: "The Δ = 1, 0, −1 insertions are associated with leading, sub-leading and sub-sub-leading soft behaviour respectively"; p. 31: "residues of poles at integer Δ ≤ 1" (gravity section) | no — new record |
| 2 | **Donnay, Pasterski, Puhm**, *Asymptotic symmetries and celestial CFT*, JHEP 09 (2020) 176, DOI `10.1007/JHEP09(2020)176`, arXiv:2005.08990 — **most explicit about gravity at both values** | §1: "a subleading conformally soft theorem in gravity is obtained … in the Δ = 0 limit … This theme appears to continue for the subsubleading conformally soft theorem in gravity which arises in the Δ = −1 limit" — says *limit*, not *pole* | no — new record |
| 3 | **Pasterski**, *Lectures on celestial amplitudes*, EPJC 81 (2021) 1062, DOI `10.1140/epjc/s10052-021-09846-7`, arXiv:2108.04801 | §4.4: "The sub-subleading soft graviton appears at Δ = −1, J = ±2"; §4: "poles at Δ = 1, 0, …" — no single sentence pairing *subleading* with Δ = 0 | no — new record |
| 4 | **Adamo, Mason, Sharma**, *Celestial amplitudes and conformal soft theorems*, CQG 36 (2019) 205018, arXiv:1905.09224 | §3.3: "the graviton vertex operator … has a simple pole at Δ = 0 … the Δ → 0 conformal soft limit is just the Mellin transform of the subleading energetic soft limit"; Δ = −1 only as an attributed limit | no — new record |
| 5 | **`AMS2022`** (already in the set, already cited six times) | §1: "an infinite tower of conformal soft graviton theorems arising when the soft external graviton has scaling dimension Δ = 2, 1, 0, −1, …" — the numbers, not the labels or the word *pole* | **reuse** |
| 6 | **`Pasterski2023`** (already in the set, cited six times including line 624's *soft theorems become poles in Δ*) | "residues at integer conformal dimensions … namely at Δ=1,0,-1,−2…" | **reuse** |
| 7 | Banerjee, Ghosh, Samal, JHEP 08 (2021) 067, arXiv:2104.02546 | both labels right for gravity ("Δ = 1 (leading) and Δ = 0 (subleading)"; subsubleading at Δ→−1) but no pole language | no — new record |
| 8 | Pano thesis (HAL tel-04719897) — the "review" search lead | metadata verified; **full text behind a bot wall, quote NOT verified** — not recommended | no |

**Corpus signal (the principal author's own context).** No sibling
manuscript touches the topic (the corpus grep returns only 09-hcp; the
sibling citation files contain no celestial records). Inside 09-hcp the
same claim appears three ways: line 624 sources the general statement to
`PRS2017,PPR2021`; line 1336 **derives** the triple internally (*the
double copy of the two soft orders of the gluon gives the three of the
graviton, $\Delta=1,0,-1$*) and line 1338 then says *the soft theorems
are from the literature* with **no source named**; and the suite itself
attributes subleading-soft *content* to white paper (3.1) (tests T45 and
T55). The intended source is therefore not recoverable from the corpus —
the decision is the authors'.

**Ranked options (no edit made):**
1. **SAGEX Chapter 11** — the only source putting all three values in
   one sentence, in pole language; costs one new record.
2. **Donnay–Pasterski–Puhm 2020** — the only source tying both values
   explicitly to gravity's subleading/subsubleading theorems; says
   *limit*; costs one new record.
3. **Reuse `AMS2022`** for the tower Δ = 2, 1, 0, −1 — zero cost, the
   numbers without the labels.
4. **Reuse `Pasterski2023`** for the residues at Δ = 1, 0, −1, −2 —
   zero cost, weakest labelling, but it already carries line 624.
5. Drop the cite (the clause reads fine; line 1338 already says the
   soft theorems are from the literature), or reword to what `PPR2021`
   actually says.

## 2. *The double copy and the cohomology* (`main.tex` ~1925, no cite in the proposition)

- **Double copy → `BCJ` (reuse, high confidence).** The manuscript's
  own line 931 uses the identical wording *with* the attribution:
  "coincides with the double copy, graviton $=$ Yang--Mills$^2$
  ~\cite{BCJ}". Crossref confirms Bern–Carrasco–Johansson, PRL 105
  (2010) 061602; the abstract states "gravity amplitudes are obtained
  using two copies of gauge-theory diagram numerators".
- **Cohomology → genuinely ambiguous among three reuse records:**
  - `Penrose1976` — the author's own precedent: lines 710–714 attribute
    the same geometry (rational curves with normal bundle
    $\mathcal O(1)\oplus\mathcal O(1)$, Einstein metric) to it.
    Metadata verified (Gen. Rel. Grav. 7, 31–52, DOI
    `10.1007/BF00762011`); **full text paywalled — its Serre-duality
    coverage unverified**.
  - `ADM2017` — full text fetched: "rational curves in PT with normal
    bundle O(1) ⊕ O(1) … H¹(L_p, N(L_p)) = 0 … H⁰(L_p, N) ≅ T_p M_C"
    (h⁰(N) = 4) and "an element of the cohomology group H¹(L_p,
    O(−2))" — but no occurrence of *Serre*.
  - `Witten2004` — full text fetched: "sheaf cohomology group H²(PT′,
    O(−2h−2))", "O(−4) is the canonical bundle" — twistor-string side,
    not the line's Serre duality.

**Proposals (exact text):**
- Primary: `the double copy~\cite{BCJ} and the cohomology~\cite{Penrose1976} are from the literature`
- Variant A (only text actually read): `… the cohomology~\cite{Penrose1976,ADM2017} …`
- Variant B (twistor-string side): `… the cohomology~\cite{Penrose1976,Witten2004} …`
- Alternate placement: put `~\cite{BCJ}` on the double-copy clause of
  item 1 instead ("their numerators are the squares of those of
  \eqref{eq:r5-sine}~\cite{BCJ}").

## 3. *The flat distance is that of* `eq:m-hodges` (`main.tex` ~2191, no cite in the proposition)

**Single candidate, high confidence: `Hodges2013` (reuse).** Three
converging lines: the equation's definition site already cites it
(lines 1021 and 1029); *Hodges* occurs in this manuscript only through
`Hodges2013` and the record pool holds exactly one Hodges record; and
the equation appears verbatim in the source (arXiv:0905.1473, the paper
of record for JHEP 05 (2013) 135): "s₁₂ = ½(p₁+p₂)² = ⟨12⟩[12] =
½(x₀−x₂)² = ⟨0123⟩/(⟨01⟩⟨23⟩)", whose i=0, j=2 case is the manuscript's
$\tfrac12(x_i-x_j)^2=\langle i\,i{+}1\,j\,j{+}1\rangle/(\langle
i\,i{+}1\rangle_I\langle j\,j{+}1\rangle_I)$.

**Proposals (exact text):**
- Primary: `the flat distance is that of~\eqref{eq:m-hodges}~\cite{Hodges2013}.`
- Alternate (on the item that names Hodges): `… tends monotonically to the flat distance of Hodges~\cite{Hodges2013}.`

## Unverified, stated as such

Penrose1976's full text (paywalled) — its Serre/adjunction coverage is
unverified; no single source covers every clause of the cohomology claim
verbatim; KLT1986's primary text was not fetched (paywalled) and is
offered only as an optional companion; the line numbers above were read
while the file was being edited concurrently — anchor any edit on the
sentence, not the number.

## Related documents

- `docs/reports/20261215_DEC-001_open_decisions.md` — row 1 carries §1; rows 4–5 below carry §§2–3.
- `docs/reports/20261215_MRG-003_witness_migration_execution.md` — the two unresolved rows these traces answer.
