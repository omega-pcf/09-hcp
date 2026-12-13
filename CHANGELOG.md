# Changelog

## [0.4.0](https://github.com/omega-pcf/07-rep-wh/compare/v0.3.2...v0.4.0) (2026-12-10)

### Features

* **deposit:** add the Figshare mirror dataplane (SPEC-006 phase 2) ([0d3dd9e](https://github.com/omega-pcf/07-rep-wh/commit/0d3dd9e0c3fa3a4587ef6e2c54a60387d463e638))
* **deposit:** source the Dataverse contact email from package.json ([3e667bb](https://github.com/omega-pcf/07-rep-wh/commit/3e667bba9c133177e60fb2968b962479885f1b11))

### Bug Fixes

* **deposit:** pin the live catalog hosts in the test ([7d9d677](https://github.com/omega-pcf/07-rep-wh/commit/7d9d677c959c81bfa4c49c17caca3460b0ace899))
* **deposit:** point Harvard at omega-pcf and Recherche at its entrepot host ([a829119](https://github.com/omega-pcf/07-rep-wh/commit/a829119be2295ccd48554316f89456a56a4a6ead))
* **deposit:** read the Dataverse upload response in its real shape ([2d2967d](https://github.com/omega-pcf/07-rep-wh/commit/2d2967d33738b60350816c29058b0d51c8d7ffda))
* **deposit:** tolerate gated Dataverse endpoints instead of failing ([cc90e01](https://github.com/omega-pcf/07-rep-wh/commit/cc90e012b40d2edcb12fe89b388c3efb2eb3ff70))
* **release:** guard the pyproject bump and relock uv.lock ([5afb988](https://github.com/omega-pcf/07-rep-wh/commit/5afb9884ab6f2a0f8b17ca27baabc657fdb7d48a))

## [0.3.2](https://github.com/omega-pcf/07-rep-wh/compare/v0.3.1...v0.3.2) (2026-12-08)

### Bug Fixes

* **title:** break the subtitle at phrase boundaries ([0241a76](https://github.com/omega-pcf/07-rep-wh/commit/0241a76ab3bb41d90f9adbbd0ded1f28adcabc0e))

## [0.3.1](https://github.com/omega-pcf/07-rep-wh/compare/v0.3.0...v0.3.1) (2026-12-07)

### Bug Fixes

* **manifest:** validate the exclusion registry and name the whole family ([8d42b45](https://github.com/omega-pcf/07-rep-wh/commit/8d42b450e7c799bb635965dba6234d64359bb0a6))

## [0.3.0](https://github.com/omega-pcf/07-rep-wh/compare/v0.2.0...v0.3.0) (2026-12-07)

### Features

* **frontmatter:** print the Zenodo concept DOI on page 1 ([1506eda](https://github.com/omega-pcf/07-rep-wh/commit/1506eda90914f993a3ac89fcc67ec57f2bd37129))

### Bug Fixes

* **counts:** drop the suite sentence from the counts generator ([df61f44](https://github.com/omega-pcf/07-rep-wh/commit/df61f447e8fd5388c259d625be90d0025227739b))
* **identity:** put the authors in the order the manuscript declares ([bdfa216](https://github.com/omega-pcf/07-rep-wh/commit/bdfa216c6aa7feba54f80c63f90ccf9a8e8fde98))
* **identity:** record the concept DOI of the deposit ([d270f6d](https://github.com/omega-pcf/07-rep-wh/commit/d270f6ded03a4f64229ed9c8502b101f9708313e))

## 0.2.0 (2026-12-07)

### Features

* **citations:** add the 179 manuscript references ([7e8e260](https://github.com/omega-pcf/07-rep-wh/commit/7e8e260f2ba39cd05c1c62c69c6afac6b915e26f))
* **dataplane:** adopt the one-way data model (SPEC-006 phase 0) ([9599e98](https://github.com/omega-pcf/07-rep-wh/commit/9599e98ac55cc7ec09c70d17f44cf499d0245353))
* **figures:** carry the two work-9 figures from 05-kk-golden-throat ([4866142](https://github.com/omega-pcf/07-rep-wh/commit/486614251b1744c0b877649e119b5b42070c7ec7))
* **figures:** source the anamorphosis plate from the cited page ([9b87236](https://github.com/omega-pcf/07-rep-wh/commit/9b87236ea0498e8289778f8d5c42bd010ae89f5d))
* **figures:** wire the round's generators into the figure pipeline ([64e2805](https://github.com/omega-pcf/07-rep-wh/commit/64e2805a58c511ad4f70513aede501f3cc226bd4))
* **pipeline:** set repository identity for 07-rep-wh ([bea67a8](https://github.com/omega-pcf/07-rep-wh/commit/bea67a8e6d30a8a69b5d2ba5812532101805e1c9))

### Bug Fixes

* **citation:** add and restore the seven DOIs of the gap check ([ad35ea1](https://github.com/omega-pcf/07-rep-wh/commit/ad35ea1357669fcd36b705085ce6547383e507f4))
* **citation:** add the Lex Fridman record the retargeted citation needs ([949085d](https://github.com/omega-pcf/07-rep-wh/commit/949085d7dbddcb9dfc29bcc54e3387af17d4c883))
* **citation:** add the ten DOIs the authority pass found, restore manin2008's ([c523120](https://github.com/omega-pcf/07-rep-wh/commit/c5231209ce20ed4260880705d1d7aa2eb874c19e))
* **citation:** settle the two DOI conflicts with the register ([f7552a1](https://github.com/omega-pcf/07-rep-wh/commit/f7552a17c31a63e08e9c23fe16311b5c324a0f89))
* **figures:** replace the figure assets with the delivered ones ([3914383](https://github.com/omega-pcf/07-rep-wh/commit/3914383e2f6d48f46670dd8f904392e7462afa22))
* **float:** pull the background figure inside the bottom margin ([859c51a](https://github.com/omega-pcf/07-rep-wh/commit/859c51aa7a5c21ed089699a5699a1f50287a3210))
* **frontmatter:** restore the four author emails and drop the stray period ([9ce9c3a](https://github.com/omega-pcf/07-rep-wh/commit/9ce9c3a3c3758c95fa77b1f23d8745e385485a13))
* **frontmatter:** set the page-1 date line and the keyword line ([1634d4d](https://github.com/omega-pcf/07-rep-wh/commit/1634d4d2a1cf87aedb3625ed7704ede761aa71a4))
* **paper:** split the Penrose attribution between the lecture and the podcast ([5c67fe8](https://github.com/omega-pcf/07-rep-wh/commit/5c67fe818143a48eedec336c3f7b6db35b918b38)), closes [#85](https://github.com/omega-pcf/07-rep-wh/issues/85)
