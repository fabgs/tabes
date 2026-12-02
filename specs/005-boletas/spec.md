# Spec 005 — Boletas

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 |
| Depende de | 000, 003, 004 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Que el equipo de tab introduzca el resultado de cada debate a partir del acta en papel, con validaciones que impidan resultados imposibles, un paso de confirmación y la posibilidad de corregir sin perder la versión anterior.

Lo que recoge la boleta depende del modo de puntuación del torneo (ver [glosario](../../docs/glosario.md)):
- **Ítems de equipo** (el del Académico de ADA): ganador, hoja de ítems de cada equipo, avisos y faltas, y nominaciones a mejor orador y a mejor intervención.
- **Puntos de orador** (opción de BP, lo habitual en el circuito): puesto de cada equipo y puntos de cada intervención.
- **Solo puestos** (el del BP de ADA): nada más que el puesto de cada equipo.

## 2. Actores
Miembro del equipo de tab. (En fase 2, el juez desde su móvil con el mismo formulario y las mismas validaciones.)

## 3. Historias de usuario
- Como tab, quiero ver qué debates de la ronda tienen ya resultado y cuáles faltan.
- Como tab, quiero teclear el acta de un debate en un par de minutos y que el sistema sume por mí y me avise si algo no cuadra.
- Como tab, quiero anotar los avisos y las faltas de cada equipo para que se resten solos y cuenten en los desempates.
- Como tab, quiero anotar a quién han nombrado los jueces mejor orador y mejor de cada intervención, para tener al final los premios individuales sin recontar papeles.
- Como tab, quiero que otra persona confirme lo que he tecleado para evitar errores.
- Como tab, quiero corregir un resultado ya confirmado dejando constancia del motivo.

## 4. Requisitos funcionales

### Generales
- **RF-005-01** — El sistema deberá mostrar el estado de resultados de la ronda: total de debates, sin boleta, en borrador, pendientes de confirmar y confirmadas.
- **RF-005-02** — El sistema deberá ofrecer un formulario por debate adaptado al modo de puntuación del torneo y al tipo de acta de la ronda (completa o solo ganador), con la moción debatida si la ronda tenía varias.
- **RF-005-03** — El sistema deberá permitir guardar una boleta como borrador y enviarla a confirmar. Si el torneo exige doble control, la confirmación deberá hacerla un usuario distinto del que la introdujo.
- **RF-005-04** — Cuando se confirme una boleta, el sistema deberá fijar sus resultados para la clasificación y registrar quién y cuándo.
- **RF-005-05** — El sistema no deberá permitir editar una boleta confirmada; para corregir, se crea una versión nueva y, al confirmarla, la anterior pasa a descartada con el motivo indicado.
- **RF-005-06** — El sistema deberá permitir registrar una incomparecencia: el equipo presente gana y la boleta no lleva puntuaciones ni nominaciones.
- **RF-005-07** — Cuando todas las boletas de una ronda estén confirmadas, el sistema deberá permitir marcar la ronda como completada.
- **RF-005-08** — En modo de consenso, el sistema deberá recoger una única hoja por debate. En modo de voto individual, deberá recoger una hoja por juez del panel (sin contar a los jueces en prácticas), decidir el resultado por mayoría y calcular las puntuaciones según la agregación configurada (media de todos o de la mayoría). Si los votos empatan, decide la hoja del juez principal y queda anotado.
- **RF-005-09** — Si la regla de ganador es "por puntuación", el sistema deberá calcular el ganador o los puestos a partir de las puntuaciones y mostrarlos. Si es "declarado", deberá pedir el ganador que consta en el acta; si contradice las puntuaciones y el torneo no lo permite, deberá impedir guardar; si lo permite, deberá pedir confirmación y marcar el resultado como "decidido por el jurado".
- **RF-005-10** — Si el torneo no permite empates y dos equipos de un debate de 2 equipos tienen la misma puntuación, el sistema deberá pedir el ganador que decidió el jurado y marcar el resultado como "decidido por el jurado".
- **RF-005-11** — Si las posiciones del debate se sortearon en la sala y aún no constan, el sistema deberá pedir qué equipo ocupó cada posición antes de guardar el resultado.
- **RF-005-12** — Si el torneo puntúa por solo puestos, o la ronda usa acta de solo ganador, el sistema deberá pedir únicamente el resultado: el ganador en debates de 2 equipos; en debates de 4, el puesto de cada equipo del 1.º al 4.º sin repetir (en eliminatorias, basta con los equipos que avanzan); y, si las hubo, las faltas muy graves.

