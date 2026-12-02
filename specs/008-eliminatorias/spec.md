# Spec 008 — Rondas eliminatorias

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 (adelantada desde la fase 2: el Nacional la necesita) |
| Depende de | 004, 005, 006, 007 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Llevar el torneo desde el break hasta la final: generar el cuadro de eliminatorias a partir de los equipos clasificados, hacer avanzar a los ganadores ronda a ronda y publicarlo.

## 2. Actores
Miembro del equipo de tab; público (cuadro publicado).

## 3. Historias de usuario
- Como tab, quiero generar los cuartos de final directamente desde el break confirmado.
- Como tab, quiero que, al confirmar los resultados de una eliminatoria, la siguiente ronda se prepare sola con los ganadores.
- Como tab, quiero publicar el cruce de una eliminatoria sin posiciones cuando estas se sortean en la sala, y anotarlas después con el resultado.
- Como público, quiero ver el cuadro del torneo hasta la final.

## 4. Requisitos funcionales
- **RF-008-01** — Cuando el tab confirme el break de una categoría, el sistema deberá permitir crear las rondas eliminatorias necesarias (p. ej. con 8 equipos en formato de 2: cuartos, semifinal y final).
- **RF-008-02** — En formato de 2 equipos, el sistema deberá emparejar la primera eliminatoria por siembra (1.º–8.º, 4.º–5.º, 2.º–7.º, 3.º–6.º con 8 equipos) de forma que los mejores sembrados no se crucen hasta el final.
- **RF-008-03** — En BP, el sistema deberá formar salas de 4 por siembra (con 8 equipos: 1-4-5-8 y 2-3-6-7; con 16: 1-8-9-16, 2-7-10-15, 3-6-11-14, 4-5-12-13) y hacer pasar a los 2 primeros de cada sala.
- **RF-008-04** — Si el número de clasificados no es potencia de 2 (formato de 2 equipos), el sistema deberá dar pase directo a los mejores sembrados en la primera eliminatoria.
- **RF-008-05** — El sistema deberá tratar las posiciones en eliminatorias según la regla configurada: sorteo en la sala (el sistema no las asigna: el debate se crea y se publica sin posiciones y se anotan al introducir el resultado), elige el mejor sembrado, sorteo hecho por el sistema o equilibrio de posiciones.
- **RF-008-06** — Cuando todas las boletas de una eliminatoria estén confirmadas, el sistema deberá generar la siguiente con los equipos que avanzan, manteniendo el orden del cuadro.
- **RF-008-07** — El sistema deberá permitir configurar el tipo de acta de las eliminatorias (completa, como en las preliminares, o solo ganador) y el tamaño de panel.
- **RF-008-08** — En eliminatorias de 2 equipos no se permitirán empates, sea cual sea la configuración de las rondas preliminares.
- **RF-008-09** — El sistema deberá reutilizar la asignación de jueces (spec 004), las boletas (spec 005) y la publicación (spec 007), y mostrar en la web pública un cuadro con el avance de cada equipo.
- **RF-008-10** — Los resultados de eliminatorias no deberán afectar a la clasificación de equipos de las rondas preliminares ni a las puntuaciones y nominaciones de las clasificaciones individuales. Sí fijan la fase más avanzada que alcanza cada equipo, que desempata las clasificaciones individuales (spec 006).
- **RF-008-11** — Si un equipo no se presenta a una eliminatoria, el sistema deberá permitir registrar la incomparecencia (RF-005-06) y hacer avanzar al rival.

## 5. Reglas de negocio y validaciones
- El cuadro se fija al generar la primera eliminatoria; cambios manuales posteriores quedan en auditoría.
- Un equipo eliminado no aparece en rondas posteriores.
- Con sorteo en la sala, la siguiente eliminatoria se genera igual: las posiciones de cada debate quedan pendientes hasta su resultado.
- Fase más avanzada de un equipo: la última eliminatoria que disputó; el ganador de la final es el campeón.
- Un equipo descalificado tras el break se trata como un equipo retirado.
- Un pase directo (RF-008-04) no es un debate: el equipo avanza a la siguiente eliminatoria sin resultado ni puntos, y el cuadro lo muestra como pase directo.
- Equipo retirado tras el break: el tab decide si lo sustituye el siguiente clasificado (acción manual con motivo).

