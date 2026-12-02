# Spec 001 — Gestión de datos e importación

| Campo | Valor |
|---|---|
| Estado | borrador |
| Fase | 1 |
| Depende de | 000 |
| Última actualización | 2026-12-02 |

## 1. Objetivo
Que el equipo de tab pueda dar de alta y mantener instituciones, equipos, oradores, jueces, salas y mociones de un torneo, tanto a mano como importando ficheros CSV o Excel, y marcar quién está disponible en cada ronda.

## 2. Actores
Miembro del equipo de tab.

## 3. Historias de usuario
- Como tab, quiero importar la hoja de inscripciones en un paso para no teclear 100 personas.
- Como tab, quiero ver los errores de la importación fila a fila antes de guardar nada.
- Como tab, quiero reutilizar instituciones y personas de torneos anteriores para no duplicarlas.
- Como tab, quiero marcar qué equipos, jueces y salas están disponibles en cada ronda.
- Como tab, quiero retirar a un equipo sin perder sus resultados anteriores.

## 4. Requisitos funcionales
- **RF-001-01** — El sistema deberá permitir crear, ver, editar, buscar y filtrar instituciones, equipos (con sus oradores), jueces, salas y mociones. Las rondas se crean y editan en la spec 000 (RF-000-09).
- **RF-001-02** — El sistema deberá ofrecer plantillas descargables (CSV y Excel) para: instituciones, equipos con oradores (una fila por orador), jueces y salas. La plantilla de conflictos pertenece a la spec 002.
- **RF-001-03** — Cuando el tab suba un fichero, el sistema deberá mostrar una vista previa con cada fila clasificada como "nueva", "actualiza existente" o "error", y el motivo de cada error.
- **RF-001-04** — Si hay alguna fila con error, el sistema no deberá permitir confirmar la importación hasta corregir el fichero. La importación es todo o nada.
- **RF-001-05** — Cuando una persona del fichero tenga el mismo email que una persona ya registrada en la organización, el sistema deberá reutilizarla en vez de crear otra.
- **RF-001-06** — Cuando un equipo o juez del fichero pertenezca a una institución inexistente, el sistema deberá proponer crearla en la vista previa.
- **RF-001-07** — El sistema deberá aceptar CSV separado por comas o punto y coma, en UTF-8 o Windows-1252, y ficheros .xlsx.
- **RF-001-08** — El sistema deberá permitir copiar instituciones, equipos y jueces desde un torneo anterior.
- **RF-001-09** — El sistema deberá permitir marcar la disponibilidad de equipos, jueces y salas por ronda, individualmente y en bloque. Al crear una ronda se copiará la disponibilidad de la anterior.
- **RF-001-10** — El sistema deberá permitir retirar equipos, jueces y salas (baja lógica) conservando su histórico.
- **RF-001-11** — El sistema deberá permitir añadir mociones con infoslide opcional: una o varias por ronda o, si el torneo usa la misma para todas las rondas, una única moción del torneo.
- **RF-001-12** — El sistema deberá mostrar avisos (no bloqueantes) cuando un equipo tenga menos o más oradores de los que permite el formato.
- **RF-001-13** — El sistema deberá permitir marcar a un orador como capitán de su equipo, a mano o en la importación; como mucho uno por equipo.
- **RF-001-14** — El sistema deberá permitir descalificar a un equipo indicando el motivo, y deshacerlo; ambas acciones quedarán en auditoría.

## 5. Reglas de negocio y validaciones
- Claves de coincidencia al importar: institución → código; equipo → nombre dentro del torneo; persona → email (o nombre completo + equipo si no hay email); sala → nombre.
- Una persona solo puede ser oradora de un equipo por torneo. Puede ser oradora y jueza a la vez solo si el tab lo confirma (aviso).
- Nombres de equipo y sala únicos dentro del torneo.
- Nota de juez dentro del rango configurado en las reglas del torneo (por defecto 1,0–5,0).
- Un equipo retirado no se empareja en rondas posteriores; sus debates pasados siguen contando.
- Un equipo descalificado tampoco se empareja en rondas posteriores ni puede pasar a eliminatorias; sus debates pasados siguen contando para sus rivales.
- Si se marca un capitán nuevo en un equipo que ya tenía, el anterior deja de serlo.
- Con moción única del torneo, las rondas no tienen moción propia.