### Ítems de equipo
- **RF-005-13** — El sistema deberá pedir, para cada equipo, la nota de cada ítem de la hoja de ítems del torneo, y calcular y mostrar la puntuación de ítems (la suma) mientras se teclea.
- **RF-005-14** — El sistema deberá rechazar notas de ítem fuera del rango o que no sean múltiplo del paso configurado.
- **RF-005-15** — El sistema deberá permitir anotar, para cada equipo, sus avisos, faltas leves, faltas graves y faltas muy graves, cada uno con la persona a la que se señaló y una nota, ambas opcionales.
- **RF-005-16** — El sistema deberá convertir los avisos de un equipo en faltas leves según la regla del torneo (por defecto, cada 2 avisos en un mismo debate son una falta leve), restar a la puntuación de ítems los puntos de cada falta leve y grave, y mostrar la puntuación global resultante.
- **RF-005-17** — Si un equipo recibe una falta muy grave, el sistema deberá darle el debate por perdido, tengan los equipos las puntuaciones que tengan, y ofrecer al tab descalificarlo del torneo (RF-001-14).
- **RF-005-18** — El sistema deberá pedir las nominaciones a mejor orador del debate: tantas personas distintas como puestos configure el torneo (por defecto 3), en orden, elegidas entre los oradores de los equipos del debate, y asignarles los puntos de cada puesto (por defecto 3, 2 y 1).
- **RF-005-19** — El sistema deberá pedir, para cada intervención destacada del formato, la persona nombrada mejor de esa intervención en el debate, elegida entre los oradores de los equipos del debate.
- **RF-005-20** — Si el torneo recoge quién hizo cada intervención, el sistema deberá permitir anotarlo por equipo, admitiendo que una misma persona haga varias; deberá avisar, sin impedir guardar, si en un equipo intervienen menos personas que el mínimo del formato, y deberá rechazar una nominación a mejor intervención de alguien que no hizo esa intervención.
- **RF-005-21** — El sistema deberá permitir guardar y confirmar una boleta sin nominaciones o con menos de las previstas, avisando de las que faltan.

### Puntos de orador
- **RF-005-22** — El sistema deberá pedir, para cada turno puntuable, el orador que lo hizo y su puntuación, proponiendo por defecto el orden de oradores de la ronda anterior de cada equipo.
- **RF-005-23** — El sistema deberá rechazar puntuaciones fuera del rango o que no sean múltiplo del paso del formato.
- **RF-005-24** — En debates de 4 equipos con ganador "por puntuación", el sistema deberá rechazar que dos equipos del mismo debate tengan el mismo total y que un equipo quede por delante de otro con más total.
- **RF-005-25** — Si el formato es de una intervención por orador, el sistema deberá rechazar que un mismo orador haga dos turnos salvo que el torneo permita iron-man; en ese caso pedirá confirmación y lo marcará.

