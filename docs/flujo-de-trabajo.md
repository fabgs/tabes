# Flujo de trabajo con los comandos

Cómo pasa una funcionalidad de idea a `main` usando los comandos del proyecto. Es la guía práctica; las reglas están en [AGENTS.md](../AGENTS.md), el detalle de las specs en [specs/README.md](../specs/README.md) y el trabajo con varios agentes en [trabajo-paralelo.md](trabajo-paralelo.md).

## 1. El camino completo

```
idea ─► /sdd-spec ─► aprobar ─► /sdd-plan ─► /sdd-tasks ─► /sdd-implement ─► /sdd-verify ─► commit, push y PR ─► fusión
         (qué)      (persona)     (cómo)       (pasos)     (test y código)    (contra los AC)      (se pide)       (se pide)
```

Cada paso deja un documento o un cambio que el siguiente necesita. Ningún comando se salta el anterior: `/sdd-plan` se niega si la spec no está aprobada, y `/sdd-implement`, si no hay tareas.

## 2. Los comandos

Los comandos están en [.claude/commands/](../.claude/commands/). `NNN` es el número de la spec.

| Paso | Comando | Qué hace | Qué deja | Qué hace la persona |
|---|---|---|---|---|
| 1 | `/sdd-spec NNN` o `/sdd-spec "una idea"` | Crea o refina la spec: qué debe hacer el sistema y por qué, sin tecnología. | `specs/NNN-slug/spec.md` en `borrador`, con sus preguntas abiertas | Responde las preguntas y pasa la spec a `aprobada` |
| 2 | `/sdd-plan NNN` | Escribe el plan técnico: modelo, servicios, vistas y tests. | `plan.md` | Revisa el plan |
| 3 | `/sdd-tasks NNN` | Parte el plan en tareas de 2 h como máximo, cada una con su verificación y los AC que cubre. | `tasks.md` | Nada, salvo reordenar |
| 4 | `/sdd-implement NNN` o `/sdd-implement NNN T-03` | Por cada tarea: escribe el test, comprueba que falla, implementa lo mínimo, pasa `uv run poe check` y marca la tarea. | Código, tests y tareas marcadas; la spec pasa a `en curso` | Mira el resultado |
| 5 | `/sdd-verify NNN` | Comprueba cada AC contra el test que lo cita. No arregla nada. | Tabla `AC, test, estado` y lista de huecos | Decide qué huecos se corrigen |

Sin argumento de tarea, `/sdd-implement` coge la siguiente tarea pendiente cuyas dependencias estén hechas.

## 3. Lo que siempre decide una persona

- Pasar una spec a `aprobada`.
- Lanzar una oleada.
- Hacer commit, push, abrir el PR y fusionarlo. El agente lo hace cuando se le pide, con esas palabras; no por su cuenta.
- Pasar a producción.

## 4. De la rama a `main`

1. Cada spec se trabaja en su rama, `NNN-slug-de-la-spec`.
2. Antes de cada commit: diff completo revisado y `python scripts/check_leaks.py --staged`. Antes de cada push: `python scripts/check_leaks.py --push`. Hay hooks que lo repiten y bloquean si encuentran algo.
3. `main` está protegida: solo se entra por PR y el control `leaks` tiene que pasar. No se puede borrar ni reescribir.
4. Al fusionar el PR, GitHub borra la rama.
5. A producción se pasa con una etiqueta de versión (ver [arquitectura](arquitectura.md), §6).

En la práctica, al agente se le dice "commit, push y PR" y, cuando el control está en verde, "fusiónalo".

## 5. Varias specs a la vez: `/sdd-wave N`

Lanza la oleada N de [specs/oleadas.toml](../specs/oleadas.toml):

- un agente por carril, cada uno en su copia del repositorio y solo con sus ficheros;
- otro agente, independiente, revisa cada carril contra la spec;
- la sesión que lanza la oleada hace de integrador: fusiona carril a carril en la rama `oleada-N` y vuelve a pasar los controles después de cada fusión.

Exige que las specs de la oleada estén aprobadas y tengan plan y tareas, y que la oleada anterior esté fusionada. Gasta muchos tokens (dos agentes por carril): con un solo carril se usa `/sdd-implement`. Detalle en [trabajo-paralelo.md](trabajo-paralelo.md).

## 6. Orden previsto en este proyecto

1. **Spec 000** (oleada 0, un solo carril): aprobar, `/sdd-plan 000`, `/sdd-tasks 000`, `/sdd-implement 000`, `/sdd-verify 000`, PR.
2. **Specs 001 a 010**: aprobarlas y, para cada una, `/sdd-plan` y `/sdd-tasks`.
3. **Oleadas 1 a 4**: `/sdd-wave 1`, PR y fusión; después la 2, la 3 y la 4.
4. **Specs 101 y 102** (mejoras opcionales): no están en ninguna oleada; cada una con `/sdd-implement`.

El estado de cada spec está en la tabla §5 de [PLAN.md](../PLAN.md).

## 7. Cuando algo falla después

Depende de qué esté mal:

| Caso | Qué se hace |
|---|---|
| El código no hace lo que dice la spec (un error) | Se escribe un test que lo reproduce y cita el AC, se comprueba que falla, se corrige, `uv run poe check` y PR. La spec no cambia. Commit `fix(<app>): ...`. |
| La spec está mal o le falta un caso | Se corrige primero la spec (fecha y nota en su historial) y la aprueba una persona. Después, plan, tareas e implementación de ese cambio. |
| Es una idea nueva | `/sdd-spec "la idea"` y el camino completo. |

Un error que se arregla sin test vuelve a aparecer: el test es lo primero, también con prisa.

## 8. Comprobaciones a mano

| Para | Comando |
|---|---|
| Specs coherentes (cabeceras, dependencias, IDs, estado igual que en PLAN.md) | `python scripts/sdd_check.py specs` |
| Qué specs pueden ir en paralelo | `python scripts/sdd_check.py waves` |
| Reparto de oleadas y carriles | `python scripts/sdd_check.py lanes` |
| Ningún AC ha perdido su test | `python scripts/sdd_check.py ac --base main` |
| Fugas en lo que se va a subir | `python scripts/check_leaks.py --staged` y `--push` |
| Lint, tipos y tests (existe desde la spec 000) | `uv run poe check` |
