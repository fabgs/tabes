# Glosario y formatos de ADA

Vocabulario común para specs, código e interfaz. En el código los identificadores van en inglés (columna "Código"); en la interfaz, en español.

## Términos del dominio

| Término (UI) | Código | Definición |
|---|---|---|
| Torneo | `Tournament` | Competición con varias rondas, participantes y reglas propias. |
| Institución | `Institution` | Centro, universidad o club al que pertenecen equipos y jueces. |
| Equipo | `Team` | Grupo de oradores que compite junto en un torneo. |
| Orador / debatiente | `Speaker` | Participación de una persona como miembro de un equipo en un torneo. |
| Capitán | `Speaker.is_captain` | Miembro que representa al equipo ante la organización. Uno por equipo. |
| Persona | `Person` | Identidad global (entre torneos) de un debatiente o juez. Base del histórico y de las cuentas de la app. |
| Juez | `Adjudicator` | Participación de una persona como juez en un torneo. Tiene una **nota** (nivel) usada para la asignación. |
| Sala | `Venue` | Aula donde se celebra un debate. |
| Ronda preliminar / fase clasificatoria | `Round(stage=prelim)` | Ronda abierta a todos los equipos; se empareja por sistema suizo. |
| Ronda eliminatoria / fase eliminatoria | `Round(stage=elim)` | Octavos, cuartos, semifinal, final. Solo equipos clasificados (spec 008). |
| Draw / emparejamiento | `Debate` + `DebateTeam` | Lista de debates de una ronda: quién contra quién, en qué posición y sala. |
| Ruleta / sorteo en directo | — | Forma de hacer el sorteo de la ronda 1 a la vista de los equipos: cada tirada saca un equipo; primero salen todos los "A favor" y después todos los "En contra" (spec 003). |
| Sistema suizo / power pairing | — | Emparejar equipos con puntuación similar ronda a ronda. |
| Bracket | `Debate.bracket` | Grupo de equipos con los mismos puntos de equipo antes de la ronda. |
| Pull-up | `DebateTeam.flags.pullup` | Equipo que sube a un bracket superior para completar un debate. |
| Revancha | — | Dos equipos que ya se han enfrentado. Se evita en formato de 2 equipos. |
| Posición / postura / lado | `DebateTeam.side` | A favor / En contra (Académico) o una de las 4 posiciones de BP. Se guarda como índice 0..N-1. |
| Equipo comodín (swing) | `Team.is_swing` | Equipo formado ad hoc para completar un número impar. No clasifica. |
| Bye | `RoundBye` | Ronda sin rival para un equipo (alternativa al swing). No es un debate. En eliminatorias se llama pase directo. |
| Moción / pregunta | `Motion` | Tema del debate. Puede tener **infoslide** (contexto). Puede ser una por ronda o la misma para todo el torneo. En el Académico de ADA se llama "pregunta". |
| Turno / intervención | `speech_slots` | Cada una de las partes del debate, con su posición y duración. |
| Intervención destacada | `speech_slots[].featured` | Turno para el que los jueces eligen al mejor de cada debate (en el Académico de ADA: exposición inicial, primera refutación, segunda refutación y conclusión). |
| Boleta / acta | `Ballot` | Resultado de un debate tal como lo decide el panel. Tiene versiones; solo una confirmada. ADA la llama "acta". |
| Hoja de boleta | `BallotSheet` | Lo que rellena un juez concreto (panel con voto individual) o el panel entero (consenso). |
| Modo de puntuación | `scoring_mode` | Cómo se puntúa un debate: por **ítems de equipo** (`team_items`), por **puntos de orador** (`speaker_scores`) o **solo puestos** (`ranks_only`: solo se anota el ganador o el puesto de cada equipo). |
| Hoja de ítems | `rubric` | Lista de criterios con los que el panel puntúa a cada equipo (modo ítems de equipo). |
| Ítem | `rubric[]` | Cada criterio de la hoja de ítems, con su rango. |
| Puntuación de ítems | `TeamResult.item_total` | Suma de las notas de los ítems de un equipo en un debate. |
| Puntuación global | `TeamResult.score` | Puntuación de ítems menos las penalizaciones. En modo puntos de orador, suma de los puntos de los oradores del equipo. |
| Aviso | `BallotPenalty(kind=warning)` | Amonestación sin penalización. Un número configurable de avisos equivale a una falta leve. |
| Falta leve / grave | `BallotPenalty(kind=minor/serious)` | Infracción que resta puntos a la puntuación de ítems del equipo. |
| Falta muy grave | `BallotPenalty(kind=very_serious)` | Infracción que hace perder el debate; la organización puede además descalificar al equipo. |
| Nominación a mejor orador | `BallotNomination(kind=best_speaker)` | Los jueces nombran a los mejores oradores de cada debate, en orden; cada puesto da puntos para el premio al mejor orador. |
| Nominación a mejor intervención | `BallotNomination(kind=best_speech)` | Los jueces nombran al mejor de cada intervención destacada del debate. |
| Equipo ideal | — | Premio a la persona más nominada en cada intervención destacada del torneo. |
| Panel | `DebateAdjudicator` | Jueces asignados a un debate: **juez principal** (`chair`), **vocales** (`panellist`) y **en prácticas** (`trainee`). |
| Juez principal | `DebateAdjudicator(role=chair)` | Dirige el panel. Si no hay consenso, su voto decide. |
| Importancia | `Debate.importance` | Prioridad del debate para recibir mejores jueces y salas (−2..+2). |
| Conflicto / incompatibilidad | `*Conflict` | Restricción: un juez no puede juzgar a un equipo, a una institución o junto a otro juez. |
| Puntos de equipo | `TeamResult.points` | Puntos por resultado, según la tabla de puntos por puesto del torneo: Académico 1/0 (victoria/derrota); BP 3/2/1/0. |
| Puntos de orador | `SpeechScore.score` | Nota individual por intervención, dentro del rango del formato (solo en modo puntos de orador). |
| Desempate | `team_tiebreaks` | Criterios ordenados que deciden la clasificación cuando hay igualdad. |
| Draw strength | `draw_strength` | Suma de los puntos de los rivales a los que se ha enfrentado un equipo. |
| Enfrentamiento directo (who-beat-whom) | `who_beat_whom` | Si dos equipos empatados se enfrentaron, gana quien venció ese debate. |
| Iron-man | `SpeechScore.is_iron` | En formatos de una intervención por orador, orador que interviene dos veces porque falta un compañero. |
| Break | `BreakingTeam` | Equipos que pasan a eliminatorias. Puede haber varias **categorías de break** (general, noveles…). |
| Ronda silenciosa | `Round.is_silent` | Ronda cuyos resultados no se publican hasta que el tab lo decida. |
| Publicar (liberar) | `*_released_at` | Hacer visible en la web pública el draw, las mociones o los resultados. Siempre acción explícita. |
| Equipo de tab | rol `tab` | Personas que gestionan el torneo en la herramienta. |
| CA (Chief Adjudicator) | rol `ca` | Responsable de jueces y mociones (fase 2: permisos propios). |
| Valoración del feedback | `FeedbackScore` | Nota que cada equipo da al feedback de cada juez de su debate. De ella sale el premio al mejor juez (spec 009). |
| Boleta electrónica | `Ballot(source=eballot)` | Boleta que el juez rellena desde el móvil con un enlace privado (fase 2). |
| Feedback ampliado | `FeedbackSubmission` | Cuestionario de equipos y jueces sobre los jueces, desde el móvil (fase 2). |

