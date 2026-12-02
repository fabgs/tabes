# Spec 101 — Boletas electrónicas

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 2 |
| Depende de | 005 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Que el juez rellene el acta de su debate en su móvil, desde un enlace privado, y llegue al equipo de tab lista para revisar y confirmar, sin que nadie la teclee desde el papel. El acta en papel sigue siendo posible en cualquier debate.

## 2. Actores
Juez (el juez principal del debate; con voto individual, cada juez del panel). Miembro del equipo de tab.

## 3. Historias de usuario
- Como juez principal, quiero rellenar el acta en el móvil con los equipos ya puestos y la suma hecha, para no calcular a mano ni entregar papeles.
- Como juez, quiero que no se pierda lo que llevo rellenado si cierro la página o me quedo sin cobertura.
- Como tab, quiero recibir las actas ya rellenadas para solo revisarlas y confirmarlas.
- Como tab, quiero ver qué jueces no han enviado su acta para ir a buscarlos.
- Como tab, quiero poder seguir tecleando un acta en papel cuando un juez no use el móvil.

## 4. Requisitos funcionales
- **RF-101-01** — El sistema deberá dar a cada juez del torneo un enlace privado propio, que no exige cuenta ni contraseña y que el tab puede enviar, mostrar como código QR o imprimir.
- **RF-101-02** — El tab deberá poder invalidar el enlace de un juez y generar otro; el anterior deberá dejar de funcionar en ese momento.
- **RF-101-03** — Cuando un juez abra su enlace, el sistema deberá mostrarle sus debates de las rondas con el emparejamiento publicado (sala, equipos, posiciones y estado de la boleta) y nada de los debates en los que no juzga.
- **RF-101-04** — En modo de consenso, solo el juez principal del debate deberá poder rellenar y enviar la boleta; el resto del panel la ve sin poder cambiarla. En modo de voto individual, cada juez del panel rellena y envía su propia hoja, salvo los jueces en prácticas.
- **RF-101-05** — El formulario del juez deberá pedir los mismos datos y aplicar las mismas validaciones que el del tab para el modo de puntuación del torneo y el tipo de acta de la ronda, y mostrar los totales calculados mientras se rellena.
- **RF-101-06** — Si las posiciones del debate se sortearon en la sala y aún no constan, el sistema deberá pedir al juez qué equipo ocupó cada posición antes de lo demás.
- **RF-101-07** — El sistema deberá guardar lo que el juez va rellenando sin que lo pida; al volver a abrir el enlace, deberá continuar donde lo dejó.
- **RF-101-08** — El sistema no deberá permitir al juez enviar una boleta con datos obligatorios sin rellenar, incluidas las nominaciones previstas, y deberá indicar cuáles faltan.
- **RF-101-09** — Cuando el juez envíe la boleta, el sistema deberá dejarla pendiente de confirmar para el tab, con quién la envió y cuándo. No deberá contar para la clasificación hasta que el tab la confirme.
- **RF-101-10** — Una boleta enviada no deberá poder cambiarla el juez. El tab deberá poder devolvérsela con un motivo; entonces vuelve a ser editable y el juez ve el motivo.
- **RF-101-11** — El tab deberá poder corregir una boleta recibida antes de confirmarla; el cambio quedará en auditoría con el valor anterior y el nuevo.
- **RF-101-12** — El tab deberá poder introducir la boleta desde el papel en cualquier momento. Si el juez tenía un borrador, el sistema deberá avisar al tab y, cuando la del tab se envíe a confirmar, descartar el borrador y mostrar al juez que el acta ya está introducida.
- **RF-101-13** — El estado de resultados de la ronda deberá mostrar, por debate, si el juez aún no ha abierto el acta, si la tiene en borrador o si la ha enviado.
- **RF-101-14** — El sistema deberá permitir activar o desactivar las boletas electrónicas en cada torneo. Desactivadas, el enlace del juez muestra sus debates sin formulario.
- **RF-101-15** — El enlace del juez no deberá mostrar resultados de otros debates, clasificaciones ni las valoraciones que los equipos hacen de él.

## 5. Reglas de negocio y validaciones
- El juez cuenta como la persona que introdujo la boleta: con doble control, la confirma cualquier miembro del tab.
- Una boleta enviada por un juez es una boleta como las demás: como mucho una confirmada por debate, y una confirmada se corrige con una versión nueva, que solo crea el tab.
- Un enlace da acceso solo a los debates de ese juez en ese torneo.
- Las incomparecencias las registra el tab, no el juez.
- Si cambia el juez principal de un debate con un borrador empezado, el borrador pasa al nuevo juez principal.
- Si se retira a un juez del panel después de enviar su boleta, la boleta se conserva pendiente y el tab decide si la confirma o la descarta.

