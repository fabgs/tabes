# Trabajo en paralelo: oleadas y carriles

Cómo trabajan varios agentes de código a la vez en TabES sin pisarse. Las reglas obligatorias están en [AGENTS.md](../AGENTS.md) ("Trabajo en paralelo"); aquí está el porqué, el reparto y el procedimiento.

## 1. Cuándo compensa

Varios agentes a la vez gastan muchos tokens: cada carril usa dos agentes (el que implementa y el que verifica), más la integración. Compensa cuando hay **piezas independientes de varias horas cada una**. Para una spec suelta, una corrección o cualquier cosa que quepa en una sesión, usa `/sdd-implement`: es más barato y suele salir mejor.

## 2. El método

| Regla | En TabES |
|---|---|
| Auditar antes de tocar | Ya lo hace el flujo SDD: spec aprobada → `plan.md` → `tasks.md`. Cada tarea tiene ID, ficheros, AC que cubre y comando de verificación. |
| Cada carril es dueño de ficheros enteros | Los patrones `ficheros` de cada carril en [specs/oleadas.toml](../specs/oleadas.toml). La unidad natural es la carpeta de una app (`apps/draw/`) o una capa dentro de ella (`apps/draw/engine/`). |
| Oleadas con condición de entrada | Campos `entrada` y `requiere` de cada oleada. Máximo 4 carriles. |
| Controles que solo pueden mejorar | El proyecto empieza limpio: cero fallos permitidos, y así se queda. Ver §6. |
| Un único integrador | La sesión que ejecuta `/sdd-wave`. Los carriles nunca fusionan ni hacen push. |
| Una persona aprueba | Cada spec, el lanzamiento de cada oleada, el push y el paso a producción. |

## 3. Piezas

| Pieza | Qué es |
|---|---|
| [specs/oleadas.toml](../specs/oleadas.toml) | Backlog: oleadas, carriles, ficheros de cada carril y ficheros compartidos (del integrador). |
| [scripts/sdd_check.py](../scripts/sdd_check.py) | Controles: `specs` (coherencia del árbol de specs), `waves` (qué specs pueden ir a la vez), `lanes` (el backlog es válido y la oleada se puede lanzar), `lane` (un carril solo ha tocado lo suyo), `ac` (cada AC tiene test y ninguno lo pierde). |
| [.claude/agents/lane-worker.md](../.claude/agents/lane-worker.md) | Agente "trabajador de carril": implementa las tareas de un carril en su worktree. |
| [.claude/agents/spec-verifier.md](../.claude/agents/spec-verifier.md) | Agente verificador: revisa un carril contra los AC a partir de la spec y el diff. No modifica nada. |
| [.claude/workflows/oleada.js](../.claude/workflows/oleada.js) | Workflow: un trabajador por carril en paralelo y, en cuanto cada uno termina, su verificador. No fusiona. |
| [.claude/commands/sdd-wave.md](../.claude/commands/sdd-wave.md) | `/sdd-wave <N>`: comprueba la entrada, lanza el workflow, integra carril a carril y cierra la oleada. |

## 4. Por qué el reparto no sigue el orden de las specs

Por specs completas no hay nada que paralelizar: dependen unas de otras en cadena.

```
000 → 001 → 002 → 003 → 004 → 005 → 006 → 007 → 008
                        │     └──→ 011    └──→ 010
                        └──→ 009 → 012
```

(`python scripts/sdd_check.py waves` lo calcula a partir del campo "Depende de" de cada spec.)

La cadena viene de los **modelos**: el panel necesita el debate, la boleta necesita el panel, la clasificación necesita la boleta. Pero el código de cada app no necesita que la app anterior esté *terminada*; necesita sus **tablas** y poder crear datos de prueba. Y los algoritmos (`engine/`) son funciones puras que no tocan la base de datos. De ahí salen dos cortes:

