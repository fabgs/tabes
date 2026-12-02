# Spec 012 — Valoración de jueces desde el móvil

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 (adelantada desde las mejoras opcionales) |
| Depende de | 009 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Que cada equipo valore el feedback de sus jueces desde el móvil, con un enlace privado, al acabar el debate. Así el equipo de tab no teclea las notas y se pierden menos rondas por valoraciones que faltan.

## 2. Actores
Equipo (su capitán o cualquiera de sus miembros). Miembro del equipo de tab.

## 3. Historias de usuario
- Como equipo, quiero valorar a mis jueces en un momento desde el móvil, sin cuenta y sin papeles.
- Como tab, quiero que las valoraciones entren solas en la clasificación de jueces.
- Como tab, quiero ver qué equipos no han valorado para recordárselo antes de que se vayan.
- Como juez, quiero que las notas que me ponen los equipos no las vea nadie más que el tab.

## 4. Requisitos funcionales
- **RF-012-01** — El sistema deberá dar a cada equipo del torneo un enlace privado propio, que no exige cuenta ni contraseña y que el tab puede enviar, mostrar como código QR o imprimir.
- **RF-012-02** — El tab deberá poder invalidar el enlace de un equipo y generar otro; el anterior deberá dejar de funcionar en ese momento.
- **RF-012-03** — El tab deberá poder abrir y cerrar la valoración de cada ronda preliminar. Con la valoración cerrada, los equipos no pueden enviar.
- **RF-012-04** — Cuando un equipo abra su enlace, el sistema deberá mostrarle sus debates de las rondas con la valoración abierta, con los jueces de cada panel, y cuáles ha valorado ya.
- **RF-012-05** — El sistema deberá pedir, para cada juez del panel, un número entero dentro del rango del torneo, y no deberá permitir enviar la valoración de un debate si falta la de algún juez.
- **RF-012-06** — Cuando el equipo envíe, el sistema deberá guardar esas notas como las valoraciones de ese equipo a esos jueces, con que las envió el equipo y cuándo, y deberán contar desde ese momento en la clasificación de jueces.
- **RF-012-07** — Una valoración enviada no deberá poder cambiarla el equipo. El tab puede corregirla o borrarla, con registro en auditoría.
- **RF-012-08** — La pantalla de valoraciones del tab deberá distinguir, por ronda, las valoraciones enviadas por los equipos de las tecleadas por el tab, y listar los equipos que faltan por valorar.
- **RF-012-09** — El tab deberá poder seguir tecleando valoraciones entregadas en papel. Si el tab ya tecleó las de un equipo en un debate, el enlace de ese equipo deberá mostrar ese debate como valorado.
- **RF-012-10** — El enlace del equipo no deberá mostrar las valoraciones de otros equipos, la clasificación de jueces ni la nota de ningún juez.
- **RF-012-11** — El sistema deberá permitir activar o desactivar la valoración desde el móvil en cada torneo.
- **RF-012-12** — El enlace de un equipo solo deberá funcionar mientras el torneo esté en curso.
- **RF-012-13** — Después de abrir el enlace, la dirección que muestra el navegador no deberá contener la clave del enlace.
- **RF-012-14** — Si desde un mismo origen llegan más de 20 intentos con enlaces no válidos en 5 minutos, el sistema deberá avisar al tab con la hora y el número de intentos. Los enlaces válidos deberán seguir funcionando.
- **RF-012-15** — El sistema deberá permitir enviar a cada equipo su enlace por correo, de uno en uno, a su capitán, y al imprimirlos deberá sacar cada enlace en un recorte separado con el nombre del equipo. En las pantallas del tab ningún enlace deberá estar a la vista hasta que se pide uno concreto.

## 5. Reglas de negocio y validaciones
- Valen las reglas de la valoración del feedback: solo se valora a los jueces del propio debate, solo en rondas preliminares, y una ronda cuenta para un juez cuando lo han valorado todos los equipos de su debate.
- Un envío por equipo y debate, con todos los jueces del panel a la vez.
- Un equipo comodín no tiene enlace.
- El enlace no identifica a una persona: da acceso a quien lo tiene. Para una valoración el daño posible es pequeño (un envío por debate, que el tab ve y puede corregir), así que no se pide código: pedirlo haría que los equipos valorasen menos.
- Los jueces no ven las valoraciones por ninguna vía.
- Si el panel cambia después del envío, la nota a un juez que ya no está se conserva marcada y no cuenta; si entra un juez nuevo, el debate vuelve a aparecer como pendiente solo para ese juez.

