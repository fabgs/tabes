# Spec 006 — Clasificaciones, desempates y break

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 |
| Depende de | 005 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Calcular en todo momento la clasificación de equipos con los criterios de desempate que configure cada torneo, las clasificaciones individuales (mejor orador y mejor de cada intervención, o puntos de orador, según el modo de puntuación) y determinar qué equipos pasan a eliminatorias (break) en cada categoría, señalando los empates que necesiten decisión humana.

## 2. Actores
Miembro del equipo de tab. (Publicación al público en la spec 007.)

## 3. Historias de usuario
- Como tab, quiero ver la clasificación actualizada en cuanto confirmo boletas.
- Como tab, quiero elegir el orden de los desempates del torneo.
- Como tab, quiero saber qué equipos pasan al break y si hay un empate en la línea de corte.
- Como tab, quiero saber en cualquier momento quién va primero a mejor orador y quién es el más nombrado en cada intervención, sin recontar actas.
- Como tab, quiero clasificaciones de oradores también por categorías (p. ej. noveles).
- Como tab, quiero ver la clasificación tal como estaba al acabar una ronda concreta.

## 4. Requisitos funcionales

### Equipos
- **RF-006-01** — El sistema deberá calcular la clasificación de equipos usando solo boletas confirmadas de rondas preliminares y excluyendo a los equipos comodín.
- **RF-006-02** — El sistema deberá ordenar a los equipos por la lista de métricas configurada, en orden; cada métrica solo se aplica si las anteriores empatan.
- **RF-006-03** — El sistema deberá ofrecer estas métricas de equipo: puntos de equipo, victorias, puntuación global acumulada, puntuación de ítems acumulada, total y media de puntos de orador, suma de márgenes, draw strength (suma de puntos de los rivales), enfrentamiento directo, número de faltas graves, de faltas leves y de avisos (en las tres, menos es mejor), número de primeros y de segundos puestos (debates de 4 equipos), votos de jueces ganados (voto individual) y sorteo (con semilla).
- **RF-006-04** — El enfrentamiento directo solo se aplicará cuando exactamente dos equipos sigan empatados y se hayan enfrentado; en otro caso se pasa a la métrica siguiente.
- **RF-006-05** — Si tras todas las métricas siguen empatados, el sistema deberá mostrarlos con el mismo puesto (p. ej. "5=") y marcarlos.
- **RF-006-06** — El sistema deberá mostrar, junto a cada equipo, el valor de cada métrica usada, para que el orden se pueda comprobar a mano.

### Individuales
- **RF-006-07** — En torneos por ítems de equipo, el sistema deberá calcular la clasificación a mejor orador con los puntos de las nominaciones a mejor orador de las rondas preliminares, y desempatar con la lista de métricas de oradores configurada (por defecto: número de nominaciones a mejor intervención y fase más avanzada alcanzada por su equipo).
- **RF-006-08** — En torneos por ítems de equipo, el sistema deberá calcular, para cada intervención destacada, la clasificación de personas por número de nominaciones a mejor de esa intervención en las rondas preliminares, desempatando por número de nominaciones a mejor orador y, después, por la fase más avanzada alcanzada por su equipo; y mostrar el "equipo ideal": la primera persona de cada intervención destacada.
- **RF-006-09** — En torneos por puntos de orador, el sistema deberá calcular la clasificación de oradores con las métricas: total, media, media recortada (sin mejor ni peor nota), desviación típica (menor es mejor) y número de rondas habladas, con un mínimo de rondas configurable para aparecer.
- **RF-006-10** — Si en una clasificación individual dos personas siguen empatadas tras todas las métricas, el sistema deberá mostrarlas con el mismo puesto y marcarlas como "decide el jurado", y permitir al tab anotar la decisión con un motivo.
- **RF-006-11** — El sistema deberá permitir filtrar las clasificaciones individuales por categoría de orador.
- **RF-006-12** — El sistema deberá generar la lista de mejores oradores (top N configurable; 3 en la plantilla Académico).

