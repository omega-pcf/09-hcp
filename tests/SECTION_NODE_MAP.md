# Section → node-id map (W7's input)

Measured from the working tree, never typed. The sections, their bodies
and the checks they cite come from `main.tex` under the delivered
script's own census rules (`hcp.consolidado.secciones_del_articulo`); the
node ids come from the `def test_TNNN` of the suite's modules —
`uv run pytest tests/ --collect-only -q` collects 356 of them, T1–T348
and R1–R8, so **every id below is a test that runs in this repository**
and is a candidate for `\witness[\testref{id}]{N}`. Nothing is invented:
where no test runs, the row says `no-id-possible` and why.

Regenerate with `uv run python tests/section_node_map.py` — it re-reads
`main.tex` (321833 bytes) and the 356 test nodes, so the
map cannot drift from the tree that produced it.

## Front matter (before §1)

The legend that defines the marks, not a claim — so it carries no check:

- `\tier{N}` → **no-id-possible** (line 308): this is the mark's own definition, not a checked statement (`\tier{P}, \tier{N}, \tier{L}, \tier{R} & proved; checked numerically; from the literature; a reading \\`)

## §1 Introduction

**no-id-possible** — a parent section: it holds no check of its own, the
checks belong to its subsections.

## §1.1 Two programmes and where they meet

**no-id-possible** — the section cites no check.

## §1.2 The precedents of the object

2 check(s) cited here; each has an in-repo test:

- T294 → `tests/test_sprint105.py::test_T294` — **in-repo**
- T300 → `tests/test_sprint115.py::test_T300` — **in-repo**

3 figure(s): 1 `fig_ewald2d_marco.png`, 2 `fig_ewald3d_marco.png`, 3 `fig_superspace_marco.png`

## §1.3 The object

2 check(s) cited here; each has an in-repo test:

- T297 → `tests/test_sprint105.py::test_T297` — **in-repo**
- T306 → `tests/test_sprint128.py::test_T306` — **in-repo**

2 figure(s): 1 `fig_smith_marco.png`, 2 `garganta_disco_modular.png`

## §2 Background

**no-id-possible** — a parent section: it holds no check of its own, the
checks belong to its subsections.

## §2.1 What is preserved: numbers, symmetries and dualities

**no-id-possible** — figures only; a figure's checks live in the section
that explains it.

2 figure(s): 1 `ciclotomia_poligonos.png`, 2 `cubo_dodecaedro_icosaedro.png`

1 `\tier{N}` mark(s):
- `\tier{N}` → **no-id-possible** (line 696): the sentence cites no check (`(Figure~\ref{fig:d-solids}) \tier{N}. The three solids share symmetries without sharing a lattice: the rotations of the dodecahedron that keep one …`)
- `\tier{N}` → **no-id-possible** (line 696): the sentence cites no check (`(Figure~\ref{fig:d-solids}) \tier{N}. The three solids share symmetries without sharing a lattice: the rotations of the dodecahedron that keep one …`)

## §2.2 Units and tiers

**no-id-possible** — definitions and criteria, no numbered check cited:
its `\tier{P}` / `\tier{L}` / `\Lean{…}` marks name a proof or a source,
not a test of this suite.

1 `\tier{N}` mark(s):
- `\tier{N}` → **no-id-possible** (line 731): the sentence cites no check (`\tier{P} proved, in the article or in the cited source; \tier{N} checked numerically; \tier{L} taken from`)

## §2.3 Verification

37 check(s) cited here; each has an in-repo test:

- T36 → `tests/test_sprint59.py::test_T36` — **in-repo**
- T139 → `tests/test_sprint70.py::test_T139` — **in-repo**
- T140 → `tests/test_sprint70.py::test_T140` — **in-repo**
- T141 → `tests/test_sprint70.py::test_T141` — **in-repo**
- T142 → `tests/test_sprint70.py::test_T142` — **in-repo**
- T143 → `tests/test_sprint70.py::test_T143` — **in-repo**
- T144 → `tests/test_sprint70.py::test_T144` — **in-repo**
- T145 → `tests/test_sprint70.py::test_T145` — **in-repo**
- T146 → `tests/test_sprint70.py::test_T146` — **in-repo**
- T180 → `tests/test_sprint73.py::test_T180` — **in-repo**
- T181 → `tests/test_sprint73.py::test_T181` — **in-repo**
- T182 → `tests/test_sprint73.py::test_T182` — **in-repo**
- T183 → `tests/test_sprint73.py::test_T183` — **in-repo**
- T184 → `tests/test_sprint73.py::test_T184` — **in-repo**
- T185 → `tests/test_sprint73.py::test_T185` — **in-repo**
- T186 → `tests/test_sprint73.py::test_T186` — **in-repo**
- T187 → `tests/test_sprint73.py::test_T187` — **in-repo**
- T188 → `tests/test_sprint73.py::test_T188` — **in-repo**
- T189 → `tests/test_sprint73.py::test_T189` — **in-repo**
- T215 → `tests/test_sprint77.py::test_T215` — **in-repo**
- T216 → `tests/test_sprint77.py::test_T216` — **in-repo**
- T217 → `tests/test_sprint77.py::test_T217` — **in-repo**
- T218 → `tests/test_sprint77.py::test_T218` — **in-repo**
- T219 → `tests/test_sprint77.py::test_T219` — **in-repo**
- T220 → `tests/test_sprint77.py::test_T220` — **in-repo**
- T221 → `tests/test_sprint77.py::test_T221` — **in-repo**
- T222 → `tests/test_sprint77.py::test_T222` — **in-repo**
- T266 → `tests/test_sprint85.py::test_T266` — **in-repo**
- T288 → `tests/test_sprint92.py::test_T288` — **in-repo**
- T289 → `tests/test_sprint92.py::test_T289` — **in-repo**
- T299 → `tests/test_sprint113.py::test_T299` — **in-repo**
- T302 → `tests/test_sprint124.py::test_T302` — **in-repo**
- T303 → `tests/test_sprint124.py::test_T303` — **in-repo**
- T310 → `tests/test_sprint131.py::test_T310` — **in-repo**
- T311 → `tests/test_sprint131.py::test_T311` — **in-repo**
- T330 → `tests/test_sprint148.py::test_T330` — **in-repo**
- T331 → `tests/test_sprint148.py::test_T331` — **in-repo**

1 `\tier{N}` mark(s):
- `\tier{N}` → **no-id-possible** (line 756): the sentence cites no check (`Every statement of Sections~\ref{sec:methods} and~\ref{sec:results} tagged \tier{P} or \tier{N} is checked by a numbered test of the`)

## §3 The topological demonstration

**no-id-possible** — a parent section: it holds no check of its own, the
checks belong to its subsections.

1 figure(s): 1 `demostracion_mapa.png`

## §3.1 The triad and the isometric plane

2 check(s) cited here; each has an in-repo test:

- T301 → `tests/test_sprint124.py::test_T301` — **in-repo**
- T333 → `tests/test_estaciones.py::test_T333` — **in-repo**

2 figure(s): 1 `fig_plate1_h_marco.png`, 2 `farish_tres.png`

1 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T333}]{N}` — **in-repo** (line 881)

## §3.2 The number and the cell

35 check(s) cited here; each has an in-repo test:

- T1 → `tests/test_sprint57.py::test_T1` — **in-repo**
- T2 → `tests/test_sprint57.py::test_T2` — **in-repo**
- T3 → `tests/test_sprint57.py::test_T3` — **in-repo**
- T4 → `tests/test_sprint57.py::test_T4` — **in-repo**
- T5 → `tests/test_sprint57.py::test_T5` — **in-repo**
- T8 → `tests/test_sprint57.py::test_T8` — **in-repo**
- T9 → `tests/test_sprint57.py::test_T9` — **in-repo**
- T11 → `tests/test_sprint57.py::test_T11` — **in-repo**
- T13 → `tests/test_sprint57.py::test_T13` — **in-repo**
- T15 → `tests/test_sprint57.py::test_T15` — **in-repo**
- T16 → `tests/test_sprint57.py::test_T16` — **in-repo**
- T45 → `tests/test_sprint62.py::test_T45` — **in-repo**
- T81 → `tests/test_sprint66.py::test_T81` — **in-repo**
- T82 → `tests/test_sprint66.py::test_T82` — **in-repo**
- T83 → `tests/test_sprint66.py::test_T83` — **in-repo**
- T84 → `tests/test_sprint66.py::test_T84` — **in-repo**
- T85 → `tests/test_sprint66.py::test_T85` — **in-repo**
- T86 → `tests/test_sprint66.py::test_T86` — **in-repo**
- T87 → `tests/test_sprint66.py::test_T87` — **in-repo**
- T88 → `tests/test_sprint66.py::test_T88` — **in-repo**
- T104 → `tests/test_sprint66c.py::test_T104` — **in-repo**
- T108 → `tests/test_sprint66c.py::test_T108` — **in-repo**
- T109 → `tests/test_sprint66c.py::test_T109` — **in-repo**
- T110 → `tests/test_sprint66c.py::test_T110` — **in-repo**
- T234 → `tests/test_sprint80.py::test_T234` — **in-repo**
- T245 → `tests/test_sprint81.py::test_T245` — **in-repo**
- T246 → `tests/test_sprint81.py::test_T246` — **in-repo**
- T247 → `tests/test_sprint81.py::test_T247` — **in-repo**
- T272 → `tests/test_sprint87.py::test_T272` — **in-repo**
- T291 → `tests/test_sprint97.py::test_T291` — **in-repo**
- T292 → `tests/test_sprint97.py::test_T292` — **in-repo**
- T308 → `tests/test_sprint130.py::test_T308` — **in-repo**
- T309 → `tests/test_sprint130.py::test_T309` — **in-repo**
- T334 → `tests/test_estaciones.py::test_T334` — **in-repo**
- T348 → `tests/test_estaciones.py::test_T348` — **in-repo**

1 figure(s): 1 `v3_celda.png`

1 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T334}]{N}` — **in-repo** (line 1047)

