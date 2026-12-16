# Open decision: the two floats that exceed the text block

| Field | Value |
|---|---|
| id | DEC-002 |
| Title | The `Float too large` warnings of the converted build |
| Status | applied 2026-12-15 — option (a) executed as a page sprint, 0 warnings, both pages verified visually |
| Date | 2026-12-15 |
| Version | 1.0 |

Scope: the one gate of `MRG-001` that its execution (`MRG-002`) could
not close — the plan asked for *no `Float too large` in the log*, and the
log carries two. The fix lives in figure sizing or caption length, which
the conversion's zones forbid it to touch, so the row is the author's.

## Row

| # | Site | Finding | Evidence | Options | Ruled |
|---|---|---|---|---|---|
| 1 | `main.tex` line 695 (`fig:background`, page 14) and line 1996 (`fig:levels`, page 36) — **RULING: option (a) applied as a page sprint** (`fig_background_art9` → `width=0.95\textwidth`, `fig_levels` → `height=0.57\textheight`); the log reads **0 `Float too large`**, and pages 14 and 36 were rendered and inspected: both figures fit the text block, all panels legible, captions intact, no overflow or gap | | The image-plus-caption boxes exceed the 9-inch text block: **16.60 pt** over on `fig:background`, **0.11 pt** on `fig:levels` under `amsart`. | Both figure environments were compiled under both classes with identical geometry, captions and images: `article` gives 8.387 pt over on `fig:background` and **fits** `fig:levels`; `amsart` gives 16.598 pt and 0.112 pt. So the first overflow is inherited from the delivered layout (the delivered build already warned) and the class swap widens it and tips the second over. Neither figure leaves the page: the overflow dips into the 1-inch bottom margin (≈ 5.8 mm at 16.6 pt). | **(a)** shrink the two `\includegraphics` widths a few percent (a body edit, outside the conversion's zones — the delivered artwork renders slightly smaller); **(b)** trim the two captions (also body); **(c)** accept both warnings: the overflow is inside the margin and invisible off-page; **(d)** reduce the caption skips in the preamble — measured insufficient alone (the caption-skip delta explains ≈ 8 pt of the 16.6 pt, not all of it). | ☐ |

## Notes

- The measurement and the table live in `MRG-002` § *The float
  warnings, attributed*; this row only carries the ruling.
- Ruling (a) or (b) is a one-line body edit each and can be executed on
  the word; (c) closes the gate as *accepted, measured* in the next
  report rather than green.