## Métricas de clasificación

Lista cerrada de claves que admiten `team_tiebreaks` y `speaker_tiebreaks` en las reglas del torneo. La spec 000 valida contra esta lista; la spec 006 define cómo se calcula cada una. Añadir una métrica es añadirla aquí y en la spec 006.

| Clave | Para | Métrica |
|---|---|---|
| `points` | equipos | Puntos de equipo |
| `wins` | equipos | Victorias (debates ganados) |
| `score_total` | equipos (ítems) | Puntuación global acumulada (ítems menos penalizaciones) |
| `item_total` | equipos (ítems) | Puntuación de ítems acumulada, sin restar penalizaciones |
| `speaker_total` | equipos (puntos de orador) | Total de puntos de orador |
| `speaker_average` | equipos (puntos de orador) | Media de puntos de orador |
| `margin_sum` | equipos | Suma de márgenes |
| `draw_strength` | equipos | Suma de los puntos de los rivales |
| `who_beat_whom` | equipos | Enfrentamiento directo (solo entre dos equipos empatados) |
| `serious_faults` | equipos (ítems) | Número de faltas graves (menos es mejor) |
| `minor_faults` | equipos (ítems) | Número de faltas leves (menos es mejor) |
| `warnings` | equipos (ítems) | Número de avisos (menos es mejor) |
| `firsts` | equipos (4 equipos por debate) | Número de primeros puestos |
| `seconds` | equipos (4 equipos por debate) | Número de segundos puestos |
| `votes_won` | equipos (voto individual) | Votos de jueces ganados |
| `random` | equipos | Sorteo con semilla guardada |
| `total` | oradores (puntos de orador) | Total de puntos |
| `average` | oradores (puntos de orador) | Media |
| `trimmed_average` | oradores (puntos de orador) | Media recortada (sin la mejor ni la peor nota) |
| `stdev` | oradores (puntos de orador) | Desviación típica (menor es mejor) |
| `rounds_spoken` | oradores (puntos de orador) | Número de rondas habladas |
| `best_speaker_points` | oradores (ítems) | Puntos por nominaciones a mejor orador |
| `best_speaker_nominations` | oradores (ítems) | Número de nominaciones a mejor orador |
| `best_speech_nominations` | oradores (ítems) | Número de nominaciones a mejor intervención |
| `team_progress` | oradores | Fase más avanzada que ha alcanzado el equipo del orador |