## §3.3 The torus and the string

30 check(s) cited here; each has an in-repo test:

- T17 → `tests/test_sprint57.py::test_T17` — **in-repo**
- T27 → `tests/test_sprint58.py::test_T27` — **in-repo**
- T37 → `tests/test_sprint59.py::test_T37` — **in-repo**
- T38 → `tests/test_sprint60.py::test_T38` — **in-repo**
- T89 → `tests/test_sprint66.py::test_T89` — **in-repo**
- T90 → `tests/test_sprint66.py::test_T90` — **in-repo**
- T91 → `tests/test_sprint66.py::test_T91` — **in-repo**
- T92 → `tests/test_sprint66.py::test_T92` — **in-repo**
- T93 → `tests/test_sprint66.py::test_T93` — **in-repo**
- T94 → `tests/test_sprint66.py::test_T94` — **in-repo**
- T96 → `tests/test_sprint66b.py::test_T96` — **in-repo**
- T97 → `tests/test_sprint66b.py::test_T97` — **in-repo**
- T100 → `tests/test_sprint66b.py::test_T100` — **in-repo**
- T106 → `tests/test_sprint66c.py::test_T106` — **in-repo**
- T121 → `tests/test_sprint67.py::test_T121` — **in-repo**
- T147 → `tests/test_sprint71.py::test_T147` — **in-repo**
- T148 → `tests/test_sprint71.py::test_T148` — **in-repo**
- T149 → `tests/test_sprint71.py::test_T149` — **in-repo**
- T150 → `tests/test_sprint71.py::test_T150` — **in-repo**
- T243 → `tests/test_sprint80.py::test_T243` — **in-repo**
- T271 → `tests/test_sprint87.py::test_T271` — **in-repo**
- T276 → `tests/test_sprint88.py::test_T276` — **in-repo**
- T277 → `tests/test_sprint88.py::test_T277` — **in-repo**
- T278 → `tests/test_sprint88.py::test_T278` — **in-repo**
- T279 → `tests/test_sprint88.py::test_T279` — **in-repo**
- T280 → `tests/test_sprint88.py::test_T280` — **in-repo**
- T332 → `tests/test_sprint149.py::test_T332` — **in-repo**
- T335 → `tests/test_estaciones.py::test_T335` — **in-repo**
- T336 → `tests/test_estaciones.py::test_T336` — **in-repo**
- T337 → `tests/test_estaciones.py::test_T337` — **in-repo**

4 figure(s): 1 `v3_toro.png`, 2 `v3_cuerda_k.png`, 3 `diamante_celeste.png`, 4 `fig_levels_torus_marco.png`

3 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T337}]{N}` — **in-repo** (line 1215)
- `\tier{N}` → `\witness[\testref{T335}]{N}` — **in-repo** (line 1217)
- `\tier{N}` → `\witness[\testref{T336}]{N}` — **in-repo** (line 1222)

## §3.4 The ring

9 check(s) cited here; each has an in-repo test:

- T7 → `tests/test_sprint57.py::test_T7` — **in-repo**
- T10 → `tests/test_sprint57.py::test_T10` — **in-repo**
- T18 → `tests/test_sprint57.py::test_T18` — **in-repo**
- T154 → `tests/test_sprint71.py::test_T154` — **in-repo**
- T155 → `tests/test_sprint71.py::test_T155` — **in-repo**
- T194 → `tests/test_sprint74.py::test_T194` — **in-repo**
- T195 → `tests/test_sprint74.py::test_T195` — **in-repo**
- T293 → `tests/test_sprint103.py::test_T293` — **in-repo**
- T338 → `tests/test_estaciones.py::test_T338` — **in-repo**

1 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T338}]{N}` — **in-repo** (line 1530)

## §3.5 The throat

**no-id-possible** — figures only; a figure's checks live in the section
that explains it.

1 figure(s): 1 `cadena_cerrada.png`

## §3.6 The closing in five

