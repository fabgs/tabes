# Spec 000 — Base de la plataforma

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 |
| Depende de | — |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Dejar lista la base sobre la que se construye todo: acceso seguro del equipo de tab, creación de torneos a partir de los formatos de ADA (Académico y BP) con reglas configurables, gestión de rondas, registro de auditoría y un entorno publicado en internet con copias de seguridad.

## 2. Actores
- **Administrador de ADA**: crea torneos y usuarios del tab.
- **Miembro del equipo de tab**: opera un torneo.

## 3. Historias de usuario
- Como administrador, quiero crear un torneo eligiendo el formato Académico o BP para no configurar todo desde cero.
- Como administrador, quiero ajustar las reglas de un torneo concreto (tiempos, número de refutaciones, hoja de ítems, penalizaciones, rango de puntos, desempates) porque cada torneo puede variar.
- Como miembro del tab, quiero entrar con mi email y contraseña y recuperar la contraseña si la olvido.
- Como ADA, quiero que quede registrado quién hizo cada cambio relevante para resolver reclamaciones.
- Como ADA, quiero que los datos estén a salvo aunque falle el servidor.

## 4. Requisitos funcionales
- **RF-000-01** — El sistema deberá exigir autenticación para toda la zona de tab.
- **RF-000-02** — Cuando un usuario solicite restablecer su contraseña, el sistema deberá enviarle un enlace de un solo uso que caduque en 24 h.
- **RF-000-03** — El sistema deberá incluir dos plantillas de formato, "Académico" y "British Parliament", con los valores de `docs/glosario.md` por defecto: turnos, posiciones, tiempos, modo de puntuación, puntos por puesto y desempates en las dos y, en "Académico", además la hoja de ítems y las penalizaciones. Cada organización podrá crear sus propias plantillas a partir de ellas.
- **RF-000-04** — Cuando se cree un torneo a partir de una plantilla, el sistema deberá copiar sus reglas al torneo; los cambios posteriores en la plantilla no afectarán a ese torneo.
- **RF-000-05** — El sistema deberá permitir configurar por torneo:
  - **formato**: equipos por debate (2 o 4), nombres de posiciones, turnos (orden, posición, nombre, duración, si puntúa y si es intervención destacada), oradores por equipo (mínimo y máximo), si una persona puede hacer varias intervenciones, mínimo de personas que deben intervenir, y si hay una moción por ronda o la misma para todo el torneo;
  - **puntuación**: modo de puntuación (ítems de equipo, puntos de orador o solo puestos); en el primero, la hoja de ítems (nombre, rango y paso de cada ítem), las penalizaciones (cuántos avisos equivalen a una falta leve y cuánto restan la falta leve y la grave), los puntos de cada puesto de la nominación a mejor orador y si la boleta recoge quién hizo cada intervención; en el segundo, rango y paso de los puntos de orador y si se permite iron-man; en el tercero no hay nada más que configurar;
  - **resultado**: puntos de equipo por puesto, empates permitidos, regla de ganador (por puntuación o declarado, y si puede contradecir la puntuación) y modo de panel (consenso o voto individual);
  - **jueces**: tamaño de panel por defecto, si hay jueces en prácticas, rango de la nota de los jueces y rango de la valoración del feedback;
  - **emparejamiento y clasificación**: reglas de emparejamiento (incluidos los puntos del bye), orden de desempates de equipos y de oradores, y si las rondas preliminares son silenciosas por defecto;
  - **eliminatorias**: regla de posiciones (incluido el sorteo en la sala), tipo de acta (completa o solo ganador) y tamaño de panel.
