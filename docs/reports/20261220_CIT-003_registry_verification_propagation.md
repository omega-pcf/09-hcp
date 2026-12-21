# CIT-003 — Registry verification of the 194 records: the propagation wave's live pass and its 56 findings

| Field | Value |
|---|---|
| **id** | `CIT-003` |
| **title** | Registry verification of the 194 records: the propagation wave's live pass and its 56 findings |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |
| **repository** | `09-hcp` at the wave head of `wave/q7-propagation` |

**Scope.** The findings of the live passes of
`scripts/tasks/verify-citations.ts` over all 194 records of
`citation.csl.json` (`--live` read-only, then `--stamp`), run by the
propagation wave that carries the verification process from `08-sp-clock`
to this repository. The report itemises every row the pass made a FINDING
(50 `MISMATCH`, 6 `NO-DOI-CANDIDATE`) with the register's own values
quoted, so that the stamped clauses of those rows read `discrepancy
reported (CIT-003)`. No record field was edited by this wave: the only
change to `citation.csl.json` is the embedded clause. The 108 `MATCH`
rows carry `fields match` and the 30 `NO-DOI-NEGATIVE` rows carry `no DOI
record (negative title search)`; neither is itemised here. This wave does
NOT touch this repository's three docker-wave files (`scripts/tasks/compile.ts`,
`docs/build-pipeline.md`, `scripts/tests/atomic-pdf-swap.test.ts`) or the
map's pins for them.

## Method

- Resolve: a `10.5281`/`10.48550` DOI at DataCite, every other `10.x` DOI
  at Crossref, a record with no DOI to the negative title search (both
  routes are the script's own; one request per 1.1 s, one retry, a 900 s
  runtime budget).
- Compare field by field: `title`, `author` family sequence, `issued`
  year, `container-title`, `volume`/`issue`/`page`, `type` through the
  closed Crossref→CSL map; case and punctuation are representation.
- Transport note: the read-only pass answered all but two rows with
  `HTTP 429 after retry` (the register throttling a request); a row with
  no answer is never stamped, so the stamp pass was run and reported 194
  rows processed, 0 not stamped. An unanswered row is never read as a
  verification, and no clause was ever written for one.
- The `donsetch search` second path over the no-DOI rows was NOT run by
  this wave (the tool is not available in this session); the two
  in-script routes are the ones quoted in the pass's own table, and the
  second path stays open as an open item, without affecting any clause.

## Counts

| Quantity | Value |
|---|---|
| records verified | 194 of 194 |
| records with a DOI | 158 — 108 `MATCH`, 50 `MISMATCH` |
| records without a DOI | 36 — 30 `NO-DOI-NEGATIVE`, 6 `NO-DOI-CANDIDATE` |
| `MISMATCH` (finding) | **50** |
| `NO-DOI-CANDIDATE` (finding) | **6** |
| `BLOCKED` / `UNRESOLVED` | 0 / 0 (after the stamp pass) |
| records edited by this wave | 0 — report, never fix |

## The 56 findings, with the register's own values