## 6. Criterios de aceptación
- **AC-001-01** — Dado un Excel con 20 equipos y 100 oradores válidos, cuando lo importo, entonces la vista previa muestra 20 equipos y 100 oradores "nuevos" y, al confirmar, aparecen todos en el torneo.
- **AC-001-02** — Dado un CSV con 3 filas con email inválido, cuando lo subo, entonces la vista previa marca esas 3 filas con el motivo y el botón de confirmar está deshabilitado.
- **AC-001-03** — Dado un CSV exportado de Excel en español (punto y coma, Windows-1252, con tildes), cuando lo subo, entonces los nombres con tildes se leen correctamente.
- **AC-001-04** — Dada una persona ya registrada con email ana@ejemplo.org, cuando importo un equipo que la incluye con ese email, entonces se vincula a la persona existente y no se crea un duplicado.
- **AC-001-05** — Dado un fichero que incluye a la misma persona en dos equipos, cuando lo subo, entonces ambas filas se marcan como error.
- **AC-001-06** — Dado un torneo con la ronda 2 creada, cuando creo la ronda 3, entonces su disponibilidad es la misma que la de la ronda 2.
- **AC-001-07** — Dado un equipo con resultados en las rondas 1 y 2, cuando lo retiro, entonces no aparece como disponible en la ronda 3 y sus resultados siguen en el histórico.
- **AC-001-08** — Dado un torneo anterior con 15 instituciones, cuando copio participantes desde él, entonces las instituciones y personas se reutilizan, no se duplican.
- **AC-001-09** — Dado un torneo Académico con la misma moción para todo el torneo, cuando guardo la moción, entonces las 4 rondas la muestran y ninguna permite añadir otra.
- **AC-001-10** — Dado un equipo de 4 oradores con Ana como capitana, cuando marco a Luis como capitán, entonces el capitán es Luis y Ana deja de serlo.
- **AC-001-11** — Dado un equipo con resultados en las rondas 1 y 2, cuando lo descalifico con motivo "falta muy grave", entonces no aparece como disponible en la ronda 3, sus resultados siguen en el histórico y la acción consta en auditoría con el motivo.
- **AC-001-12** — Dado un Excel de equipos con dos oradores marcados como capitán en el mismo equipo, cuando lo subo, entonces ambas filas se marcan como error.

## 7. Casos límite
- Fichero vacío o solo con cabecera → mensaje claro.
- Columnas en otro orden o con mayúsculas/espacios distintos → se reconocen.
- Filas totalmente vacías intermedias → se ignoran.
- Importar dos veces el mismo fichero → la segunda vez todo sale como "actualiza existente" sin cambios.

## 8. Requisitos no funcionales
- Ficheros de hasta 5 MB y 5.000 filas; vista previa en < 5 s.
- Las listas de 200 elementos se cargan en < 500 ms.

## 9. Fuera de alcance
- Formulario público de inscripción de equipos.
- Sincronización con Google Sheets.
- Fusión manual de personas duplicadas (se valorará en fase 2).
- Formadores de los equipos y encargados de sala: no se guardan.
- Cobro de inscripciones.

## 10. Preguntas abiertas
- [ ] ¿Qué columnas tienen hoy los formularios de inscripción de equipos y de jueces? Pedir una exportación sin datos personales. — ADA
- [ ] ¿Escala de nota de jueces que usa ADA (1–5, 1–10…)? ¿Tienen a los jueces ordenados por nivel? — ADA
- [ ] ¿Hace falta guardar al formador de cada equipo? Supuesto: no. — ADA

## Historial
- 2026-11-25 — creación.
- 2026-12-02 — las rondas quedan en la spec 000 y la plantilla de conflictos en la 002; el rango de la nota de juez se configura en las reglas del torneo; "registrada en la organización" en RF-001-05.
- 2026-12-02 — ajuste al reglamento del III Torneo Nacional: moción única del torneo (RF-001-11), capitán (RF-001-13) y descalificación de equipos (RF-001-14); AC-001-09 a 12.
