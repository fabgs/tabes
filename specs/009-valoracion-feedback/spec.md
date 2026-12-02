# Spec 009 — Valoración del feedback y mejor juez

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 (forma mínima adelantada desde la fase 2: el Nacional da un premio al mejor juez) |
| Depende de | 004 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Recoger la nota que cada equipo da al feedback de cada juez de su debate y calcular con ella la clasificación de jueces de la que sale el premio al mejor juez, sin recontar papeles a mano.

## 2. Actores
Miembro del equipo de tab. Los equipos valoran en papel o por el medio que use la organización; en esta spec las notas las teclea el tab.

## 3. Historias de usuario
- Como tab, quiero teclear las valoraciones de una ronda en una sola pantalla.
- Como tab, quiero ver qué valoraciones faltan para reclamarlas antes de que los equipos se vayan.
- Como tab, quiero la clasificación de jueces calculada sola, con la regla del reglamento, y poder comprobarla.
- Como juez, quiero que las notas que me ponen los equipos no sean públicas.

## 4. Requisitos funcionales
- **RF-009-01** — El sistema deberá ofrecer, por ronda preliminar, una pantalla con una fila por debate y, en ella, una casilla por cada pareja equipo–juez del panel, para introducir la valoración de ese equipo a ese juez.
- **RF-009-02** — El sistema deberá rechazar valoraciones que no sean números enteros dentro del rango configurado en el torneo (por defecto, de 1 a 10).
- **RF-009-03** — El sistema deberá mostrar, por ronda, cuántas valoraciones hay de las esperadas y cuáles faltan (equipo y juez).
- **RF-009-04** — El sistema deberá calcular la nota de cada juez en cada ronda como la suma de las valoraciones de todos los equipos de su debate.
- **RF-009-05** — Si en una ronda falta la valoración de algún equipo a un juez, esa ronda no deberá contar para ese juez.
- **RF-009-06** — El sistema deberá calcular la nota final de cada juez como la media aritmética de sus rondas contadas y mostrar la clasificación de jueces con: nota final, rondas juzgadas, rondas contadas y nota de cada ronda.
- **RF-009-07** — El sistema deberá permitir fijar un mínimo de rondas contadas para optar al premio (por defecto 1); los jueces que no lleguen se muestran aparte, sin puesto.
- **RF-009-08** — Si dos jueces tienen la misma nota final, el sistema deberá mostrarlos con el mismo puesto y marcarlos.
- **RF-009-09** — El sistema deberá permitir corregir o borrar una valoración; cada cambio quedará en auditoría con el valor anterior y el nuevo.
- **RF-009-10** — Las valoraciones y la clasificación de jueces solo serán visibles para el equipo de tab. No se publican en la web pública.

## 5. Reglas de negocio y validaciones
- Solo puede valorar a un juez un equipo que debatió en ese debate, y solo a los jueces de su panel.
- Se valora a todos los jueces del panel, sea cual sea su función en él.
- Cuentan las rondas preliminares. Las eliminatorias no se valoran.
- En formato de 2 equipos la nota de una ronda es la suma de 2 valoraciones (máximo 20 con el rango 1–10); en formato de 4 equipos, de 4.
- Un equipo comodín no valora; en su debate la ronda cuenta con las valoraciones de los demás equipos.
- Si el panel de un debate cambia después de introducir valoraciones, las de un juez que ya no está en el panel se conservan marcadas y no cuentan.
- La nota final se muestra con dos decimales y se compara sin redondear.

## 6. Criterios de aceptación
- **AC-009-01** — Dado un juez valorado con 8 y 9 en la ronda 1, con 7 y 10 en la ronda 2 y solo por un equipo (9) en la ronda 3, cuando consulto la clasificación de jueces, entonces su nota de las rondas 1 y 2 es 17, la ronda 3 no cuenta, su nota final es 17,00 y aparece "2 rondas contadas de 3".
- **AC-009-02** — Dado el rango 1–10, cuando introduzco 0, 11 o 7,5, entonces se rechaza indicando que debe ser un número entero de 1 a 10.
- **AC-009-03** — Dada una ronda con 10 debates de 2 equipos y 2 jueces cada uno, cuando hay 38 valoraciones introducidas, entonces el estado muestra "38 de 40" y lista las 2 que faltan con su equipo y su juez.
- **AC-009-04** — Dados tres jueces con notas finales 18,00, 17,50 y 18,00, entonces los dos de 18,00 aparecen como "1=" marcados como empatados y el otro, 3.º.
- **AC-009-05** — Dado un mínimo de 2 rondas contadas y un juez con una sola ronda contada de nota 20, entonces aparece aparte, sin puesto.
- **AC-009-06** — Dada una valoración de 8 ya guardada, cuando la corrijo a 6, entonces la nota de esa ronda y la nota final se recalculan y el cambio aparece en el log de auditoría con 8 y 6.
- **AC-009-07** — Dado un visitante sin sesión, cuando abre la dirección de la clasificación de jueces, entonces es redirigido al login; y la web pública del torneo no muestra valoraciones ni la clasificación de jueces en ninguna página.
- **AC-009-08** — Dado un debate cuyo panel son los jueces J1 y J2, cuando intento guardar una valoración para el juez J3, entonces se rechaza.
- **AC-009-09** — Usando solo el teclado, puedo introducir las 40 valoraciones de una ronda de 10 debates pasando de casilla en casilla en orden, y cada error se anuncia junto a su casilla y en un resumen.

## 7. Casos límite
- Juez que no juzgó ninguna ronda: no aparece.
- Juez con todas sus rondas sin contar: aparece aparte, sin nota final.
- Debate con incomparecencia: no hubo debate; no se esperan valoraciones.
- Equipo retirado después de valorar: sus valoraciones se conservan.
- Dos personas tecleando la misma ronda a la vez: la segunda ve los valores ya guardados y un aviso si pisa uno distinto.

## 8. Requisitos no funcionales
- Introducir las valoraciones de una ronda de 10 debates en menos de 5 minutos.
- Clasificación de 150 jueces en < 1 s.
- WCAG 2.2 AA. Cada casilla tiene una etiqueta que dice equipo y juez.
- Privacidad: las valoraciones no aparecen en logs ni en exportaciones públicas.

## 9. Fuera de alcance
- Que los equipos valoren desde el móvil con un enlace privado: spec 012, que amplía esta. Preguntas de texto, valoraciones entre jueces y que la valoración ajuste la nota de nivel del juez: sin spec todavía.
- Enseñar a cada juez sus valoraciones.
- Decidir el premio cuando hay empate: lo decide la organización.

## 10. Preguntas abiertas
- [ ] ¿Cómo recogen hoy las valoraciones (papel, formulario)? ¿Quién calcula la media? — ADA
- [ ] ¿La valoración es un número entero de 1 a 10? — ADA
- [ ] ¿Se valora también en las eliminatorias? Supuesto: no. — ADA
- [ ] ¿Hay un mínimo de rondas para optar al premio al mejor juez? ¿Cómo se desempata? — ADA
- [ ] ¿Se valora a los jueces en prácticas, si los hay? — ADA

## Historial
- 2026-12-02 — creación, a partir del reglamento del III Torneo Nacional (premio al mejor juez). Adelanta la parte mínima de la antigua spec 102.
- 2026-12-02 — la valoración desde el móvil pasa a tener spec propia (102).
- 2026-12-02 — la valoración desde el móvil pasa a la primera entrega como spec 012.