1. **Motores por delante.** Los motores de draw, asignación y clasificación solo necesitan sus dataclasses de entrada, que fija cada plan. Se pueden escribir a la vez, antes que nada más.
2. **Todos los modelos de una vez.** [modelo-datos.md](modelo-datos.md) ya define el esquema entero. Si un carril crea todos los modelos, migraciones y factories en una oleada, las apps dejan de esperarse: cada una construye su servicio y sus pantallas sobre datos de prueba.

### El ciclo 003 ↔ 005/006

La spec 003 (emparejamientos) depende, sin decirlo, de las specs 005 y 006: desde la ronda 2 agrupa a los equipos por puntos acumulados (salen de boletas confirmadas, spec 005) y ordena dentro del bracket por clasificación (spec 006). Y la 005 depende de la 003. Como dependencia entre specs es un ciclo; por capas no lo es:

- el **motor** de draw recibe puntos y clasificación ya calculados (no depende de nadie) → oleada 1;
- el **servicio** de draw, que lee esos puntos de la base de datos, va después de boletas y clasificaciones → oleada 3.

Por eso en el reparto las boletas (005) y las clasificaciones (006) van antes que el servicio de draw (003). La spec 003 lo recoge en sus reglas de negocio (§5).

## 5. Plan de oleadas (propuesta)

Es una propuesta: se confirma al aprobar las specs y se ajusta cuando existan los planes. Vive en [specs/oleadas.toml](../specs/oleadas.toml).

| Oleada | Carriles en paralelo | Entrada |
|---|---|---|
| **0** | A · Spec 000 completa | 000 aprobada con plan y tareas |
| **1** | A · Modelos, migraciones y factories de todas las apps · B · Motor de draw (003) · C · Motor de asignación (004) · D · Motor de clasificación y break (006) | Oleada 0 fusionada; specs 001–012 aprobadas, todas con plan y tareas |
| **2** | A · Datos e importación (001) · B · Conflictos (002) · C · Boletas (005) · D · Clasificaciones y break: servicio y pantallas (006) | Oleada 1 fusionada |
| **3** | A · Draw: servicio y edición (003) · B · Asignación: servicio y tablero (004) · C · Web pública (007) · D · Importación de conflictos (002) | Oleada 2 fusionada |
| **4** | A · Eliminatorias (008), simulador y e2e de torneo completo · B · Valoración del feedback y mejor juez (009) · C · Estadísticas de uso (010) · D · Enlaces privados de jueces y equipos (011 y 012) | Oleada 3 fusionada |
| **5** | A · Boletas electrónicas (011) · B · Valoración de jueces desde el móvil (012) | Oleada 4 fusionada |

Seis oleadas en vez de trece specs casi en fila, con cuatro de ellas a 4 carriles. Lo que exige a cambio:

- **Todas las specs aprobadas y todos los planes escritos antes de la oleada 1**, porque el carril de modelos implementa el esquema de las doce. Coincide con el calendario de [PLAN.md](../PLAN.md) ("Semana 0: specs 000–012 aprobadas").
- **Interfaces entre apps fijadas en los planes** (apartado "Reparto para trabajo en paralelo" de la plantilla): firmas de los servicios que otra app llama y dataclasses de los motores. En la oleada 3, draw y asignación usan la consulta de conflictos de la 002, que ya está fusionada.
- Si un carril descubre que un modelo de la oleada 1 necesita un cambio, lo hace en su propia app (es dueño de `apps/<app>/` entera, con una migración nueva) o lo pide al integrador si es de otra.

Si se prefiere no adelantar los modelos, la alternativa es el orden de la cadena con `/sdd-implement`, sin paralelismo.

## 6. Lo que la spec 000 debe dejar hecho

Es el equivalente a "trocear el código para que cada carril sea dueño de ficheros enteros". El plan de la spec 000 debería incluir:

- Las 12 apps creadas y registradas (`INSTALLED_APPS`, `config/urls.py` con el `include` de cada una, `tests/__init__.py`), aunque estén vacías. Así ningún carril posterior toca `config/`.
- Navegación y plantillas base que no haya que editar al añadir una pantalla (por ejemplo, cada app aporta su fragmento de menú).
- Traducciones por app (`apps/<app>/locale/`), no un único `locale/` global: un `.po` compartido sería un conflicto de fusión en cada oleada.
- CSS generado fuera del repositorio (se construye, no se versiona).
- `uv run poe check` funcionando y en verde, y la comprobación automática de accesibilidad montada.

## 7. Controles

Todos deben pasar antes de entregar un carril, después de cada fusión y al cerrar la oleada:

| Control | Qué garantiza |
|---|---|
| `uv run poe check` | Lint, formato, tipos y tests. Existe a partir de la spec 000. |
| `python scripts/sdd_check.py specs` | Specs, PLAN.md, índice y `tasks.md` coherentes; dependencias sin ciclos; todo AC en alguna tarea. |
| `python scripts/sdd_check.py lanes --oleada N` | La oleada se puede lanzar: anteriores fusionadas, specs aprobadas con plan y tareas, carriles sin ficheros en común. |
| `python scripts/sdd_check.py lane --oleada N --carril X --base <commit>` | El carril solo ha tocado sus ficheros. |
| `python scripts/sdd_check.py ac --base main` | Las specs implementadas tienen test para cada AC, y ningún AC que tenía test lo pierde. |
| `python scripts/check_leaks.py --staged` | Sin secretos ni datos personales. En un worktree usa la lista privada del clon principal. |

No hay "número de fallos permitidos" que ir bajando, porque se parte de cero. Lo que solo puede subir es la cobertura de AC, y eso lo vigila `ac --base`.

## 8. Lanzar una oleada

```
/sdd-wave 1
```

El comando hace, en orden: comprobar la entrada → crear la rama `oleada-1` → marcar la oleada `en curso` → ejecutar el workflow `oleada` (un `lane-worker` por carril, cada uno en un worktree bajo `.claude/worktrees/`, y un `spec-verifier` por carril) → fusionar carril a carril en `oleada-1`, con los controles después de cada fusión → aplicar las peticiones a ficheros compartidos → marcar tareas y estados → informe. El push y la fusión en `main` se piden aparte.

Un carril `no apto`, `parcial` o que rompe los controles al fusionar **no se fusiona**: se devuelve con la salida del fallo y la oleada sigue `en curso`.

### A mano, sin workflow

Sirve igual con una sesión de Claude Code (u otro agente) por carpeta:

```bash
git switch -c oleada-1 main
git worktree add ../tabes-1B -b lane/1-B oleada-1     # uno por carril
# en cada carpeta: abrir una sesión y darle su carril de specs/oleadas.toml
python scripts/sdd_check.py lane --oleada 1 --carril B --base oleada-1   # antes de fusionar
git merge --no-ff lane/1-B                             # el integrador, en oleada-1
```

La lista privada del detector de fugas (`.leakcheck-denylist.txt`) no hace falta copiarla: se lee del clon principal.

## 9. Qué se puede adelantar antes de programar

Con las specs en `borrador` no se puede lanzar ninguna oleada. Cuando estén aprobadas, lo primero que admite paralelo es **escribir los planes**: cada `/sdd-plan` escribe solo su `plan.md`. Los cambios en `docs/modelo-datos.md` se proponen en el apartado 2 de cada plan y los reúne una sola sesión, para no editarlo desde varias a la vez.

## 10. Límites conocidos

- El workflow y los agentes están escritos pero **no se han ejecutado todavía**: no hay código que repartir. La primera oleada real (la 1) conviene vigilarla de cerca y ajustar los encargos con lo que se vea.
- Los worktrees de los agentes salen de la rama por defecto, no de la rama de la oleada. Por eso cada trabajador empieza avanzando hasta el commit base que recibe (`git merge --ff-only`). Si esto diera problemas, Claude Code tiene el ajuste `worktree.baseRef` para partir del `HEAD` actual.
- `sdd_check.py lanes` detecta solapes entre patrones de forma conservadora: si dos patrones con comodines *podrían* coincidir, los da por solapados.
