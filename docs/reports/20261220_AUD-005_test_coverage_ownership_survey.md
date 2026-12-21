# AUD-005 — Survey de cobertura y ownership de la suite (356 tests)

| Campo | Valor |
|---|---|
| **id** | `AUD-005` |
| **title** | Clasificación, cobertura y provenance de `tests/test_*.py` (T1–T348, R1–R8) |
| **status** | informe de solo lectura — ningún archivo del repositorio fue modificado salvo este |
| **date** | 2026-12-20 |
| **version** | 1.0 |
| **repository** | `09-hcp` (NTFS, leído con `core.fileMode=false`; sin commit) |

**Scope.** Respuesta a Victor (operador), que reporta ver «muchos tests
vacíos, sin nada» y pregunta si vienen así de la entrega. Tres entregables:
(1) clasificación AST test por test, (2) cobertura de los T-id citados en
`main.tex` contra los tests que existen, (3) provenance de los wrappers con
citas literales. Este informe no toca `main.tex`, `tests/` ni nada más.

## Resumen ejecutivo

1. **No hay ni un test vacío real**: los 356 tests contienen al menos un
   `assert` ejecutable; 0 pasarían trivialmente.
2. **327 son wrappers-del-guion por diseño** (`assert value("T###"),
   statement("T###")`) y **29 son sustantivos** (recomputan el número desde
   primera principios: `math.isclose`, listas literales, `pytest`-free pero
   con tolerancia propia) — todos los sustantivos están en los tres módulos
   nuevos (`test_sprint148`, `test_sprint149`, `test_estaciones`).
3. **Cobertura**: 317 T-id citados en `main.tex` por los patrones pedidos,
   317 con test (huecos = 0); 31 ids con test nunca citados en ese patrón,
   de los cuales 22 no aparecen siquiera como token en el manuscrito.
4. **Provenance**: el wrapper es el diseño documentado (docstring de
   `harness.py`, reglas de `tests/README.md`, informe `TST-001`); el
   booleano lo computa el guion entregado `reproduce_hcp_v1.py`, no el test.
5. Los «vacíos» que ve Victor son la *apariencia* de un wrapper de una
   línea; la aserción es real y falla si la comprobación entregada falla.

## 1. Clasificación (AST sobre `def test_*` de `tests/test_*.py`)

**Método.** Parseo con `ast` de los 50 módulos `tests/test_*.py`. Para cada
`def test_*` se leen sus `assert` (propios y los de los helpers del mismo
módulo que invoca, transitivamente: `_T###`, `_enunciado`, `_line`, …).
Categorías:

- **(a) VACIO-Real** — ningún `assert` se ejecuta en el test: pasaría
  trivialmente. *Resultado: ninguno.*
- **(b) WRAPPER-SOLO** — todos sus `assert` son del patrón de la entrega:
  `value(...)`/`statement(...)`, pertenencias de cadena a `_tex()`/`_log()`/
  `_enunciado()` y guardas de lookup (`len(hits) == 1`). Sin cómputo numérico
  propio.
- **(c) SUSTANTIVO** — al menos un `assert` que compara números o recomputa
  el resultado (`math.isclose`, `abs(x−y) < tol`, listas/tuplas literales,
  matrices `np`), además de o en lugar del wrapper.

**Conteos:**

| categoría | tests | % |
|---|---:|---:|
| (a) VACIO-Real | 0 | 0.0 % |
| (b) WRAPPER-SOLO | 327 | 91.9 % |
| (c) SUSTANTIVO | 29 | 8.1 % |
| **total** | **356** | **100 %** |

Verificado contra el recolector real: `uv run pytest tests/
--collect-only -q` → `356 tests collected in 1.16s`.

**VACIO-Real (lista explícita):** *ninguno* — 0 archivos:línea. Todo test
tiene al menos un `assert` propio (mínimo 1, verificado por AST: no existe
ningún `test_*` con `own_asserts == 0`).

**Desglose por archivo/sprint:**