| key | verdict | authority | finding |
|---|---|---|---|
| `PR1984` | MISMATCH | https://api.crossref.org/works/10.1017/CBO9780511564048 | title: record "Spinors and Space-Time, Vol. 1: Two-Spinor Calculus and Relativistic Fields" vs registry "Spinors and Space-Time" (one title contains the other (truncation or extension)) |
| `PR1986` | MISMATCH | https://api.crossref.org/works/10.1017/CBO9780511524486 | title: record "Spinors and Space-Time, Vol. 2: Spinor and Twistor Methods in Space-Time Geometry" vs registry "Spinors and Space-Time" (one title contains the other (truncation or extension)) |
| `Hopf1931` | MISMATCH | https://api.crossref.org/works/10.1007/BF01457962 | title: record "Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche" vs registry "�ber die Abbildungen der dreidimensionalen Sph�re auf die Kugelfl�che" (wording differs) |
| `connes98` | MISMATCH | https://api.crossref.org/works/10.1088/1126-6708/1998/02/003 | title: record "Noncommutative geometry and matrix theory: compactification on tori" vs registry "Noncommutative geometry and Matrix theory" (one title contains the other (truncation or extension)) |
| `Veneziano` | MISMATCH | https://api.crossref.org/works/10.1007/BF02824451 | title: record "Construction of a crossing-symmetric, Regge-behaved amplitude for linearly rising trajectories" vs registry "Construction of a crossing-simmetric, Regge-behaved amplitude for linearly rising trajectories" (wording differs) |
| `Strominger2021` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.127.221601 | title: record "w₁₊∞ algebra and the celestial sphere: infinite towers of soft graviton, photon, and gluon symmetries" vs registry "<mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML" display="inline"><mml:mrow><mml:msub><mml:mrow><mml:mi mathvariant="normal">w</mml:mi></mml:mrow><mml:mrow><mml:mn>1</mml:mn><mml:mo>+</mml:mo><mml:mi>∞</mml:mi></mml:mrow></mml:msub></mml:mrow></mml:math> |
| `AMS2022` | MISMATCH | https://api.crossref.org/works/10.3842/SIGMA.2022.016 | title: record "Celestial w₁₊∞ symmetries from twistor space" vs registry "Celestial w |
| `TaylorZhu2024` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.132.221602 | title: record "w₁₊∞ algebra with a cosmological constant and the celestial sphere" vs registry "<mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML" display="inline"><mml:mrow><mml:msub><mml:mi mathvariant="normal">w</mml:mi><mml:mrow><mml:mn>1</mml:mn><mml:mo>+</mml:mo><mml:mi>∞</mml:mi></mml:mrow></mml:msub></mml:mrow></mml:math> |
| `BBHKMS2024` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP07(2024)010 | title: record "On AdS₄ deformations of celestial symmetries" vs registry "On AdS4 deformations of celestial symmetries" (wording differs) |
| `RSV2004` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevD.70.026009 | title: record "On the tree-level S-matrix of Yang–Mills theory" vs registry "Tree-level<i>S</i>matrix of Yang-Mills theory" (wording differs) |
| `Dareau2017` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.119.215304 | author: record "dareau; levy; bosch aguilera; bouganne; akkermans; gerbier; beugnon" vs registry "dareau; levy; aguilera; bouganne; akkermans; gerbier; beugnon" (names differ) |
| `Klein1884` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Vorlesungen%20%C3%BCber%20das%20Ikosaeder%20und%20die%20Aufl%C3%B6sung%20der%20Gleichungen%20vom%20f%C3%BCnften%20Grade&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Vorlesungen%20%C3%BCber%20das%20Ikosaeder%20und%20die%20Aufl%C3%B6sung%20der%20Gleichungen%20vom%20f%C3%BCnften%20Grade&page[size]=5 | candidate: DataCite 10.14463/gbv:1010095277 — report, never auto-add |
| `EffrosShen1980` | MISMATCH | https://api.crossref.org/works/10.1512/iumj.1980.29.29013 | title: record "Approximately finite C∗-algebras and continued fractions" vs registry "" (one title contains the other (truncation or extension)); author: record "effros; shen" vs registry "effros; chao liang" (names differ) |
| `Rieffel1981` | MISMATCH | https://api.crossref.org/works/10.2140/pjm.1981.93.415 | title: record "C∗-algebras associated with irrational rotations" vs registry "<i>C</i> |
| `Gleason1957` | MISMATCH | https://api.crossref.org/works/10.1512/iumj.1957.6.56050 | container-title: record "Journal of Mathematics and Mechanics" vs registry "Indiana University Mathematics Journal" (different venue) |
| `Heisenberg1927` | MISMATCH | https://api.crossref.org/works/10.1007/BF01397280 | title: record "Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik" vs registry "�ber den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik" (one title contains the other (truncation or extension)) |
| `Heisenberg1971` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Physics%20and%20Beyond%3A%20Encounters%20and%20Conversations&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Physics%20and%20Beyond%3A%20Encounters%20and%20Conversations&page[size]=5 | candidate: Crossref 10.2307/40201087 — report, never auto-add |
| `Deninger1998` | MISMATCH | https://api.crossref.org/works/10.4171/dms/1-1/2 | container-title: record "Documenta Mathematica" vs registry "Proceedings of the International Congress of Mathematicians 1998" (different venue); type: record "article-journal" vs registry "book-chapter → chapter" |
| `Mersenne2026` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.21681394 | title: record "Simultaneous identities of the golden ratio and Euler's identity, formally verified in Lean 4 over the known Mersenne prime exponents" vs registry "Simultaneous identities of the golden ratio and Euler's identity over the known Mersenne prime exponents" (wording differs) |
| `BMS1962` | MISMATCH | https://api.crossref.org/works/10.1098/rspa.1962.0161 | title: record "Gravitational waves in general relativity. VII. Waves from axisymmetric isolated systems" vs registry "Gravitational waves in general relativity, VII. Waves from axi-symmetric isolated system" (wording differs) |
| `Sachs1962` | MISMATCH | https://api.crossref.org/works/10.1098/rspa.1962.0206 | title: record "Gravitational waves in general relativity. VIII. Waves in asymptotically flat space-times" vs registry "Gravitational waves in general relativity VIII. Waves in asymptotically flat space-time" (one title contains the other (truncation or extension)) |
| `ScholzeWeinstein2020` | MISMATCH | https://api.crossref.org/works/10.23943/princeton/9780691202082.001.0001 | title: record "Berkeley Lectures on p-adic Geometry" vs registry "Berkeley Lectures on p-adic Geometry: (AMS-207)" (one title contains the other (truncation or extension)) |
| `HCPcode` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.25304931 | title: record "reproduce_hcp_v1.py: reproduction script of The holographic celestial palace" vs registry "The holographic celestial palace: Between Palatial Twistor Theory, Celestial Holography and the 𝔽₁ Programme" (wording differs) |
| `tHooft1981` | MISMATCH | https://api.crossref.org/works/10.1016/0550-3213(81)90442-9 | author: record "t hooft" vs registry "hooft" (names differ) |
| `Mandelstam1976` | MISMATCH | https://api.crossref.org/works/10.1016/0370-1573(76)90043-0 | title: record "Vortices and quark confinement in non-Abelian gauge theories" vs registry "II. Vortices and quark confinement in non-Abelian gauge theories" (one title contains the other (truncation or extension)) |
| `Wall1960` | MISMATCH | https://api.crossref.org/works/10.1080/00029890.1960.11989541 | title: record "Fibonacci series modulo m" vs registry "Fibonacci Series Modulo |
| `SunSun1992` | MISMATCH | https://api.crossref.org/works/10.4064/aa-60-4-371-388 | author: record "sun; sun" vs registry "sun" (names differ) |
| `BaakeGrimm2013` | MISMATCH | https://api.crossref.org/works/10.1017/CBO9781139025256 | title: record "Aperiodic Order. Vol. 1: A Mathematical Invitation" vs registry "Aperiodic Order" (one title contains the other (truncation or extension)) |
| `ABHY2018` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP05(2018)096 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `Loday2004` | MISMATCH | https://api.crossref.org/works/10.1007/s00013-004-1026-y | container-title: record "Arch. Math." vs registry "Archiv der Mathematik" (different venue) |
| `Holly2001` | MISMATCH | https://api.crossref.org/works/10.1080/00029890.2001.11919803 | title: record "Pictures of ultrametric spaces, the p-adic numbers, and valued fields" vs registry "Pictures of Ultrametric Spaces, the |
| `Manin1991` | MISMATCH | https://api.crossref.org/works/10.1007/BF01245074 | container-title: record "Invent. Math." vs registry "Inventiones mathematicae" (different venue) |
| `ManinMarcolli2001` | MISMATCH | https://api.crossref.org/works/10.4310/ATMP.2001.v5.n3.a6 | container-title: record "Adv. Theor. Math. Phys." vs registry "Advances in Theoretical and Mathematical Physics" (different venue) |
| `Zabrodin1989` | MISMATCH | https://api.crossref.org/works/10.1007/BF01238811 | container-title: record "Commun. Math. Phys." vs registry "Communications in Mathematical Physics" (different venue) |
| `GKPSW2017` | MISMATCH | https://api.crossref.org/works/10.1007/s00220-016-2813-6 | container-title: record "Commun. Math. Phys." vs registry "Communications in Mathematical Physics" (different venue) |
| `HMSS2018` | MISMATCH | https://api.crossref.org/works/10.4310/ATMP.2018.v22.n1.a4 | title: record "Tensor networks, p-adic fields, and algebraic curves: arithmetic and the AdS₃/CFT₂ correspondence" vs registry "Tensor networks, $p$-adic fields, and algebraic curves: arithmetic and the $\mathrm{AdS}_3 / \mathrm{CFT}_2$ correspondence" (wording differs); container-title: record "Adv. Theor. Math. Phys." vs registry "Advances in Theoretical and Mathematical Physics" (different venue) |
| `Penrose1963` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.10.66 | container-title: record "Phys. Rev. Lett." vs registry "Physical Review Letters" (different venue) |
| `Fro78` | MISMATCH | https://api.crossref.org/works/10.1515/crelle-1878-18788403 | title: record "Über lineare Substitutionen und bilineare Formen" vs registry "Ueber lineare Substitutionen und bilineare Formen" (wording differs); container-title: record "J. reine angew. Math." vs registry "Journal für die reine und angewandte Mathematik (Crelles Journal)" (different venue) |
| `Jul90` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-642-75405-0_30 | container-title: record "Number Theory and Physics" vs registry "Springer Proceedings in Physics" (different venue) |
| `HY25` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP07(2025)281 | container-title: record "JHEP" vs registry "Journal of High Energy Physics" (different venue) |
| `COV17` | MISMATCH | https://api.crossref.org/works/10.1140/epjc/s10052-017-4670-7 | container-title: record "Eur. Phys. J. C" vs registry "The European Physical Journal C" (different venue) |
| `GO15` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevD.91.044031 | container-title: record "Phys. Rev. D" vs registry "Physical Review D" (different venue) |
| `BH86` | MISMATCH | https://api.crossref.org/works/10.1007/BF01211590 | container-title: record "Commun. Math. Phys." vs registry "Communications in Mathematical Physics" (different venue) |
| `FKL1913` | MISMATCH | https://api.crossref.org/works/10.1002/andp.19133461004 | container-title: record "Ann. Phys." vs registry "Annalen der Physik" (different venue) |
| `Shechtman1984` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.53.1951 | container-title: record "Phys. Rev. Lett." vs registry "Physical Review Letters" (different venue) |
| `Bhaskar2013` | MISMATCH | https://api.crossref.org/works/10.4324/9780203066928-8 | page: record "11-21" vs registry "18-28" |
| `Jacobi1828` | MISMATCH | https://api.crossref.org/works/10.1515/crll.1828.3.376 | title: record "Über die Anwendung der elliptischen Transcendenten auf ein bekanntes Problem der Elementargeometrie" vs registry "lieber die Anwendung der elliptischen Transcendenten auf ein bekanntes Problem, der Elementargeometrie : „Die Relation zwischen der Distanz der Mittelpiancte und den Radien zweier Kreise zu finden , von denen der eine einem unregelmäfsigen Polygon eingeschrieben, der andere demselben umgeschrieben ist.”" (wording differs) |
| `GriffithsHarris1978` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=On%20Cayley's%20explicit%20solution%20to%20Poncelet's%20porism&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=On%20Cayley's%20explicit%20solution%20to%20Poncelet's%20porism&page[size]=5 | candidate: DataCite 10.5169/seals-49688 — report, never auto-add |
| `Boethius` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=De%20institutione%20arithmetica&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=De%20institutione%20arithmetica&page[size]=5 | candidate: DataCite 10.11588/diglit.19722 — report, never auto-add |
| `Newton1687` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Philosophi%C3%A6%20Naturalis%20Principia%20Mathematica&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Philosophi%C3%A6%20Naturalis%20Principia%20Mathematica&page[size]=5 | candidate: Crossref 10.14711/spcol/b706487 — report, never auto-add |
| `Argand1806` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Essai%20sur%20une%20mani%C3%A8re%20de%20repr%C3%A9senter%20les%20quantit%C3%A9s%20imaginaires%20dans%20les%20constructions%20g%C3%A9om%C3%A9triques&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Essai%20sur%20une%20mani%C3%A8re%20de%20repr%C3%A9senter%20les%20quantit%C3%A9s%20imaginaires%20dans%20les%20constructions%20g%C3%A9om%C3%A9triques&page[size]=5 | candidate: DataCite 10.3931/e-rara-61562 — report, never auto-add |
| `DESI25` | MISMATCH | https://api.crossref.org/works/10.1103/tr6y-kpc6 | author: record "desi collaboration" vs registry "abdul karim; aguilar; ahlen; alam; allen; prieto; alves; anand; andrade; armengaud; aviles; bailey; baltay; bansal; bault; behera; benzvi; bianchi; blake; brieden; brodzeller; brooks; buckley geer; burtin; calderon; canning; rosell; carrilho; casas; castander; charles; chaussidon; chaves montero; chebat; chen; claybaugh; cole; cooper; cuceu; dawson; de la macorra; de mattia; deiosso; della costa; demina; dey; dey; ding; doel; edelstein; eisenstein; elbers; fagrelius; fanning; fernández garcía; ferraro; font ribera; forero romero; frenk; garcia quintero; garrison; gaztañaga; gil marín; gontcho; gonzalez; gonzalez morales; gordon; green; gutierrez; guy; hadzhiyska; hahn; he; herbold; herrera alcantar; ho; honscheid; howlett; huterer; ishak; juneau; kamble; karaçayl𝚤; kehoe; kent; kim; kirkby; kisner; koposov; kremin; krolewski; lahav; lamman; landriau; lang; lasker; le goff; le guillou; leauthaud; levi; li; li; lodha; lokken; lozano rodríguez; magneville; manera; martini; matthewson; meisner; mena fernández; menegas; mergulhão; miquel; moustakas; muñoz gutiérrez; muñoz santos; myers; nadathur; naidoo; napolitano; newman; niz; noriega; paillas; palanque delabrouille; pan; peacock; ibanez; percival; pérez fernández; pérez ràfols; pieri; poppett; prada; rabinowitz; raichoor; ramírez pérez; rashkovetskyi; ravoux; rich; rocher; rockosi; rohlf; román herrera; ross; rossi; ruggeri; ruhlmann kleider; samushia; sanchez; sanders; schlegel; schubnell; seo; shafieloo; sharples; silber; sinigaglia; sprayberry; tan; tarlé; taylor; turner; ureña lópez; vaisakh; valdes; valogiannis; vargas magaña; verde; walther; weaver; weinberg; white; wolfson; yèche; yu; zaborowski; zarrouk; zhai; zhang; zhao; zhao; zhou; zou; desi collaboration" (names differ) |
| `Dovekie26` | MISMATCH | https://api.crossref.org/works/10.1093/mnras/stag632 | author: record "b popovic et al" vs registry "popovic; shah; kenworthy; kessler; davis; goobar; scolnic; vincenzi; wiseman; chen; charleton; acevedo; armstrong; boyd; brout; camilleri; frieman; galbany; grayling; kelsey; rose; sánchez; lee; möller; smith; sullivan; shiamtanis; alarcon; allam; andrade oliveira; avila; bacon; blazek; bocquet; brooks; burke; rosell; carretero; cawthon; da costa; pereira; diehl; dodelson; doel; everett; frohmaier; garcía bellido; gruen; gutierrez; herner; hinton; hollowood; honscheid; huterer; james; jeffrey; kuehn; lahav; lee; lidman; marshall; mena fernández; menanteau; miquel; muir; myles; ogando; paterno; malagón; porredon; prat; nichol; romer; roodman; sanchez; cid; sevilla noarbe; suchyta; swanson; to; tucker; walker; weaverdyck; aguena" (names differ) |
| `ACT25` | MISMATCH | https://api.crossref.org/works/10.1088/1475-7516/2025/11/062 | author: record "t louis et al" vs registry "louis; la posta; atkins; jense; abril cabezas; addison; ade; aiola; alford; alonso; amiri; an; austermann; barbavara; battaglia; battistelli; beall; bean; beheshti; beringue; bhandarkar; biermann; bolliet; bond; calabrese; capalbo; carrero; chen; chesmore; cho; choi; clark; cothard; coughlin; coulton; crichton; crowley; darwish; devlin; dicker; duell; duff; duivenvoorden; dunkley; dunner; embil villagra; fankhanel; farren; ferraro; foster; freundt; fuzia; gallardo; garrido; gerbino; giardiello; gill; givans; gluscevic; goldstein; golec; gong; guan; halpern; harrison; hasselfield; healy; henderson; hensley; hervías caimapo; hill; hilton; hilton; hincks; hložek; ho; hood; hornecker; huber; hubmayr; huffenberger; hughes; ikape; irwin; isopi; joshi; keller; kim; knowles; koopman; kosowsky; kramer; kusiak; laguë; lakey; lee; li; li; limon; lokken; lungu; maccrann; macinnis; madhavacheril; maldonado; maldonado; mallaby kay; marques; van marrewijk; mccarthy; mcmahon; mehta; menanteau; moodley; morris; mroczkowski; naess; namikawa; nati; nerval; newburgh; nicola; niemack; nolta; orlowski scherer; pagano; page; pandey; partridge; perez sarmiento; prince; puddu; qu; ragavan; ried guachalla; rogers; rojas; sakuma; schaan; schmitt; sehgal; shaikh; sherwin; sierra; sievers; sifón; simon; sonka; spergel; staggs; storer; surrao; switzer; tampier; thornton; trac; tucker; ullom; vale; van engelen; van lanen; vargas; vavagiakis; wagoner; wang; wenzl; wollack; zheng; the atacama cosmology telescope collaboration" (names differ) |
| `Papadopoulos2026` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.2602.06515 | title: record "Simone Weil, André Weil, Bourbaki and Pythagorean mathematics" vs registry "Simone Weil, Andr{é} Weil, Bourbaki and Pythagorean mathematics" (wording differs) |
| `BTVW2011` | MISMATCH | https://api.crossref.org/works/10.1007/JHEP01(2011)038 | title: record "The Grassmannian and the twistor string: connecting all trees in 𝒩 = 4 SYM" vs registry "The Grassmannian and the twistor string: connecting all trees in $ \mathcal{N} = 4 $ SYM" (wording differs) |

