# How Can a Wormhole Be Really Represented?: Presentation of a research program on toy models in quantum gravity from a perspective leaning toward critical realism

<!-- selfcite:begin id="badge" -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24948556.svg)](https://doi.org/10.5281/zenodo.24948556)
<!-- selfcite:end id="badge" -->

## Authors

**Jorge Armando González García**¹, **Víctor Manuel González García**¹, **Itzel Marion Dressler Pérez**², **Luz María García Ordóñez**¹

¹ *TTAMAYO PUNTO COM, S.A.P.I. de C.V., Research & Development Division, Mexico*
² *Independent Researcher*

---

## Abstract

This article presents a research program of ten works that treats the problem of vacuum selection, in its various forms within the AdS/CFT correspondence---among them, the lack of an individual boundary theory in low dimensions---as a problem of representation rather than of selection. The program grew out of an investigation into the relationship between cosmology, cosmogony, and art. That investigation brought to light resources that quantum gravity shares with art and design: the toy model as a prototype, holographic encoding as a representation of the third dimension on the plane, and the use of geometries such as the hyperbolic and the conformal to transform a representation without losing its information. However, an analysis of the literature, published separately, shows that quantum gravity seldom discusses its tools of representation, or their possibilities and limitations. We call that absence a metaphysical, epistemological, and representational bias. The program responds with a critical realist methodology combined with tools from design thinking and the digital humanities, as well as the Lean proof assistant, in order to formulate a method and a methodology with which a series of prototypes was developed to attack the problem articulated above. If the toy model is to the theoretical physicist what the laboratory is to the empirical physicist, would it not be worth modeling the processes by which prototypes are built inside that laboratory?

**Keywords:** AdS/CFT, vacuum selection, wormhole, representation, prototypes, toy models, exploration and exploitation, critical realism, scientific illustration, field with one element.

<!-- selfcite:begin id="citation" -->
## Citation

González García, J. A., García Ordóñez, L. M., González García, V. M., & Dressler Pérez, I. M. (2026). *How Can a Wormhole Be Really Represented?: Presentation of a research program on toy models in quantum gravity from a perspective leaning toward critical realism*. Preprint. DOI: [10.5281/zenodo.24948556](https://doi.org/10.5281/zenodo.24948556).

```bibtex
@article{Gonzalez2026WormholeRep,
  author  = {González García, J. A. and García Ordóñez, L. M. and González García, V. M. and Dressler Pérez, I. M.},
  title   = {How Can a Wormhole Be Really Represented?: Presentation of a research program on toy models in quantum gravity from a perspective leaning toward critical realism},
  journal = {Preprint},
  year    = {2026},
  doi     = {10.5281/zenodo.24948556},
  url     = {https://doi.org/10.5281/zenodo.24948556}
}
```
<!-- selfcite:end id="citation" -->

## Repository Structure

### Manuscript

- **`main.tex`**: the manuscript, a single file, in the English version of the delivered round.

### Author round

- The round as delivered is not kept in the repository: its content was promoted to the build path and authored into the citation records. Its provenance — the delivered file's sha256 (`96e3828042f0645fd844cbd113b66b133579ae5feae013dbf86127fded488dff`) and the two commits that received and placed it — is recorded in [`SCF-001`](docs/reports/20261205_SCF-001_scaffold_and_gate_status.md).

### Build and metadata pipeline

- **`scripts/`**: the TypeScript tasks of the family build — citation, compile, checksums, self-citations, counts, manifest. Their chains are tabulated in [`docs/architecture.md`](docs/architecture.md).
- **`scripts/figures/`**: the figure entry point. Two generators are registered, `background` and `levels_clock`, which reproduce `images/fig_background.pdf` and `images/fig_levels_clock.pdf` from the round's own drivers; the third plate, `anamorfosis_cabezas_vector.pdf`, ships without a script and stays a committed asset. See [`docs/figures.md`](docs/figures.md).
- **`docs/`**: the family documentation — index at [`docs/README.md`](docs/README.md).

## Verification Execution

```bash
pnpm run validate     # = selfcitations:check + parity + counts:check + inventory:check + manifest:check + csl:check + verify
pnpm run verify       # = type-check + test:build
```

## Build and Compilation

```bash
pnpm install           # once
pnpm run type-check    # tsc --noEmit
pnpm run build         # citation sync + Docker latexmk + checksums
pnpm run build:full    # generate:figures first, then build
pnpm metadata      # metadata only: re-render CITATION.cff + .zenodo.json, no LaTeX
```

> [!IMPORTANT]
> - **Metadata flow**: `package.json` + `citation.csl.json` → `CITATION.cff` + `.zenodo.json`; `citation.csl.json` → `src/bibliography.bib`, all regenerated by `pnpm run build`.
> - **Verification**: `build` produces the PDF only; the verification suite runs through `pnpm run verify`.

## Release

```bash
pnpm run release
```

Releases, tags and GitHub publication are handled by `release-it` and are **not** executed in this repository without an explicit instruction from the author.

## License

See [LICENSE](LICENSE) for details.