| archivo | sprint / rango | tests | vacíos | wrappers | sustantivos | citados (patrón) | huérfanos |
|---|---|---:|---:|---:|---:|---:|---:|
| `test_estaciones.py` | estaciones (T333–T348) | 16 | 0 | 1 | 15 | 16 | 0 |
| `test_retro60.py` | retro60 (R1–R8) | 8 | 0 | 8 | 0 | 0 | 8 |
| `test_sprint103.py` | sprint103 | 1 | 0 | 1 | 0 | 1 | 0 |
| `test_sprint105.py` | sprint105 | 4 | 0 | 4 | 0 | 4 | 0 |
| `test_sprint111.py` | sprint111 | 1 | 0 | 1 | 0 | 1 | 0 |
| `test_sprint113.py` | sprint113 | 1 | 0 | 1 | 0 | 0 | 1 |
| `test_sprint115.py` | sprint115 | 1 | 0 | 1 | 0 | 1 | 0 |
| `test_sprint124.py` | sprint124 | 5 | 0 | 5 | 0 | 3 | 2 |
| `test_sprint128.py` | sprint128 | 2 | 0 | 2 | 0 | 2 | 0 |
| `test_sprint130.py` | sprint130 | 2 | 0 | 2 | 0 | 2 | 0 |
| `test_sprint131.py` | sprint131 | 2 | 0 | 2 | 0 | 2 | 0 |
| `test_sprint148.py` | sprint148 | 20 | 0 | 7 | 13 | 20 | 0 |
| `test_sprint149.py` | sprint149 (T332 + figuras) | 1 | 0 | 0 | 1 | 1 | 0 |
| `test_sprint57.py` | sprint57 | 18 | 0 | 18 | 0 | 18 | 0 |
| `test_sprint58.py` | sprint58 | 11 | 0 | 11 | 0 | 11 | 0 |
| `test_sprint59.py` | sprint59 | 8 | 0 | 8 | 0 | 7 | 1 |
| `test_sprint60.py` | sprint60 | 6 | 0 | 6 | 0 | 6 | 0 |
| `test_sprint62.py` | sprint62 | 7 | 0 | 7 | 0 | 7 | 0 |
| `test_sprint63.py` | sprint63 | 7 | 0 | 7 | 0 | 7 | 0 |
| `test_sprint63b.py` | sprint63 | 2 | 0 | 2 | 0 | 2 | 0 |
| `test_sprint64.py` | sprint64 | 9 | 0 | 9 | 0 | 9 | 0 |
| `test_sprint65.py` | sprint65 | 12 | 0 | 12 | 0 | 12 | 0 |
| `test_sprint66.py` | sprint66 | 15 | 0 | 15 | 0 | 15 | 0 |
| `test_sprint66b.py` | sprint66 | 8 | 0 | 8 | 0 | 8 | 0 |
| `test_sprint66c.py` | sprint66 | 7 | 0 | 7 | 0 | 7 | 0 |
| `test_sprint67.py` | sprint67 | 13 | 0 | 13 | 0 | 13 | 0 |
| `test_sprint68.py` | sprint68 | 10 | 0 | 10 | 0 | 10 | 0 |
| `test_sprint69.py` | sprint69 | 5 | 0 | 5 | 0 | 5 | 0 |
| `test_sprint70.py` | sprint70 | 8 | 0 | 8 | 0 | 0 | 8 |
| `test_sprint71.py` | sprint71 | 12 | 0 | 12 | 0 | 12 | 0 |
| `test_sprint72.py` | sprint72 | 21 | 0 | 21 | 0 | 21 | 0 |
| `test_sprint73.py` | sprint73 | 10 | 0 | 10 | 0 | 0 | 10 |
| `test_sprint74.py` | sprint74 | 9 | 0 | 9 | 0 | 9 | 0 |
| `test_sprint75.py` | sprint75 | 7 | 0 | 7 | 0 | 7 | 0 |
| `test_sprint76.py` | sprint76 | 9 | 0 | 9 | 0 | 9 | 0 |
| `test_sprint77.py` | sprint77 | 8 | 0 | 8 | 0 | 0 | 8 |
| `test_sprint78.py` | sprint78 | 8 | 0 | 8 | 0 | 8 | 0 |
| `test_sprint80.py` | sprint80 | 14 | 0 | 14 | 0 | 14 | 0 |
| `test_sprint81.py` | sprint81 | 8 | 0 | 8 | 0 | 8 | 0 |
| `test_sprint82.py` | sprint82 | 7 | 0 | 7 | 0 | 7 | 0 |
| `test_sprint83.py` | sprint83 | 4 | 0 | 4 | 0 | 4 | 0 |
| `test_sprint84.py` | sprint84 | 2 | 0 | 2 | 0 | 2 | 0 |
| `test_sprint85.py` | sprint85 | 1 | 0 | 1 | 0 | 0 | 1 |
| `test_sprint86.py` | sprint86 | 4 | 0 | 4 | 0 | 4 | 0 |
| `test_sprint87.py` | sprint87 | 5 | 0 | 5 | 0 | 5 | 0 |
| `test_sprint88.py` | sprint88 | 5 | 0 | 5 | 0 | 5 | 0 |
| `test_sprint90.py` | sprint90 | 7 | 0 | 7 | 0 | 7 | 0 |
| `test_sprint92.py` | sprint92 | 2 | 0 | 2 | 0 | 2 | 0 |
| `test_sprint94.py` | sprint94 | 1 | 0 | 1 | 0 | 1 | 0 |
| `test_sprint97.py` | sprint97 | 2 | 0 | 2 | 0 | 2 | 0 |
| **total (50 archivos)** | — | **356** | **0** | **327** | **29** | **317** | **39** |

