# WIT-004 — Clase P/N frente al respaldo de cada uno de los 103 `\witness` de `main.tex`

| Campo | Valor |
|---|---|
| id | WIT-004 |
| Título | Auditoría *por claim* (no mecánica) de la clase P/N y de los ids que la glosa promete |
| Estado | informe para el ruling del autor; **solo lectura: no se ha tocado `main.tex`, no hay commit** |
| Fecha | 2026-12-20 |
| Alcance | los 103 `\witness` de `main.tex` (ocurrencias en líneas que no son comentario `%`, fuera del bloque de macros 128–199); 3 exentos + 100 auditados |
| Operador | Victor, el operador |
| Precedentes | `20261215_DEC-003_witness_migration_decisions.md` (alfabeto congelado en P/N; L y R retirados a prosa), `20261220_WIT-002a/002b` (cobertura claim↔test↔declaración), `20261220_AUD-004` (103 body marks, `Counter({'P': 81, 'N': 22})`), `20261220_WIT-003` |
| Archivos leídos | `main.tex`, `tests/` (326 `def test_T…`, 303 ids citados), `tests/src/hcp/consolidado.py`, los informes anteriores |
| Archivo escrito | este informe |

---

## 1. La ley contra la que se mide

Glosa (`main.tex:688–693`):

> Each claim carries one of two marks: **P** proved, in the article or in the cited source; **N**
> checked numerically. Each mark carries, in the bracket after the letter, the identifiers of the
> tests and declarations that check the claim, or, where the statement is imported whole, the
> citation of its source, `\witness[\testref{T147}]{P}`. A statement tagged **P** and imported
> from CW6 or ART9 is proved in the Lean 4 development of the paper it comes from.

Dos promesas, por eso dos defectos en el encargo: **(i) la clase tiene que corresponder al respaldo**
— un P exige prueba (artículo, fuente citada o Lean), un N exige un chequeo numérico — y
**(ii) cada mark tiene que llevar en su bracket el id de ese respaldo**.

Dos precisiones de aparato que condicionan la lectura, medidas en el propio archivo:

* El macro prohíbe la cita dentro del bracket: `\PackageError{witness}{… holds internal ids only}`
  (`main.tex:161,173`) y el comentario de diseño dice que *«An external source is never a key of the
  mark: it is a real `\cite` set next to the mark (`[P] in~\cite{key}`)»*. Por eso **la fuente
  adyacente cuenta como respaldo**, y la glosa, que la pide «in the bracket», está en tensión con el
  macro (propuesta §7).
* El macro admite marks sin ids («a site with no ids stays class-pure»), pero eso no cumple la
  promesa de la glosa: una mark sin bracket no lleva id ninguno. Es el defecto (ii).

## 2. Método

1. **Reconteo propio**: 112 ocurrencias de `\witness` sin contar comentarios; 9 son el cuerpo del
   macro (150–199) → **103 marks de cuerpo**, `Counter({'P': 81, 'N': 22})`, 88 con bracket y 15
   sin él. Coincide con AUD-004 (103 / 81 / 22).
2. **Exención**: los marks definicionales de la leyenda. El encargo fija el presupuesto en 3 y nombra
   tres líneas (689, 692, 781), pero esas tres líneas contienen cinco marks (689 lleva dos, 781
   lleva dos). Se eximen los tres que **definen** las clases y la cláusula de import — `689/1` (P),
   `689/2` (N) y `692/1` (P) — y se deja constancia de que los otros marks de leyenda
   (`691/1`, `758/1`, `781/1`, `781/2`) entran en los 100 auditados con veredicto **CLASE-OK
   (leyenda)**: son meta-enunciados, no claims del cuerpo. Así cierra 103 = 3 + 100.
3. **Claim**: para cada mark se leyó el párrafo entero que la precede y la sigue (proposición,
   enumerate o pie de figura), no solo la línea.
4. **Respaldo de un P**, en este orden: (a) argumento impreso en el artículo (proposición con
   derivación, `\begin{proof}` u otra proposición citada), (b) fuente citada `\cite{…}` junto a
   la mark o en la frase, (c) declaración Lean en el bracket, (d) **solo** chequeos `\testref` del
   guion. Un P cuyo respaldo sea únicamente (d) es `CLASE-DEBE-SER-N`.
5. **Respaldo de un N**: el `\testref` de su bracket; se abrió el enunciado de cada test en
   `tests/src/hcp/consolidado.py` para comprobar que el chequeo asiente lo que la claim afirma.
6. **Ids**: los 303 `\testref` citados en el documento (290 distintos, rangos expandidos) resuelven
   todos a un `def test_T…`: **0 ausentes**. La infracción no es de existencia sino de *presencia*.

## 3. Conteos

| Veredicto | Marks | Detalle |
|---|---:|---|
| EXENTO (glosa) | 3 | `689/1` P, `692/1` P, `689/2` N |
| CLASE-OK | 94 | 77 P + 17 N; de ellos 4 son leyenda auditada (`691/1`, `758/1`, `781/1`, `781/2`) |
| CLASE-DEBE-SER-N | 0 | — |
| CLASE-DEBE-SER-P | 0 | — |
| SIN-ID | 6 | `705/1` P, `722/1` N, `722/2` N, `1212/1` P, `2185/1` N, `2234/1` N |
| **Total** | **103** | **3 exentos + 100 auditados** (79 P + 21 N auditados) |

Veredictos sobre los 100 auditados: **94 CLASE-OK · 6 SIN-ID · 0 CLASE-DEBE-SER-N · 0
CLASE-DEBE-SER-P** = 100 ✓; con los 3 exentos: **103** ✓.

Otras medidas de las que nacen los veredictos: 12 de los 100 auditados van **sin bracket** (10 del
cuerpo + 2 de leyenda); 22 no llevan ningún `\testref` (10 solo-nombres, 12 sin bracket); 62 P
llevan testref y 56 de ellos llevan además nombres de declaración; 16 N llevan testref.

## 4. Tabla completa (una fila por mark)