### Histórico y break
- **RF-006-13** — El sistema deberá permitir ver todas las clasificaciones a fecha de cualquier ronda completada.
- **RF-006-14** — El sistema deberá permitir definir categorías de break (general, noveles…) con tamaño, prioridad, equipos elegibles y límite opcional de equipos por institución.
- **RF-006-15** — Cuando el tab calcule el break de una categoría, el sistema deberá listar a los equipos elegibles en orden de clasificación, marcar los N que pasan y explicar las exclusiones: no elegible, superado el límite por institución, ya clasificado en una categoría de mayor prioridad, retirado o descalificado.
- **RF-006-16** — Si hay empate en la línea de corte del break, el sistema deberá marcarlo y no cerrar el break hasta que el tab lo resuelva a mano (con nota) o aplique sorteo.
- **RF-006-17** — El sistema deberá permitir ajustes manuales del break con motivo, registrados en auditoría.

## 5. Reglas de negocio y validaciones
- Puntuación global acumulada: suma de las puntuaciones globales (ítems menos penalizaciones) del equipo en sus debates. Puntuación de ítems acumulada: lo mismo sin restar penalizaciones.
- Faltas graves, faltas leves y avisos: recuentos de las boletas confirmadas, después de convertir avisos en faltas leves (spec 005). A igualdad en lo anterior, va por delante quien tiene menos.
- Una falta muy grave cuenta como derrota en ese debate; no es una métrica.
- Draw strength excluye a los rivales comodín.
- Los puntos de un bye (spec 003) se suman a los puntos de equipo y, si el torneo lo configura así, cuentan como victoria. Un bye no aporta puntuación, margen, rival ni faltas.
- Una incomparecencia cuenta como victoria del equipo presente, sin puntuación para ninguno de los dos.
- Las nominaciones solo cuentan en rondas preliminares. Las de una boleta descartada no cuentan.
- Fase más avanzada alcanzada por un equipo, de menor a mayor: no pasó el break, primera eliminatoria, …, finalista, campeón. Antes de las eliminatorias vale lo mismo para todos y no desempata.
- Media de oradores (puntos de orador): sobre los turnos efectivamente hablados; los iron-man cuentan una vez por turno.
- Un equipo retirado o descalificado sigue en la clasificación con los resultados que tenga, marcado, y no puede entrar al break. Sus oradores siguen en las clasificaciones individuales, marcados.
- Con solo puestos no hay puntuaciones ni nominaciones: la clasificación de equipos usa puntos de equipo y recuento de puestos, y no hay clasificaciones individuales.
- Categorías de break se procesan por prioridad: un equipo que pasa en la general no ocupa plaza en noveles (salvo configuración contraria).

## 6. Criterios de aceptación
- **AC-006-01** — Dado el fixture `standings_academico_6eq` (6 equipos, 4 rondas, con ítems, faltas y avisos conocidos), cuando calculo la clasificación con los desempates [victorias, puntuación global, enfrentamiento directo, faltas graves, faltas leves, avisos], entonces el orden y el valor de cada métrica coinciden exactamente con los calculados a mano en el fixture.
- **AC-006-02** — Dados dos equipos con 3 victorias y 168 de puntuación global en los que A ganó a B, con esos desempates, entonces A queda por delante.
- **AC-006-03** — Dados tres equipos X, Y y Z con 3 victorias y 168 de puntuación global, con faltas graves 0, 1 y 0 y faltas leves 1, 0 y 0, con esos desempates, entonces no se aplica el enfrentamiento directo y el orden es Z, X, Y.
- **AC-006-04** — Dado un break de 8 equipos donde el 8.º y el 9.º empatan en todas las métricas, cuando calculo el break, entonces se marca "empate en el corte" y no se puede confirmar hasta resolverlo.
- **AC-006-05** — Dado un límite de 2 equipos por institución y 3 equipos de la misma institución entre los 4 primeros, cuando calculo el break, entonces el tercero se marca "límite por institución" y pasa el siguiente elegible.
- **AC-006-06** — Dado un equipo descalificado que estaría 5.º y un break de 8, cuando calculo el break, entonces aparece marcado "descalificado" y pasa el 9.º.
- **AC-006-07** — Dadas Ana, con nominaciones a mejor orador 1.ª, 1.ª y 2.ª (8 puntos) y 2 nominaciones a mejor intervención, y Lucía, con 1.ª, 2.ª y 1.ª (8 puntos) y 1 nominación a mejor intervención, entonces Ana queda por delante en la clasificación a mejor orador.
- **AC-006-08** — Dadas las nominaciones a mejor conclusión de 4 rondas (Marta 3, Pablo 2, Inés 1), entonces Marta ocupa "Conclusión" en el equipo ideal, y el equipo ideal muestra una persona por cada una de las 4 intervenciones destacadas.
- **AC-006-09** — Dadas dos personas con 2 nominaciones a mejor primera refutación y las mismas nominaciones a mejor orador, antes de las eliminatorias, entonces aparecen empatadas y marcadas "decide el jurado"; cuando el equipo de una llega a semifinales y el de la otra cae en cuartos, entonces la primera queda por delante.
- **AC-006-10** — Dado un torneo con nominaciones en cuartos de final, cuando consulto la clasificación a mejor orador, entonces solo cuentan las de las rondas preliminares.
- **AC-006-11** — Dado un torneo con 4 rondas completadas, cuando consulto la clasificación "tras la ronda 2", entonces solo se usan las boletas de las rondas 1 y 2.
- **AC-006-12** — Dado un torneo de 4 equipos por debate, por puntos de orador, con desempates [puntos, total, primeros], entonces el equipo con más primeros puestos queda por delante cuando empatan en puntos y total.
- **AC-006-13** — Dado un torneo por puntos de orador, un orador con 2 rondas habladas y un mínimo de 3, entonces no aparece en la clasificación de oradores.
- **AC-006-14** — Dado un torneo de BP por solo puestos con desempates [puntos, primeros, segundos, sorteo], y dos equipos con 7 puntos tras 4 rondas, A con puestos 1.º, 1.º, 3.º y 4.º y B con 1.º, 2.º, 2.º y 4.º, entonces A queda por delante (2 primeros puestos frente a 1); y no existe clasificación de oradores.