(Los 39 huérfanos de esta tabla = 31 T-id + los 8 R-id de `test_retro60.py`;
R1–R8 no se citan con estos patrones — ver §2.)

**Los 29 SUSTANTIVOS (archivo:línea → test):**

- `tests/test_estaciones.py:244` `test_T333`
- `tests/test_estaciones.py:249` `test_T334`
- `tests/test_estaciones.py:254` `test_T335`
- `tests/test_estaciones.py:259` `test_T336`
- `tests/test_estaciones.py:264` `test_T337`
- `tests/test_estaciones.py:269` `test_T338`
- `tests/test_estaciones.py:283` `test_T339`
- `tests/test_estaciones.py:294` `test_T341`
- `tests/test_estaciones.py:299` `test_T342`
- `tests/test_estaciones.py:304` `test_T343`
- `tests/test_estaciones.py:309` `test_T344`
- `tests/test_estaciones.py:320` `test_T345`
- `tests/test_estaciones.py:325` `test_T346`
- `tests/test_estaciones.py:332` `test_T347`
- `tests/test_estaciones.py:337` `test_T348`
- `tests/test_sprint148.py:207` `test_T316`
- `tests/test_sprint148.py:212` `test_T317`
- `tests/test_sprint148.py:219` `test_T318`
- `tests/test_sprint148.py:224` `test_T319`
- `tests/test_sprint148.py:229` `test_T320`
- `tests/test_sprint148.py:234` `test_T321`
- `tests/test_sprint148.py:240` `test_T322`
- `tests/test_sprint148.py:245` `test_T323`
- `tests/test_sprint148.py:250` `test_T324`
- `tests/test_sprint148.py:255` `test_T325`
- `tests/test_sprint148.py:265` `test_T327`
- `tests/test_sprint148.py:280` `test_T330`
- `tests/test_sprint148.py:285` `test_T331`
- `tests/test_sprint149.py:39` `test_T332`

Los 327 wrappers son, literalmente, una línea cada uno:

```python
def test_T147():
    """T147 — sprint71 (...)."""
    assert value("T147"), statement("T147")
```

El `assert` no está vacío: `value("T147")` es el booleano que el guion
entregado computó para esa comprobación (con su tolerancia adentro) y
`statement("T147")` es el mensaje de fallo.

## 2. Coverage — T-id citados en `main.tex` vs tests que existen