The rows are classified as the pass classified them, and none of them is
repaired here: the record stays exactly as cited, and the fix — if the
author rules on one — is a separate, explicit act.

## Disposition

- The 56 findings are stamped `Registry check: <Authority>, 2026-12-21;
  discrepancy reported (CIT-003).`; the 108 matches carry `fields match`
  and the 30 negative rows `no DOI record (negative title search)`;
  `pnpm run csl:verify` re-checks every clause offline.
- Date note: the clause date is the UTC day the pass answered
  (`todayUtc()` in the script), and this pass ran in the evening of the
  local day 2026-12-20, which is already 2026-12-21 in UTC — so the
  clauses of this repository (and of `11-ledger`, stamped in the same
  window) carry `2026-12-21` while the rest of the wave carries
  `2026-12-20`. The report's own date stays the local day of the wave.
- Open: the `donsetch search` second path over the 36 no-DOI rows; the
  author's rulings on the 56 findings — a record whose title, author,
  year, venue or `type` the register disagrees with is never repaired by
  a wave, and neither is a DOI candidate that is added only by his call.

---

## Related documents

- `docs/citations.md` §4 step 1 — the process this pass executes, named
  family-wide.
- `08-sp-clock` `docs/reports/20261220_CIT-002_61_record_registry_verification.md`
  — the first application of the process.