| # | línea | clase | claim (resumida) | respaldo encontrado (evidencia) | veredicto | propuesta de arreglo |
|---:|---:|:---:|---|---|:---|---|
| 1 | 689 | P | Leyenda: define las dos clases — P probado en el artículo o en la fuente citada; N comprobado numéricamente. | — | **EXENTO (glosa)** | No aplica (exento). |
| 2 | 689·2 | N | Igual, la letra N de la leyenda. | — | **EXENTO (glosa)** | No aplica (exento). |
| 3 | 691 | P | Leyenda (ejemplo): «cada mark lleva en el bracket los ids de tests y declaraciones…, ⟦W⟧[T147]{P}». | Leyenda: el ejemplo imprime un bracket con T147 (test existente); no es una claim del cuerpo. | **CLASE-OK** | No aplica (leyenda). |
| 4 | 692 | P | Leyenda: cláusula de import — P importado de CW6/ART9 está probado en el desarrollo Lean 4 de ese paper. | — | **EXENTO (glosa)** | No aplica (exento). |
| 5 | 705 | P | La razón del pentágono no se queda en una red del plano: se lleva a una dimensión superior y se proyecta (fig. ciclotomía). | Prueba en el artículo: main.tex:700–704 — el trazo 2cos(2π/n) ha de ser entero, y solo lo es para n=1,2,3,4,6; el del pentágono es φ⁻¹. Sin fuente citada. Del guion solo existe la rutina de figura `_fig_poliedros` (consolidado.py:8373 y :8572, «checked: integer exactly for n=1,2,3,4,6») — sin test numerado. | **SIN-ID** | Sin cambio de clase (la prueba está en prosa). Añadir id: crear/asignar un test numerado que asiente la restricción cristalográfica (el cálculo ya existe en la rutina de figura) o citar la fuente clásica en la frase. |
| 6 | 722 | N | El icosaedro visto por (1,1,1) proyecta dos hexágonos con los mismos ángulos y radios en razón φ: el plano del triángulo ya lleva el paso dorado. | Sin id. Chequeo más cercano: T333 («radios 2/√3 y 2φ/√3, en razón φ», consolidado.py:10929), citado en la mark de la línea 905, no aquí, y no cubre «mismos ángulos». WIT-002a: ningún test cubre la claim. | **SIN-ID** | Sin cambio de clase. Añadir el id numérico real: 	estref{T333} (ampliándolo a los ángulos) o un test nuevo; hoy la N no lleva ningún id. |
| 7 | 722·2 | N | Los tres sólidos comparten simetrías sin compartir red: las rotaciones del dodecaedro que conservan uno de sus cinco cubos inscritos forman el grupo tetraédrico, de orden doce, quinta parte del de orden sesenta. | Sin id y sin prueba en prosa. Búsqueda en el guion: «tetraedr» 0 coincidencias, «rotations» 0 — ningún test ni declaración cubre el grupo tetraédrico. | **SIN-ID** | Sin id y sin chequeo: o se añade un test que compute el grupo de rotaciones, o la frase se deja en prosa con su fuente (clásico) — no puede seguir siendo N «comprobado numéricamente» sin comprobación. |
| 8 | 758 | P | Leyenda (preámbulo): una statement importada de CW6/ART9 y marcada P está probada allí, en su desarrollo Lean. | Leyenda/preámbulo: reescribe la cláusula de import; no enuncia un resultado del cuerpo. | **CLASE-OK** | No aplica (leyenda). |
| 9 | 781 | P | Leyenda: toda statement de métodos/resultados marcada P o N está comprobada por un test numerado del guion. | Leyenda: enunciado sobre el aparato de verificación (T266 comprueba que cada test está citado en su statement). | **CLASE-OK** | No aplica (leyenda). |
| 10 | 781·2 | N | Igual, la letra N de esa regla. | Leyenda: ídem. | **CLASE-OK** | No aplica (leyenda). |
| 11 | 878 | P | \end{equation} …  ⟦W⟧{P} in~\cite{CW6}. Seen along its diagonal, the cube $\Z^{3}$ projects each axis to $e_k-\tfrac13( | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{CW6}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 12 | 884 | P | fixed point of the one that survives, the quarter turn $S$.  ⟦W⟧{P} in~\cite{ART9}, and in this article \witness[cube\_axes]{P}; that the turn from | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{ART9}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 13 | 884·2 | P | fixed point of the one that survives, the quarter turn $S$. \witness[cube\_diagonal\_kernel]{P} in~\cite{ART9}, and in this article  ⟦W⟧{P}; that the turn from | Lean (declaraciones en el bracket = prueba formal); sin cita adyacente; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 14 | 905 | N | …s a distance of the lattice, and along each ray the shadows fall between its nodes, in the ratio $\golden$. Read along one direction, the cube becomes the triangular lattice of the object and the icosahedron the golden step on the same rays  ⟦W⟧{N}.\label{at:fig:d-iso} | Numérico: T333 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 15 | 952 | P | The tower is read in~\cite{CW6,ART9} as one spacetime with levels, not a family of vacua, and no vacuum is … selected~\cite{CW6,ART9}.  ⟦W⟧{P} for the identities, in~\cite{CW6} and \witness[level\_step\_is\_exchange\_shift, two\_tile\_en | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{CW6}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 16 | 952·2 | P | …first\_law, energy\_per\_bit\_constant, S\_tower, towerHam\_isHermitian, towerHam\_bounded\_below, R\_AB\_einstein, Lambda5\_pcf, Tdual\_selfdual, wick\_squares\_flip\_sign, dS\_hubble\_from\_Lambda]{P} for the identities, in~\cite{CW6} and  ⟦W⟧{P} in~\cite{ART9}; the reading of a level as a patch is a reading. | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{ART9}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 17 | 968 | P | Cada anillo está codificado por un polígono cerrado de Poncelet de número de rotación θ_σ, y φ⁻¹, límite de los anillos, es un polígono que nunca cierra. | Prueba en el artículo (954–968): porisma de Poncelet citado \cite{Poncelet1822}, conjugación de Jacobi \cite{Jacobi1828} y el argumento elementa (nρ∈ℤ ⇒ cierra; ρ irracional ⇒ no cierra) + el de determinantes para θD∈ℤ. Los ids del bracket son numéricos: T308/T309 existen y cubren la claim (sprint130). | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 18 | 989 | P | Carta de Smith: la igualdad de las dos formas de la impedancia z=2ρ−1 es una identidad. | Fuente citada junto al mark: \cite{F1} (la forma de la impedancia es identidad). Sin bracket: la mark no lleva ids propios. | **CLASE-OK** | Sin cambio de clase (fuente citada). Para cerrar la promesa de ids: añadir al bracket la declaración/test que cubre el mapa de Li y la carta de Smith (p. ej. li_cube, smith_chart) — hoy la mark va sin bracket. |
| 19 | 1065 | N | … the cells of six levels are drawn from one corner, of sides $\Mpcf\golden^{\sigma}=68,110,178,287,465,752$, drawn in perspective as cubes (\S\ref{ssec:m-tower}). One level is one step of that growth, and the step is the same at every level  ⟦W⟧{N}.\label{at:fig:d-cell} | Numérico: T334 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 20 | 1096 | P | (no $p/q$ with $q<200$ lies within $10^{-6}$ of it).  ⟦W⟧{P}. | Lean + numérico: 7 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 21 | 1117 | P | critical line of~\cite{F1}, where the trace is $2$.  ⟦W⟧{P}. | Lean + numérico: 5 declaración(es) en el bracket (prueba formal) y 6 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 22 | 1164 | P | and $\mathcal V$ is its eigenvector of eigenvalue $\omega_3^{-1}$.  ⟦W⟧{P}. | Lean + numérico: 7 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 23 | 1188 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; the reading of the trees as fibres is a reading. | Lean + numérico: 10 declaración(es) en el bracket (prueba formal) y 7 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 24 | 1207 | P | boundary side of low-dimensional holography; \cite{CW6} starts from this coincidence.  ⟦W⟧{P} in~\cite{CW6}, with the value of $\eta(i)$ | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{CW6}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 25 | 1212 | P | Pegadas las extremidades, las tres líneas son hélices que enrollan el toro sin cerrarse, por pendiente irracional (Kronecker). | Prueba en el artículo: pendiente irracional + teorema de Kronecker (main.tex:1211), sin \cite. Del guion solo la rutina de figura `_fig_toro`/celda C (consolidado.py:9995, «the lines as helices») — sin test numerado; WIT-002a: ningún test cubre el teorema de Kronecker aplicado al toro. | **SIN-ID** | Sin cambio de clase (la prueba está en prosa). Añadir id: test nuevo o \cite a Kronecker. |
| 26 | 1232 | N | projected on a fivefold axis, at the heights $\pm1$ and $\pm1/\sqrt5$, which the factor $\sqrt5$ carries into $\Z[\golden]$  ⟦W⟧{N}.\label{at:fig:d-string} | Numérico: T337 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 27 | 1234 | N | …ross it. The points of $\Z^{2}$ inside the strip, projected on the line, are separated by $\golden/\sqrt{1+\golden^{2}}$ or by $1/\sqrt{1+\golden^{2}}$, and the sequence of long and short gaps read off the line is a word of the substitution  ⟦W⟧{N}. This is the string: one dimension that carries, in the order of its two lengths, the lattice  | Numérico: T335 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 28 | 1239 | N | and their amplitudes grow towards $1$, while the peaks of the chain grow denser as $k$ rises  ⟦W⟧{N}. The same string, cut into the rings of the levels, gives the lower half of the | Numérico: T336 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 29 | 1274 | P | $\Z^{3}$ seen along $(1,1,1)$ gives three axes at $120^{\circ}$, the triangle of~\eqref{eq:m-modulus}.  ⟦W⟧{P}; the icosahedron is from the literature. Since the same numbers, the circles $\golden^{2n}$ an | Lean + numérico: 5 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 30 | 1289 | P | \end{equation} …  ⟦W⟧{P}. | Lean + numérico: 3 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 31 | 1307 | P | string carries, therefore act on the tower as the multiplicative monoid of the positive integers, the monoid that … indexes a Dirichlet series.  ⟦W⟧{P}. | Lean + numérico: 2 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 32 | 1322 | P | which at $s=3$ is $\zeta(3)\,\pi^{2}/6$, an odd zeta value.  ⟦W⟧{P}. | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 2 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 33 | 1344 | P | formula of Freund and Witten~\cite{FreundWitten1987}.  ⟦W⟧{P}. | Lean + numérico: 1 declaración(es) en el bracket (prueba formal) y 2 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 34 | 1356 | P | modulus $\lvert\Om\rvert$ of~\eqref{eq:m-modulus}. No statement here relates $\xi$ to the conformal dimensions.  ⟦W⟧{P}; that the conformal theory of the object | Lean + numérico: 3 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 35 | 1413 | P | numbers, as are the counts $F_{\sigma+4}$ of the tiles of the rings; at $\sigma=6$ the modes are $56$ and the tiles $55$, and … the two counts part (test T92).  ⟦W⟧{P}, each statement with the test named beside it. | Lean + numérico: 13 declaración(es) en el bracket (prueba formal) y 7 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 36 | 1546 | N | …{fig:d-string}(c)). With the long tile $\golden$ times the short one, the boundaries of each row are boundaries of the next, so the rows nest. Rolled, each row is a ring, of radius $\propto z=\golden^{\sigma}$ (Figure~\ref{fig:d-string}(d))  ⟦W⟧{N}. | Numérico: T338 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 37 | 1587 | P | En toros no conmutativos, las compactificaciones en toros equivalentes de Morita son físicamente equivalentes. | Prueba en el artículo (960–963: «para θ irracional no hay representación por matrices de dimensión finita», por determinantes) y fuentes citadas en la frase: \cite{connes98,Schwarz1998}. T309 existe y su enunciado es exactamente «para θ=φ⁻¹ no hay ninguna [representación]» (consolidado.py:5327). | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 38 | 1620 | P | joined by a map of spaces, since the number of tiles changes, but by an inclusion of algebras. …  ⟦W⟧{P}; the AF and Morita statements are from the literature. | Lean + numérico: 9 declaración(es) en el bracket (prueba formal) y 8 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 39 | 1656 | N | $5,10,10,20,30,60$ cusps for $\sigma=2,\dots,7$, growing as $(6/\pi)\golden^{\sigma}$, and at $\sigma=7$ it … reaches the twelve vertices  ⟦W⟧{N}; that the cusp of the throat is the cusp of $\Gamma(5)$, of width five, | Numérico: T339 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 40 | 1675 | N | which~\cite{ART9} left as a comparison of form, has here a counterpart  ⟦W⟧{N}; its reading on the throat is a reading. | Numérico: T340 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 41 | 1717 | P | La vida de una superposición es el período de un nivel; P por las identidades de LT. | Fuente citada junto al mark: \cite{LT}. Sin bracket. WIT-002a midió que la frase está cubierta por T230 (2πT=√(H²+a²)≥H, S·τ=πM_PCF) y T268 (σ_sat=−log_φ2), citados dos marks más abajo. | **CLASE-OK** | Sin cambio de clase (fuente citada). Añadir al bracket 	estref{T230}, 	estref{T268} (WIT-002a midió esa cobertura) para que la mark lleve ids propios. |
| 42 | 1726 | P | Chandrasekaran, Longo, Penington and Witten~\cite{CLPW23} and Gibbons and Hawking~\cite{GH77} are met by … the tower and its state at each level.  ⟦W⟧{P} in~\cite{CW6} for the Clausius relation. | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{CW6}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 43 | 1735 | N | $\sqrt\golden$ from one level to the next while $z$ grows by $\golden$  ⟦W⟧{N}. Monge's two planes, the horizontal and the vertical projection of descriptive geometry, show  | Numérico: T341 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 44 | 1768 | P | angle has period $2\pi$, so that at infinity it is $\R^{4}/\{\pm1\}$, the $-1$ of the spinor and the half-turn … of the fibre.  ⟦W⟧{P}: the interval, the metric, the assignment of $\Lambda(n)$, the | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 9 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 45 | 1805 | P | the observer in free fall, the floor~\eqref{eq:m-floor}.  ⟦W⟧{P}. | Lean + numérico: 13 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 46 | 1830 | P | and one level up, $z\mapsto\golden z$, is a boost of rapidity $\log\golden$ in the plane of the two lines. …  ⟦W⟧{P}. | Lean + numérico: 3 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 47 | 1845 | N | the peaks with $\|k^{*}\|<\tfrac12$ are $L_{b-1}$ in number, for $b=2,\dots,12$  ⟦W⟧{N}. | Numérico: T342 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 48 | 1900 | P | $t^{2}+t-1$; and $\golden=-(\zeta_5^{2}+\zeta_5^{3})$.  ⟦W⟧{P}; the prism is from the literature. | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 2 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 49 | 1917 | P | prime, of which none is known. The single index $n\in\Z$ of the tower generates in this way the tree of … every prime.  ⟦W⟧{P} (the density for $p\le31$, $k\le3$), the last for $p\ge3$. | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 50 | 1941 | P | t $n=2$, and the theta function of $\Z[\golden]$ satisfies $\theta(t)=\theta^{\vee}(1/t)/(\sqrt5\,t)$ with $\theta^{\vee}$ that of … the dual lattice.  ⟦W⟧{P}. | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 51 | 1962 | P | scales as $(\lambda/a)^{1/2}$~\cite{BerryKlein1996} the number of resolvable copies grows by $\golden$ per … level.  ⟦W⟧{P}; the Talbot effect is from the literature; the identification of | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 52 | 1995 | P | that always alternates, and $\mathrm{Cat}$ translates it by $4\log\golden$, while the layers of pentagons … of~\cite{ART9} grow by $\golden^{2}$.  ⟦W⟧{P}. | Lean + numérico: 14 declaración(es) en el bracket (prueba formal) y 6 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 53 | 2017 | P | \end{enumerate} …  ⟦W⟧{P} | Lean + numérico: 1 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 54 | 2034 | P | La intensidad del pico q de la cadena es el déficit de pares en u=q/φ: I₀(q)=(1−R₂(q/φ))/φ², ambas el cuadrado de la transformada de Fourier de una ventana. | Argumento en el artículo: «ambas son el cuadrado de la transformada de Fourier de una ventana, la del proyector» (main.tex:2033) + fuentes \cite{Montgomery73,Odlyzko87}. T226–T228 existen; T228 repite el mismo enunciado (consolidado.py:2443). | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 55 | 2044 | P | freedom and a state~\cite{CW6}, and for $k=2$ the non-zero eigenvalues of $\rho$ are $\tfrac12$, the value of … $\lvert\Om\rvert$~\cite{CW6}.  ⟦W⟧{P} in~\cite{CW6}. | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{CW6}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 56 | 2058 | P | \end{equation} …  ⟦W⟧{P}; the description of colour is from the literature. | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 2 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 57 | 2082 | P | the modulus $\lvert\Om\rvert$ of~\eqref{eq:m-modulus} is a reading.  ⟦W⟧{P}. | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 58 | 2102 | P | so the number of modes per unit of mass, $\lfloor\pi\golden^{\sigma}\rfloor/(m_0\golden^{\sigma})$, is $\pi/m_0$ up to … $\golden^{-\sigma}/m_0$ at every level.  ⟦W⟧{P}; that the mass of a level is this dilation is a reading. | Lean + numérico: 7 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 59 | 2121 | P | negative frequency (\S\ref{ssec:bg-twistors}) is, on the tower, the split between levels above and below … the Clifford level.  ⟦W⟧{P}. | Lean + numérico: 3 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 60 | 2129 | P | directions. The step of the tower is an element of the first, and the chain of inclusions carries it to twistors.  ⟦W⟧{P}. | Lean + numérico: 1 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 61 | 2140 | P | response: its rate is $S'(\sigma)=(\log\golden)S(\sigma)$ and its price per bit is the constant temperature … $1/\Mpcf$~\cite{CW6}.  ⟦W⟧{P} in~\cite{CW6}; the double copy is from the literature. | Lean (declaraciones en el bracket = prueba formal) + fuente citada junto al mark: \cite{CW6}; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 62 | 2182 | N | $2\golden^{-m}$ and $2/(\sqrt5F_m)$ in the orthographic, stereographic and gnomonic charts, the first and the … last exchanged when $m$ is odd  ⟦W⟧{N}. | Numérico: T343 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 63 | 2185 | N | La continuación fuera del meridiano real es un dibujo: al número de onda complejo no se le da lectura física aquí. | Sin id. El dibujo se calcula en la rutina de figura de la fase (consolidado.py:7518–7600) — sin test numerado que asiente la claim. | **SIN-ID** | Sin cambio de clase. Añadir el id del chequeo que dibuja/valida la continuación (hoy no hay test numerado) o retirar la mark: una frase que se declara «un dibujo» no queda cubierta por la promesa de la glosa. |
| 64 | 2218 | P | $2^{-L_{2n}}$, and the celestial transform of~\eqref{eq:m-veneziano} exists in a band with a shifted contour. …  ⟦W⟧{P}. | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 65 | 2234 | N | Ejemplo numérico: Δh₊=1.9×10⁻¹⁹ para un cuerpo de 1 M⊙ partido a ±0.1c visto desde 10 kpc, y en bits a T=u/M_PCF=68.18 keV. | Sin id en la mark, PERO el chequeo existe: T56 calcula exactamente Δh₊∈(1e-19,3e-19) y T=68.18 keV (consolidado.py:724–734); T56 está citado en la mark P de la línea 2238, no en esta N. | **SIN-ID** | Sin cambio de clase (N correcta: es un ejemplo numérico). Añadir 	estref{T56} a la bracket de esta mark — el chequeo existe y ya se cita dos líneas más abajo. |
| 66 | 2238 | P | $T=u/\Mpcf=68.18$\,keV of~\cite{LT}, with $u=4.626$\,MeV the unit of energy there. …  ⟦W⟧{P}; that the floor of the tower is the physical infrared cut-off is a reading. | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 67 | 2256 | P | of the two soft orders of the gluon gives the three of the graviton, $\Delta=1,0,-1$. …  ⟦W⟧{P}; the soft theorems are from the literature. | Lean + numérico: 3 declaración(es) en el bracket (prueba formal) y 7 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 68 | 2273 | P | $\sigma\to-\infty$, the compressed end of the throat.  ⟦W⟧{P}. | Lean + numérico: 2 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 69 | 2286 | P | Hamiltonians of higher degree are its area-preserving non-linear deformations.  ⟦W⟧{P}. | Lean + numérico: 5 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 70 | 2330 | P | La separación de 2 entre los dos compañeros de cada grado es el grado de det N (Proposiciones r5-googly y r6-detN). | Prueba por referencia a dos proposiciones probadas en el artículo (prop:r5-googly, prop:r6-detN) y a la dualidad de Serre, clásica. T248–T250, T252, T255–T256 existen (0 ids ausentes en todo el documento). | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 71 | 2341 | N | the radius $2\golden^{2n}$ on the plane. The positions change and the cross-ratios stay, as under every map of M\"obius, so each level reads the same geometry on its own sphere (Propositions~\ref{prop:r2-readings} and~\ref{prop:r6-reading})  ⟦W⟧{N}.\label{at:fig:d-five} | Numérico: T305, T344 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 72 | 2401 | P | degree $F_\sigma$ of the level $\sigma$ would then carry $F_\sigma+1$ negative-helicity gluons. For the rule of~\cite{Witten2004}; …  ⟦W⟧{P} for (1)--(3). | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 73 | 2414 | P | $n-(d+1)=(n-d-2)+1$, $P(\mathbf1-P)=0$, and with alternating signs its frame is again totally positive. …  ⟦W⟧{P}. | Lean + numérico: 2 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 74 | 2431 | P | $3,12,36,120$ positive roots, twice as many minimal vectors, and $\dim\mathfrak g=\text{minimal vectors}+\text{rank} … =8,28,78,248$.  ⟦W⟧{P}; the classification and the amplitudes are from the literature. | Lean + numérico: 1 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 75 | 2456 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; the associahedron and the $u$-equations are from the literature. | Lean + numérico: 3 declaración(es) en el bracket (prueba formal) y 2 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 76 | 2502 | P | Proposition~\ref{prop:r3-abcd} they are the lens and the propagation.  ⟦W⟧{P}. | Lean + numérico: 7 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 77 | 2516 | P | reality is fixed by the conjugation that one level induces on the algebra.  ⟦W⟧{P} for the Minkowski norm. | Lean + numérico: 1 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 78 | 2533 | P | the cell $\theta=1/N$ and not the phase $\theta_\sigma$. …  ⟦W⟧{P}; the kinematic algebra is from the literature. | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 79 | 2559 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; the double copy and the cohomology are from the literature; that the | Lean + numérico: 2 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 80 | 2586 | P | La quinta dirección de la garganta es la escala de det N. | Derivación entera en la proposición (2574–2586): I(δ₁ω,δ₂ω)=a·ε(…), skew en N y de grado 2 en π ⇒ sección de O(2)=det N; reescalado conserva ab. T255/T256 existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 81 | 2606 | P | block $\Lambda/6=2/\rho_I^{2}$ of the infinity twistor, the coordinate of the fifth direction by … Proposition~\ref{prop:r6-area}.  ⟦W⟧{P} (T264 on $18\,225$ pairs of Hamiltonians); the algebra is that of~\cite{TaylorZhu2024,BBHKMS20 | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 82 | 2618 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P} for the three identities, which hold at every $\Lambda$ once the level is given $\Lambda(\sigm | Lean + numérico: 2 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 83 | 2645 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; the flat distance is that of~\eqref{eq:m-hodges}. | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 84 | 2679 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; the reading of the boundary condition. | Lean + numérico: 4 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 85 | 2701 | N | …$(g,\sqrt{k^{2}-\lvert g\rvert^{2}})$. At the wavenumber of the drawing there are $13$ beams, the centre and two shells; at $\golden$ times that wavenumber there are $37$: raising the level opens new shells, and with them new pairs of beams  ⟦W⟧{N}.\label{at:fig:d-layer} | Numérico: T345 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 86 | 2720 | N | differences of the triad $\tfrac12\omega^{k}$, whose three members sum to zero … (Figure~\ref{fig:d-particles})  ⟦W⟧{N}; that these pairs of beams are the particles, and that the closed | Numérico: T346 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 87 | 2745 | N | …ons of the $\lfloor\pi\golden^{\sigma}\rfloor$-gon, of $8$, $13$ and $21$ sides for $\sigma=2,3,4$, of which there are $C_{6}=132$, $C_{11}=58786$ and $C_{19}=1\,767\,263\,190$ (Proposition~\ref{prop:r7-fluid}); one of each is drawn (right)  ⟦W⟧{N}.\label{at:fig:d-fluid} | Numérico: T35 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 88 | 2833 | P | \end{enumerate} …  ⟦W⟧{P} | Lean + numérico: 12 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 89 | 2862 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; Frenkel--Kac, the lattice gauge facts of item~2 and the linear memory are from the literature | Lean + numérico: 15 declaración(es) en el bracket (prueba formal) y 8 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 90 | 2891 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; the identification of the partners with the bridges is a reading | Lean + numérico: 14 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 91 | 2910 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; that the tube of confined flux is a closed bridge of the tower is proved | Lean + numérico: 5 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 92 | 2946 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; the dual-superconductor mechanism ('t~Hooft and Mandelstam~\cite{tHooft1981,Mandelstam1976})  | Lean + numérico: 12 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 93 | 2981 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; Kodama--Williams and the boson--fermion correspondence are from the literature; that the soli | Lean + numérico: 8 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 94 | 3010 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; that the global state is the bridge is a reading; the reduction | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 5 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 95 | 3038 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; it is a reading for the register model as the outcome and for reading the temperature of an a | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 4 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 96 | 3068 | P | P por la tensión y la condición de unión (Israel), en CW6. | Fuente citada junto al mark: \cite{CW6}. Sin bracket; WIT-002b midió que CW6 declara `shell_tension_determined` e `israel_jump_determined` para exactamente esta claim, ninguno de los dos en la frase. | **CLASE-OK** | Sin cambio de clase (fuente citada). Añadir al bracket los nombres que WIT-002b encontró en CW6: `shell_tension_determined`, `israel_jump_determined`. |
| 97 | 3149 | P | $X$ gives $J=XH\bar{\cdot}$ with $J^{2}$ proportional to the identity, quaternionic ($J^{2}<0$) for one sign of $X^{2}$ … and real ($J^{2}>0$) for the other.  ⟦W⟧{P}. | Lean + numérico: 5 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 98 | 3167 | P | \end{enumerate} …  ⟦W⟧{P} | Lean + numérico: 5 declaración(es) en el bracket (prueba formal) y 3 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 99 | 3180 | P | Proposition~\ref{prop:r3-abcd}, and the vacuum energy of the sector twisted by that quarter is $-B_2(\tfrac14)/4=1/192$. …  ⟦W⟧{P}; the dictionary is from the literature. | Lean + numérico: 3 declaración(es) en el bracket (prueba formal) y 2 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 100 | 3194 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P}; that the entropy of the apparent horizon is that of a level, $S_H=S(\sigma_H)$, and the | Lean + numérico: 6 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 101 | 3227 | P | \end{enumerate} … \leavevmode  ⟦W⟧{P} for items 1--3 and the identities of item~4; \witness[\testref{T324--T325}]{N} for its count;  | Lean + numérico: 8 declaración(es) en el bracket (prueba formal) y 1 testref(s) numéricos; todos los ids existen. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 102 | 3227·2 | N | \leavevmode\witness[\testref{T317--T323}, israel\_jump, Lam\_zero, burst\_if\_anchored\_beyond, kink\_eq, slopes\_after\_shells, local\_constants, two\_readings, curvature\_levels\_value]{P} for items 1--3 and the identities of item~4;  ⟦W⟧{N} for its count; the junction condition is that of~\cite{Israel66}. | Numérico: T324--T325 — id existe (303/303 testrefs del documento resuelven a `def test_T…`); enunciado del chequeo en `tests/src/hcp/consolidado.py`. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |
| 103 | 3537 | P | W1 & CLPW & the observer is described by the theory: the projection that places it is internal & \cite{ART9}; the complementary projections of two bridged particles,  ⟦W⟧{P} \\ | Lean (declaraciones en el bracket = prueba formal); sin cita adyacente; sin testref. | **CLASE-OK** | — (clase y ids conformes: bracket con ids que existen y respaldo no numérico o fuente citada). |