**Patrones buscados en `main.tex`** (324 499 bytes, 3 668 líneas):

- `(test T###)` / `(tests T###, T###, …)` — paréntesis, mayúsculas
  indiferentes, con saltos de línea, con rangos `T215--T222` expandidos y
  con listas `T295 and T307`; **46 coincidencias**.
- `\testref{T###}` / `\testref{T1--T5}` (rangos expandidos, listas por
  coma) — **219 coincidencias**.
- Complemento (reportado aparte, no cuenta como «citado por patrón»):
  menciones en prosa sin paréntesis — «the tests T215--T222»,
  «One test, T266» — **3 coincidencias / 9 ids**.

**Resumen numérico:**

| métrica | valor |
|---|---:|
| T-id citados (patrones pedidos) | **317** |
| … con test en `tests/test_*.py` | **317 (100 %)** |
| … clasificados WRAPPER-SOLO | **288** |
| … clasificados SUSTANTIVO | **29** |
| … clasificados VACIO-Real | **0** |
| **huecos** (citados sin test) | **0** — lista vacía |
| huérfanos (test existente, nunca citado por patrón) | **31** |
| … de ellos, citados en prosa sin paréntesis (T215–T222, T266) | 9 |
| … sin ninguna cita (jamás aparecen como token en `main.tex`) | **22** |
| R1–R8 citados por patrón | 0 (T266 enumera solo T, comportamiento entregado) |

**Huecos (citados sin test): ninguno.** Todo id citado tiene su
`def test_T###`; coincide con T266, que contra `main.tex` integrado devuelve
`sin ubicar: []` (`tests/README.md`, sección «How a T-number stays
resolvable»).

**Huérfanos estrictos (31) — dueño (sprint/archivo):**

- `test_sprint59.py` → T36
- `test_sprint70.py` → T139, T140, T141, T142, T143, T144, T145, T146
- `test_sprint73.py` → T180, T181, T182, T183, T184, T185, T186, T187, T188, T189
- `test_sprint77.py` → T215, T216, T217, T218, T219, T220, T221, T222 *(citados en prosa, no por paréntesis)*
- `test_sprint85.py` → T266 *(citados en prosa, no por paréntesis)*
- `test_sprint113.py` → T299
- `test_sprint124.py` → T302, T303

**Los 22 sin ninguna cita en `main.tex`** (existen y corren, pero el
manuscrito no los nombra en ningún sitio — hallazgo de cobertura, no de
provenance):

```
T36, T139, T140, T141, T142, T143, T144, T145, T146, T180, T181
T182, T183, T184, T185, T186, T187, T188, T189, T299, T302, T303
```
Por dueño — `test_sprint59.py`: T36; `test_sprint70.py`: T139, T140, T141, T142, T143, T144, T145, T146; `test_sprint73.py`: T180, T181, T182, T183, T184, T185, T186, T187, T188, T189; `test_sprint113.py`: T299; `test_sprint124.py`: T302, T303.

Coinciden con las *diferidas* que `TST-001` ya registró («its twenty
*diferidas* (T36, T139–T146, T180–T189, T263)») más tres comprobaciones de
figura (T299, T302, T303). T263, que estaba en esa lista, ya está citado
hoy.

**Corrobación:** la corrida entregada impresa por el propio guion
(`tests/README.md`) dice `comprobaciones en el consolidado: 347; citadas en
el artículo: 317`. Este conteo independiente da exactamente **317** citados
y **0** huecos: los dos métodos concuerdan.

## 3. Provenance — ¿los wrappers vienen del diseño de la entrega?

**Veredicto: SÍ — «wrapper by design». Y no hay un solo «vacío real» que
reportar como hallazgo de provenance.** Evidencia literal, en cuatro fuentes:

### 3.1 `tests/src/hcp/harness.py` — el contrato, en su docstring (líneas 1–8)

