# Spec 010 — Estadísticas de uso

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 (adelantada desde las mejoras opcionales: si no cuenta durante el primer Nacional, de ese torneo no hay datos) |
| Depende de | 000, 007 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Saber cómo se ha usado la plataforma en un torneo: cuánta gente entra, cuándo, qué mira, cuánto tarda el equipo de tab en cada paso y qué falla. Sirve para dimensionar el siguiente torneo y decidir qué mejorar. Se mide el uso, no a las personas: nadie queda identificado ni se le sigue.

## 2. Actores
Administrador de la organización y miembro del equipo de tab, que consultan las estadísticas. Los visitantes de la web pública no hacen nada: sus visitas se cuentan.

## 3. Historias de usuario
- Como organización, quiero saber cuánta gente usó la web pública y en qué momentos, para saber si la plataforma aguantó y si el servidor está bien dimensionado.
- Como tab, quiero ver cuánto tardamos en cada ronda desde el emparejamiento hasta la última boleta, para encontrar dónde perdemos tiempo.
- Como organización, quiero un resumen del torneo que pueda comparar con el del año anterior.
- Como participante, quiero que usar la web no deje rastro de mí.

## 4. Requisitos funcionales
- **RF-010-01** — El sistema deberá contar las visitas a las páginas públicas de cada torneo por tipo de página (emparejamiento, pregunta o moción, resultados, clasificaciones, eliminatorias) y por franjas de 5 minutos.
- **RF-010-02** — El sistema deberá estimar cuántos visitantes distintos hubo cada día sin guardar ningún dato que identifique a una persona o a un dispositivo, y sin poder relacionar las visitas de un día con las de otro.
- **RF-010-03** — El sistema no deberá usar cookies ni guardar nada en el dispositivo del visitante para las estadísticas, ni enviar datos de las visitas a ningún servicio externo.
- **RF-010-04** — El sistema deberá mostrar, por torneo, el minuto con más visitas y, para cada publicación (emparejamiento de una ronda, resultados, clasificación), las visitas de los 10 minutos siguientes.
- **RF-010-05** — El sistema deberá contar las visitas por clase de dispositivo (móvil, ordenador, otro), solo como total.
- **RF-010-06** — El sistema deberá contar aparte las recargas automáticas (modo proyector y páginas que se actualizan solas), sin sumarlas a las visitas ni a los visitantes.
- **RF-010-07** — El sistema deberá contar cuántas búsquedas de equipo se hacen y cuántas no encuentran nada, sin guardar el texto buscado.
- **RF-010-08** — El sistema no deberá contar las visitas de los usuarios con sesión del equipo de tab ni las de buscadores y otros programas automáticos reconocibles.
- **RF-010-09** — El sistema deberá mostrar, por franja, el tiempo de respuesta de las páginas públicas (mediana y percentil 95) y el número de errores.
- **RF-010-10** — El sistema deberá calcular, a partir del registro de auditoría y sin recoger datos nuevos, para cada ronda: el tiempo desde que se genera el emparejamiento hasta que se publica; el tiempo desde la publicación hasta la última boleta confirmada; los cambios manuales al emparejamiento y a la asignación de jueces; las boletas corregidas después de confirmadas; y las publicaciones retiradas.
- **RF-010-11** — Si el torneo usa enlaces privados para jueces o equipos, el sistema deberá mostrar qué parte de las boletas y de las valoraciones llegó por esos enlaces y qué parte tecleó el tab, solo como total del torneo y de cada ronda.
- **RF-010-12** — El sistema deberá ofrecer un resumen del torneo con todo lo anterior, compararlo con torneos anteriores de la misma organización y permitir exportarlo.
- **RF-010-13** — Las estadísticas solo deberán ser visibles para los administradores de la organización y el equipo de tab del torneo. No se publican.
- **RF-010-14** — El sistema deberá permitir desactivar el recuento de visitas en un torneo. Lo ya contado se conserva.
- **RF-010-15** — Si el recuento falla, el sistema deberá servir la página igualmente y anotar el fallo.

## 5. Reglas de negocio y validaciones
- Todas las estadísticas son totales. No hay ninguna por persona, por juez ni por equipo, y no se cuentan las visitas a la página de un equipo concreto.
- El número de visitantes distintos es una estimación y se muestra como aproximado.
- Lo que haga falta guardar un momento para estimar los visitantes distintos de un día se borra antes de 24 horas.
- Los totales no contienen datos personales y se conservan sin límite, para poder comparar torneos.
- Las acciones del equipo de tab ya quedan en el registro de auditoría con su autor. Las estadísticas de operación (RF-010-10) muestran tiempos y recuentos del torneo, no un ranking de personas.
- Un torneo de prueba o de demostración no entra en las comparaciones.