## 6. Criterios de aceptación
- **AC-101-01** — Dado el juez J1, principal del debate de la sala 1 en la ronda 4 (equipo A a favor, equipo B en contra) y sin más debates en esa ronda, cuando abre su enlace, entonces ve ese debate con sus equipos y posiciones y ningún otro debate de la ronda.
- **AC-101-02** — Dado un torneo por ítems de equipo, cuando J1 puntúa al equipo A con 4, 4, 3, 5, 4, 3, 4, 4, 3, 4, 5, 4, 3 y al B con 4, 5, 4, 4, 4, 4, 3, 4, 4, 3, 4, 4, 4, anota un aviso a A y una falta leve a B, completa las nominaciones, marca ganador a A y envía, entonces ve 50 y 48 como puntuaciones globales antes de enviar, el tab encuentra la boleta pendiente de confirmar con esos valores y "enviada por J1", y la clasificación no cambia hasta que se confirma.
- **AC-101-03** — Dado un acta con el ítem 7 del equipo B sin puntuar, cuando J1 intenta enviarla, entonces no se envía y se le indica ese ítem.
- **AC-101-04** — Dado un torneo en modo de consenso y J2, juez del mismo panel que no es el principal, cuando abre su enlace, entonces ve el debate y el estado del acta, pero no puede rellenarla ni enviarla.
- **AC-101-05** — Dado que J1 ha puntuado 10 ítems del equipo A y cierra la página, cuando vuelve a abrir su enlace, entonces encuentra esos 10 valores.
- **AC-101-06** — Dado que el tab invalida el enlace de J1 y genera otro, cuando alguien abre el enlace antiguo, entonces ve que no es válido y ningún dato del torneo; el nuevo funciona.
- **AC-101-07** — Dada una boleta enviada por J1, cuando J1 intenta cambiarla, entonces no puede; cuando el tab se la devuelve con el motivo "falta anotar una falta leve", entonces J1 ve el motivo, puede corregirla y volver a enviarla, y la devolución queda en auditoría.
- **AC-101-08** — Dado un borrador de J1 para un debate, cuando el tab abre ese debate para teclear el acta en papel, entonces se le avisa de que el juez tiene un borrador; y cuando el tab envía la suya a confirmar, el enlace de J1 muestra que el acta ya está introducida y no deja rellenarla.
- **AC-101-09** — Dado el enlace de J1, cuando se usa para pedir la dirección del acta de un debate en el que J1 no juzga, entonces se rechaza sin mostrar datos de ese debate.
- **AC-101-10** — Dado un torneo de BP por solo puestos, cuando el juez principal pone a dos equipos en el 2.º puesto, entonces no puede enviar; cuando ordena a los cuatro del 1.º al 4.º, se envía sin puntuaciones ni nominaciones.
- **AC-101-11** — Dada una ronda de 8 debates con 3 actas enviadas por jueces, 2 en borrador y 3 sin abrir, cuando el tab consulta el estado de resultados, entonces ve esos tres números y qué debates hay en cada grupo.
- **AC-101-12** — Dado un torneo con las boletas electrónicas desactivadas, cuando J1 abre su enlace, entonces ve sus debates y ningún formulario.
- **AC-101-13** — En una pantalla de 360 px de ancho y usando solo el teclado, puedo rellenar y enviar un acta completa del formato Académico; cada control dice a qué ítem y a qué equipo corresponde.

## 7. Casos límite
- El mismo enlace abierto en dos dispositivos: vale lo último guardado y el otro dispositivo avisa de que hay cambios más recientes.
- Sin conexión al enviar: se avisa, no se pierde lo rellenado y se puede reintentar.
- El juez envía cuando el tab ya confirmó un acta tecleada: se rechaza el envío y se le muestra que el acta ya está introducida.
- Debate sin juez principal asignado: nadie puede rellenar el acta desde el móvil hasta que lo haya.
- Ronda cuyo emparejamiento se retira de lo público: los enlaces dejan de mostrar esos debates; los borradores se conservan.

## 8. Requisitos no funcionales
- Rellenar un acta del formato Académico (26 ítems, faltas y 7 nominaciones) en el móvil en menos de 3 minutos.
- Enviar un acta en menos de 2 s con todos los jueces de la ronda enviando a la vez.
- Los enlaces no se pueden adivinar ni deducir unos de otros, y no aparecen en logs.
- WCAG 2.2 AA; controles táctiles de al menos 24 × 24 px con separación.

## 9. Fuera de alcance
- Cuentas de juez con usuario y contraseña y permisos por rol (spec 104).
- Perfil de juez dentro de la app móvil (fase 3, repositorio `tabes-app`): mostrará estas mismas pantallas.
- Rellenar el acta sin conexión de principio a fin.
- Firma electrónica del acta.

## 10. Preguntas abiertas
- [ ] ¿El acta en papel firmada es obligatoria? ¿Puede quedar como respaldo y usarse la electrónica? — ADA
- [ ] ¿La rellena siempre el juez principal? ¿Deben dar su conformidad los demás jueces del panel? Supuesto: no. — ADA
- [ ] ¿Las nominaciones son obligatorias para que el juez pueda enviar? Supuesto: sí; el tab puede confirmar con menos, como en el papel. — ADA
- [ ] ¿Hay cobertura o wifi en las salas? — ADA
- [ ] ¿Se prueba en un simulacro o en un torneo pequeño antes de usarla en el Nacional? — ADA

## Historial
- 2026-12-02 — creación.
