# Modelo de datos

> Documento vivo y **fuente de verdad** del esquema. Todo cambio de modelo se propone aquí (en el `plan.md` de la spec que lo necesite) antes de escribir la migración.
> Base de datos: PostgreSQL 17. Nombres de tablas y campos en inglés; descripciones en español.

## 1. Decisiones de modelado

| # | Decisión | Por qué |
|---|---|---|
| M1 | **Identidad global `Person`** separada de su participación por torneo (`Speaker`, `Adjudicator`). | Permite histórico entre torneos, estadísticas personales y cuentas de la app móvil (fase 3) sin duplicar personas. |
| M2 | **`Organization`** desde el día 1, con su identidad visual (marca blanca). En el MVP solo existe ADA. | TabES se ofrecerá a otras asociaciones; cada una ve su marca. Añadirlo después exigiría migrar todos los datos. |
| M3 | **Reglas copiadas al torneo** (`TournamentRules`), a partir de plantillas (`FormatTemplate`). | Cambiar una plantilla nunca altera torneos pasados. |
| M4 | **Posición como índice** (`side` 0..N-1) con etiquetas en las reglas. | Un único modelo para Académico (2 equipos) y BP (4 equipos). |
| M5 | **`round_id` desnormalizado** en `DebateTeam` y `DebateAdjudicator`. | Permite que PostgreSQL garantice "un equipo/juez como máximo una vez por ronda" con un `UNIQUE`. |
| M6 | **Boletas versionadas e inmutables una vez confirmadas.** Corregir = nueva versión. | Trazabilidad ante reclamaciones; nunca se pierde un resultado. |
| M7 | **Hojas de boleta** (`BallotSheet`): una por juez (voto individual) o una única (consenso). Resultados agregados en `TeamResult`/`SpeechScore` al confirmar. | Soporta ambos modos de panel sin ramas en las consultas de clasificación. |
| M14 | **Tres modos de puntuación** (`scoring_mode`) sobre las mismas tablas: ítems de equipo (Académico de ADA), puntos de orador (una nota por intervención) y solo puestos (BP de ADA: no hay puntuación, solo el puesto de cada equipo). La puntuación del equipo en un debate se guarda siempre en `TeamResult.score`. | Las clasificaciones de equipos leen lo mismo en todos los modos; lo propio de cada modo (ítems, penalizaciones y nominaciones, o notas por intervención) va en columnas y tablas que el otro deja vacías. |
| M8 | **Clasificaciones calculadas**, no almacenadas (solo boletas confirmadas). | Siempre coherentes; con 250 personas el cálculo es instantáneo. Se cachean en Valkey. |
| M9 | **Configuración tipada** en columnas; listas (turnos, desempates, hoja de ítems, penalizaciones) en `JSONB` validado por esquema. | Validación fuerte sin multiplicar tablas de configuración. |
| M10 | **Integridad en la base de datos**: `UNIQUE`, `CHECK` y `UNIQUE` parciales, no solo validación en Python. | El tab no puede quedar en estado imposible aunque haya un bug o dos personas editando a la vez. |
| M11 | Claves `bigint` internas; **slugs** para URLs públicas; **tokens aleatorios** (≥128 bits) para enlaces privados. | Sin IDs secuenciales enumerables en lo público. |
| M12 | **Bajas lógicas** (`status`) para equipos, jueces y salas con histórico. | Un equipo retirado conserva sus resultados. |
| M13 | **Bloqueo optimista** (`version`) en `Round` y `Debate`. | Dos miembros del tab editando el mismo draw/panel reciben aviso en vez de pisarse. |

Todas las tablas llevan `created_at` y `updated_at`.

## 2. Diagrama (MVP)

