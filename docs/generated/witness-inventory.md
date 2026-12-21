# Witness inventory — 09-hcp

> **GENERATED** — `pnpm run witness:inventory` (`scripts/tasks/witness-inventory.ts`) rewrites
> this file from the working tree; `pnpm run inventory:check` (inside `validate`) fails with
> a diff when it drifts. Do not edit by hand.

Measured over the tracked manuscript sources (`main.tex` and `src/**/*.tex`) — 1 files. TeX comments (a line whose first non-space character is `%`) and the lines that *define* a counted macro are excluded; nothing here is copied from an older document. The form taxonomy is the one of `docs/witness-contract.md` §6.1.

## Marks

| form | count |
|---|--:|
| own-line `\witness[ids]{P}` | 6 |
| own-line `\witness[ids]{N}` | 0 |
| own-line `\witness{P}` (bare) | 0 |
| own-line `\witness{N}` (bare) | 0 |
| inline `\witness[ids]{P}` | 66 |
| inline `\witness[ids]{N}` | 16 |
| inline `\witness{P}` (bare) | 9 |
| inline `\witness{N}` (bare) | 6 |
| `\witness[\testref{…}]{N}` marks | 16 |

Ids carried by `N` marks: **17 ids over 17 distinct**.

## Decoration and accounting macros

| macro | occurrences in the manuscript |
|---|--:|
| `\LeanInline` | 0 |
| `\LeanStar` | 0 |
| `\LeanTally` | 0 |
| `\LeanCW` | 0 |
| `\leanline` | 0 |
| `\code` | 0 |
| `\testref` | 219 |
| `\witness` | 103 |
| `\witnessblock` | 0 |

## Gates measured here

| gate | result |
|---|---|
| citation-key lint (no key, no `\cite` inside a tag) | **0 failures** |
| stars (`\LeanStar` body uses) | **0** |
| `Tier` column in a table | **0** |
| `pending(D7)` markers | **0** |
| `\witness[…]` id parts that are neither a `\testref`, a snake_case id nor a qualified declaration | **55** |
| open sites (`(open;`) | **0** |

`\witness[…]` ids that are neither a `\testref`, a snake_case id nor a namespace-qualified declaration (55 occurrences, 50 distinct):

- `Lam\_eq\_three\_Hub\_sq` ×2
- `Lam\_zero` ×2
- `eps0\_Mpcf\_pi` ×2
- `pf\_Iinf` ×2
- `sigmaSat\_bounds` ×2
- `B\_fixed` ×1
- `B\_half\_phase` ×1
- `Cat\_commutator` ×1
- `Cat\_eq\_TL` ×1
- `FibM\_sq` ×1
- `Iinf\_nondegenerate` ×1
- `Jw\_commutator` ×1
- `Jw\_mul` ×1
- `Lam\_mul\_S` ×1
- `Lambda5\_pcf` ×1
- `Omega\_eigenvalues` ×1
- `R\_AB\_einstein` ×1
- `S\_sq` ×1
- `S\_tower` ×1
- `Tdual\_selfdual` ×1
- `anomaly\_SU2` ×1
- `anomaly\_SU3` ×1
- `associahedron\_K5` ×1
- `beta\_SM` ×1
- `clock\_shift\_N` ×1
- `dS\_hubble\_from\_Lambda` ×1
- `det\_FibM` ×1
- `dim\_Gr2` ×1
- `entropy\_response\_hasDerivAt` ×1
- `faceInv\_apex` ×1
- `fixed\_points\_Cat` ×1
- `fixed\_points\_Cat\_all` ×1
- `lambda\_S\_exponent` ×1
- `li\_S3` ×1
- `pf\_sphereBivector` ×1
- `rhoI\_sq` ×1
- `sphereBivector\_J\_sq` ×1
- `sphereBivector\_quaternionic` ×1
- `sum\_pderiv\_X\_mul` ×1
- `tension\_mul\_S` ×1
- `tension\_prop\_Lam` ×1
- `towerHam\_bounded\_below` ×1
- `towerHam\_isHermitian` ×1
- `tower\_points\_strictMono` ×1
- `trace\_Cat\_pow` ×1
- `trace\_Cat\_pow\_all` ×1
- `wC\_jacobi` ×1
- `wLambda\_flat` ×1
- `wLambda\_jacobi` ×1
- `worldline\_modulus\_is\_GN` ×1

## Per-file marks

| file | `\witness` marks |
|---|--:|
| `main.tex` | 103 |

Re-generate with `pnpm run witness:inventory`; a hand-edited figure is a defect.