## 5. Reglas de negocio y validaciones
- Puntuación de ítems de un equipo: suma de las notas de sus ítems. Puntuación global: puntuación de ítems menos penalizaciones. No baja de 0.
- Penalizaciones: las de las reglas del torneo. En la plantilla Académico, falta leve −3 y falta grave −5.
- Avisos: con la regla "2 avisos = 1 falta leve", 2 avisos de un equipo en un debate cuentan como 1 falta leve y 0 avisos; 3 avisos, como 1 falta leve y 1 aviso. Los avisos no se arrastran de un debate a otro.
- Una falta muy grave no resta puntos: hace perder el debate. Los ítems del equipo, si constan en el acta, se guardan igual.
- Los avisos y las faltas son del equipo aunque se señalen a una persona.
- Las penalizaciones y las nominaciones son del debate, no de cada juez: con voto individual se introducen una sola vez.
- Las nominaciones a mejor orador y a mejor intervención pueden recaer en personas de cualquiera de los equipos del debate. Una misma persona puede ser nominada a mejor orador y a mejor intervención, y a varias intervenciones.
- Margen (2 equipos): diferencia de puntuaciones globales, positiva para quien tiene más. No existe en actas de solo ganador.
- Totales con puntos de orador: suma de las puntuaciones de los turnos puntuables de cada equipo. Debates de 4 equipos: puestos únicos 1–4; con ganador "por puntuación", mayor total = mejor puesto. Los turnos no puntuables no piden nota.
- Puntos de equipo según la tabla de puntos por puesto del torneo.
- Con solo puestos o con acta de solo ganador no hay ítems, puntos de orador ni nominaciones.
- En debates de 4 equipos, un equipo que no se presenta queda 4.º.