```mermaid
erDiagram
    ORGANIZATION ||--o{ TOURNAMENT : organiza
    ORGANIZATION ||--o{ INSTITUTION : agrupa
    ORGANIZATION ||--o{ PERSON : registra
    ORGANIZATION ||--o{ FORMAT_TEMPLATE : plantillas
    PERSON |o--o| USER : cuenta
    TOURNAMENT ||--|| TOURNAMENT_RULES : reglas
    TOURNAMENT ||--o{ TEAM : inscribe
    TOURNAMENT ||--o{ ADJUDICATOR : convoca
    TOURNAMENT ||--o{ VENUE : usa
    TOURNAMENT ||--o{ ROUND : tiene
    TOURNAMENT ||--o{ BREAK_CATEGORY : define
    TOURNAMENT ||--o{ SPEAKER_CATEGORY : define
    INSTITUTION |o--o{ TEAM : representa
    INSTITUTION |o--o{ ADJUDICATOR : procede
    TEAM ||--o{ SPEAKER : miembros
    PERSON ||--o{ SPEAKER : participa
    PERSON ||--o{ ADJUDICATOR : juzga
    TOURNAMENT ||--o{ MOTION : mociones
    ROUND |o--o{ MOTION : "moción de la ronda"
    ROUND ||--o{ DEBATE : debates
    ROUND ||--o{ ROUND_AVAILABILITY : disponibles
    VENUE |o--o{ DEBATE : sala
    DEBATE ||--|{ DEBATE_TEAM : equipos
    TEAM ||--o{ DEBATE_TEAM : juega
    DEBATE ||--o{ DEBATE_ADJUDICATOR : panel
    ADJUDICATOR ||--o{ DEBATE_ADJUDICATOR : asignado
    DEBATE ||--o{ BALLOT : versiones
    BALLOT ||--|{ BALLOT_SHEET : hojas
    BALLOT_SHEET ||--|{ SHEET_TEAM_RESULT : resultado
    BALLOT_SHEET ||--o{ SHEET_SPEECH_SCORE : notas
    BALLOT ||--|{ TEAM_RESULT : agregado
    BALLOT ||--o{ SPEECH_SCORE : agregado
    BALLOT ||--o{ BALLOT_PENALTY : penalizaciones
    BALLOT ||--o{ BALLOT_NOMINATION : nominaciones
    DEBATE ||--o{ FEEDBACK_SCORE : valoraciones
    ADJUDICATOR ||--o{ FEEDBACK_SCORE : recibe
    ADJUDICATOR ||--o{ CONFLICT : tiene
    ROUND ||--o{ ROUND_BYE : byes
    TEAM ||--o{ ROUND_BYE : descansa
    BREAK_CATEGORY ||--o{ BREAKING_TEAM : clasificados
    TEAM ||--o{ BREAKING_TEAM : clasifica
```

`CONFLICT` y `ROUND_AVAILABILITY` agrupan varias tablas (ver §3.5 y §3.6).

## 3. Entidades del MVP (fase 1)

### 3.1 Núcleo

**`Organization`** — asociación cliente y su identidad visual.
| Campo | Tipo | Notas |
|---|---|---|
| name | varchar(150) | nombre legal |
| display_name | varchar(80) | nombre visible en la web, p. ej. "Debate Alicante" |
| slug | slug | único; ruta de respaldo `/o/<slug>/` |
| domain | varchar null | dominio propio, único (p. ej. `tab.<dominio-de-ada>`) |
| logo, logo_dark, favicon | imagen | logo para tema claro y oscuro |
| primary_color, accent_color | char(7) | hexadecimal; se validan contraste AA contra blanco/negro |
| contact_email | email | remitente y respuesta de los correos |
| privacy_policy_url, legal_notice_url | url null | textos legales de la asociación |
| default_locale | varchar | `es` por defecto |

**`User`** (auth de Django, login por email) — `email` (único), `password`, `is_active`, `is_staff`. En fase 1 solo lo usan administradores y equipo de tab. Segundo factor opcional y bloqueo tras intentos fallidos (spec 000): sus tablas las aporta la librería que elija el plan.

**`Person`** — identidad global.
| Campo | Tipo | Notas |
|---|---|---|
| organization | FK | |
| full_name | varchar(150) | |
| display_name | varchar(80) | nombre corto opcional |
| email | citext null | `UNIQUE(organization, email)` cuando no es null |
| pronouns | varchar(30) null | opcional |
| user | O2O → User null | se vincula cuando la persona crea cuenta (fase 3) |

Datos mínimos a propósito (RGPD): nada de fecha de nacimiento, DNI ni teléfono en el MVP.

**`AuditLog`** (solo inserción) — `organization`, `tournament` null, `user` null, `action` (código, p. ej. `draw.generate`, `ballot.confirm`), `object_type`, `object_id`, `summary`, `data` JSONB (antes/después), `ip`, `created_at`. Índice por `(tournament, created_at)`.