- **RF-000-06** — El sistema deberá permitir modificar el número de refutaciones del formato Académico, y si hay refutación cruzada y cuánto dura, regenerando la lista de turnos.
- **RF-000-07** — Si un torneo ya tiene boletas confirmadas, cuando se modifique una regla que afecte a puntuaciones o clasificaciones, el sistema deberá pedir confirmación explícita y registrar el cambio.
- **RF-000-08** — El sistema deberá gestionar los estados del torneo: borrador, en curso, finalizado y archivado. Un torneo archivado será de solo lectura.
- **RF-000-09** — El sistema deberá permitir crear varias rondas preliminares de una vez y editar su nombre, abreviatura y hora de inicio.
- **RF-000-10** — El sistema deberá registrar en un log de auditoría consultable por torneo cada acción que cambie el estado del torneo: usuario, acción, objeto, fecha y valores antes/después.
- **RF-000-11** — El sistema deberá mostrar toda la interfaz en español, con los textos preparados para traducirse.
- **RF-000-12** — El sistema deberá estar accesible por HTTPS y hacer copias de seguridad automáticas diarias, y cada hora durante los días de torneo, en una ubicación distinta del servidor.
- **RF-000-13** — El sistema deberá mostrar cada página (zona de tab, web pública y correos) con la identidad de la organización a la que pertenece: nombre visible, logotipo, colores, favicon, email de contacto y enlaces legales. Ningún texto ni imagen de una organización concreta estará fijado en el producto.
- **RF-000-14** — Cuando llegue una petición por el dominio propio de una organización, el sistema deberá identificar esa organización. Si no tiene dominio propio, la identificará por su ruta (`/o/<slug>/`).
- **RF-000-15** — El sistema deberá garantizar el contraste AA con cualquier color de la organización: elegirá automáticamente texto blanco o negro sobre cada color de marca y, si un color no contrasta lo suficiente con el fondo de la página, no lo usará para texto, enlaces ni bordes de controles (usará un tono que sí contraste). Al guardar los colores, avisará de cada ajuste.
- **RF-000-16** — El sistema deberá mostrar en el pie de todas las páginas un aviso discreto "Funciona con TabES", con enlace al código fuente y a su licencia. La AGPL obliga a ofrecer el código a los usuarios de una versión que se use a través de la red. El enlace apuntará al código de la versión desplegada (configurable si la instalación usa una versión modificada).
- **RF-000-17** — Toda la interfaz deberá cumplir WCAG 2.2 nivel AA ([constitución, principio XIII](../../docs/constitucion.md)). Esta spec fija la base común que heredan las demás: idioma de la página declarado, título único por página, enlace "Saltar al contenido", foco siempre visible, regiones de cabecera, navegación, contenido y pie, y anuncio a los lectores de pantalla de cada actualización parcial y de cada mensaje de éxito o error.
- **RF-000-18** — Cuando la sesión vaya a caducar, el sistema deberá avisar al menos 2 minutos antes y permitir ampliarla sin perder lo que se esté escribiendo.
- **RF-000-19** — El inicio de sesión deberá admitir gestores de contraseñas y pegar en los campos, sin pruebas que exijan resolver acertijos, cálculos o reconocer imágenes.
- **RF-000-20** — Tras 5 intentos fallidos seguidos de inicio de sesión en una cuenta, el sistema deberá rechazar nuevos intentos en esa cuenta durante 15 minutos, con el mismo mensaje exista o no la cuenta.
- **RF-000-21** — El sistema deberá permitir a cada usuario activar un segundo factor para su cuenta: un código de un solo uso generado por una aplicación de autenticación, que se puede pegar. Es opcional. Mientras esté activado, se pide al iniciar sesión después de la contraseña. Al activarlo, el usuario recibe 10 códigos de recuperación de un solo uso, y puede marcar un dispositivo como de confianza durante 30 días. Para desactivarlo, el usuario deberá escribir un código válido.
- **RF-000-22** — Un administrador deberá poder ver qué usuarios tienen activado el segundo factor y desactivar el de otro usuario que lo haya perdido. Queda en auditoría, y ese usuario puede volver a activarlo cuando quiera.

## 5. Reglas de negocio y validaciones
- Puntos de orador (solo en ese modo de puntuación): `score_min < score_max`; `score_step > 0` y `(score_max − score_min)` múltiplo del paso.
- Hoja de ítems (solo en modo ítems de equipo): al menos un ítem; nombres sin repetir; en cada ítem, mínimo < máximo, paso > 0 y (máximo − mínimo) múltiplo del paso.
- Penalizaciones: los puntos que restan la falta leve y la grave son ≥ 0, y la grave resta al menos lo que la leve; el número de avisos que equivalen a una falta leve es ≥ 2 o no hay conversión.
- Puntos de la nominación a mejor orador: lista no vacía, de enteros positivos y decreciente.
- Una intervención destacada tiene un turno en cada posición.
- Número de posiciones = equipos por debate; cada turno pertenece a una posición existente.
- `points_by_rank` tiene tantos valores como equipos por debate y es no creciente.
- El orden de desempates solo admite las claves de métrica de `docs/glosario.md` (las calcula la spec 006) y sin repetir.
- Rango de la nota de los jueces: mínimo < máximo.
- `speakers_per_team_min ≤ speakers_per_team_max`; mínimo de personas que deben intervenir ≤ `speakers_per_team_max`.
- Rango de la valoración del feedback: mínimo < máximo.
- Las cuentas son personales: una por persona y no se comparten, porque la auditoría dice quién hizo cada cosa.