## 6. Criterios de aceptación
- **AC-005-01** — Dado un torneo por ítems con la hoja de 13 ítems de 0 a 5, cuando introduzco para "A favor" las notas 4, 4, 3, 5, 4, 3, 4, 4, 3, 4, 5, 4 y 3, entonces su puntuación de ítems es 50 y se muestra antes de guardar.
- **AC-005-02** — Dada esa hoja con paso 1, cuando introduzco 6 o 3,5 en un ítem, entonces el formulario lo rechaza indicando el rango y el paso.
- **AC-005-03** — Dado un equipo con 50 de puntuación de ítems, una falta leve y una falta grave (−3 y −5), cuando guardo, entonces su puntuación global es 42 y constan 1 falta leve y 1 falta grave.
- **AC-005-04** — Dado un equipo con 50 de puntuación de ítems y la regla "2 avisos = 1 falta leve", cuando anoto 3 avisos, entonces constan 1 falta leve y 1 aviso y su puntuación global es 47.
- **AC-005-05** — Dado un debate en el que "En contra" tiene 55 de puntuación global y "A favor" 40, cuando anoto una falta muy grave a "En contra", entonces gana "A favor" y se me ofrece descalificar a "En contra".
- **AC-005-06** — Dada la regla de ganador "declarado" sin permitir decisiones contrarias a la puntuación, cuando declaro ganador a "A favor" con 42 frente a 47 de "En contra", entonces no se puede guardar.
- **AC-005-07** — Dada la misma boleta en un torneo que sí lo permite, cuando declaro ganador a "A favor" y confirmo el aviso, entonces se guarda y el resultado queda marcado como "decidido por el jurado".
- **AC-005-08** — Dada la regla de ganador "por puntuación" sin empates, cuando ambos equipos tienen 45 de puntuación global, entonces el formulario pide el ganador y el resultado queda marcado como "decidido por el jurado".
- **AC-005-09** — Dadas las nominaciones a mejor orador 1.º Ana (A favor), 2.º Luis (En contra) y 3.º Marta (A favor), cuando confirmo la boleta, entonces Ana recibe 3 puntos, Luis 2 y Marta 1.
- **AC-005-10** — Dada una boleta en la que elijo a Ana como 1.º y como 3.º mejor orador, cuando guardo, entonces se rechaza indicando que cada puesto es de una persona distinta.
- **AC-005-11** — Dado un debate entre "Equipo 1" y "Equipo 2", cuando elijo la mejor conclusión, entonces solo puedo elegir entre los oradores de esos dos equipos.
- **AC-005-12** — Dado un torneo que recoge quién hizo cada intervención y un mínimo de 2 personas por equipo, cuando anoto que Ana hizo las 5 intervenciones de "A favor", entonces se muestra el aviso "Solo interviene 1 persona; el mínimo es 2" y se puede guardar.
- **AC-005-13** — Dada una ronda eliminatoria con acta de solo ganador, cuando abro la boleta, entonces solo se pide el ganador; al confirmarla, no hay ítems ni nominaciones y la clasificación de la fase clasificatoria no cambia.
- **AC-005-14** — Dado un debate de cuartos con las posiciones sorteadas en la sala, cuando abro la boleta, entonces no puedo guardarla sin indicar qué equipo fue "A favor".
- **AC-005-15** — Dado un debate de cuartos en el que "En contra" no se presenta, cuando registro la incomparecencia, entonces gana "A favor" y la boleta no tiene ítems ni nominaciones.
- **AC-005-16** — Dado un torneo por puntos de orador con rango 60–80 y paso 0,5, cuando introduzco 80,5 o 72,3, entonces el formulario lo rechaza indicando el rango y el paso.
- **AC-005-17** — Dado un torneo de 4 equipos por debate, por puntos de orador y con ganador "por puntuación", cuando introduzco puntuaciones, entonces los puestos se calculan solos y no puedo asignar el 1.º a un equipo con menos total que otro.
- **AC-005-18** — Dado un torneo de una intervención por orador sin iron-man, cuando un orador aparece en dos turnos, entonces se rechaza.
- **AC-005-19** — Dado doble control activado, cuando el usuario que introdujo la boleta intenta confirmarla, entonces la acción no está disponible para él.
- **AC-005-20** — Dada una boleta confirmada, cuando creo una corrección y la confirmo con motivo "error de transcripción", entonces la anterior queda descartada con ese motivo, la clasificación usa la nueva y ambas siguen consultables.
- **AC-005-21** — Dado un panel de 3 jueces con voto individual en el que 2 dan ganador a "A favor", cuando confirmo, entonces gana "A favor" con 2 votos de 3.
- **AC-005-22** — Dado un panel de 2 jueces con voto individual en el que el juez principal vota "En contra" y el vocal "A favor", cuando confirmo, entonces gana "En contra" con 1 voto de 2 y consta que decidió el voto del juez principal.
- **AC-005-23** — Dada una ronda con 10 debates y 10 boletas confirmadas, entonces el estado muestra 10/10 y se puede marcar la ronda como completada.
- **AC-005-24** — Dada una boleta con un ítem fuera de rango, cuando guardo, entonces el foco va a un resumen de errores que indica qué ítem de qué equipo falla y qué rango se admite, con un enlace que lleva al campo.
- **AC-005-25** — Usando solo el teclado, puedo introducir un acta completa del formato Académico (26 ítems, una falta y 7 nominaciones) y enviarla a confirmar.
- **AC-005-26** — Dado un torneo de BP por solo puestos, cuando introduzco Cámara Alta a favor 2.º, Cámara Alta en contra 4.º, Cámara Baja a favor 1.º y Cámara Baja en contra 3.º y confirmo, entonces reciben 2, 0, 3 y 1 puntos de equipo y la boleta no tiene puntuaciones ni nominaciones; si pongo a dos equipos en el mismo puesto, se rechaza.

## 7. Casos límite
- Dos personas introduciendo a la vez la boleta del mismo debate: la segunda ve que ya existe un borrador.
- Penalizaciones mayores que la puntuación de ítems: la puntuación global se queda en 0.
- Falta muy grave a los dos equipos del mismo debate: el debate se confirma sin ganador (dos derrotas), con aviso. En una eliminatoria, el tab decide a mano quién avanza.
- Acta sin nominaciones (los jueces no las rellenaron): se confirma con aviso y se pueden añadir después con una corrección.
- Persona nominada que no consta en ningún equipo del debate (error del acta): no se puede elegir; el tab deja la nominación vacía.
- Equipo de 2 oradores con uno ausente en un formato de una intervención por orador (iron-man).
- Cambio de reglas de puntuación después de tener boletas (ver RF-000-07).