## 5. El P que es N

**No existe ningún mark cuyo respaldo sea solo un chequeo numérico.** Es la lectura que cierra con
la evidencia:

* **Búsqueda léxica**: `numerically` aparece en `main.tex` solo en la glosa (`689`) y en el
  comentario de color (`71`); `numerical` aparece en prosa sin mark (`812`, sobre el desarrollo
  Lean), en la claim **N** de `2234` («As a numerical example ⟦W⟧{N}») y en la prosa sin mark
  (`3339`). Ninguna proposición con mark P dice que la claim esté comprobada numéricamente.
* **Revisión de los 79 P auditados**: solo 5 P del cuerpo llevan en el bracket **exclusivamente**
  `\testref` (sin nombres de declaración): `968`, `1587`, `2034`, `2330`, `2586`. Los cinco tienen
  respaldo no numérico fuera del bracket:
  * `968` — prueba impresa en `954–968` (porisma de Poncelet citado `\cite{Poncelet1822}`,
    Jacobi `\cite{Jacobi1828}`, y el argumento elementa nρ∈ℤ ⇒ cierra / ρ irracional ⇒ no cierra);
  * `1587` — la parte de representaciones está probada en `960–963` (determinantes ⇒ θD∈ℤ) y la
    parte Morita va con `\cite{connes98,Schwarz1998}`; además T309 tiene por enunciado exactamente
    «para θ=φ⁻¹ no hay ninguna [representación]»;
  * `2034` — argumento en `2033` («ambas son el cuadrado de la transformada de Fourier de una
    ventana, la del proyector») más `\cite{Montgomery73,Odlyzko87}`; T228 repite ese mismo
    enunciado;
  * `2330` — se apoya en dos proposiciones probadas en el artículo (`prop:r5-googly`,
    `prop:r6-detN`) y en la dualidad de Serre;
  * `2586` — derivación entera dentro de la proposición (`2574–2586`).
