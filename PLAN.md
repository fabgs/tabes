# PLAN — TabES

Plataforma de tabulación de debate en marca blanca. Primer cliente: Asociación de Debate de Alicante (ADA).

Hoja de ruta del proyecto. Se actualiza al cerrar cada spec o hito.
Última actualización: 2026-12-02 · Estado global: **planificación**

## 1. Visión
La Asociación de Debate de Alicante gestiona sus torneos, y en especial su **Nacional anual**, con una herramienta propia en español adaptada a sus formatos (**Académico** y **British Parliament**), que:
1. Ahorra horas al equipo de tab y reduce errores en emparejamientos, jueces y resultados.
2. Publica al momento draw, mociones y resultados en una web que aguanta a todo el torneo a la vez.
3. Sienta la base (ficha única de cada debatiente) para una app móvil con avisos push y un histórico entre torneos.

**Perfil de uso**: un Nacional al año (2–3 días, 100–250 personas a la vez) y uso residual el resto del año. La infraestructura se dimensiona para ese pico, no para un uso continuo (ver [docs/arquitectura.md](docs/arquitectura.md) §6–7).

## 2. Partes

| Parte | Contenido | Desarrollo (con IA) |
|---|---|---|
| **1 — Tabulación** | Specs 000–012: gestión de datos e importación, conflictos, emparejamientos suizos (Académico y BP), jueces y salas con arrastrar y soltar, boletas (hoja de ítems, faltas y nominaciones en Académico; solo puestos en BP, con puntos de orador opcionales), clasificaciones, premios individuales y break, web pública, **rondas eliminatorias**, valoración del feedback (mejor juez), estadísticas de uso sin datos personales y **enlaces privados** para que el juez rellene el acta y cada equipo valore a sus jueces desde el móvil. | ~7 semanas + 1 semana de simulacro |
| **Mejoras opcionales** | Specs 104, 105: roles y permisos, exportación PDF/Excel. | ~0,5 semanas |
| **2 — App de debatientes** | Specs 201–203 (backend) + app iOS/Android (Expo): cuentas, mi ronda, horario en vivo, avisos push, resultados, cronómetro. Publicación en tiendas. | ~4 semanas + beta + trámites de tiendas (3–6 semanas, en paralelo) |

En las specs y en la documentación técnica estas partes se llaman **fases**: Parte 1 = fase 1 (specs 000–099), Mejoras opcionales = fase 2 (specs 100–199) y Parte 2 = fase 3 (specs 200–299).

**De dónde sale la estimación de la Parte 1** (revisada el 2026-12-02). La primera, de ~4 semanas, se hizo el 2026-11-25 con las specs 000–008 y 117 requisitos. Hoy son las specs 000–012 y 213 requisitos: entraron los ajustes al reglamento del III Nacional, el mejor juez, las estadísticas de uso, los enlaces privados con su seguridad, el bloqueo y el segundo factor del acceso y la ruleta de la ronda 1. Al mismo ritmo salen unas 7 semanas (entre 6 y 8). Contar requisitos es una medida gruesa: la estimación se corrige con el ritmo real al cerrar H1. Las mejoras opcionales bajan a media semana porque ya solo quedan dos specs.

## 3. Calendario (relativo al Nacional = N)

| Cuándo | Qué |
|---|---|
| Antes de empezar | Reunión con ADA: respuestas a §7, actas en papel, formularios de inscripción, fecha del Nacional. Aprobación en junta. |
| Semana 0 | Specs 000–012 aprobadas. Si hay app: ADA empieza el D-U-N-S y las cuentas de Apple y Google **ya**. |
| Semanas 1–7 | Parte 1. Demo a las 2 semanas (importación, emparejamientos y sorteo con ruleta), a las 5 (torneo simulado completo desde el ordenador del tab) y a las 7 (acta y valoración de jueces desde el móvil). |
| Semana 8 | Mejoras opcionales + **simulacro de torneo con socios** (todos los flujos, móviles reales). |
| Semanas 9–12 | App (si se contrata). |
| Semana 13 | Beta con socios (TestFlight + prueba interna de Android). |
| Semana 14 | Envío a revisión de App Store y Google Play. |
| N − 3 semanas | Prueba de carga (500 usuarios virtuales) y simulacro general. Congelación de funcionalidades. |
| N − 1 semana | Refuerzo del servidor si la prueba lo pide; copias cada hora activadas; datos del Nacional importados. |
| **N** | Nacional, con soporte en directo. |
| N + 1 semana | Volver al servidor pequeño, retrospectiva, correcciones. |