## 8. Requisitos no funcionales
- Formulario utilizable solo con teclado (tabulación en orden lógico) para introducir rápido: un acta completa del formato Académico en menos de 2 minutos.
- WCAG 2.2 AA. Cada error aparece en texto junto a su campo y en un resumen al principio del formulario. La puntuación calculada se anuncia a los lectores de pantalla sin mover el foco.
- Guardar una boleta < 500 ms.

## 9. Fuera de alcance
- Boletas electrónicas desde el móvil del juez (spec 011), que reutilizan estas validaciones.
- Doble entrada ciega (dos personas teclean por separado y se comparan): se valorará.
- Sanciones que no salen de un debate (por ejemplo, por conducta fuera de la sala): la descalificación se hace desde la gestión de equipos (spec 001).
- El discurso final de los tres mejores oradores y su veredicto: se celebran fuera de la herramienta.

## 10. Preguntas abiertas
- [ ] ¿Gana siempre el equipo con más puntuación global, o el jurado puede dar ganador al que tiene menos? Hasta saberlo, la plantilla usa ganador "declarado" y permite la contradicción con aviso. — ADA
- [ ] ¿Qué pasa si los dos equipos empatan a puntuación? Supuesto: decide el jurado (el juez principal si no hay consenso) y queda marcado. — ADA
- [ ] ¿Cada ítem es un entero de 0 a 5 o admite medios puntos? — ADA
- [ ] ¿Una hoja de ítems por equipo consensuada entre los jueces, o una por juez y se hace media? — ADA
- [ ] Dos avisos son una falta leve: ¿dentro del mismo debate o acumulados en el torneo? Supuesto: dentro del mismo debate. — ADA
- [ ] Con una falta muy grave, ¿qué se apunta en el acta: los ítems que tuviera el equipo o cero? — ADA
- [ ] ¿En las eliminatorias el acta recoge solo el ganador? ¿Se anotan faltas? ¿Hay nominaciones? — ADA
- [ ] ¿Quieren que se teclee la ficha de cada equipo (quién hizo cada intervención)? — ADA
- [ ] Pedir un acta en blanco y una rellenada (sin nombres) de fase clasificatoria y de eliminatoria. — ADA
- [ ] ¿Quieren doble control obligatorio? — ADA
- [ ] Incomparecencia en la fase clasificatoria: ¿gana el rival, como en eliminatorias? ¿Con qué puntuación de ítems cuenta para los desempates? — ADA
- [x] BP: ¿cómo se puntúa? — Solo puestos (3-2-1-0), como en el último torneo de BP de ADA; los puntos de orador de 50 a 100 quedan como opción por torneo.
- [ ] BP: en un torneo nacional hay nominaciones por equipos e individuales, pero no se sabe cómo se hacen. Hasta saberlo, la boleta de BP no las recoge. — ADA

## Historial
- 2026-11-25 — creación.
- 2026-11-26 — accesibilidad: AC-005-10 y requisito de errores accesibles.
- 2026-12-02 — dependencias: se añade la 004, porque el voto individual (RF-005-09, AC-005-07) necesita el panel asignado.
- 2026-12-02 — reescrita para coincidir con el reglamento del III Torneo Nacional: dos modos de puntuación (ítems de equipo y puntos de orador), hoja de ítems, avisos y faltas, nominaciones a mejor orador y a mejor intervención, acta de solo ganador y posiciones sorteadas en la sala. Se renumeran los RF y los AC; los ID citados en las entradas anteriores de este historial son los de la versión previa. La puntuación de BP quedó entonces por definir.
- 2026-12-02 — BP definido: modo solo puestos (RF-005-12, AC-005-26); los puntos de orador quedan como opción.
- 2026-12-02 — las boletas electrónicas pasan a la primera entrega como spec 011.