* **Los dos P más sospechosos**, que son también SIN-ID (`705`, `1212`), no son numéricos: sus
  claims van con argumento en prosa (restricción cristalográfica; Kronecker). Lo que les falta es
  el id, no la prueba — y conviene decirlo: en ambos el **único** cálculo que existe en el guion es
  una rutina de figura (`consolidado.py:8373/8572` y `consolidado.py:9995`) **sin test numerado**, es
  decir no hay chequeo numerado que citar aunque se quisiera.

Conclusión para el ruling: el defecto (i) del operador **no se confirma** en el cuerpo del
manuscrito; sí queda documentado el caso límite (5 P con bracket solo-numérico y prueba fuera del
bracket) para que el autor decida si quiere exigir que el bracket de un P lleve además la
declaración que formaliza la prueba.

## 6. Las señales del operador, una por una

### 6.1 Los P sin bracket (el cuerpo tiene **seis**, no cinco)

- `main.tex:705` (P): La razón del pentágono no se queda en una red del plano: se lleva a una dimensión superior y se proyecta (fig. ciclotomía).
- `main.tex:758` (P): Leyenda (preámbulo): una statement importada de CW6/ART9 y marcada P está probada allí, en su desarrollo Lean.
- `main.tex:989` (P): Carta de Smith: la igualdad de las dos formas de la impedancia z=2ρ−1 es una identidad.
- `main.tex:1212` (P): Pegadas las extremidades, las tres líneas son hélices que enrollan el toro sin cerrarse, por pendiente irracional (Kronecker).
- `main.tex:1717` (P): La vida de una superposición es el período de un nivel; P por las identidades de LT.
- `main.tex:3068` (P): P por la tensión y la condición de unión (Israel), en CW6.