## 7. Casos límite
- Equipo que no jugó una ronda (llegó tarde): tiene menos victorias y menos puntuación acumulada; no se compensa.
- Boleta corregida: la clasificación cambia al momento.
- Rondas silenciosas: se calculan igual, pero no se publican (spec 007).
- Persona nominada cuyo equipo se retira después: conserva sus nominaciones.
- Intervención destacada sin ninguna nominación: su puesto del equipo ideal queda vacío.

## 8. Requisitos no funcionales
- Clasificación de 200 equipos y 9 rondas en < 1 s.
- Cálculo determinista (el sorteo usa semilla guardada).
- WCAG 2.2 AA. Los empates y las marcas (retirado, descalificado, decide el jurado) se indican con texto, no solo con color.

## 9. Fuera de alcance
- Generación de rondas eliminatorias a partir del break (spec 008).
- El discurso final de los mejores oradores y la decisión del jurado sobre los premios: se celebran fuera de la herramienta; aquí solo se anota la decisión cuando hay empate (RF-006-10).
- El premio al mejor juez (spec 009).
- Rankings de la liga o temporada entre torneos (se valorará; el modelo de datos lo permite).

## 10. Preguntas abiertas
- [ ] La "puntuación de ítems" de la clasificación, ¿es antes o después de restar las penalizaciones? Supuesto: después (puntuación global). — ADA
- [ ] ¿El equipo ideal del torneo es la persona más nominada en cada intervención? ¿Cuentan solo las rondas de la fase clasificatoria? — ADA
- [ ] En el desempate del equipo ideal, "más nominaciones a mejor orador": ¿número de nominaciones o puntos? Supuesto: número. — ADA
- [x] BP: ¿orden de desempates? — Puntos de equipo → primeros puestos → segundos puestos → sorteo; con puntos de orador, el total del equipo va tras los puntos de equipo (lo habitual en el circuito).
- [ ] BP: ¿hay premios individuales o por equipos y cómo se deciden? — ADA
- [ ] ¿Categorías de break y de oradores (noveles…)? ¿Hay límite de equipos por institución en el break? — ADA
- [ ] Si hay bye, ¿cuenta como victoria en los desempates? ¿Con qué puntuación? — ADA

## Historial
- 2026-11-25 — creación.
- 2026-12-02 — los puntos de un bye cuentan como puntos de equipo.
- 2026-12-02 — reescrita para coincidir con el reglamento del III Torneo Nacional: métricas de puntuación global, ítems, faltas y avisos; clasificación a mejor orador por nominaciones y equipo ideal; los puntos de orador quedan para los torneos que los usen. Se renumeran los RF y los AC.
- 2026-12-02 — BP definido: clasificación por puntos de equipo y recuento de puestos (AC-006-14).