2 check(s) cited here; each has an in-repo test:

- T339 → `tests/test_estaciones.py::test_T339` — **in-repo**
- T340 → `tests/test_estaciones.py::test_T340` — **in-repo**

2 figure(s): 1 `garganta_pentagono_triangulo.png`, 2 `garganta_icosaedro_densifica.png`

2 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T339}]{N}` — **in-repo** (line 1640)
- `\tier{N}` → `\witness[\testref{T340}]{N}` — **in-repo** (line 1659)

## §4 Results

**no-id-possible** — a parent section: it holds no check of its own, the
checks belong to its subsections.

## §4.1 The reading from the bulk

20 check(s) cited here; each has an in-repo test:

- T127 → `tests/test_sprint68.py::test_T127` — **in-repo**
- T193 → `tests/test_sprint74.py::test_T193` — **in-repo**
- T209 → `tests/test_sprint76.py::test_T209` — **in-repo**
- T210 → `tests/test_sprint76.py::test_T210` — **in-repo**
- T211 → `tests/test_sprint76.py::test_T211` — **in-repo**
- T212 → `tests/test_sprint76.py::test_T212` — **in-repo**
- T213 → `tests/test_sprint76.py::test_T213` — **in-repo**
- T214 → `tests/test_sprint76.py::test_T214` — **in-repo**
- T223 → `tests/test_sprint78.py::test_T223` — **in-repo**
- T224 → `tests/test_sprint78.py::test_T224` — **in-repo**
- T225 → `tests/test_sprint78.py::test_T225` — **in-repo**
- T253 → `tests/test_sprint82.py::test_T253` — **in-repo**
- T254 → `tests/test_sprint82.py::test_T254` — **in-repo**
- T257 → `tests/test_sprint82.py::test_T257` — **in-repo**
- T258 → `tests/test_sprint82.py::test_T258` — **in-repo**
- T259 → `tests/test_sprint82.py::test_T259` — **in-repo**
- T312 → `tests/test_sprint148.py::test_T312` — **in-repo**
- T313 → `tests/test_sprint148.py::test_T313` — **in-repo**
- T314 → `tests/test_sprint148.py::test_T314` — **in-repo**
- T341 → `tests/test_estaciones.py::test_T341` — **in-repo**

1 figure(s): 1 `monge_esfera.png`

1 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T341}]{N}` — **in-repo** (line 1720)

## §4.2 The vacuum as the light shows it

51 check(s) cited here; each has an in-repo test:

- T12 → `tests/test_sprint57.py::test_T12` — **in-repo**
- T19 → `tests/test_sprint58.py::test_T19` — **in-repo**
- T20 → `tests/test_sprint58.py::test_T20` — **in-repo**
- T21 → `tests/test_sprint58.py::test_T21` — **in-repo**
- T22 → `tests/test_sprint58.py::test_T22` — **in-repo**
- T23 → `tests/test_sprint58.py::test_T23` — **in-repo**
- T24 → `tests/test_sprint58.py::test_T24` — **in-repo**
- T25 → `tests/test_sprint58.py::test_T25` — **in-repo**
- T26 → `tests/test_sprint58.py::test_T26` — **in-repo**
- T28 → `tests/test_sprint58.py::test_T28` — **in-repo**
- T29 → `tests/test_sprint58.py::test_T29` — **in-repo**
- T30 → `tests/test_sprint59.py::test_T30` — **in-repo**
- T98 → `tests/test_sprint66b.py::test_T98` — **in-repo**
- T99 → `tests/test_sprint66b.py::test_T99` — **in-repo**
- T101 → `tests/test_sprint66b.py::test_T101` — **in-repo**
- T102 → `tests/test_sprint66b.py::test_T102` — **in-repo**
- T103 → `tests/test_sprint66b.py::test_T103` — **in-repo**
- T107 → `tests/test_sprint66c.py::test_T107` — **in-repo**
- T111 → `tests/test_sprint67.py::test_T111` — **in-repo**
- T112 → `tests/test_sprint67.py::test_T112` — **in-repo**
- T113 → `tests/test_sprint67.py::test_T113` — **in-repo**
- T114 → `tests/test_sprint67.py::test_T114` — **in-repo**
- T115 → `tests/test_sprint67.py::test_T115` — **in-repo**
- T116 → `tests/test_sprint67.py::test_T116` — **in-repo**
- T117 → `tests/test_sprint67.py::test_T117` — **in-repo**
- T118 → `tests/test_sprint67.py::test_T118` — **in-repo**
- T119 → `tests/test_sprint67.py::test_T119` — **in-repo**
- T120 → `tests/test_sprint67.py::test_T120` — **in-repo**
- T122 → `tests/test_sprint67.py::test_T122` — **in-repo**
- T123 → `tests/test_sprint67.py::test_T123` — **in-repo**
- T124 → `tests/test_sprint68.py::test_T124` — **in-repo**
- T125 → `tests/test_sprint68.py::test_T125` — **in-repo**
- T126 → `tests/test_sprint68.py::test_T126` — **in-repo**
- T129 → `tests/test_sprint68.py::test_T129` — **in-repo**
- T131 → `tests/test_sprint68.py::test_T131` — **in-repo**
- T132 → `tests/test_sprint68.py::test_T132` — **in-repo**
- T133 → `tests/test_sprint68.py::test_T133` — **in-repo**
- T134 → `tests/test_sprint69.py::test_T134` — **in-repo**
- T135 → `tests/test_sprint69.py::test_T135` — **in-repo**
- T136 → `tests/test_sprint69.py::test_T136` — **in-repo**
- T137 → `tests/test_sprint69.py::test_T137` — **in-repo**
- T177 → `tests/test_sprint72.py::test_T177` — **in-repo**
- T192 → `tests/test_sprint74.py::test_T192` — **in-repo**
- T204 → `tests/test_sprint75.py::test_T204` — **in-repo**
- T205 → `tests/test_sprint75.py::test_T205` — **in-repo**
- T226 → `tests/test_sprint78.py::test_T226` — **in-repo**
- T227 → `tests/test_sprint78.py::test_T227` — **in-repo**
- T228 → `tests/test_sprint78.py::test_T228` — **in-repo**
- T298 → `tests/test_sprint111.py::test_T298` — **in-repo**
- T342 → `tests/test_estaciones.py::test_T342` — **in-repo**
- T347 → `tests/test_estaciones.py::test_T347` — **in-repo**

