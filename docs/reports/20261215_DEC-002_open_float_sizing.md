# Open decision: the two floats that exceed the text block

| Field | Value |
|---|---|
| id | DEC-002 |
| Title | The `Float too large` warnings of the converted build |
| Status | v1 row applied 2026-12-15 (option (a), 0 warnings); v2 row accepted, measured 2026-12-18 (option (c)) — **release-blocking under the propagate wave’s new log gate, see row 2** |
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

| 2 | `main.tex` lines 404–432 (opens at the `figure` environment, `%% figs 1-3 together` on 405, closes on 432) — the single `[p]` block the author marks `%% figs 1-3 together` (`fig:ewald2d`, `fig:ewald3d`, `fig_superspace`, three full-width images with their captions) — **accepted, measured 2026-12-18 (option c)** | `Float too large for page by 62.61829pt on input line 432`, one occurrence, in every build since the round landed | The stack of three image-plus-caption boxes exceeds the amsart text block by 62.6 pt (≈ 2.2 cm); the overflow sits inside the 1-inch bottom margin (62.6 < 72 pt), so nothing leaves the page — measured in the W8 build, log `scratch/w8_validate.log`. DEC-002's row 1 covered the v1 sites only; this is the v2 block, accepted under the operator's option (c). | **(a)** shrink the three widths a few percent (body edit; the author's artwork renders smaller); **(b)** trim the three captions (body); **(c)** accept the warning as measured (the overflow is inside the margin); **(d)** split the block into separate floats — this re-designs the author's own `figs 1-3 together` choice and is excluded by standing rule. | **☑ (c)** accepted, measured 2026-12-18: page 5 rendered and inspected — all three figures and their three captions fully on the page, nothing clipped, no overlap with the page number, the last caption ending inside the 1-inch bottom margin (62.6 pt < 72 pt), white space still visible below it. **The acceptance does not turn the build green**: the propagate wave’s log gate (`compile.ts` `assertLogGate`) fails `pnpm run build` on any `Float too large` and has no acceptance path — the release stays blocked on this row until the author rules (a)/(b) or the family extends the gate. |

## Notes

- The measurement and the table live in `MRG-002` § *The float
  warnings, attributed*; this row only carries the ruling.
- Ruling (a) or (b) is a one-line body edit each and can be executed on
  the word; (c) closes the gate as *accepted, measured* in the next
  report rather than green.
