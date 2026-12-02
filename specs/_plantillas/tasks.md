# Tareas NNN — Título

Plan: [plan.md](plan.md) · Leyenda: `[ ]` pendiente · `[~]` en curso · `[x]` hecha · `[P]` paralelizable

- [ ] **T-01** — Objetivo de la tarea.
  - Ficheros: `apps/x/models.py`, `apps/x/migrations/`
  - Cubre: AC-NNN-01
  - Depende de: —
  - Carril: A
  - Verificación: `uv run pytest apps/x/tests/test_models.py`
- [ ] **T-02** [P] — …

`Ficheros` va entre comillas invertidas y con rutas completas: con ellas se comprueba que cada carril solo toca lo suyo. `Depende de` cita otras tareas (`T-01, T-02`) o `—`. `Carril` es opcional y solo se usa si la spec se reparte en una oleada (`specs/oleadas.toml`).

## Desviaciones
Cambios respecto al plan y su motivo.