## 6. Criterios de aceptación
- **AC-000-01** — Dado un visitante sin sesión, cuando abre cualquier página de la zona de tab, entonces es redirigido al login.
- **AC-000-02** — Dada la plantilla "Académico", cuando creo un torneo con ella, entonces el torneo tiene 2 equipos por debate, posiciones "A favor" y "En contra", los 12 turnos del glosario con sus duraciones, puntuación por ítems de equipo con la hoja de 13 ítems de 0 a 5, falta leve −3, falta grave −5 y el orden de desempates del glosario.
- **AC-000-03** — Dado un torneo creado con "British Parliament", cuando cambio la duración de los turnos en la plantilla, entonces las reglas del torneo siguen igual.
- **AC-000-04** — Dado un torneo Académico, cuando cambio el número de refutaciones a 1, entonces la lista de turnos pasa a 10 y cada equipo conserva su refutación cruzada de 1:30.
- **AC-000-05** — Dado un torneo que puntúa por puntos de orador, con un rango de mínimo 80 y máximo 70, cuando guardo, entonces se muestra un error y no se guarda.
- **AC-000-06** — Dado un torneo Académico con una boleta confirmada, cuando cambio lo que resta una falta leve de 3 a 2, entonces se me pide confirmación y, si confirmo, el cambio aparece en el log de auditoría con valor anterior y nuevo.
- **AC-000-07** — Dado un torneo archivado, cuando intento editar cualquier dato, entonces la acción no está disponible.
- **AC-000-08** — Dado el entorno de producción, cuando se restaura la última copia en un servidor nuevo siguiendo `deploy/restore.md`, entonces la aplicación funciona con los datos en menos de 1 hora.
- **AC-000-09** — Dadas dos organizaciones con logos y colores distintos, cuando abro la web pública de cada una por su dominio, entonces cada una muestra solo su nombre, logo y colores.
- **AC-000-10** — Dada una búsqueda de "ADA" y "Alicante" en el código fuente y las plantillas (excluyendo datos de demo, fixtures y documentación), entonces no aparece ninguna coincidencia.
- **AC-000-11** — Dada cualquier página pública o de tab, cuando miro el pie, entonces aparece "Funciona con TabES" con enlace al repositorio del código fuente y a la licencia AGPL.
- **AC-000-12** — Dadas todas las páginas de esta spec (inicio de sesión, restablecer contraseña, lista y creación de torneos, reglas, rondas y auditoría), cuando pasa la comprobación automática de accesibilidad, entonces no hay ningún incumplimiento de WCAG 2.2 A ni AA.
- **AC-000-13** — Usando solo el teclado, puedo iniciar sesión, crear un torneo con la plantilla "Académico" y cambiar la duración de un turno, viendo en todo momento dónde está el foco.
- **AC-000-14** — Dada una organización con color principal amarillo claro (`#FFE14D`), cuando guardo sus colores, entonces los botones de ese color llevan texto negro, los enlaces usan un tono con contraste de al menos 4,5:1 sobre el fondo y se muestra un aviso que explica el ajuste.
- **AC-000-15** — Dada la página de reglas del torneo a 320 px de ancho, entonces se lee y se usa entera sin desplazamiento horizontal.
- **AC-000-16** — Dado un formulario de reglas a medio rellenar y una sesión que caduca en 2 minutos, cuando aparece el aviso y elijo seguir conectado, entonces la sesión se amplía y no se pierde nada de lo escrito.
- **AC-000-17** — Con NVDA y Firefox, cuando guardo las reglas del torneo, entonces se anuncia "Reglas guardadas" (o el error concreto) y el foco no salta al principio de la página.
- **AC-000-18** — Dada una hoja de ítems con un ítem de mínimo 5 y máximo 0, o con dos ítems del mismo nombre, cuando guardo, entonces se muestra el error junto a ese ítem y no se guarda.
- **AC-000-19** — Dado un torneo creado con "British Parliament", entonces tiene 4 equipos por debate, las 4 posiciones y los 8 turnos del glosario con sus duraciones, equipos de 2 oradores, 3, 2, 1 y 0 puntos por puesto y puntuación por solo puestos; cuando cambio el modo a puntos de orador, se me pide el rango y se propone de 50 a 100 con paso 1.
- **AC-000-20** — Dada una cuenta existente, cuando se introducen 5 contraseñas erróneas seguidas, entonces el sexto intento se rechaza aunque la contraseña sea correcta, durante 15 minutos; y con un email que no existe, el mensaje es el mismo.
- **AC-000-21** — Dado un usuario con el segundo factor activado, cuando pone bien su email y su contraseña, entonces no entra hasta escribir o pegar un código válido; un código de recuperación le deja entrar una sola vez; y en un dispositivo marcado como de confianza hace 10 días no se le pide. Un usuario que no lo ha activado entra solo con su email y su contraseña.
- **AC-000-22** — Dado un usuario que ha perdido su segundo factor, cuando un administrador se lo desactiva, entonces el cambio aparece en auditoría con quién lo hizo y el usuario entra con su email y su contraseña.