## 6. Criterios de aceptación
- **AC-012-01** — Dado el equipo A, que debatió en la ronda 4 con los jueces J1 y J2, la valoración de la ronda abierta y 38 de 40 valoraciones guardadas, cuando el equipo abre su enlace, pone 9 a J1 y 8 a J2 y envía, entonces la pantalla del tab muestra esas dos notas como enviadas por el equipo y el estado "40 de 40".
- **AC-012-02** — Dado el mismo debate, cuando el equipo solo ha puesto nota a J1 e intenta enviar, entonces no se envía y se le indica que falta J2.
- **AC-012-03** — Dado el rango 1–10, entonces el equipo solo puede elegir números enteros del 1 al 10, y una petición con 0, 11 o 7,5 se rechaza.
- **AC-012-04** — Dada una valoración ya enviada, cuando el equipo vuelve a abrir su enlace, entonces ve ese debate como enviado y no puede cambiar las notas.
- **AC-012-05** — Dada la ronda 4 con la valoración cerrada, cuando el equipo abre su enlace, entonces no puede valorar esa ronda y se le dice que está cerrada.
- **AC-012-06** — Dado que el tab invalida el enlace del equipo A y genera otro, cuando alguien abre el antiguo, entonces ve que no es válido y ningún dato del torneo; el nuevo funciona.
- **AC-012-07** — Dado que el tab ya tecleó las notas del equipo A a J1 y J2 en la ronda 3, cuando el equipo abre su enlace, entonces la ronda 3 aparece como valorada y no se le piden notas.
- **AC-012-08** — Dado el enlace del equipo A, cuando se usa para pedir la clasificación de jueces o las valoraciones de otro equipo, entonces se rechaza sin mostrar datos.
- **AC-012-09** — Dada una nota de 9 enviada por el equipo A a J1, cuando el tab la corrige a 6, entonces la nota de esa ronda y la nota final de J1 se recalculan y el cambio queda en auditoría con 9 y 6.
- **AC-012-10** — Dado un torneo con la valoración desde el móvil desactivada, cuando el equipo abre su enlace, entonces no se le ofrece valorar.
- **AC-012-11** — En una pantalla de 360 px de ancho y usando solo el teclado, puedo valorar a los dos jueces de un debate y enviar; cada control dice a qué juez corresponde.
- **AC-012-12** — Dado un torneo que el tab ha dado por terminado, cuando el equipo A abre su enlace, entonces ve que ya no está activo y ningún dato del torneo.
- **AC-012-13** — Cuando el equipo A abre su enlace, entonces la dirección que queda en el navegador no contiene la clave, y al recargar la página sigue viendo sus debates.
- **AC-012-14** — Dados 21 intentos con enlaces no válidos desde el mismo origen en 5 minutos, entonces el tab ve un aviso con la hora y el número de intentos, y el enlace del equipo A abierto desde ese mismo origen sigue funcionando.
- **AC-012-15** — Dada la pantalla del tab con los 16 equipos del torneo, entonces no hay ningún enlace a la vista; al pedir el del equipo A se muestra solo el suyo, y al imprimir sale un recorte por equipo con su nombre.

## 7. Casos límite
- Dos miembros del equipo envían a la vez: vale el primer envío y el segundo ve que ya está enviada.
- Debate con incomparecencia: no hubo debate y no se pide valoración.
- Equipo retirado después de valorar: sus valoraciones se conservan.
- Sin conexión al enviar: se avisa, no se pierde lo elegido y se puede reintentar.
- El tab cierra la valoración de una ronda con envíos a medias: lo no enviado no se guarda.

## 8. Requisitos no funcionales
- Valorar a los jueces de un debate en menos de 30 segundos.
- Enviar en menos de 2 s con todos los equipos de la ronda enviando a la vez.
- Los enlaces no se pueden adivinar ni deducir unos de otros, y no aparecen en logs. Las valoraciones tampoco.
- No se pide ningún dato personal a quien valora.
- WCAG 2.2 AA; controles táctiles de al menos 24 × 24 px con separación.

## 9. Fuera de alcance
- Comentarios de texto, valoraciones entre jueces y que la valoración ajuste la nota de nivel del juez: no tienen spec todavía; se escribirá si la organización los pide (ver preguntas abiertas).
- Valoración desde la app móvil y recordatorios con avisos push (fase 3): mostrarán estas mismas pantallas.
- Valorar en las eliminatorias.
- Enseñar a cada juez sus valoraciones.

## 10. Preguntas abiertas
- [ ] ¿Valora el capitán o cualquiera del equipo? ¿En la sala, antes de salir? — ADA
- [ ] ¿Los equipos llevan móvil y hay cobertura o wifi en las salas? — ADA
- [ ] ¿Cuántas rondas se pierden hoy porque falta la nota de un equipo? — ADA
- [ ] ¿Quieren además comentarios de texto, valoraciones entre jueces o que la valoración cambie la nota de nivel del juez? — ADA
- [ ] ¿Puede el equipo corregir una valoración enviada por error? Supuesto: no; lo pide al tab. — ADA

## Historial
- 2026-12-02 — creación, como spec 102 entre las mejoras opcionales.
- 2026-12-02 — pasa a la primera entrega y se renumera como 012 (los RF y los AC cambian de 102 a 012).
- 2026-12-02 — seguridad de los enlaces: caducidad, clave fuera de la dirección, aviso por intentos no válidos y reparto de uno en uno (RF-012-12 a 15, AC-012-12 a 15).