### 3.2 Torneo y reglas

**`Tournament`**
| Campo | Tipo | Notas |
|---|---|---|
| organization | FK | |
| name, short_name | varchar | |
| slug | slug | `UNIQUE(organization, slug)`; se usa en URLs públicas |
| status | enum | `draft`, `active`, `finished`, `archived` (archivado = solo lectura) |
| start_date, end_date | date | `CHECK end_date >= start_date` |
| location | varchar null | |
| timezone | varchar | por defecto `Europe/Madrid` |
| is_public | bool | si la web pública existe |
| public_name_display | enum | `full`, `initials`, `hidden` (privacidad, menores) |
| adjudicator_code_required | bool | los enlaces de juez piden además un código entregado en persona (spec 011) |
| eballots_enabled | bool | por defecto false: los jueces pueden rellenar la boleta desde su enlace privado (spec 011) |
| team_feedback_enabled | bool | por defecto false: los equipos pueden valorar a sus jueces desde su enlace privado (spec 012) |
| usage_stats_enabled | bool | por defecto true: se cuentan las visitas a la web pública del torneo (spec 010) |
| public_scores | enum | `never`, `after_tournament`, `live`: cuándo se ven en público las puntuaciones detalladas (ítems y penalizaciones de cada equipo, o puntos de orador) |
| motion_released_at | timestamptz null | publicación de la moción única del torneo (`motion_scope = tournament`) |