1 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T342}]{N}` — **in-repo** (line 1830)

## §4.3 The sphere and its charts

31 check(s) cited here; each has an in-repo test:

- T41 → `tests/test_sprint60.py::test_T41` — **in-repo**
- T46 → `tests/test_sprint62.py::test_T46` — **in-repo**
- T47 → `tests/test_sprint62.py::test_T47` — **in-repo**
- T48 → `tests/test_sprint62.py::test_T48` — **in-repo**
- T49 → `tests/test_sprint62.py::test_T49` — **in-repo**
- T51 → `tests/test_sprint63.py::test_T51` — **in-repo**
- T52 → `tests/test_sprint63.py::test_T52` — **in-repo**
- T53 → `tests/test_sprint63.py::test_T53` — **in-repo**
- T54 → `tests/test_sprint63.py::test_T54` — **in-repo**
- T55 → `tests/test_sprint63.py::test_T55` — **in-repo**
- T56 → `tests/test_sprint63.py::test_T56` — **in-repo**
- T63 → `tests/test_sprint64.py::test_T63` — **in-repo**
- T64 → `tests/test_sprint64.py::test_T64` — **in-repo**
- T65 → `tests/test_sprint64.py::test_T65` — **in-repo**
- T66 → `tests/test_sprint64.py::test_T66` — **in-repo**
- T67 → `tests/test_sprint64.py::test_T67` — **in-repo**
- T76 → `tests/test_sprint65.py::test_T76` — **in-repo**
- T77 → `tests/test_sprint65.py::test_T77` — **in-repo**
- T78 → `tests/test_sprint65.py::test_T78` — **in-repo**
- T79 → `tests/test_sprint65.py::test_T79` — **in-repo**
- T80 → `tests/test_sprint65.py::test_T80` — **in-repo**
- T151 → `tests/test_sprint71.py::test_T151` — **in-repo**
- T152 → `tests/test_sprint71.py::test_T152` — **in-repo**
- T153 → `tests/test_sprint71.py::test_T153` — **in-repo**
- T167 → `tests/test_sprint72.py::test_T167` — **in-repo**
- T168 → `tests/test_sprint72.py::test_T168` — **in-repo**
- T175 → `tests/test_sprint72.py::test_T175` — **in-repo**
- T176 → `tests/test_sprint72.py::test_T176` — **in-repo**
- T235 → `tests/test_sprint80.py::test_T235` — **in-repo**
- T260 → `tests/test_sprint83.py::test_T260` — **in-repo**
- T343 → `tests/test_estaciones.py::test_T343` — **in-repo**

1 figure(s): 1 `esfera_fase_fibonacci_K.png`

3 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T343}]{N}` — **in-repo** (line 2171)
- `\tier{N}` → **no-id-possible** (line 2174): the sentence cites no check (`drawing \tier{N}: off the real meridian the wavenumber is complex and is given no physical reading here, and the figure shows only`)
- `\tier{N}` → **no-id-possible** (line 2223): the sentence cites no check (`As a numerical example \tier{N}, for a body at rest that splits into two masses of $1\,M_\odot$ leaving at $\pm0.1c$ along an axis, seen from`)