```
"""The lookups a test uses over one canonical run (no asserts, no prints).

The suite asserts values, never stdout: ``value(token)`` is the boolean
the delivered check computed, with the delivered tolerance inside it,
and ``statement(token)`` is the check's own enunciado, used as the
assertion's failure message.  Nothing here decides whether a check
passes — that is the test's job, one assertion per T-number.
"""
```

Y sus firmas (líneas 28–44): `value()` → *«The computed value of check
``token`` (its delivered truth value)»*; `statement()` → *«The enunciado of
check ``token``, as the delivered key writes it»*. Si el token no existe,
`value()` lanza `KeyError("… the suite and the delivered script disagree")`:
un wrapper nunca pasa en silencio ante un check ausente.

### 3.2 `reproduce_hcp_v1.py` — cómo calcula `RESULTADOS`

El guion entregado (781 946 bytes, 11 079 líneas) define cada
comprobación **con su enunciado y su valor booleano** en el mismo sitio:

- **línea 21**: `RESULTADOS = {}`
- **línea 49** (sprint 57):
  `ok['T1'] = np.allclose(pts[:, 2], 0) and np.allclose(np.linalg.norm(pts, axis=1), 1)`
  — el booleano se computa *aquí*, con su tolerancia adentro.
- **línea 822** (sprint 62):
  `res['T60 Virasoro c=3 (Sugawara de tres bosones)'] = ok_vir and np.allclose(cvals, 3)`
  — **la clave del dict es el enunciado**: 280 claves llevan el texto y 65
  son `ok['T#'] = …` (más T59, escrito como la segunda mitad de un literal
  de dict — comportamiento entregado, registrado en `TST-001` §2).
- **líneas 11071–11075** (el `main`):
  `RESULTADOS.update(fn())` … `fallas = [k for k, v in RESULTADOS.items() if not v]`
  … `print(' '.join(f"{k}:{'OK' if v else 'FALLA'}" for k, v in RESULTADOS.items()))`

Es decir: el guion ya hace el trabajo de verificar; el test solo *lee* ese
booleano. De ahí la forma del wrapper.

### 3.3 `tests/README.md` — el patrón está escrito como regla

líneas 3–11:

> The verification suite of this repository: the **356 checks** of round
> 261217-hcp — T1–T348 and R1–R8 — as pytest tests that assert **values**
> (the boolean each delivered check computed, with the sprint's own
> tolerance inside it), never a printed line.

líneas 114–118 («Rules of the suite»):

