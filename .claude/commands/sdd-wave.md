---
description: Lanzar una oleada de trabajo en paralelo (un agente por carril) e integrarla
argument-hint: <N>
---

Lanza la oleada $ARGUMENTS de `specs/oleadas.toml`. En esta sesión eres el **integrador**: repartes, fusionas y vuelves a pasar los controles. No implementas las tareas de los carriles.

Varios agentes a la vez gastan muchos tokens (dos por carril). Si la oleada tiene un solo carril, hazla con `/sdd-implement` y dilo.

## 1. Condición de entrada

1. Lee `docs/trabajo-paralelo.md` y la oleada en `specs/oleadas.toml`.
2. `git status` limpio y rama `main` al día.
3. `python scripts/sdd_check.py specs` y `python scripts/sdd_check.py lanes --oleada $ARGUMENTS` sin errores. El segundo exige: oleadas anteriores fusionadas, specs aprobadas con `plan.md` y `tasks.md`, tareas asignadas y carriles sin ficheros en común.
4. `uv run poe check` en verde (a partir de la oleada 1).

Si algo falla, detente y enséñalo con la salida. No lances la oleada "casi lista".

## 2. Preparar

1. Crea la rama de integración `oleada-$ARGUMENTS` desde `main` (si ya existe, úsala).
2. Marca la oleada como `en curso` en `specs/oleadas.toml` y pasa a `en curso` las specs que estuvieran `aprobada` (en la spec y en `PLAN.md`). Haz commit de eso: el commit base de los carriles tiene que incluirlo.
3. Enseña al usuario el reparto: carril, spec, tareas y ficheros.

## 3. Ejecutar los carriles

Ejecuta el workflow `oleada` pasando como `args` la salida de `python scripts/sdd_check.py lanes --oleada $ARGUMENTS --json`.

Si el workflow no está disponible, lanza en un solo mensaje un subagente `lane-worker` por carril, con el mismo encargo (oleada, carril, specs, tareas, ficheros, commit base, verificación). Cuando terminen, lanza un `spec-verifier` por carril, con la spec y el diff, no con el informe del trabajador.

## 4. Integrar, carril a carril

Solo se fusiona un carril con estado `hecho` y veredicto `apto` o `apto con reparos`. En el orden de `oleadas.toml`:

1. `python scripts/sdd_check.py lane --oleada $ARGUMENTS --carril <X> --base <base>` desde el worktree del carril. Si toca algo que no es suyo, no se fusiona.
2. `git merge --no-ff <rama del carril>` en `oleada-$ARGUMENTS`.
3. Controles después de **cada** fusión: `uv run poe check`, `python scripts/sdd_check.py specs` y `python scripts/sdd_check.py ac --base main`.
4. Si hay conflicto o un control falla: no arregles tú el código del carril. Deshaz esa fusión (`git merge --abort`, o `git reset --merge ORIG_HEAD` si ya se había completado), deja el carril sin fusionar y anótalo con la salida.

Después, en commits propios del integrador:

5. Aplica las `peticiones_integrador` de los carriles fusionados (ficheros compartidos) y vuelve a pasar los controles.
6. Marca `[x]` las tareas hechas en cada `tasks.md` y copia las desviaciones.
7. Si una spec tiene todas sus tareas hechas, ejecuta `/sdd-verify` sobre ella antes de pasarla a `implementada` en la spec y en `PLAN.md`. Actualiza `docs/modelo-datos.md` y `docs/arquitectura.md` si cambiaron.
8. Antes de cada commit: diff completo revisado y `python scripts/check_leaks.py --staged`.

## 5. Cerrar

- La oleada pasa a `fusionada` en `specs/oleadas.toml` solo si **todos** sus carriles están fusionados y los controles pasan. Si queda alguno fuera, sigue `en curso` y se dice cuál y por qué.
- Limpia solo lo ya fusionado: `git worktree remove <ruta>` y `git branch -d <rama>` (con `-d`, nunca `-D`). Los carriles sin fusionar se conservan.
- No hagas push, PR ni fusión en `main` salvo que se pida.

## 6. Informe

Tabla `carril | estado | veredicto | fusionado | reparos`, la salida de los controles finales, las peticiones aplicadas y lo que queda pendiente (carriles devueltos, reparos, huecos de spec o de plan que necesitan decisión).
