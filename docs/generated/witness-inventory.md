# Witness inventory — 09-hcp

> **GENERATED** — `pnpm run witness:inventory` (`scripts/tasks/witness-inventory.ts`) rewrites
> this file from the working tree; `pnpm run inventory:check` (inside `validate`) fails with
> a diff when it drifts. Do not edit by hand.

Measured over the tracked manuscript sources (`main.tex` and `src/**/*.tex`) — 1 files. TeX comments (a line whose first non-space character is `%`) and the lines that *define* a counted macro are excluded; nothing here is copied from an older document. The form taxonomy is the one of `docs/witness-contract.md` §6.1.

## Marks

| form | count |
|---|--:|
| own-line `\witness[ids]{P}` | 2 |
| own-line `\witness[ids]{N}` | 0 |
| own-line `\witness{P}` (bare) | 0 |
| own-line `\witness{N}` (bare) | 0 |
| inline `\witness[ids]{P}` | 62 |
| inline `\witness[ids]{N}` | 0 |
| inline `\witness{P}` (bare) | 5 |
| inline `\witness{N}` (bare) | 2 |
| `\witness[\testref{…}]{N}` marks | 0 |

Ids carried by `N` marks: **0 ids over 0 distinct**.

## Decoration and accounting macros

| macro | occurrences in the manuscript |
|---|--:|
| `\LeanInline` | 0 |
| `\LeanStar` | 0 |
| `\LeanTally` | 0 |
| `\LeanCW` | 0 |
| `\leanline` | 0 |
| `\code` | 0 |
| `\testref` | 192 |
| `\witness` | 73 |
| `\witnessblock` | 0 |

## Gates measured here

| gate | result |
|---|---|
| citation-key lint (no key, no `\cite` inside a tag) | **0 failures** |
| stars (`\LeanStar` body uses) | **0** |
| `Tier` column in a table | **0** |
| `pending(D7)` markers | **0** |
| `\witness[…]` id parts that are neither a `\testref`, a snake_case id nor a qualified declaration | **13** |
| open sites (`(open;`) | **0** |

`\witness[…]` ids that are neither a `\testref`, a snake_case id nor a namespace-qualified declaration (13 occurrences, 12 distinct):

- `eps0\_Mpcf\_pi` ×2
- `Lambda5\_pcf` ×1
- `Omega\_eigenvalues` ×1
- `R\_AB\_einstein` ×1
- `S\_tower` ×1
- `Tdual\_selfdual` ×1
- `dS\_hubble\_from\_Lambda` ×1
- `entropy\_response\_hasDerivAt` ×1
- `faceInv\_apex` ×1
- `towerHam\_bounded\_below` ×1
- `towerHam\_isHermitian` ×1
- `worldline\_modulus\_is\_GN` ×1

## Per-file marks

| file | `\witness` marks |
|---|--:|
| `main.tex` | 71 |

Re-generate with `pnpm run witness:inventory`; a hand-edited figure is a defect.