## 6. Criterios de aceptación
- **AC-010-01** — Dadas 3 visitas a la página del emparejamiento de la ronda 2 a las 16:01, 16:02 y 16:03 y una a la de resultados a las 16:20, cuando consulto las estadísticas, entonces veo 3 visitas de emparejamiento en la franja 16:00–16:05, 1 de resultados en la franja 16:20–16:25 y 4 en total.
- **AC-010-02** — Dado un mismo dispositivo que abre la web 5 veces el mismo día y 2 veces al día siguiente, entonces el primer día cuenta 5 visitas y 1 visitante, y el segundo, 2 visitas y 1 visitante, sin que nada los relacione.
- **AC-010-03** — Dado un torneo con visitas contadas, cuando se examina todo lo guardado para las estadísticas, entonces no hay direcciones de red, identificadores de navegador o de dispositivo, nombres ni textos de búsqueda; y la respuesta a un visitante sin sesión no crea ninguna cookie ni guarda nada en su dispositivo.
- **AC-010-04** — Dado el emparejamiento de la ronda 3 publicado a las 16:02 y 180 visitas entre las 16:02 y las 16:12, con 41 de ellas en el minuto 16:03, entonces el resumen muestra "Ronda 3: 180 visitas en los 10 minutos siguientes" y las 16:03 como minuto con más visitas, con 41.
- **AC-010-05** — Dadas 40 búsquedas de equipo, 6 de ellas sin resultado, entonces veo 40 y 6, y el texto buscado no está guardado en ningún sitio.
- **AC-010-06** — Dada una pantalla en modo proyector que se recarga sola cada 30 segundos durante 10 minutos, entonces se cuentan 20 recargas automáticas y ninguna visita ni visitante más.
- **AC-010-07** — Dada una ronda con el emparejamiento generado a las 15:40 y publicado a las 15:52, la última boleta confirmada a las 17:31, 3 cambios manuales al emparejamiento y 1 boleta corregida, entonces el resumen de la ronda muestra 12 minutos, 1 hora y 39 minutos, 3 y 1.
- **AC-010-08** — Dado un usuario del equipo de tab con sesión que abre 4 páginas públicas, entonces las visitas no aumentan.
- **AC-010-09** — Dado un visitante sin sesión, cuando abre la dirección de las estadísticas, entonces es redirigido al login; y un usuario de otra organización recibe un error de acceso.
- **AC-010-10** — Dado un fallo al guardar el recuento, cuando un visitante abre el emparejamiento publicado, entonces lo ve con normalidad y el fallo queda anotado.
- **AC-010-11** — Dado un torneo con el recuento desactivado a las 12:00, entonces las visitas posteriores no se cuentan y las anteriores siguen en el resumen.
- **AC-010-12** — Dada una visita a las 10:00 de un día, cuando pasan 24 horas, entonces no queda nada de lo guardado para estimar los visitantes de ese día, y el total de visitantes del día se conserva.
- **AC-010-13** — Cuando exporto el resumen, entonces el fichero contiene franja, tipo de página y número de visitas, y ningún dato personal.
- **AC-010-14** — Usando solo el teclado y un lector de pantalla, puedo consultar el resumen; cada gráfica tiene una tabla con los mismos datos y ninguna información depende solo del color.

## 7. Casos límite
- Torneo sin web pública: no hay visitas; las estadísticas de operación sí se calculan.
- Publicación retirada y vuelta a publicar: cada publicación tiene sus 10 minutos siguientes.
- Muchas personas detrás de la misma conexión (la Wi-Fi de la sede): la estimación de visitantes no debe contarlas como una sola.
- Ronda sin ninguna boleta confirmada: el tiempo hasta la última boleta aparece vacío, no como cero.
- Cambio de hora o torneo con días en dos husos: las franjas usan la zona horaria del torneo.

## 8. Requisitos no funcionales
- Contar una visita no añade más de 5 ms al tiempo de respuesta de una página pública (percentil 95), con 500 usuarios a la vez.
- El resumen de un torneo se carga en menos de 2 s.
- Privacidad: ningún dato personal en las estadísticas ni en lo exportado. Los registros técnicos del servidor que contengan direcciones de red se borran en un plazo fijado y corto (ver preguntas abiertas).
- WCAG 2.2 AA.

## 9. Fuera de alcance
- Estadísticas personales de cada debatiente (evolución, posiciones, victorias): son de la app móvil.
- Servicios de analítica de terceros, grabación de sesiones, mapas de calor y cualquier uso publicitario.
- Avisos en directo cuando algo falla: eso es la monitorización del servidor.
- Estadísticas por persona, por juez o por equipo.

## 10. Preguntas abiertas
- [ ] ¿Qué quiere saber la organización después de un torneo? ¿Falta o sobra algo de esta lista? — ADA
- [x] ¿Debe estar activa en el primer Nacional? — Sí: pasa a la primera entrega (decisión del 2026-12-02).
- [x] ¿Hace falta una confirmación de protección de datos? — No: no se guarda ningún dato de una persona ni nada en su dispositivo, solo totales (decisión del 2026-12-02). Lo garantizan RF-010-02, RF-010-03 y AC-010-03.
- [ ] ¿Cuánto tiempo se conservan los registros técnicos del servidor con direcciones de red? Supuesto: 7 días. — desarrollador
- [ ] ¿Interesa saber de qué provincia o ciudad son las visitas, en total? Supuesto: no se recoge. — ADA

## Historial
- 2026-12-02 — creación, como spec 106 entre las mejoras opcionales.
- 2026-12-02 — pasa a la primera entrega y se renumera como 010 (los RF y los AC cambian de 106 a 010). Cerradas las preguntas sobre el primer Nacional y sobre protección de datos.