## 6. Criterios de aceptación
- **AC-008-01** — Dado un break confirmado de 8 equipos en Académico, cuando genero los cuartos, entonces los debates son 1–8, 4–5, 2–7 y 3–6, y los ganadores de 1–8 y 4–5 se enfrentan en semifinales.
- **AC-008-02** — Dado un break de 16 equipos en BP, cuando genero los cuartos, entonces hay 4 salas con siembras 1-8-9-16, 2-7-10-15, 3-6-11-14 y 4-5-12-13; al confirmar resultados, pasan los 2 primeros de cada sala a 2 semifinales.
- **AC-008-03** — Dado un break de 6 equipos en Académico, cuando genero la primera eliminatoria, entonces los sembrados 1.º y 2.º pasan directos y se juegan 3–6 y 4–5.
- **AC-008-04** — Dada una semifinal con las 2 boletas confirmadas, entonces la final se genera con los 2 ganadores y la regla de posiciones configurada.
- **AC-008-05** — Dado un torneo con eliminatorias jugadas, cuando consulto la clasificación de equipos de las rondas preliminares, entonces no ha cambiado.
- **AC-008-06** — Dado un cuadro publicado, cuando un visitante lo abre en el móvil, entonces ve cada ronda con los equipos, el ganador marcado y las rondas pendientes.
- **AC-008-07** — Dado un torneo Académico con posiciones por sorteo en la sala y un break de 8, cuando genero los cuartos, entonces los 4 debates se crean sin posiciones y se pueden confirmar y publicar así; al confirmar la boleta de 1–8 indicando que el 8.º fue "A favor", el cuadro lo muestra.
- **AC-008-08** — Dado un torneo con acta de solo ganador en eliminatorias, cuando confirmo las 4 boletas de cuartos indicando solo el ganador, entonces se generan las 2 semifinales con los ganadores.
- **AC-008-09** — Dada una semifinal en la que un equipo no se presenta, cuando registro la incomparecencia, entonces su rival pasa a la final.
- **AC-008-10** — Dado un torneo terminado con cuartos, semifinales y final, entonces la fase más avanzada es "campeón" para 1 equipo, "finalista" para 1, "semifinales" para 2, "cuartos" para 4 y "no pasó el break" para el resto.

## 7. Casos límite
- Break con empate en el corte sin resolver: no se pueden generar eliminatorias (spec 006).
- Varias categorías de break (general y noveles) con cuadros independientes.
- Final de BP con 4 equipos: solo hay un ganador (1.º puesto).
- Falta muy grave a los dos equipos de una eliminatoria: no avanza ninguno automáticamente; el tab decide a mano, con motivo.

## 8. Requisitos no funcionales
- Generar una ronda eliminatoria en < 1 s.

## 9. Fuera de alcance
- Re-siembra entre rondas (re-seeding) distinta del cuadro fijo.
- Rondas de repesca.

## 10. Preguntas abiertas
- [x] Tamaño del break del Nacional y número de eliminatorias. — Pasan 8 equipos: cuartos, semifinales y final (reglamento del III Torneo Nacional, art. 8).
- [x] ¿Quién elige posición en eliminatorias? — Se sortea entre los capitanes en la sala (art. 10).
- [x] ¿Se puntúa en eliminatorias? — La hoja de ítems no es obligatoria (art. 25).
- [ ] Si no se usa hoja de ítems, ¿el acta de una eliminatoria recoge solo el ganador? Supuesto: sí. — ADA
- [ ] ¿Cuántos jueces por sala en eliminatorias? ¿Siempre impares? — ADA
- [ ] Cruces de cuartos: ¿1.º contra 8.º, 2.º contra 7.º, 3.º contra 6.º y 4.º contra 5.º? — ADA
- [ ] Si un clasificado se retira antes de cuartos, ¿entra el noveno? — ADA
- [ ] ¿Hay break de noveles u otras categorías con cuadro propio en algún torneo? — ADA
- [ ] BP: ¿hacen eliminatorias en sus torneos? RF-008-03 sigue lo habitual en el circuito (salas de 4 por siembra, pasan 2). ¿Hay final de noveles? — ADA

## Historial
- 2026-11-25 — creación (adelantada de la fase 2, antigua 103).
- 2026-12-02 — dependencias: se añade la 007, porque el cuadro se publica en la web pública (RF-008-09, AC-008-06). Se aclara que un pase directo no es un debate.
- 2026-12-02 — ajuste al reglamento del III Torneo Nacional: posiciones sorteadas en la sala (RF-008-05), acta de solo ganador (RF-008-07), incomparecencia (RF-008-11) y fase más avanzada de cada equipo (RF-008-10); AC-008-07 a 10.
- 2026-12-02 — BP: siembra con 8 clasificados (RF-008-03).