---

## Addendum (2026-12-21) — MATERIAL fixes applied

Applied on branch `wave/cit-material` under the operator's ruling on the
triage `CIT_TRIAGE_20261221`: every MATERIAL row of that triage is applied,
the `type` rows included at the triage's medium confidence, one rejection
noted below. The rows of this report stay untouched as the snapshot of the
pass; this section records the settlement.

| key | field | before | after | authority |
|---|---|---|---|---|
| `Mersenne2026` | title | `Simultaneous identities of the golden ratio and Euler's identity, formally verified in Lean 4 over the known Mersenne prime exponents` | `Simultaneous identities of the golden ratio and Euler's identity over the known Mersenne prime exponents` | DataCite 10.5281/zenodo.21681394 + `04-mersenne-cr` `package.json` description |
| `Bhaskar2013` | page | `11-21` | `18-28` | Crossref 10.4324/9780203066928-8 |

`Bhaskar2013`'s `note` prose was rewritten in the same pass: it asserted that
the record *follows* the print pages 11-21, which the applied fix makes false.
The note now records that the record carries the register's 18-28 per this
addendum, and the registry clause keeps its original form. The repository's
pre-existing in-flight work (`main.tex`, `docs/counts.md`,
`docs/generated/witness-inventory.md`, `tests/test_sprint148.py`, the shared
`scripts/` pair and eight untracked figures) belongs to another session and was
not staged or committed.

Derived artifacts were regenerated with `pnpm run metadata`
(`src/bibliography.bib` and `CITATION.cff` follow the records; `.zenodo.json`
moves only in the reference and related-identifier lines these records drive
and is byte-identical across regeneration runs). Gates after the edit, all
exit 0: `selfcitations:check`, `parity`, `counts:check`, `inventory:check`,
`manifest:check`, `csl:check`, `csl:verify`, `type-check`, `test:build` and
`preprint-notes:check` — the `validate` chain ran green through `csl:verify`
and into `verify`, where `verify:py` did not finish inside the 1500 s cap:
it was killed inside `tests/test_estaciones.py::test_T333`, which renders the
`hcp/consolidado.py` figure pipeline. That behaviour predates this wave —
`test_T333` alone, run on a clean worktree at the pre-wave HEAD
(`9d04cbd`) with none of this wave's edits and none of the checkout's
in-flight work, was still running when the same 420 s cap killed it (exit
137) — and no Python test in this repository reads `citation.csl.json`, so
the records this wave changed are not an input to the suite. Nothing was
pushed; the work is a local `--no-ff` merge of `wave/cit-material`.