Inicio más tarde posible: **N − 17/19 semanas** con app; **N − 11 semanas** solo con tabulación (N − 9 si los enlaces privados, H3, se dejan para después del Nacional).

Referencia: el III Nacional fue el 6 y 7 de marzo de 2026. Si el IV repite fechas, N − 11 semanas cae el 19 de diciembre de 2026 y N − 9, el 2 de enero de 2027. Con app habría que haber empezado a primeros de noviembre de 2026: la app queda para después de ese Nacional.

## 4. Hitos de la Parte 1

| Hito | Semana | Contenido | Demo |
|---|---|---|---|
| H0 | 0 | Specs aprobadas, repo + CI, servidor de pruebas con HTTPS y copias. | Entorno online vacío. |
| H1 | 1–2 | 000, 001, 002, 003: base, formatos, datos, importación, conflictos, emparejamientos. | Importar el último Nacional (anonimizado) y generar draws: la ronda 1 con la ruleta sobre los datos importados y las siguientes con resultados simulados. |
| H2 | 3–5 | 004, 005, 006, 007, 008, 009, 010: jueces y salas, boletas, clasificaciones, break, web pública, eliminatorias, mejor juez, estadísticas de uso. | Torneo simulado completo hasta la final, con premios individuales, todo desde el ordenador del tab. |
| H3 | 6–7 | 011, 012: enlaces privados con su seguridad, acta del juez y valoración de jueces desde el móvil. | El mismo torneo con jueces y equipos desde el móvil. |
| H4 | 8 | Simulacro con socios, ajustes, manual y formación del tab. | Acta de aceptación. |

**H3 es el margen del calendario.** Las specs 011 y 012 se activan por torneo y el papel vale siempre. Si H1 o H2 se retrasan, se recorta H3 (el Nacional se hace con actas y valoraciones en papel, tecleadas por el tab) antes que mover el simulacro.

Las specs dependen unas de otras casi en cadena (`python scripts/sdd_check.py waves`), así que el desarrollo en paralelo se organiza por capas dentro de cada spec, en oleadas y carriles: ver [docs/trabajo-paralelo.md](docs/trabajo-paralelo.md) y [specs/oleadas.toml](specs/oleadas.toml).

## 5. Estado de las specs

| Spec | Parte | Estado |
|---|---|---|
| 000 Base de la plataforma | 1 | borrador |
| 001 Gestión de datos e importación | 1 | borrador |
| 002 Conflictos | 1 | borrador |
| 003 Emparejamientos | 1 | borrador |
| 004 Asignación de jueces y salas | 1 | borrador |
| 005 Boletas | 1 | borrador |
| 006 Clasificaciones y break | 1 | borrador |
| 007 Publicación | 1 | borrador |
| 008 Rondas eliminatorias | 1 | borrador |
| 009 Valoración del feedback y mejor juez | 1 | borrador |
| 010 Estadísticas de uso | 1 | borrador |
| 011 Boletas electrónicas | 1 | borrador |
| 012 Valoración de jueces desde el móvil | 1 | borrador |
| 104 Roles · 105 Exportación | Mejoras | por escribir |
| 201 Cuentas · 202 API · 203 Notificaciones y horario | 2 | por escribir |

## 6. Operación del Nacional (checklist)

- [ ] Prueba de carga con 500 usuarios virtuales en el entorno real (p95 < 500 ms en páginas públicas).
- [ ] Simulacro general con el equipo de tab y socios haciendo de jueces y equipos.
- [ ] Refuerzo del servidor si hace falta (y anotar cuándo volver al plan pequeño).
- [ ] Copias cada hora activadas y restauración ensayada esa misma semana.
- [ ] Draw imprimible y exportación del torneo preparados como plan B en papel.
- [ ] Wi-Fi de la sede comprobada; móvil con datos como respaldo para el tab.
- [ ] Congelar cambios de código desde N − 3 semanas salvo correcciones.
- [ ] Cada persona del tab con su cuenta propia probada (y su segundo factor, si lo activa). Enlaces privados repartidos de uno en uno (correo o recorte), nunca en una hoja común; códigos de los jueces entregados en mano.
- [ ] [Guía de incidencias](docs/incidencias.md) leída por el equipo de tab; responsable de tab y guardia técnica decididos; vuelta a la versión anterior y despliegue sin GitHub ensayados.

