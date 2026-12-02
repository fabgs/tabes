---
description: Descomponer el plan de una spec en tareas ejecutables
argument-hint: <NNN>
---

Descompón en tareas el plan de la spec $ARGUMENTS.

1. Requiere `specs/$ARGUMENTS-*/plan.md`. Si no existe, detente.
2. Crea `tasks.md` con la plantilla `specs/_plantillas/tasks.md`.
3. Tareas de 2 h como máximo, ordenadas por dependencias: modelos y migraciones → motores puros con tests → servicios → vistas y plantillas → tests e2e → documentación.
4. Cada tarea indica: objetivo, ficheros previstos (rutas completas entre comillas invertidas), AC que cubre, tareas de las que depende y comando de verificación.
5. Marca con `[P]` las que pueden hacerse en paralelo. Dos tareas `[P]` no pueden compartir ficheros.
6. Si la spec va a repartirse en una oleada, propón el carril de cada tarea siguiendo el apartado "Reparto para trabajo en paralelo" del plan. No edites `specs/oleadas.toml`: es del integrador.
7. Ejecuta `python scripts/sdd_check.py specs`: comprueba que todos los AC aparecen en alguna tarea y que las dependencias existen. Si falla, corrígelo o dilo.