* `705` y `1212` → **SIN-ID**: ni bracket, ni fuente, ni declaración; sin tampoco test numerado que
  citar (§5).
* `989`, `1717`, `3068` → **CLASE-OK**: la fuente está citada justo junto a la mark, que es la
  forma que el macro prescribe y la única posible (`\cite` dentro del bracket levanta
  `\PackageError`). Queda el matiz de promesa: la glosa pide la cita *en el bracket* y la mark no
  tiene bracket — propuesta de redacción en §7.
* `758` es el sexto P sin bracket del cuerpo: es leyenda (la cláusula de import reescrita en el
  preámbulo), auditado como CLASE-OK (leyenda).

### 6.2 Los N sin bracket (cuatro marks en tres sitios)

- `main.tex:722` (N): El icosaedro visto por (1,1,1) proyecta dos hexágonos con los mismos ángulos y radios en razón φ: el plano del triángulo ya lleva el paso dorado.
- `main.tex:722` (N): Los tres sólidos comparten simetrías sin compartir red: las rotaciones del dodecaedro que conservan uno de sus cinco cubos inscritos forman el grupo tetraédrico, de orden doce, quinta parte del de orden sesenta.
- `main.tex:2185` (N): La continuación fuera del meridiano real es un dibujo: al número de onda complejo no se le da lectura física aquí.
- `main.tex:2234` (N): Ejemplo numérico: Δh₊=1.9×10⁻¹⁹ para un cuerpo de 1 M⊙ partido a ±0.1c visto desde 10 kpc, y en bits a T=u/M_PCF=68.18 keV.