## 7. Reglas de ADA: lo que ya se sabe y lo que falta

Las specs están escritas sobre el **reglamento del III Torneo Nacional** (6 y 7 de marzo de 2026), que se cita por artículo. El detalle del formato está en [docs/glosario.md](docs/glosario.md#formatos-de-ada).

### 7.1 Resuelto por el reglamento (confirmar que el IV Nacional será igual)

| Tema | Lo que dice el reglamento | Art. |
|---|---|---|
| Formato | Académico: 2 equipos, A favor y En contra, 12 turnos | 15 |
| Equipos | De 2 a 5 personas, intervienen al menos 2, una persona puede hacer varias intervenciones; capitán | 3, 4 |
| Pregunta | La misma en todo el torneo | 5 |
| Estructura | 4 rondas de fase clasificatoria por sistema suizo; pasan 8 a cuartos, semifinales y final | 8 |
| Ronda 1 | Sorteo en directo en la reunión previa | 9 |
| Posturas | En clasificatoria las asigna el sistema; en eliminatorias se sortean en la sala | 9, 10 |
| Puntuación | Hoja de 13 ítems de 0 a 5 por equipo; no hay puntos por orador | 29 |
| Decisión | Por consenso del panel; si no lo hay, decide el juez principal. Mínimo 2 jueces | 22, 26, 27 |
| Penalizaciones | Avisos (2 = 1 falta leve), falta leve −3, falta grave −5, falta muy grave = debate perdido o descalificación | 34–37 |
| Clasificación | Debates ganados → puntuación de ítems → enfrentamiento directo → menos faltas graves → menos leves → menos avisos | 11 |
| Resultados | En clasificatoria hay feedback sin decir quién ha ganado | 12 |
| Eliminatorias | Hoja de ítems no obligatoria; si un equipo no se presenta, gana el rival | 13, 25 |
| Mejor orador | Los jueces nombran a los 3 mejores de cada debate (3, 2 y 1 puntos) | 30–33 |
| Equipo ideal | Mejor de cada intervención principal (exposición inicial, dos refutaciones y conclusión) | 30–33 |
| Mejor juez | Media de las valoraciones de 1 a 10 que los equipos dan a su feedback | 40 |

### 7.2 Sigue abierto (bloquea la aprobación de specs)

**Nacional**
1. Fecha y sedes del IV Nacional; número de equipos, jueces y salas a la vez.
2. ¿Cambia algo del reglamento respecto al III (§7.1)?

**Boleta y puntuación** (specs 000 y 005)
3. ¿Gana siempre el equipo con más puntuación (ítems menos penalizaciones), o el jurado puede dar ganador al que tiene menos? ¿Qué pasa si empatan?
4. ¿Cada ítem es un entero de 0 a 5 o admite medios puntos? ¿Una hoja consensuada por equipo, o una por juez y se hace media?
5. Dos avisos son una falta leve: ¿dentro del mismo debate o acumulados en el torneo?
6. Con una falta muy grave, ¿qué se apunta en el acta? ¿Quién decide entre debate perdido y descalificación?
7. Acta en blanco y una rellenada (sin nombres), de clasificatoria y de eliminatoria; ficha de equipo.

**Clasificación y premios** (specs 006 y 009)
8. La "puntuación de ítems" de la clasificación, ¿es antes o después de restar las penalizaciones?
9. ¿El equipo ideal es la persona más nominada en cada intervención? ¿Se publican estas clasificaciones o solo los premiados?
10. Mejor juez: ¿cómo se recogen hoy las valoraciones? ¿Mínimo de rondas para optar al premio? ¿Desempate?

**Emparejamiento y jueces** (specs 003 y 004)
11. "Sistema suizo" sin más detalle: método dentro del grupo con las mismas victorias, regla de pull-up, ¿se evita repetir rival y enfrentar a la misma universidad?
12. El sorteo de la ronda 1 se hace con la ruleta de la herramienta, primero todos los "A favor" y después todos los "En contra": al sortear el rival, ¿se aparta a los equipos de la misma universidad?
13. Número impar de equipos: ¿equipo comodín o bye? Si hay bye, ¿cuenta como victoria y con qué puntuación?
14. ¿Siempre 2 jueces en clasificatoria? ¿Cuántos en eliminatorias? ¿Cómo se elige al juez principal? ¿Tienen a los jueces ordenados por nivel (escala)? ¿Jueces en prácticas?
15. ¿Las salas tienen prioridad (mejores aulas) o da igual?

**Eliminatorias y publicación** (specs 007 y 008)
16. Si no se usa hoja de ítems en eliminatorias, ¿el acta recoge solo el ganador? Cruces de cuartos (1.º–8.º…); si un clasificado se retira, ¿entra el noveno?
17. ¿Cuándo se publican resultados y clasificación de la fase clasificatoria? ¿Se publican los ítems y las faltas de cada equipo?
18. ¿Nombres completos en la web pública?

**British Parliament**
19. BP queda definido con lo que hace ADA (solo puestos: 3, 2, 1 y 0 puntos) y, como opción, los puntos de orador de 50 a 100 del circuito. Falta saber: si hay nominaciones o premios individuales o por equipos en BP y cómo se deciden; tamaño de panel; si quieren eliminatorias y final de noveles.

**Operativa**
20. ¿Qué otros torneos organizan durante el año y con qué formato? ¿Participan menores en alguno? ¿Menores de 14?
21. ¿Qué usan hoy (Tabbycat, Excel, papel)? ¿Qué les duele más?
22. Formularios de inscripción de equipos y de jueces (sin datos personales) y si recogen incompatibilidades.
23. Dominio o subdominio; persona de contacto; logo en alta resolución (claro y oscuro), colores y nombre visible.
24. ¿Doble control obligatorio al confirmar actas?

## 8. Riesgos

| Riesgo | Prob. | Impacto | Mitigación |
|---|---|---|---|
| El Nacional es la única prueba real del año: un fallo se ve mucho | Media | Alto | Simulacro con socios, prueba de carga, plan B en papel, copias cada hora, soporte en directo. |
| El reglamento del IV Nacional cambia respecto al III, o deja huecos (§7.2) | Media | Medio | Specs escritas sobre el reglamento del III; resolver §7.2 antes de empezar; reglas configurables por torneo. |
| Las boletas electrónicas se estrenan en un Nacional (red de la sede, jueces que no las conocen) | Media | Alto | Se activan por torneo y el papel vale siempre: quien no use el móvil entrega su acta y el tab la teclea. Se prueban en el simulacro con socios. |
| Calendario ajustado respecto al Nacional | Media | Alto | Empezar con margen (§3); si no llega, se recorta primero H3 (móvil de jueces y equipos: el papel vale siempre) y la app queda para el año siguiente. |
| Trámites de tiendas lentos (D-U-N-S, verificación) | Media | Medio | Iniciarlos en la semana 0; cuentas a nombre de ADA. |
| Algoritmo de emparejamiento BP más complejo de lo previsto | Media | Medio | Specs con propiedades verificables, Hypothesis y simulador. |
| Un único desarrollador | Media | Alto | Documentación SDD completa y cláusula de continuidad (código a ADA si se deja de mantener). |
| Mantenimiento anual de la app (Apple/Google cambian requisitos cada año) | Alta | Medio | Puesta a punto anual antes del Nacional; renovar la cuota de Apple a tiempo. |
| Datos de menores | Media | Alto | Datos mínimos, modo iniciales, acuerdo RGPD, app solo 14+. |

## 9. Próximos pasos
1. Presentar el proyecto a la junta de ADA.
2. Reunión para responder a §7 y conseguir boletas, hoja de inscripción y la fecha del Nacional.
3. Actualizar las specs 000–012 con las respuestas y pasarlas a "en revisión".
4. Crear el esqueleto (spec 000) tras la aprobación. El repositorio ya existe y es público. Protecciones:
   - [x] `git config core.hooksPath .githooks` y `user.email` con el email anónimo de GitHub (repetir en cada clon nuevo);
   - [x] primer push con `python scripts/check_leaks.py --tree` limpio;
   - [x] en el repositorio de GitHub, **Secret Protection** y **Push protection** activados (gratis en repos públicos);
   - [x] en la cuenta de GitHub, "Keep my email addresses private" activado. "Block command line pushes that expose my email" no se activa: vale para toda la cuenta y bloquearía otros repositorios del autor que sí usan un email público. En este repositorio lo cubre `scripts/check_leaks.py`, que bloquea cualquier commit o push con un email de autor que no sea el anónimo de GitHub.