## §4.4 The rays: twistors, the googly and the infinity twistor

44 check(s) cited here; each has an in-repo test:

- T6 → `tests/test_sprint57.py::test_T6` — **in-repo**
- T39 → `tests/test_sprint60.py::test_T39` — **in-repo**
- T40 → `tests/test_sprint60.py::test_T40` — **in-repo**
- T43 → `tests/test_sprint60.py::test_T43` — **in-repo**
- T44 → `tests/test_sprint62.py::test_T44` — **in-repo**
- T159 → `tests/test_sprint72.py::test_T159` — **in-repo**
- T160 → `tests/test_sprint72.py::test_T160` — **in-repo**
- T161 → `tests/test_sprint72.py::test_T161` — **in-repo**
- T162 → `tests/test_sprint72.py::test_T162` — **in-repo**
- T163 → `tests/test_sprint72.py::test_T163` — **in-repo**
- T164 → `tests/test_sprint72.py::test_T164` — **in-repo**
- T165 → `tests/test_sprint72.py::test_T165` — **in-repo**
- T166 → `tests/test_sprint72.py::test_T166` — **in-repo**
- T190 → `tests/test_sprint74.py::test_T190` — **in-repo**
- T191 → `tests/test_sprint74.py::test_T191` — **in-repo**
- T196 → `tests/test_sprint74.py::test_T196` — **in-repo**
- T197 → `tests/test_sprint74.py::test_T197` — **in-repo**
- T198 → `tests/test_sprint74.py::test_T198` — **in-repo**
- T206 → `tests/test_sprint76.py::test_T206` — **in-repo**
- T207 → `tests/test_sprint76.py::test_T207` — **in-repo**
- T208 → `tests/test_sprint76.py::test_T208` — **in-repo**
- T237 → `tests/test_sprint80.py::test_T237` — **in-repo**
- T238 → `tests/test_sprint80.py::test_T238` — **in-repo**
- T248 → `tests/test_sprint81.py::test_T248` — **in-repo**
- T249 → `tests/test_sprint81.py::test_T249` — **in-repo**
- T250 → `tests/test_sprint81.py::test_T250` — **in-repo**
- T251 → `tests/test_sprint81.py::test_T251` — **in-repo**
- T252 → `tests/test_sprint81.py::test_T252` — **in-repo**
- T255 → `tests/test_sprint82.py::test_T255` — **in-repo**
- T256 → `tests/test_sprint82.py::test_T256` — **in-repo**
- T261 → `tests/test_sprint83.py::test_T261` — **in-repo**
- T262 → `tests/test_sprint83.py::test_T262` — **in-repo**
- T264 → `tests/test_sprint84.py::test_T264` — **in-repo**
- T265 → `tests/test_sprint84.py::test_T265` — **in-repo**
- T273 → `tests/test_sprint87.py::test_T273` — **in-repo**
- T281 → `tests/test_sprint90.py::test_T281` — **in-repo**
- T282 → `tests/test_sprint90.py::test_T282` — **in-repo**
- T283 → `tests/test_sprint90.py::test_T283` — **in-repo**
- T284 → `tests/test_sprint90.py::test_T284` — **in-repo**
- T285 → `tests/test_sprint90.py::test_T285` — **in-repo**
- T286 → `tests/test_sprint90.py::test_T286` — **in-repo**
- T287 → `tests/test_sprint90.py::test_T287` — **in-repo**
- T305 → `tests/test_sprint124.py::test_T305` — **in-repo**
- T344 → `tests/test_estaciones.py::test_T344` — **in-repo**

4 figure(s): 1 `k_teclado_grados.png`, 2 `v3_esfera_lineas.png`, 3 `fig_dof_marco.png`, 4 `fig_reading_marco.png`