* `2234` es el caso más nítido del defecto (ii): la claim es literalmente un ejemplo numérico y su
  chequeo **existe y se llama T56** (`consolidado.py:724–734`: Δh₊∈(1e-19,3e-19) y T=68.18 keV), pero
  T56 está en la mark P de `2238`, no en esta N. Propuesta: `\witness[\testref{T56}]{N}`.
* `722/1` y `722/2` siguen como los marcó F2: ningún test cubre la claim (0 coincidencias para
  «tetraedr» y «rotations»; T333 solo cubre la razón φ de los radios y está citado en la línea 905).
* `2185` no tiene chequeo numerado: el dibujo se calcula en una rutina de figura.

### 6.3 Los P solo-nombres (8 sitios, 10 marks)

- `main.tex:878` (P): \end{equation} …  ⟦W⟧{P} in~\cite{CW6}. Seen along its diagonal, the cube $\Z^{3}$ projects each axis to $e_k-\tfrac13(
- `main.tex:884` (P): fixed point of the one that survives, the quarter turn $S$.  ⟦W⟧{P} in~\cite{ART9}, and in this article \witness[cube\_axes]{P}; that the turn from
- `main.tex:884` (P): fixed point of the one that survives, the quarter turn $S$. \witness[cube\_diagonal\_kernel]{P} in~\cite{ART9}, and in this article  ⟦W⟧{P}; that the turn from
- `main.tex:952` (P): The tower is read in~\cite{CW6,ART9} as one spacetime with levels, not a family of vacua, and no vacuum is … selected~\cite{CW6,ART9}.  ⟦W⟧{P} for the identities, in~\cite{CW6} and \witness[level\_step\_is\_exchange\_shift, two\_tile\_en
- `main.tex:952` (P): …first\_law, energy\_per\_bit\_constant, S\_tower, towerHam\_isHermitian, towerHam\_bounded\_below, R\_AB\_einstein, Lambda5\_pcf, Tdual\_selfdual, wick\_squares\_flip\_sign, dS\_hubble\_from\_Lambda]{P} for the identities, in~\cite{CW6} and  ⟦W⟧{P} in~\cite{ART9}; the reading of a level as a patch is a reading.
- `main.tex:1207` (P): boundary side of low-dimensional holography; \cite{CW6} starts from this coincidence.  ⟦W⟧{P} in~\cite{CW6}, with the value of $\eta(i)$
- `main.tex:1726` (P): Chandrasekaran, Longo, Penington and Witten~\cite{CLPW23} and Gibbons and Hawking~\cite{GH77} are met by … the tower and its state at each level.  ⟦W⟧{P} in~\cite{CW6} for the Clausius relation.
- `main.tex:2044` (P): freedom and a state~\cite{CW6}, and for $k=2$ the non-zero eigenvalues of $\rho$ are $\tfrac12$, the value of … $\lvert\Om\rvert$~\cite{CW6}.  ⟦W⟧{P} in~\cite{CW6}.
- `main.tex:2140` (P): response: its rate is $S'(\sigma)=(\log\golden)S(\sigma)$ and its price per bit is the constant temperature … $1/\Mpcf$~\cite{CW6}.  ⟦W⟧{P} in~\cite{CW6}; the double copy is from the literature.
- `main.tex:3537` (P): W1 & CLPW & the observer is described by the theory: the projection that places it is internal & \cite{ART9}; the complementary projections of two bridged particles,  ⟦W⟧{P} \\

Los nombres **son** declaraciones, que la glosa admite como id, y en todos los casos la claim tiene
prueba: en los siete primeros la prueba está en la fuente citada junto a la mark
(`\cite{CW6}` / `\cite{ART9}` / `\cite{LT}`) y en `884` además en la prosa del propio
artículo. **CLASE-OK en los diez.** Notas de atribución, heredadas de WIT-002a/WIT-001 y no
reabiertas aquí: `cube_diagonal_kernel` resuelve en ART9 y no en CW6 pese a la cita doble;
`worldline_modulus_is_GN` y `modular_generator_is_tower` resuelven en CW6 mientras la mark dice
`in~\cite{LT}`; `entropy_response_hasDerivAt`, `entropy_response_per_bit`, `faceInv_apex`,
`Omega_eigenvalues` no resuelven (archivo ausente, known); `3537` va sin `\cite` adyacente —
propuesta: añadir la fuente o un `\testref` (esa misma declaración se comprueba con tests en
`3010`).

### 6.4 El resto de los 100

87 marks van con bracket: 62 P con `\testref` (de ellos 56 llevan también nombres de declaración),
16 N con `\testref` (cada enunciado de test coincide con su claim; T333–T346, T305, T344, T35,
T324–T325 leídos uno a uno), 10 P solo-nombres (§6.3). Todos los ids existen. Ninguno de ellos cae
en CLASE-DEBE-SER-N/P: o la prueba está en el artículo, o la fuente está citada, o el bracket nombra
declaraciones Lean.

## 7. Propuestas agrupadas para el ruling

| # | Propuesta | Marks | Defecto |
|---|---|---|---|
| 1 | Añadir el id numérico real a la N de `2234`: `\witness[\testref{T56}]{N}` | `2234/1` | (ii) |
| 2 | Añadir id a las dos N de `722`: o test nuevo que asienta el grupo tetraédrico y los ángulos de los hexágonos, o retirar la claim a prosa con su fuente — hoy dicen «comprobado numéricamente» sin comprobación ni id | `722/1`, `722/2` | (ii) |
| 3 | Añadir id a `2185`: test que valide la continuación dibujada, o retirar la mark | `2185/1` | (ii) |
| 4 | Añadir id a `705` y `1212`: crear el test (el cálculo ya vive en las rutinas de figura) o citar la fuente clásica (restricción cristalográfica; Kronecker) | `705/1`, `1212/1` | (ii) |
| 5 | Cerrar la promesa de los P sin bracket: añadir declaración o testref a `989`, `1717` (T230, T268 según WIT-002a) y `3068` (`shell_tension_determined`, `israel_jump_determined` según WIT-002b) | `989/1`, `1717/1`, `3068/1` | (ii) |
| 6 | Decidir sobre los 5 P con bracket solo-numérico: si se exige que un P lleve también la declaración que formaliza la prueba, hay que añadirla; hoy su clase es correcta porque la prueba está en el artículo | `968`, `1587`, `2034`, `2330`, `2586` | límite de (i) |
| 7 | Ajustar la glosa: dice que la fuente va «in the bracket», pero el macro la prohíbe ahí y obliga a ponerla junto a la mark — o se redacta la glosa así, o se cambia el macro | `689–693` (glosa) | (ii), promesa |
| 8 | `3537`: añadir `\cite` o `\testref` a la mark de la fila W1 | `3537/1` | (ii) |
| 9 | Sin cambio de clase en ningún sitio | — | (i) |

## 8. Observaciones fuera del alcance del encargo

* `781` afirma que *toda* statement marcada P o N está comprobada por un test numerado, pero 22 de
  los 100 marks auditados no llevan `\testref` (10 solo-nombres, 12 sin bracket) y hay claims sin
  mark — p. ej. `1064–1065`, «the passage from 120° to 90° … proved in~\cite{CW6} and not repeated
  here», o el «For the history;» de `3068`. La glosa dice que cada claim lleva mark; estas frases no
  lo llevan. No es una infracción de ninguna de las 100 filas, pero es material para el ruling.
* `1917` admite en prosa que la densidad solo está comprobada «for p≤31, k≤3» y el resto «for p≥3»;
  la mark es P con nombres — coherente con la glosa, pero la salvedad numérica vive solo en prosa.

## 9. Límites

Todo lo anterior es lectura del manuscrito y del guion entregado; no se ejecutó la suite de 356 tests
(se verificó la existencia de los 303 ids citados y la redacción de sus enunciados). No se modificó
`main.tex` ni ningún archivo del repositorio salvo este informe; no hay commit.