> * **Assertions over values, never over stdout.** `assert value("T147"),
>   statement("T147")` — the value is what the sprint computed with its
>   own tolerance, the statement (the check's enunciado) is the failure
>   message. …

### 3.4 Otros documentos del repositorio

- `docs/reports/20261215_TST-001_pytest_fold_of_the_reproduction_script.md`
  §2 (líneas 44–47 y 49–56): *«319 = 311 T-checks (T1–T311) + 8 R-checks
  (R1–R8) … The suite adds no test of its own»* y la tabla *«Every check is
  one test function named after its token: … `def test_T147():` — greppable»*.
- `docs/style-guide.md:808` (checklist D6): *«Do the tests assert values,
  not literal prose sentences (D6)?»* — regla de estilo del proyecto.
- Docstrings de los módulos con cross-checks: `tests/test_sprint148.py:3` y
  `tests/test_estaciones.py:3` — *«Each test asserts the value of one
  delivered check …: the boolean the sprint computed, with its own
  tolerance inside it, never its printed line»*; y `test_estaciones.py:5-9` —
  *«On top of the value each test carries the W6 cross-checks … the value is
  recomputed here from first principles … never by calling the delivered
  code»*.

### 3.5 Separación nítida

| caso | n | ¿provenance-by-design? |
|---|---:|---|
| **WRAPPER-SOLO** — único `assert` = `value`/`statement` (o pertenencia de
  cadena a `_tex()`/`_log()`) | 327 | **Sí, por diseño** (docstring de
  `harness.py`, reglas de `tests/README.md`) |
| **SUSTANTIVO** — recomputa el número además del wrapper (cross-checks W6)
  | 29 | Sí: documentado en los docstrings de `test_sprint148.py`,
  `test_sprint149.py` y `test_estaciones.py` y en `tests/README.md:63-70` |
| **VACIO-Real** — sin `assert`, pasaría trivialmente | **0** | **No aplica:
  no existe ninguno; no hay hallazgo que reportar** |

**Lectura para el operador.** «Vacío, sin nada» es la *apariencia* del
wrapper de una línea, no un test vacío: `assert value("T1")` falla si el
guion entregado computó `False` para T1, y `value()` lanza `KeyError` si el
token no está en la corrida. La limitación honesta es otra: un wrapper no
añade verificación independiente — su fuerza es la del check entregado. Por
eso los 29 tests sustantivos existen: recomputan el número desde primeros
principios *encima* del wrapper, y están concentrados en los tres módulos
nuevos de la ronda 261217-hcp.

## Método y límites

- Clasificación: `ast` sobre los 50 `tests/test_*.py` (356 `def test_*`),
  cerrando sobre los helpers del módulo que cada test invoca; clasificación
  por *contenido de los `assert`* (numérico vs. cadena/lookup).
- Cobertura: `main.tex` leído tal cual (324 499 bytes); rangos `T1--T5`
  expandidos; `grep def test_T###` cruzado contra los 348 T-id + 8 R-id.
- Evidencia de recolección: `uv run pytest tests/ --collect-only -q` →
  `356 tests collected in 1.16s` (no se ejecutó la corrida completa: toma
  ~16 min y el repositorio se abrió en solo lectura).
- **Ningún archivo fue modificado salvo este informe**: sin commit, sin
  tocar `main.tex`, `tests/` ni `docs/` previos.

## Related documents

- `tests/README.md` — el diseño de la suite: comandos, layout, reglas, conteos.
- `docs/reports/20261215_TST-001_pytest_fold_of_the_reproduction_script.md` —
  el fold de las 319 y la resolución de T-numbers.
- `docs/witness-contract.md` / `docs/reports/20261220_WIT-002a_*` — el
  contrato de witnesses que también lee `assert value("T###")`.

## Resolution (2026-12-20, operator's ownership ruling)

The 39 orphans of §2 split under evidence, and the operator ruled
«los huerfanos hay que quitar todo eso … no queremos nada vacio»:

- **Removed from the suite — 22 checks whose numbers never appear in
  `main.tex`** (verified token by token, `grep` = 0): `T36`,
  `T139–T146`, `T180–T189`, `T299`, `T302`, `T303`. Whole files
  deleted where they were the file's entire inventory
  (`test_sprint70.py`, `test_sprint73.py`, `test_sprint113.py`);
  `T36` out of `test_sprint59.py`, `T302`/`T303` out of
  `test_sprint124.py`. The delivered script, its shipped log and the
  manuscript's `$356$ tests` keep all 356 — provenance untouched.
  The delivered script's own `diferidas` dict already documented these
  ids as pending placement (T139–T146/T180–T189 «cuadrado del
  diagrama», T36 «abducción rechazada», T299/302/303 «figura del
  artículo anterior»).
- **Kept — the other 17 are cited claims, not orphans**: `T215–T222`
  and `T266` appear in `main.tex` (grep 4/2/1 hits — prose citations
  the parenthesis patterns miss), and `R1–R8` are cited as a group in
  the reproduction paragraph (line 792: «T1–T348 and R1–R8 … prints
  each as passed»). Removing them would un-own real claims.
- **Suite after the ruling: 334** (326 T + 8 R), collection verified
  (`334 tests collected`), `tests/README.md` and
  `tests/section_node_map.py` re-stated, `SECTION_NODE_MAP.md`
  regenerated, and the full `validate` green at 334
  (334 passed, VALIDATE_EXIT=0).

Also corrected in this wave: the wrapper's substance — `value()`
re-executes the delivered computation (`runner.results()` runs the
fifty steps once per process; the wrappers are assertion slots over
that one run), so the wrapper taxonomy above classifies *slots*, not
independent verifications; per-wrapper reporting stops here.