**`FormatTemplate`** (por organización) y **`TournamentRules`** (1:1 con `Tournament`) comparten estos campos (modelo abstracto común). Los valores de la columna "Académico" salen del reglamento del III Torneo Nacional (ver [glosario](glosario.md#formatos-de-ada)); ⚠ = por confirmar con ADA.

| Campo | Tipo | Plantilla Académico | Plantilla BP |
|---|---|---|---|
| teams_per_debate | smallint `CHECK IN (2,4)` | 2 | 4 |
| side_labels | JSONB list[str] | `["A favor","En contra"]` | `["Cámara Alta a favor", …]` |
| speech_slots | JSONB list[slot] | 12 turnos (ver glosario) | 8 turnos |
| speakers_per_team_min / max | smallint | 2 / 5 | 2 / 2 |
| speech_assignment | enum | `free` (una persona puede hacer varias intervenciones) | `one_per_speaker` |
| min_distinct_speakers | smallint | 2 | 2 |
| lineup | enum | `optional` ⚠ (`off`, `optional`, `required`): si la boleta recoge quién hizo cada intervención; con puntos de orador es siempre `required` | `off` (`required` si se activan los puntos de orador) |
| iron_man_allowed | bool | — (solo con `one_per_speaker`) | ⚠ (solo con puntos de orador) |
| motion_scope | enum | `tournament` (la misma para todo el torneo) | `round` ⚠ |
| scoring_mode | enum | `team_items` (`team_items`, `speaker_scores` o `ranks_only`) | `ranks_only` (opción: `speaker_scores`) |
| rubric | JSONB list[item] null | los 13 ítems de 0 a 5 (ver glosario) | null |
| penalties | JSONB null | `{"warnings_per_minor": 2, "minor": 3, "serious": 5, "very_serious": "loss"}` | null |
| best_speaker_points | JSONB list[int] null | `[3,2,1]` | null |
| score_min / score_max / score_step | decimal(5,2) null | — (solo con `speaker_scores`) | 50 / 100 / 1 (solo con `speaker_scores`) |
| points_by_rank | JSONB list[int] | `[1,0]` | `[3,2,1,0]` |
| draws_allowed / points_for_draw | bool / smallint | false | false |
| winner_rule | enum | `declared` ⚠ (`by_totals` o `declared`) | `declared` (el panel ordena a los equipos) |
| allow_low_point_win | bool | true ⚠ | ⚠ (solo con `speaker_scores`) |
| ballot_mode | enum | `consensus` (`consensus` o `individual`) | `consensus` ⚠ |
| individual_score_aggregation | enum | `mean_all`, `mean_majority` | — |
| default_panel_size / trainees_allowed | smallint / bool | 2 (mínimo del reglamento) / ⚠ | 2 ⚠ / ⚠ |
| silent_prelims | bool | true (las rondas preliminares se crean silenciosas) | false ⚠ |
| pairing_method | enum | ⚠ (`slide`, `fold`, `random`) | — |
| pullup_rule | enum | ⚠ (`top`, `bottom`, `random`, `fewest_pullups`) | ⚠ |
| avoid_same_institution | bool | ⚠ | ⚠ |
| odd_team_policy | enum | ⚠ (`swing`, `bye`) | `swing` |
| bye_points | smallint | ⚠ (solo con `bye`) | — |
| adj_score_min / adj_score_max | decimal(4,2) | 1,0 / 5,0 ⚠ | idem |
| bp_position_cost | enum | — | `squared`, `entropy` |
| team_tiebreaks | JSONB list[str] | `["wins","score_total","who_beat_whom","serious_faults","minor_faults","warnings"]` | `["points","firsts","seconds","random"]` (con `speaker_scores`: `["points","speaker_total","firsts","seconds","random"]`) |
| speaker_tiebreaks | JSONB list[str] | `["best_speaker_points","best_speech_nominations","team_progress"]` | `[]` (con `speaker_scores`: `["total","average"]` ⚠) |
| speaker_min_rounds | smallint | — (solo con `speaker_scores`) | — (solo con `speaker_scores`) |
| own_institution_conflict | bool | genera conflicto juez–su institución | |
| prep_time_s, deliberation_s, feedback_s | int | 600 / 900 (cronómetro) | |
| elim_side_rule | enum | `in_room` (sorteo en la sala; además `higher_seed_chooses`, `random`, `balanced`) | `random` ⚠ |
| elim_scoring | enum | `winner_only` ⚠ (`winner_only` o `full`) | `winner_only` |
| elim_panel_size | smallint | ⚠ | 3 ⚠ |
| feedback_score_min / feedback_score_max | smallint | 1 / 10 | idem |

Columna BP: ADA no tiene reglamento propio de BP. La plantilla parte de su práctica (solo puestos, 3/2/1/0) y deja como opción los puntos de orador del circuito (ver [glosario](glosario.md#british-parliament-bp-4-equipos)).

Esquema de `speech_slots`: `{order, side, label, duration_s, kind: "speech"|"questions"|"reply", scored: bool, featured: str|null}`. `scored` solo se usa con puntos de orador. `featured` es la clave de la intervención destacada (p. ej. `intro`, `rebuttal_1`, `rebuttal_2`, `conclusion`), la misma en el turno de cada posición; null si no se nomina a nadie por ese turno.
Esquema de `rubric` (hoja de ítems): `{key, label, min, max, step}`.
Esquema de `penalties`: `warnings_per_minor` (cuántos avisos equivalen a una falta leve; null = no se convierten), `minor` y `serious` (puntos que resta cada falta leve y grave) y `very_serious` (`loss` = pierde el debate).
`best_speaker_points`: puntos de cada puesto de la nominación a mejor orador; su longitud es el número de nominados por debate.
Coherencia que valida el servicio: con `team_items`, `rubric` no es null y `score_*` no se usa; con `speaker_scores`, `score_*` es obligatorio, `lineup = required` y `rubric`, `penalties` y `best_speaker_points` son null. Con `ranks_only` todo lo anterior es null, `lineup = off` y las boletas son siempre de solo ganador o puestos (`Ballot.scoring = winner_only`); no hay clasificaciones individuales. `team_items` está especificado para 2 equipos por debate.
Las claves de desempate se validan contra la lista cerrada de claves de métrica del [glosario](glosario.md#métricas-de-clasificación); la spec 006 las calcula.

**`Round`**
| Campo | Tipo | Notas |
|---|---|---|
| tournament | FK | |
| seq | smallint | `UNIQUE(tournament, seq)` |
| name, abbreviation | varchar | "Ronda 1", "R1" |
| stage | enum | `prelim`, `elim` (spec 008) |
| draw_type | enum | `random`, `power_paired`, `manual`, `elimination` |
| status | enum | `setup` → `draw_draft` → `draw_confirmed` → `in_progress` → `completed` |
| starts_at | timestamptz null | |
| is_silent | bool | |
| break_category | FK null | solo eliminatorias |
| draw_seed | bigint null | semilla del último draw generado (reproducible); en el sorteo con ruleta de la ronda 1, de ella sale cada tirada (spec 003) |
| draw_released_at, motions_released_at, results_released_at | timestamptz null | publicación explícita |
| feedback_open | bool | los equipos pueden enviar la valoración de esta ronda desde su enlace (spec 012) |
| version | int | bloqueo optimista |

**`Motion`** — `tournament`, `round` null, `seq`, `text`, `infoslide` null, `short_name` null. `round` null = moción única del torneo (`motion_scope = tournament`). `UNIQUE(round, seq)` y `UNIQUE(tournament, seq) WHERE round IS NULL`. Visible en público solo si `round.motions_released_at` (moción de ronda) o `tournament.motion_released_at` (moción del torneo) no es null.

### 3.3 Participantes

**`Institution`** — `organization`, `name`, `code` (abreviatura). `UNIQUE(organization, code)`. Global: se reutiliza entre torneos.

**`Team`**
| Campo | Tipo | Notas |
|---|---|---|
| tournament | FK | |
| institution | FK null | null = equipo mixto/sin institución |
| name, short_name | varchar | `UNIQUE(tournament, name)` |
| code_name | varchar null | nombre en clave opcional |
| is_swing | bool | no clasifica |
| status | enum | `active`, `withdrawn`, `disqualified` |
| seed | smallint null | sembrado opcional para ronda 1 |
| needs_accessible_venue | bool | |
| private_url_key | varchar null | token aleatorio (≥ 128 bits) del enlace privado, único cuando no es null e invalidable; null = sin enlace (spec 012) |

**`Speaker`** — `tournament` (desnormalizado), `team`, `person`, `is_captain` bool. `UNIQUE(tournament, person)` (una persona, un equipo por torneo). `UNIQUE(team) WHERE is_captain` (un capitán por equipo). M2M `categories` → `SpeakerCategory`.

**`SpeakerCategory`** — `tournament`, `name`, `slug`, `is_public`, `min_rounds` null. Ej.: "Noveles".

**`Adjudicator`**
| Campo | Tipo | Notas |
|---|---|---|
| tournament | FK | |
| person | FK | `UNIQUE(tournament, person)` |
| institution | FK null | null = independiente |
| base_score | decimal(4,2) | nota/nivel; `CHECK base_score >= 0` en la BD y, en el servicio, dentro de `adj_score_min`–`adj_score_max` de las reglas del torneo |
| is_trainee | bool | solo puede ir como juez en prácticas |
| needs_accessible_venue | bool | |
| private_url_key | varchar null | token aleatorio (≥ 128 bits) del enlace privado, único cuando no es null e invalidable; null = sin enlace (spec 011) |
| access_code_hash, access_code_failures | varchar null, smallint | código de acceso del enlace (solo su hash) e intentos erróneos seguidos; con 5, el enlace queda bloqueado hasta que el tab lo reactiva (spec 011) |
| status | enum | `active`, `withdrawn` |

Los enlaces privados solo funcionan con `Tournament.status = active`. Cómo se reconoce un segundo dispositivo lo fija el plan de la spec 011.

**`Venue`** — `tournament`, `name`, `building` null, `priority` (mayor = mejor sala), `capacity` null, `is_accessible`, `status`. `UNIQUE(tournament, name)`.

### 3.4 Disponibilidad por ronda

`RoundTeamAvailability(round, team)`, `RoundAdjudicatorAvailability(round, adjudicator)`, `RoundVenueAvailability(round, venue)`, cada una con `UNIQUE` del par. Al crear una ronda se copian de la anterior (o se marcan todos los activos en la primera).

### 3.5 Conflictos

| Tabla | Campos | Restricciones |
|---|---|---|
| `AdjudicatorTeamConflict` | adjudicator, team, source (`manual`/`import`), note | `UNIQUE(adjudicator, team)` |
| `AdjudicatorInstitutionConflict` | adjudicator, institution, source (`auto`/`manual`/`import`), note | `UNIQUE(adjudicator, institution)` |
| `AdjudicatorAdjudicatorConflict` | adjudicator_a, adjudicator_b, note | `CHECK adjudicator_a_id < adjudicator_b_id`, `UNIQUE(a, b)` |
| `TeamInstitutionConflict` | team, institution, note | `UNIQUE(team, institution)` |

Un conflicto juez–institución equivale a conflicto con todos los equipos de esa institución. `source=auto` se genera desde `Adjudicator.institution` si `own_institution_conflict` está activo.

### 3.6 Draw

**`Debate`**
| Campo | Tipo | Notas |
|---|---|---|
| round | FK | |
| venue | FK null | `UNIQUE(round, venue) WHERE venue IS NOT NULL` |
| bracket | decimal(5,2) | puntos del bracket |
| room_rank | smallint | orden dentro de la ronda |
| importance | smallint | `CHECK BETWEEN -2 AND 2` |
| warnings | JSONB | avisos calculados (revancha, misma institución, desequilibrio de posición) |
| bracket_slot | smallint null | posición en el cuadro de eliminatorias (define quién se cruza después); `UNIQUE(round, bracket_slot)` |
| sides_confirmed | bool | por defecto true. False cuando las posiciones se sortean en la sala (`elim_side_rule = in_room`): el draw se publica sin posiciones y se fijan al introducir el resultado |
| result_status | enum | `none`, `draft`, `confirmed` (desnormalizado para listados) |
| version | int | bloqueo optimista |

**`DebateTeam`** — `debate`, `round` (desnorm.), `team`, `side` (smallint), `flags` JSONB (`pullup`, …).
Restricciones: `UNIQUE(debate, side)`, `UNIQUE(round, team)`, `CHECK side BETWEEN 0 AND 3`. Mientras `debate.sides_confirmed` es false, `side` es provisional y no se muestra.

**`DebateAdjudicator`** — `debate`, `round` (desnorm.), `adjudicator`, `role` (`chair` = juez principal, `panellist` = vocal, `trainee` = en prácticas).
Restricciones: `UNIQUE(round, adjudicator)`, `UNIQUE(debate) WHERE role = 'chair'`.

**`RoundBye`** — ronda sin rival para un equipo: bye por número impar en preliminares (spec 003) o pase directo en eliminatorias (spec 008). `round`, `team`, `reason` (`odd_teams`, `elim_seed`), `points` (smallint; los de `bye_points` en preliminares, 0 en eliminatorias). `UNIQUE(round, team)`.
Un bye no es un `Debate`: así la invariante "cada debate tiene exactamente `teams_per_debate` equipos" no tiene excepciones. Un equipo con bye no tiene `DebateTeam` en esa ronda (lo garantiza el servicio y se prueba).

### 3.7 Resultados

**`Ballot`**
| Campo | Tipo | Notas |
|---|---|---|
| debate | FK | |
| version | smallint | `UNIQUE(debate, version)` |
| status | enum | `draft`, `submitted`, `confirmed`, `discarded`; `UNIQUE(debate) WHERE status = 'confirmed'` |
| source | enum | `tab`, `eballot` (enviada por un juez desde su enlace, spec 011) |
| motion | FK null | moción debatida si hay varias |
| forfeit_side | smallint null | incomparecencia |
| entered_by | FK User null | |
| entered_by_adjudicator | FK null | juez que la rellenó, en una boleta electrónica |
| returned_reason | text null | motivo con el que el tab devolvió al juez una boleta enviada; la boleta vuelve a `draft` |
| confirmed_by, confirmed_at | FK User null, timestamptz null | |
| discard_reason | text null | obligatorio al descartar una confirmada |

`Ballot` lleva además `scoring` (`full`, `winner_only`): qué acta se usó, copiado de las reglas al crearla (`winner_only` en eliminatorias con `elim_scoring = winner_only`).

**`BallotSheet`** — `ballot`, `adjudicator` null (null = consenso). `UNIQUE(ballot, adjudicator)`.
**`SheetTeamResult`** — `sheet`, `debate_team`, `rank` (1 = mejor), `item_scores` JSONB null (`{clave del ítem: nota}`, solo con ítems de equipo), `score` decimal(6,2) null (suma de ítems o de puntos de orador; null en acta de solo ganador). `UNIQUE(sheet, debate_team)`, `UNIQUE(sheet, rank)`.
**`SheetSpeechScore`** — `sheet`, `debate_team`, `slot_order`, `speaker`, `score` decimal(5,2). Solo con puntos de orador. `UNIQUE(sheet, debate_team, slot_order)`.

Del debate entero, no de cada juez (las decide el panel):
**`BallotPenalty`** — `ballot`, `debate_team`, `kind` (`warning`, `minor`, `serious`, `very_serious`), `speaker` null (a quién se le señaló), `note` null. Una fila por aviso o falta.
**`BallotNomination`** — `ballot`, `kind` (`best_speaker`, `best_speech`), `rank` smallint null (puesto, solo `best_speaker`), `featured` varchar null (clave de la intervención destacada, solo `best_speech`), `speaker`, `points` smallint (los de `best_speaker_points`; 0 en `best_speech`). `UNIQUE(ballot, rank) WHERE kind = 'best_speaker'`, `UNIQUE(ballot, speaker) WHERE kind = 'best_speaker'`, `UNIQUE(ballot, featured) WHERE kind = 'best_speech'`.
**`BallotLineup`** — quién hizo cada intervención cuando no hay puntos de orador (`lineup` activado): `ballot`, `debate_team`, `slot_order`, `speaker`. `UNIQUE(ballot, debate_team, slot_order)`.

Agregados (se escriben al confirmar, en la misma transacción):
**`TeamResult`** — `ballot`, `debate_team`, `rank`, `points`, `is_win`, `item_total` null (puntuación de ítems), `penalty_total` (puntos restados), `score` null (puntuación global: ítems menos penalizaciones, o total de puntos de orador), `warnings`, `minor_faults`, `serious_faults`, `very_serious_faults` (recuentos tras convertir avisos en faltas leves), `margin` null, `votes_won`, `decided_by_jury` bool (el ganador no sale de las puntuaciones: empate o decisión contraria a ellas). `UNIQUE(ballot, debate_team)`.
**`SpeechScore`** — `ballot`, `debate_team`, `slot_order`, `speaker`, `score`, `is_iron`. Solo con puntos de orador. `UNIQUE(ballot, debate_team, slot_order)`.

Las clasificaciones solo leen `TeamResult`, `SpeechScore` y `BallotNomination` de boletas `confirmed`.

### 3.8 Break

**`BreakCategory`** — `tournament`, `name`, `slug`, `size`, `priority`, `is_general`, `institution_cap` null, `released_at` null. `UNIQUE(tournament, slug)`.
**`TeamBreakEligibility`** — M2M `(category, team)`.
**`BreakingTeam`** — `category`, `team`, `standing_rank`, `break_rank` null, `remark` enum null (`capped`, `ineligible`, `different_break`, `disqualified`, `withdrawn`, `manual`), `note`. `UNIQUE(category, team)`.

### 3.9 Valoración del feedback

**`FeedbackScore`** — nota que un equipo da al feedback de un juez de su debate (spec 009). `debate`, `team`, `adjudicator`, `score` smallint (dentro de `feedback_score_min`–`feedback_score_max`), `source` (`tab`, `team`: enviada por el equipo desde su enlace, spec 012), `entered_by` FK User null (null si la envió el equipo). `UNIQUE(debate, team, adjudicator)`.
El servicio garantiza (y se prueba) que `team` debate en `debate` y que `adjudicator` está en su panel. La nota de cada juez por ronda y su media se calculan; no se almacenan (M8).

### 3.10 Estadísticas de uso

Solo totales (spec 010). Ninguna tabla guarda direcciones de red, identificadores de navegador o de dispositivo, usuarios ni textos de búsqueda. Se ajustará con el plan de la spec.

**`UsageCount`** — recuento por minuto. `tournament`, `bucket_start` timestamptz (inicio del minuto), `kind` (`page_view`, `auto_refresh`, `search`, `search_empty`, `error`), `page_type` null (`draw`, `motion`, `results`, `standings`, `bracket`), `device_class` null (`mobile`, `desktop`, `other`), `count` int. `UNIQUE(tournament, bucket_start, kind, page_type, device_class)`. Las franjas de 5 minutos y el minuto con más visitas se calculan de aquí.

**`UsageTiming`** — histograma de tiempos de respuesta de las páginas públicas. `tournament`, `bucket_start` (franja de 5 minutos), `upper_ms` (límite del tramo), `count`. `UNIQUE(tournament, bucket_start, upper_ms)`. La mediana y el percentil 95 se calculan del histograma.

**`DailyVisitorCount`** — `tournament`, `day`, `visitors` int (estimación). `UNIQUE(tournament, day)`. Lo que hace falta para estimar los visitantes distintos de un día vive en la caché con caducidad inferior a 24 horas, nunca en la base de datos.

Las visitas tras cada publicación y los tiempos del equipo de tab por ronda se calculan cruzando estos recuentos con `AuditLog`; no se almacenan (M8).

## 4. Fase 2 (tabulación ampliada)

| Entidad | Campos clave | Para |
|---|---|---|
| `TournamentMembership` | user, tournament, role (`admin`, `tab`, `ca`, `adjudicator`) — `UNIQUE(user, tournament, role)` | Roles y permisos |
| `FeedbackQuestion` | tournament, seq, text, type (`score`,`text`,`bool`,`choice`), required, from_teams, from_adjudicators, choices | Feedback ampliado |
| `FeedbackSubmission` | debate, source_team null / source_adjudicator null, target_adjudicator, score, version, status | Feedback ampliado: al aceptarse, la nota de un equipo escribe su `FeedbackScore` |
| `FeedbackAnswer` | submission, question, value JSONB | Feedback ampliado |
| `Tournament.feedback_weight` | peso del feedback en la nota del juez | Asignación |

Las eliminatorias (`Round(stage=elim)` + `break_category` + `Debate.bracket_slot`) se adelantaron a la fase 1 (spec 008) porque el Nacional las necesita. La valoración del feedback (`FeedbackScore`, spec 009) también, en su forma mínima: el Nacional da un premio al mejor juez.

## 5. Fase 3 (app de debatientes)

| Entidad | Campos clave | Para |
|---|---|---|
| `Invitation` | person, email, token_hash, expires_at, accepted_at | Alta de cuentas vinculadas a `Person` |
| `Consent` | user, kind (`terms`, `privacy`, `parental`), version, granted_at, parent_email null | RGPD y menores |
| `Device` | user, push_token (único), platform, app_version, locale, last_seen_at, is_active | Push |
| `NotificationPreference` | user, category, enabled — `UNIQUE(user, category)` | Preferencias |
| `ScheduleItem` | tournament, round null, title, starts_at, ends_at, location, notify_on_change | Horario en vivo |
| `Notification` | organization, tournament null, category, title, body, data JSONB (enlace profundo), audience (`tournament`, `team`, `person`, `adjudicators`), audience_ref, created_by, scheduled_for, status, sent_at | Avisos |
| `NotificationDelivery` | notification, device, user, ticket_id, status, error_code, receipt_checked_at | Entrega y limpieza de tokens |
| `UserNotification` | user, notification, read_at | Bandeja de avisos en la app |

## 6. Invariantes que la BD debe garantizar (resumen para tests)

1. Un equipo juega como máximo un debate por ronda. (`UNIQUE(round, team)`)
2. Un juez está como máximo en un debate por ronda. (`UNIQUE(round, adjudicator)`)
3. Una posición por equipo y debate. (`UNIQUE(debate, side)`)
4. Un único juez principal por debate. (`UNIQUE(debate) WHERE role='chair'`)
5. Una única boleta confirmada por debate. (`UNIQUE(debate) WHERE status='confirmed'`)
6. Una sala como máximo en un debate por ronda. (`UNIQUE(round, venue)`)
7. Una persona en un único equipo por torneo. (`UNIQUE(tournament, person)` en `Speaker`)
8. Un capitán como máximo por equipo. (`UNIQUE(team) WHERE is_captain`)
9. En una boleta, cada puesto de mejor orador y cada intervención destacada tienen un único nominado, y nadie ocupa dos puestos de mejor orador. (`UNIQUE` parciales de `BallotNomination`)
10. Una valoración de feedback por equipo, juez y debate. (`UNIQUE(debate, team, adjudicator)`)

Invariantes que garantiza el código (y se prueban): número de equipos por debate = `teams_per_debate`; un equipo con bye (`RoundBye`) no juega ningún debate en esa ronda; nota de juez dentro del rango de las reglas; ítems y puntos de orador dentro de rango y paso; puntuación global = ítems − penalizaciones, nunca menor que 0; coherencia ganador/puntuaciones según `winner_rule`; un equipo con falta muy grave pierde su debate; nominados y penalizados pertenecen a un equipo del debate; valoraciones de feedback solo de equipos del debate a jueces de su panel; nada público sin `*_released_at`.