1 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T305,T344}]{N}` — **in-repo** (line 2333)

## §4.5 The particles and the fluid: light diffracted with gravity

58 check(s) cited here; each has an in-repo test:

- T14 → `tests/test_sprint57.py::test_T14` — **in-repo**
- T31 → `tests/test_sprint59.py::test_T31` — **in-repo**
- T32 → `tests/test_sprint59.py::test_T32` — **in-repo**
- T33 → `tests/test_sprint59.py::test_T33` — **in-repo**
- T34 → `tests/test_sprint59.py::test_T34` — **in-repo**
- T35 → `tests/test_sprint59.py::test_T35` — **in-repo**
- T42 → `tests/test_sprint60.py::test_T42` — **in-repo**
- T50 → `tests/test_sprint62.py::test_T50` — **in-repo**
- T57 → `tests/test_sprint63.py::test_T57` — **in-repo**
- T58 → `tests/test_sprint63b.py::test_T58` — **in-repo**
- T59 → `tests/test_sprint63b.py::test_T59` — **in-repo**
- T60 → `tests/test_sprint64.py::test_T60` — **in-repo**
- T61 → `tests/test_sprint64.py::test_T61` — **in-repo**
- T62 → `tests/test_sprint64.py::test_T62` — **in-repo**
- T68 → `tests/test_sprint64.py::test_T68` — **in-repo**
- T69 → `tests/test_sprint65.py::test_T69` — **in-repo**
- T70 → `tests/test_sprint65.py::test_T70` — **in-repo**
- T71 → `tests/test_sprint65.py::test_T71` — **in-repo**
- T72 → `tests/test_sprint65.py::test_T72` — **in-repo**
- T73 → `tests/test_sprint65.py::test_T73` — **in-repo**
- T74 → `tests/test_sprint65.py::test_T74` — **in-repo**
- T75 → `tests/test_sprint65.py::test_T75` — **in-repo**
- T95 → `tests/test_sprint66.py::test_T95` — **in-repo**
- T169 → `tests/test_sprint72.py::test_T169` — **in-repo**
- T170 → `tests/test_sprint72.py::test_T170` — **in-repo**
- T171 → `tests/test_sprint72.py::test_T171` — **in-repo**
- T172 → `tests/test_sprint72.py::test_T172` — **in-repo**
- T173 → `tests/test_sprint72.py::test_T173` — **in-repo**
- T174 → `tests/test_sprint72.py::test_T174` — **in-repo**
- T178 → `tests/test_sprint72.py::test_T178` — **in-repo**
- T179 → `tests/test_sprint72.py::test_T179` — **in-repo**
- T199 → `tests/test_sprint75.py::test_T199` — **in-repo**
- T200 → `tests/test_sprint75.py::test_T200` — **in-repo**
- T201 → `tests/test_sprint75.py::test_T201` — **in-repo**
- T202 → `tests/test_sprint75.py::test_T202` — **in-repo**
- T203 → `tests/test_sprint75.py::test_T203` — **in-repo**
- T229 → `tests/test_sprint78.py::test_T229` — **in-repo**
- T230 → `tests/test_sprint78.py::test_T230` — **in-repo**
- T231 → `tests/test_sprint80.py::test_T231` — **in-repo**
- T236 → `tests/test_sprint80.py::test_T236` — **in-repo**
- T239 → `tests/test_sprint80.py::test_T239` — **in-repo**
- T240 → `tests/test_sprint80.py::test_T240` — **in-repo**
- T241 → `tests/test_sprint80.py::test_T241` — **in-repo**
- T244 → `tests/test_sprint80.py::test_T244` — **in-repo**
- T267 → `tests/test_sprint86.py::test_T267` — **in-repo**
- T268 → `tests/test_sprint86.py::test_T268` — **in-repo**
- T269 → `tests/test_sprint86.py::test_T269` — **in-repo**
- T270 → `tests/test_sprint86.py::test_T270` — **in-repo**
- T275 → `tests/test_sprint87.py::test_T275` — **in-repo**
- T290 → `tests/test_sprint94.py::test_T290` — **in-repo**
- T295 → `tests/test_sprint105.py::test_T295` — **in-repo**
- T296 → `tests/test_sprint105.py::test_T296` — **in-repo**
- T304 → `tests/test_sprint124.py::test_T304` — **in-repo**
- T307 → `tests/test_sprint128.py::test_T307` — **in-repo**
- T315 → `tests/test_sprint148.py::test_T315` — **in-repo**
- T316 → `tests/test_sprint148.py::test_T316` — **in-repo**
- T345 → `tests/test_estaciones.py::test_T345` — **in-repo**
- T346 → `tests/test_estaciones.py::test_T346` — **in-repo**

4 figure(s): 1 `capa_varillas.png`, 2 `particulas_haces_masa.png`, 3 `v3_fluido.png`, 4 `fig_plate4_marco.png`

3 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T345}]{N}` — **in-repo** (line 2697)
- `\tier{N}` → `\witness[\testref{T346}]{N}` — **in-repo** (line 2716)
- `\tier{N}` → `\witness[\testref{T35}]{N}` — **in-repo** (line 2741)

## §4.6 The fifth dimension: what this closes of the de Sitter note

25 check(s) cited here; each has an in-repo test:

- T105 → `tests/test_sprint66c.py::test_T105` — **in-repo**
- T128 → `tests/test_sprint68.py::test_T128` — **in-repo**
- T130 → `tests/test_sprint68.py::test_T130` — **in-repo**
- T138 → `tests/test_sprint69.py::test_T138` — **in-repo**
- T156 → `tests/test_sprint71.py::test_T156` — **in-repo**
- T157 → `tests/test_sprint71.py::test_T157` — **in-repo**
- T158 → `tests/test_sprint71.py::test_T158` — **in-repo**
- T232 → `tests/test_sprint80.py::test_T232` — **in-repo**
- T233 → `tests/test_sprint80.py::test_T233` — **in-repo**
- T242 → `tests/test_sprint80.py::test_T242` — **in-repo**
- T263 → `tests/test_sprint83.py::test_T263` — **in-repo**
- T274 → `tests/test_sprint87.py::test_T274` — **in-repo**
- T317 → `tests/test_sprint148.py::test_T317` — **in-repo**
- T318 → `tests/test_sprint148.py::test_T318` — **in-repo**
- T319 → `tests/test_sprint148.py::test_T319` — **in-repo**
- T320 → `tests/test_sprint148.py::test_T320` — **in-repo**
- T321 → `tests/test_sprint148.py::test_T321` — **in-repo**
- T322 → `tests/test_sprint148.py::test_T322` — **in-repo**
- T323 → `tests/test_sprint148.py::test_T323` — **in-repo**
- T324 → `tests/test_sprint148.py::test_T324` — **in-repo**
- T325 → `tests/test_sprint148.py::test_T325` — **in-repo**
- T326 → `tests/test_sprint148.py::test_T326` — **in-repo**
- T327 → `tests/test_sprint148.py::test_T327` — **in-repo**
- T328 → `tests/test_sprint148.py::test_T328` — **in-repo**
- T329 → `tests/test_sprint148.py::test_T329` — **in-repo**

1 `\tier{N}` mark(s):
- `\tier{N}` → `\witness[\testref{T317,T318,T319,T320,T321,T322,T323,T324,T325}]{N}` — **in-repo** (line 3227)

## §5 Discussion

**no-id-possible** — a parent section: it holds no check of its own, the
checks belong to its subsections.

## §5.1 The lines of future work of the de Sitter note

**no-id-possible** — the section cites no check.

## §5.2 The compressed end, in one image

**no-id-possible** — figures only; a figure's checks live in the section
that explains it.

1 figure(s): 1 `fig_diamond_marco.png`

## §5.3 What remains open

**no-id-possible** — the section cites no check.

## §6 Conclusions

**no-id-possible** — the section cites no check.

## §A The criteria and where they are met

**no-id-possible** — a parent section: it holds no check of its own, the
checks belong to its subsections.

## §A.1 Celestial holography (C.M, C.S, C.D, C.A)

**no-id-possible** — the section cites no check.

## §A.2 Celestial holography and twistor space (C.L)

**no-id-possible** — the section cites no check.

## §A.3 Palatial twistor theory (P.1–P.15; P1–P4)

**no-id-possible** — the section cites no check.

## §A.4 The joining of the two programmes (I.1–I.8)

**no-id-possible** — the section cites no check.

## §A.5 De Sitter holography (W1–W12)

**no-id-possible** — definitions and criteria, no numbered check cited:
its `\tier{P}` / `\tier{L}` / `\Lean{…}` marks name a proof or a source,
not a test of this suite.

## §A.6 State reduction: Penrose's criteria (K1–K8)

**no-id-possible** — figures only; a figure's checks live in the section
that explains it.

1 figure(s): 1 `fig_palace_marco.png`

## Checks no section owns

- **R1–R8** (8 checks): the retroductions against LT and ART9 are cited in the
  front matter as a block (`T1--T348 and R1--R8`), not at a sentence of a
  numbered section, so they carry no section of their own. All eight run
  in-repo:
  - R1 → `tests/test_retro60.py::test_R1` — **in-repo**
  - R2 → `tests/test_retro60.py::test_R2` — **in-repo**
  - R3 → `tests/test_retro60.py::test_R3` — **in-repo**
  - R4 → `tests/test_retro60.py::test_R4` — **in-repo**
  - R5 → `tests/test_retro60.py::test_R5` — **in-repo**
  - R6 → `tests/test_retro60.py::test_R6` — **in-repo**
  - R7 → `tests/test_retro60.py::test_R7` — **in-repo**
  - R8 → `tests/test_retro60.py::test_R8` — **in-repo**

## Totals

- sections of `main.tex`: 34; sections owning at least one check: 14
- T-checks mapped to a node id: 348 of 348 (T1–T348, each with a test that runs)
- R-checks mapped: 8 of 8
- `\tier{N}` marks: 23 total — 16 resolved to an in-repo id, 7 no-id-possible, motive on their row