## 7. Casos límite
- Dos administradores editando las reglas a la vez: el segundo recibe aviso de que han cambiado.
- Torneo con fechas de un solo día.
- Restablecimiento de contraseña con email inexistente: misma respuesta que con uno existente (no revela usuarios).

## 8. Requisitos no funcionales
- Páginas del tab responden en < 500 ms (p95) con un torneo de 200 equipos.
- Copias: RPO ≤ 1 h en días de torneo; RTO ≤ 1 h.
- WCAG 2.2 AA en todas las páginas (RF-000-17).

## 9. Fuera de alcance
- Roles diferenciados (admin, tab, CA, juez): fase 2. En fase 1 todo usuario del tab puede todo.
- Segundo factor por SMS o por correo, y llaves físicas.
- Registro público de usuarios, inicio de sesión con Google.
- Panel propio para que cada asociación cambie su marca o se dé de alta sola: en el MVP lo configura el autor desde la administración interna.

## 10. Preguntas abiertas
- [x] ¿Se puntúa por criterios? ¿Cuáles? — Sí: en Académico, 13 ítems de 0 a 5 por equipo, sin puntos por orador (reglamento del III Torneo Nacional, art. 29).
- [x] ¿Los paneles votan individualmente o por consenso? — Por consenso; si no lo hay, decide el juez principal (art. 26 y 27).
- [x] ¿Se permiten empates en Académico? — No: siempre hay un vencedor (art. 27).
- [ ] ¿El IV Nacional mantendrá las reglas del III (turnos, hoja de ítems, penalizaciones, desempates)? — ADA
- [ ] ¿Cada ítem es un entero de 0 a 5 o admite medios puntos? — ADA
- [ ] ¿El ganador lo deciden las puntuaciones o lo declara el jurado aunque las contradiga? — ADA
- [x] British Parliament: ¿cómo se puntúa? — ADA no tiene reglamento de BP; en su último torneo solo se anotaba el puesto de cada equipo (3, 2, 1 y 0 puntos). La plantilla usa solo puestos y deja como opción los puntos de orador de 50 a 100 habituales en el circuito.
- [ ] BP: ¿hay nominaciones o premios individuales o por equipos? ¿Cómo se deciden? ¿Quieren usar puntos de orador en algún torneo? — ADA
- [ ] ¿Nombres de los turnos en la interfaz: los del reglamento ("exposición inicial", "examen cruzado", "refutación cruzada") o los del cronómetro? Supuesto: los del reglamento. — ADA
- [ ] ¿En la interfaz se dice "acta" o "boleta", "pregunta" o "moción"? — ADA
- [ ] ¿Dominio o subdominio que usará la plataforma? — ADA
- [ ] Logo en alta resolución (claro y oscuro), colores corporativos y nombre visible. — ADA

## Historial
- 2026-11-25 — creación.
- 2026-11-26 — accesibilidad WCAG 2.2 AA: RF-000-15 reescrito, RF-000-17 a 19 y AC-000-12 a 17.
- 2026-12-02 — RF-000-05: se añaden el rango de la nota de los jueces y los puntos del bye; los desempates se validan contra la lista de claves del glosario.
- 2026-12-02 — ajuste al reglamento del III Torneo Nacional: modo de puntuación, hoja de ítems, penalizaciones, nominaciones, moción única y reglas de eliminatorias en RF-000-05; refutación cruzada en RF-000-06; AC-000-02, 04, 05 y 06 reescritos; AC-000-18 y 19 nuevos. La puntuación de BP quedó entonces por definir.
- 2026-12-02 — BP definido: solo puestos (3-2-1-0) por defecto y puntos de orador como opción (RF-000-03, RF-000-05, AC-000-19). Queda abierto lo de las nominaciones en BP.
- 2026-12-02 — seguridad del acceso del tab: bloqueo tras intentos fallidos y segundo factor opcional, que activa cada usuario (RF-000-20 a 22, AC-000-20 a 22).