## Formatos de ADA

Fuentes: el **reglamento del III Torneo Nacional de Debate de Alicante** (marzo de 2026; se cita por artículo y no se guarda en el repositorio) para el formato Académico, y la configuración por defecto del [cronómetro de ADA](https://cronometro-ada.vercel.app/). Todos los valores son **configurables por torneo**. Lo marcado con ⚠ no lo dice el reglamento y hay que confirmarlo con ADA.

### Formato Académico (2 equipos)

- Equipos por debate: **2** → posiciones `0 = A favor`, `1 = En contra`.
- Tamaño de equipo: de **2 a 5** personas; deben intervenir **al menos 2**. El reparto es libre: una persona puede hacer varias intervenciones (art. 3). Cada equipo tiene un capitán (art. 4).
- La misma pregunta para todo el torneo (art. 5).
- Modo de puntuación: **ítems de equipo**. No hay puntos por orador.
- Puntos de equipo: victoria 1, derrota 0. Sin empates: el panel decide por consenso y, si no lo hay, decide el juez principal (art. 26 y 27).
- Panel: mínimo **2** jueces por debate en la fase clasificatoria (art. 22).

| # | Turno | Posición | Duración | Intervención destacada |
|---|---|---|---|---|
| 1 | Exposición inicial | A favor | 4:00 | sí |
| 2 | Examen cruzado a A favor | A favor (responde) | 2:00 | |
| 3 | Exposición inicial | En contra | 4:00 | sí |
| 4 | Examen cruzado a En contra | En contra (responde) | 2:00 | |
| 5 | Primera refutación | A favor | 5:00 | sí |
| 6 | Primera refutación | En contra | 5:00 | sí |
| 7 | Segunda refutación | A favor | 5:00 | sí |
| 8 | Segunda refutación | En contra | 5:00 | sí |
| 9 | Refutación cruzada | A favor | 1:30 | |
| 10 | Refutación cruzada | En contra | 1:30 | |
| 11 | Conclusión | En contra | 3:00 | sí |
| 12 | Conclusión | A favor | 3:00 | sí |

Orden y duraciones: art. 15. Parámetros que se pueden cambiar por torneo: número de refutaciones (por defecto 2) y si hay refutación cruzada y cuánto dura (por defecto sí, 1:30). El cronómetro llama a estos turnos "introducción", "preguntas cruzadas" y "refutación 3"; en la herramienta se usan los nombres del reglamento. Fases auxiliares del cronómetro: deliberación de jueces 10:00 y feedback 15:00.

**Hoja de ítems** (art. 29): 13 ítems por equipo, cada uno de **0 a 5** (⚠ ¿solo enteros?). Máximo 65.

1. Contextualización de la pregunta
2. Veracidad y verosimilitud de los argumentos
3. Profundidad y complejidad de los argumentos
4. Diversidad y veracidad de evidencias, citas y ejemplos
5. Adecuación a la premisa del debate
6. Refuta los argumentos del contrario
7. Uso adecuado de la lógica y ausencia de falacias
8. Preguntas (concesión, realización y respuestas)
9. Comienzos cautivadores y finales contundentes
10. Naturalidad y expresividad
11. Dominio del espacio
12. Contacto visual y dominio de voz y silencios
13. Equilibrio entre los miembros del equipo

**Penalizaciones** (art. 34 a 37). La puntuación global del equipo es su puntuación de ítems menos las penalizaciones (art. 26).

| Tipo | Efecto |
|---|---|
| Aviso | Sin penalización. Dos avisos equivalen a una falta leve (⚠ ¿dentro del mismo debate o acumulados en el torneo?). |
| Falta leve | −3 ítems |
| Falta grave | −5 ítems |
| Falta muy grave | Pérdida inmediata del debate o descalificación, a elección de la organización |

**Clasificación de la fase clasificatoria** (art. 11), por este orden: debates ganados → puntuación de ítems → enfrentamiento directo → menos faltas graves → menos faltas leves → menos avisos. En claves: `["wins", "score_total", "who_beat_whom", "serious_faults", "minor_faults", "warnings"]` (⚠ si "puntuación de ítems" es antes o después de restar las penalizaciones; por defecto, después).

**Estructura del Nacional** (art. 8 a 13): 4 rondas de fase clasificatoria por sistema suizo; la ronda 1 se sortea en directo en la reunión previa; pasan 8 equipos a cuartos, semifinales y final. En la fase clasificatoria hay feedback en cada ronda sin decir quién ha ganado (rondas silenciosas). En las eliminatorias las posturas se sortean entre capitanes en la sala, la hoja de ítems no es obligatoria (art. 25) y, si un equipo no se presenta, gana el rival.

**Premios individuales** (art. 30 a 33 y 40):

- **Mejor orador**: en cada debate los jueces nombran a los 3 mejores oradores (3, 2 y 1 puntos). Los 3 primeros de la fase clasificatoria dan un discurso tras la final. Desempate: más nominaciones a mejor intervención → fase más avanzada alcanzada por su equipo → decide el jurado.
- **Equipo ideal**: el mejor de cada intervención destacada (exposición inicial, primera refutación, segunda refutación y conclusión). Desempate: más nominaciones a mejor orador en la fase clasificatoria → fase más avanzada de su equipo → decide el jurado.
- **Mejor juez**: cada equipo valora de 1 a 10 el feedback de cada juez. En cada ronda el juez recibe la suma de las valoraciones de los dos equipos; su nota final es la media de las rondas contadas. Una ronda en la que un equipo no valora no cuenta.

### British Parliament (BP, 4 equipos)

ADA lo usa en otros torneos. No tiene reglamento propio de BP: en su último torneo de BP solo se anotaba el puesto de cada equipo en cada debate. Lo que sigue combina esa práctica con lo habitual en los torneos de BP en España (reglamento del [V Torneo de Debate Parlamentario Ciudad de Murcia](https://um.es/documents/856257/8728134/REGLAMENTO+V+Torneo+BP+Ciudad+de+Murcia.pdf/4aeb0eae-ba4d-4844-ab02-ab2aaef03919), basado en las reglas del WUDC, del CMUDE y de la UAM). Lo marcado con ⚠ hay que confirmarlo con ADA.

- Equipos por debate: **4**, 2 oradores por equipo, una intervención por orador.
- Posiciones: `0 = Cámara Alta a favor`, `1 = Cámara Alta en contra`, `2 = Cámara Baja a favor`, `3 = Cámara Baja en contra`.
- El panel ordena a los 4 equipos del 1.º al 4.º. Puntos de equipo: **1.º 3, 2.º 2, 3.º 1, 4.º 0**. Sin empates.
- Modo de puntuación por defecto: **solo puestos** (como lo hace ADA): la boleta recoge únicamente el puesto de cada equipo.
- Opción por torneo: **puntos de orador** (lo habitual en el circuito): cada orador recibe de 50 a 100 puntos y el equipo suma los de sus dos oradores.
- Clasificación con solo puestos: puntos de equipo → número de primeros puestos → número de segundos puestos → sorteo. Con puntos de orador, el total de puntos de orador del equipo va después de los puntos de equipo.
- Equipo que no se presenta: cuarto puesto, 0 puntos.
- Eliminatorias: salas de 4 por siembra y avanzan los 2 primeros de cada sala (con 8 clasificados: 1-4-5-8 y 2-3-6-7).

| # | Turno | Posición | Duración |
|---|---|---|---|
| 1 | Primer Ministro | Cámara Alta a favor | 7:00 |
| 2 | Líder de Oposición | Cámara Alta en contra | 7:00 |
| 3 | Viceprimer Ministro | Cámara Alta a favor | 7:00 |
| 4 | Vicelíder de Oposición | Cámara Alta en contra | 7:00 |
| 5 | Extensión de Gobierno | Cámara Baja a favor | 7:00 |
| 6 | Extensión de la Oposición | Cámara Baja en contra | 7:00 |
| 7 | Látigo de Gobierno | Cámara Baja a favor | 7:00 |
| 8 | Látigo de la Oposición | Cámara Baja en contra | 7:00 |

Sigue abierto ⚠:

- Nominaciones y premios individuales o por equipos en BP: no se sabe cómo se hacen. Con solo puestos no hay clasificación de oradores.
- Si ADA quiere usar puntos de orador en algún torneo.
- Tamaño de panel y cómo decide (lo habitual: mínimo 2 jueces; unanimidad, si no mayoría y, si no, el juez principal; paneles impares en eliminatorias).
- Rondas con resultado no anunciado, penalizaciones y final de noveles.

### Implicación para el sistema

La definición de turnos (`speech_slots`) vive en las reglas del torneo y alimenta cuatro cosas: el formulario de boleta (qué intervenciones se puntúan o para cuáles se nombra al mejor), el horario del torneo y, más adelante, el cronómetro integrado en la app y el cronómetro web, que podrá cargar el formato directamente desde el torneo.

El modo de puntuación (`scoring_mode`) decide qué pide la boleta y qué clasificaciones individuales existen: con ítems de equipo, hoja de ítems, penalizaciones y nominaciones; con puntos de orador, una nota por intervención; con solo puestos, nada más que el resultado. El Académico de ADA usa el primero; su BP, solo puestos, con los puntos de orador como opción.
