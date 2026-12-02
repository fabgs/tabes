#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Controles del flujo SDD y del trabajo en paralelo de TabES.

Subcomandos:
  specs                      coherencia del árbol de specs: cabeceras, dependencias, IDs, referencias,
                             tabla de PLAN.md, índice de specs/README.md y tasks.md
  waves                      niveles de dependencia entre specs (qué puede ir en la misma oleada)
  lanes [--oleada N] [--json]
                             valida specs/oleadas.toml; con --oleada comprueba además que la oleada
                             se puede lanzar; con --json imprime la oleada para el workflow
  lane --oleada N --carril X [--base REF]
                             los ficheros cambiados respecto a REF pertenecen todos al carril
  ac [NNN ...] [--base REF]  cada AC de las specs en curso o implementadas tiene un test que lo cita;
                             con --base, ningún AC cubierto en REF deja de estarlo (solo mejora)

Sale con 1 si hay errores (con --strict, también si hay avisos).
Sin dependencias: solo biblioteca estándar de Python >= 3.11.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SPECS_DIR = ROOT / "specs"
WAVES_FILE = SPECS_DIR / "oleadas.toml"
STATES = ["borrador", "en revisión", "aprobada", "en curso", "implementada", "obsoleta"]
WAVE_STATES = {"pendiente", "en curso", "fusionada"}
TEST_DIRS = ("apps", "tests")
NO_DEPENDENCY_SECTIONS = ("fuera de alcance", "historial")

ID_RE = re.compile(r"\b((?:RF|AC)-(\d{3})-(\d{2}))\b")
ID_DEF_RE = re.compile(r"^\s*-\s+\*\*((?:RF|AC)-(\d{3})-(\d{2}))\*\*")
SPEC_MENTION_RE = re.compile(r"\bspecs?\s+(\d{3}(?:(?:\s*,\s*|\s+y\s+)\d{3})*)", re.IGNORECASE)
HEADER_RE = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*$")
TASK_RE = re.compile(r"^- \[( |~|x)\] \*\*(T-\d{2,3})\*\*")
TASK_FIELD_RE = re.compile(r"^\s+-\s+([^:]+):\s*(.*)$")
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
PLAN_ROW_RE = re.compile(r"^\|\s*(\d{3})\s[^|]*\|[^|]*\|\s*([^|]+?)\s*\|\s*$")


# --------------------------------------------------------------------------- modelo


@dataclass(frozen=True)
class Issue:
    level: str  # "ERROR" | "AVISO"
    where: str
    message: str


@dataclass
class Task:
    id: str
    done: bool
    fields: dict[str, str] = field(default_factory=dict)


@dataclass
class Spec:
    number: str
    folder: Path
    title: str = ""
    header: dict[str, str] = field(default_factory=dict)
    deps: list[str] = field(default_factory=list)
    defined: list[str] = field(default_factory=list)
    referenced: set[str] = field(default_factory=set)
    mentions: set[str] = field(default_factory=set)
    open_questions: int = 0
    history_dates: list[str] = field(default_factory=list)

    @property
    def state(self) -> str:
        return self.header.get("Estado", "")

    @property
    def rel(self) -> str:
        return self.folder.relative_to(ROOT).as_posix()

    def acs(self) -> list[str]:
        return [i for i in self.defined if i.startswith("AC-")]


def parse_spec(folder: Path) -> Spec:
    spec = Spec(number=folder.name[:3], folder=folder)
    section = ""
    for line in (folder / "spec.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("# ") and not spec.title:
            spec.title = line[2:].strip()
        elif line.startswith("## "):
            section = re.sub(r"^[\d. ]+", "", line[3:]).strip().lower()
        elif not section and (m := HEADER_RE.match(line)):
            spec.header[m.group(1)] = m.group(2)
        if m := ID_DEF_RE.match(line):
            spec.defined.append(m.group(1))
        spec.referenced.update(m.group(1) for m in ID_RE.finditer(line))
        if section not in NO_DEPENDENCY_SECTIONS:
            for m in SPEC_MENTION_RE.finditer(line):
                spec.mentions.update(re.findall(r"\d{3}", m.group(1)))
        if section == "preguntas abiertas" and line.lstrip().startswith("- [ ]"):
            spec.open_questions += 1
        if section == "historial":
            spec.history_dates.extend(DATE_RE.findall(line))
    spec.deps = re.findall(r"\d{3}", spec.header.get("Depende de", ""))
    spec.mentions.discard(spec.number)
    return spec


def load_specs() -> dict[str, Spec]:
    specs = {}
    for folder in sorted(SPECS_DIR.iterdir()):
        if folder.is_dir() and re.match(r"^\d{3}-", folder.name) and (folder / "spec.md").is_file():
            specs[folder.name[:3]] = parse_spec(folder)
    return specs


def parse_tasks(path: Path) -> list[Task]:
    tasks: list[Task] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if m := TASK_RE.match(line):
            tasks.append(Task(id=m.group(2), done=m.group(1) == "x"))
        elif tasks and (m := TASK_FIELD_RE.match(line)):
            tasks[-1].fields[m.group(1).strip().lower()] = m.group(2).strip()
        elif line.startswith("## "):
            break
    return tasks


def closure(specs: dict[str, Spec], number: str) -> set[str]:
    seen: set[str] = set()
    stack = list(specs[number].deps)
    while stack:
        n = stack.pop()
        if n not in seen and n in specs:
            seen.add(n)
            stack.extend(specs[n].deps)
    return seen


def find_cycle(specs: dict[str, Spec]) -> list[str] | None:
    state: dict[str, int] = {}

    def visit(n: str, path: list[str]) -> list[str] | None:
        state[n] = 1
        for d in specs[n].deps:
            if d not in specs:
                continue
            if state.get(d) == 1:
                return [*path[path.index(d):], d] if d in path else [n, d]
            if d not in state and (found := visit(d, [*path, d])):
                return found
        state[n] = 2
        return None

    for n in specs:
        if n not in state and (found := visit(n, [n])):
            return found
    return None


def levels(specs: dict[str, Spec]) -> dict[str, int]:
    @lru_cache(maxsize=None)
    def depth(n: str) -> int:
        return 1 + max((depth(d) for d in specs[n].deps if d in specs), default=-1)

    return {n: depth(n) for n in specs}


# --------------------------------------------------------------------------- globs


def norm_glob(pattern: str) -> tuple[str, ...]:
    p = pattern.strip().replace("\\", "/").removeprefix("./")
    if p.endswith("/"):
        p += "**"
    return tuple(s for s in p.split("/") if s)


def _wild(segment: str) -> bool:
    return any(c in segment for c in "*?[")


def _segments_overlap(a: str, b: str) -> bool:
    if not _wild(a) and not _wild(b):
        return a == b
    if _wild(a) and not _wild(b):
        return fnmatch.fnmatchcase(b, a)
    if _wild(b) and not _wild(a):
        return fnmatch.fnmatchcase(a, b)
    return True  # dos comodines: se asume solape (conservador)


@lru_cache(maxsize=None)
def globs_overlap(a: tuple[str, ...], b: tuple[str, ...]) -> bool:
    """¿Existe alguna ruta que cumpla los dos patrones? `**` vale por cero o más carpetas."""
    if not a and not b:
        return True
    if a and a[0] == "**":
        return globs_overlap(a[1:], b) or (bool(b) and globs_overlap(a, b[1:]))
    if b and b[0] == "**":
        return globs_overlap(a, b[1:]) or (bool(a) and globs_overlap(a[1:], b))
    if not a or not b:
        return False
    return _segments_overlap(a[0], b[0]) and globs_overlap(a[1:], b[1:])


def matches(path: str, patterns: list[str]) -> bool:
    target = norm_glob(path)
    return any(globs_overlap(norm_glob(p), target) for p in patterns)


# --------------------------------------------------------------------------- git


def git(*args: str, check: bool = True) -> str:
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=ROOT, capture_output=True)
    if check and r.returncode != 0:
        raise SystemExit(f"sdd_check: git {' '.join(args)} falló: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8", "replace")


# --------------------------------------------------------------------------- specs


def check_specs(specs: dict[str, Spec]) -> list[Issue]:
    out: list[Issue] = []
    err = lambda where, msg: out.append(Issue("ERROR", where, msg))  # noqa: E731
    warn = lambda where, msg: out.append(Issue("AVISO", where, msg))  # noqa: E731

    all_ids = {i for s in specs.values() for i in s.defined}
    plan_text = (ROOT / "PLAN.md").read_text(encoding="utf-8")
    plan_states = {
        m.group(1): m.group(2)
        for line in plan_text.splitlines()
        if (m := PLAN_ROW_RE.match(line)) and m.group(2) != "por escribir"
    }
    index_text = (SPECS_DIR / "README.md").read_text(encoding="utf-8")

    for folder in sorted(SPECS_DIR.iterdir()):
        if folder.is_dir() and re.match(r"^\d{3}", folder.name) and folder.name[:3] not in specs:
            err(folder.relative_to(ROOT).as_posix(), "carpeta de spec sin spec.md")

    for n, s in specs.items():
        w = f"{s.rel}/spec.md"
        if not re.match(rf"^Spec {n} — \S", s.title):
            err(w, f"el título debe empezar por 'Spec {n} — ' (es '{s.title}')")
        for key in ("Estado", "Fase", "Depende de", "Última actualización"):
            if key not in s.header:
                err(w, f"falta el campo '{key}' en la cabecera")
        if s.state and s.state not in STATES:
            err(w, f"estado desconocido '{s.state}' (válidos: {', '.join(STATES)})")

        for d in s.deps:
            if d == n:
                err(w, "la spec depende de sí misma")
            elif d not in specs:
                err(w, f"depende de la spec {d}, que no existe")

        seen: set[str] = set()
        last = {"RF": 0, "AC": 0}
        for i in s.defined:
            kind, num, seq = i[:2], i[3:6], int(i[7:])
            if num != n:
                err(w, f"{i} está definido en la spec {n}")
            if i in seen:
                err(w, f"{i} está definido dos veces")
            seen.add(i)
            if seq < last[kind]:
                warn(w, f"{i} aparece desordenado (después de {kind}-{n}-{last[kind]:02d})")
            last[kind] = max(last[kind], seq)
        for i in sorted(s.referenced - all_ids):
            err(w, f"cita {i}, que no está definido en ninguna spec")
        if not s.acs():
            err(w, "no tiene ningún criterio de aceptación")

        related = closure(specs, n) | {m for m in specs if n in closure(specs, m)}
        for m in sorted(s.mentions):
            if m not in specs:
                if not re.search(rf"\b{m}\b", plan_text):
                    warn(w, f"menciona la spec {m}, que no existe ni figura en PLAN.md")
            elif m not in related:
                warn(w, f"usa la spec {m} pero no la declara en 'Depende de' (ni al revés)")

        if n not in plan_states:
            err("PLAN.md", f"la spec {n} no está en la tabla de estado")
        elif plan_states[n] != s.state:
            err("PLAN.md", f"spec {n}: la tabla dice '{plan_states[n]}' y la spec dice '{s.state}'")
        if f"({s.folder.name}/spec.md)" not in index_text:
            err("specs/README.md", f"la spec {n} no está enlazada en el índice")

        updated = s.header.get("Última actualización", "")
        if s.history_dates and updated != max(s.history_dates):
            warn(w, f"'Última actualización' ({updated}) no coincide con el historial ({max(s.history_dates)})")

        rank = STATES.index(s.state) if s.state in STATES else 0
        if STATES.index("aprobada") <= rank <= STATES.index("implementada"):
            if s.open_questions:
                warn(w, f"está '{s.state}' con {s.open_questions} pregunta(s) abierta(s)")
            for d in s.deps:
                if d in specs and STATES.index(specs[d].state) < STATES.index("aprobada"):
                    err(w, f"está '{s.state}' pero depende de la spec {d}, que está '{specs[d].state}'")
        tasks_path = s.folder / "tasks.md"
        if rank >= STATES.index("en curso") and s.state != "obsoleta":
            for name in ("plan.md", "tasks.md"):
                if not (s.folder / name).is_file():
                    err(w, f"está '{s.state}' y no tiene {name}")
        if tasks_path.is_file():
            out.extend(check_tasks(s, parse_tasks(tasks_path)))

    for n in sorted(set(plan_states) - set(specs)):
        err("PLAN.md", f"la tabla de estado incluye la spec {n}, que no existe")
    if cycle := find_cycle(specs):
        err("specs/", "ciclo de dependencias: " + " → ".join(cycle))
    return out


def check_tasks(spec: Spec, tasks: list[Task]) -> list[Issue]:
    out: list[Issue] = []
    w = f"{spec.rel}/tasks.md"
    ids = [t.id for t in tasks]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        out.append(Issue("ERROR", w, f"{dup} está repetida"))
    covered: set[str] = set()
    for t in tasks:
        covered.update(m.group(1) for m in ID_RE.finditer(t.fields.get("cubre", "")))
        for key in ("ficheros", "verificación"):
            if not t.fields.get(key):
                out.append(Issue("ERROR", w, f"{t.id} no indica '{key}'"))
        for d in re.findall(r"T-\d{2,3}", t.fields.get("depende de", "")):
            if d not in ids:
                out.append(Issue("ERROR", w, f"{t.id} depende de {d}, que no existe"))
            elif ids.index(d) > ids.index(t.id):
                out.append(Issue("ERROR", w, f"{t.id} depende de {d}, que está después"))
    for ac in spec.acs():
        if ac not in covered:
            out.append(Issue("ERROR", w, f"ninguna tarea cubre {ac}"))
    for ac in sorted(covered - set(spec.acs())):
        out.append(Issue("ERROR", w, f"una tarea cubre {ac}, que no es de esta spec"))
    if spec.state == "implementada" and any(not t.done for t in tasks):
        out.append(Issue("ERROR", w, "la spec está 'implementada' con tareas sin marcar"))
    return out


def cmd_waves(specs: dict[str, Spec]) -> list[Issue]:
    if cycle := find_cycle(specs):
        return [Issue("ERROR", "specs/", "ciclo de dependencias: " + " → ".join(cycle))]
    by_level: dict[int, list[str]] = {}
    for n, lvl in levels(specs).items():
        by_level.setdefault(lvl, []).append(n)
    print("Niveles de dependencia (las specs de un mismo nivel no dependen entre sí):")
    for lvl in sorted(by_level):
        items = [f"{n} [{specs[n].state}] ← {', '.join(specs[n].deps) or '—'}" for n in sorted(by_level[lvl])]
        print(f"  nivel {lvl}: " + " · ".join(items))
    width = max(len(v) for v in by_level.values())
    print(f"Anchura máxima por specs completas: {width} carril(es) a la vez.")
    return []


# --------------------------------------------------------------------------- oleadas y carriles


def load_waves() -> dict[str, Any]:
    if not WAVES_FILE.is_file():
        raise SystemExit(f"sdd_check: no existe {WAVES_FILE.relative_to(ROOT).as_posix()}")
    with WAVES_FILE.open("rb") as fh:
        return tomllib.load(fh)


def find_wave(data: dict[str, Any], wave_id: int) -> dict[str, Any]:
    for wave in data.get("oleada", []):
        if wave.get("id") == wave_id:
            return wave
    raise SystemExit(f"sdd_check: la oleada {wave_id} no está en specs/oleadas.toml")


def find_lane(wave: dict[str, Any], lane_id: str) -> dict[str, Any]:
    for lane in wave.get("carril", []):
        if str(lane.get("id")) == lane_id:
            return lane
    raise SystemExit(f"sdd_check: el carril {lane_id} no está en la oleada {wave.get('id')}")


def lane_specs(lane: dict[str, Any]) -> list[str]:
    """Specs de un carril: `spec = "001"` o `specs = ["001", "002"]`."""
    raw = lane.get("specs", lane.get("spec", []))
    return [str(s) for s in (raw if isinstance(raw, list) else [raw])]


def lane_tasks(lane: dict[str, Any]) -> list[tuple[str, str]]:
    """Tareas de un carril como (spec, tarea): `T-01` (carril de una spec) o `003/T-01`."""
    default = lane_specs(lane)[0] if len(lane_specs(lane)) == 1 else ""
    pairs = []
    for raw in lane.get("tareas", []):
        spec, _, task = str(raw).rpartition("/")
        pairs.append((spec or default, task))
    return pairs


def check_lanes(data: dict[str, Any], specs: dict[str, Spec], launch: int | None) -> list[Issue]:
    out: list[Issue] = []
    w = "specs/oleadas.toml"
    err = lambda msg: out.append(Issue("ERROR", w, msg))  # noqa: E731
    warn = lambda msg: out.append(Issue("AVISO", w, msg))  # noqa: E731
    max_lanes = int(data.get("max_carriles", 4))
    shared = [str(g) for g in data.get("integrador", [])]
    waves = data.get("oleada", [])
    wave_ids = [wv.get("id") for wv in waves]
    states = {wv.get("id"): wv.get("estado", "pendiente") for wv in waves}
    for dup in sorted({i for i in wave_ids if wave_ids.count(i) > 1}):
        err(f"la oleada {dup} está repetida")

    for wave in waves:
        wid = wave.get("id")
        name = f"oleada {wid}"
        lanes = wave.get("carril", [])
        if states[wid] not in WAVE_STATES:
            err(f"{name}: estado desconocido '{states[wid]}'")
        if not wave.get("entrada"):
            err(f"{name}: falta la condición de entrada")
        for req in wave.get("requiere", []):
            if req not in wave_ids:
                err(f"{name}: requiere la oleada {req}, que no existe")
        if not lanes:
            err(f"{name}: no tiene carriles")
        if len(lanes) > max_lanes:
            err(f"{name}: {len(lanes)} carriles (máximo {max_lanes})")
        lane_ids = [str(ln.get("id")) for ln in lanes]
        for dup in sorted({i for i in lane_ids if lane_ids.count(i) > 1}):
            err(f"{name}: el carril {dup} está repetido")

        for lane in lanes:
            ln = f"{name}, carril {lane.get('id')}"
            globs = [str(g) for g in lane.get("ficheros", [])]
            if not globs:
                err(f"{ln}: no declara ficheros propios")
            if not lane.get("verificacion"):
                err(f"{ln}: no declara comando de verificación")
            # Una oleada de un solo carril no tiene con quién chocar: puede tocar ficheros compartidos.
            for g in globs if len(lanes) > 1 else []:
                for s in shared:
                    if globs_overlap(norm_glob(g), norm_glob(s)):
                        err(f"{ln}: '{g}' pisa '{s}', que es del integrador")
            numbers = lane_specs(lane)
            if not numbers:
                err(f"{ln}: no indica spec")
            for number in numbers:
                if number not in specs:
                    err(f"{ln}: la spec {number} no existe")
            tasks: dict[str, dict[str, Task]] = {}
            for number in numbers:
                path = specs[number].folder / "tasks.md" if number in specs else None
                tasks[number] = {t.id: t for t in parse_tasks(path)} if path and path.is_file() else {}
            for number, tid in lane_tasks(lane):
                if number not in numbers:
                    err(f"{ln}: la tarea '{tid}' debe indicar su spec ('NNN/{tid}')")
                elif not tasks[number]:
                    continue  # aún no hay tasks.md: se comprobará al lanzar
                elif tid not in tasks[number]:
                    err(f"{ln}: la tarea {tid} no está en el tasks.md de la spec {number}")
                else:
                    for f in re.findall(r"`([^`]+)`", tasks[number][tid].fields.get("ficheros", "")):
                        if not matches(f, globs):
                            warn(f"{ln}: {number}/{tid} prevé tocar '{f}', que no es del carril")
            if launch == wid:
                if not lane.get("tareas"):
                    err(f"{ln}: no tiene tareas asignadas")
                for number in (n for n in numbers if n in specs):
                    spec = specs[number]
                    if spec.state not in ("aprobada", "en curso"):
                        err(f"{ln}: la spec {number} está '{spec.state}' (debe estar aprobada)")
                    for doc in ("plan.md", "tasks.md"):
                        if not (spec.folder / doc).is_file():
                            err(f"{ln}: la spec {number} no tiene {doc}")

        for i, a in enumerate(lanes):
            for b in lanes[i + 1:]:
                for ga in a.get("ficheros", []):
                    for gb in b.get("ficheros", []):
                        if globs_overlap(norm_glob(str(ga)), norm_glob(str(gb))):
                            err(f"{name}: los carriles {a.get('id')} y {b.get('id')} comparten ficheros "
                                f"('{ga}' y '{gb}')")

        if launch == wid:
            if states[wid] == "fusionada":
                err(f"{name}: ya está fusionada")
            for req in wave.get("requiere", []):
                if states.get(req) != "fusionada":
                    err(f"{name}: la oleada {req} aún no está fusionada (está '{states.get(req)}')")
    if launch is not None and launch not in wave_ids:
        err(f"la oleada {launch} no existe")
    return out


def wave_as_json(data: dict[str, Any], specs: dict[str, Spec], wave_id: int) -> str:
    wave = find_wave(data, wave_id)
    payload = {
        "oleada": wave_id,
        "base": git("rev-parse", "HEAD").strip(),
        "integrador": data.get("integrador", []),
        "carriles": [
            {
                "id": str(lane["id"]),
                "nombre": lane.get("nombre", ""),
                "specs": lane_specs(lane),
                "carpetas": [specs[n].rel for n in lane_specs(lane)],
                "tareas": lane.get("tareas", []),
                "ficheros": lane.get("ficheros", []),
                "verificacion": lane.get("verificacion", ""),
            }
            for lane in wave.get("carril", [])
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def changed_files(base: str) -> list[str]:
    committed = git("diff", "--name-only", "-z", f"{base}...HEAD").split("\0")
    pending = git("ls-files", "-m", "-o", "-d", "--exclude-standard", "-z").split("\0")
    staged = git("diff", "--cached", "--name-only", "-z").split("\0")
    return sorted({p for p in [*committed, *pending, *staged] if p})


def check_lane(data: dict[str, Any], wave_id: int, lane_id: str, base: str) -> list[Issue]:
    lane = find_lane(find_wave(data, wave_id), lane_id)
    globs = [str(g) for g in lane.get("ficheros", [])]
    files = changed_files(base)
    where = f"oleada {wave_id}, carril {lane_id}"
    out = [
        Issue("ERROR", where, f"'{f}' no pertenece al carril (pídeselo al integrador en tu informe)")
        for f in files
        if not matches(f, globs)
    ]
    if not out:
        print(f"sdd_check (carril): {len(files)} fichero(s) cambiados respecto a {base}, todos del carril.")
    return out


# --------------------------------------------------------------------------- cobertura de AC


def acs_in_tree() -> set[str]:
    found: set[str] = set()
    for top in TEST_DIRS:
        base = ROOT / top
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if path.is_file() and ("tests" in path.parts or path.name.startswith("test_")):
                try:
                    found.update(m.group(1) for m in ID_RE.finditer(path.read_text(encoding="utf-8")))
                except (UnicodeDecodeError, OSError):
                    continue
    return {i for i in found if i.startswith("AC-")}


def acs_in_ref(ref: str) -> set[str]:
    raw = git("grep", "-h", "-o", "-E", r"AC-[0-9]{3}-[0-9]{2}", ref, "--", *TEST_DIRS, check=False)
    return set(raw.split())


def check_ac(specs: dict[str, Spec], numbers: list[str], base: str | None) -> list[Issue]:
    out: list[Issue] = []
    covered = acs_in_tree()
    chosen = numbers or [n for n, s in specs.items() if s.state in ("en curso", "implementada")]
    for n in chosen:
        if n not in specs:
            out.append(Issue("ERROR", "specs/", f"la spec {n} no existe"))
            continue
        spec = specs[n]
        missing = [ac for ac in spec.acs() if ac not in covered]
        print(f"spec {n} [{spec.state}]: {len(spec.acs()) - len(missing)}/{len(spec.acs())} AC con test")
        level = "ERROR" if spec.state == "implementada" else "AVISO"
        out.extend(Issue(level, f"{spec.rel}/spec.md", f"{ac} no tiene ningún test que lo cite") for ac in missing)
    if not chosen:
        print("sdd_check (ac): no hay specs en curso ni implementadas.")
    if base:
        for ac in sorted(acs_in_ref(base) - covered):
            out.append(Issue("ERROR", "tests", f"{ac} tenía test en {base} y ya no lo tiene"))
    return out


# --------------------------------------------------------------------------- salida


def report(issues: list[Issue], label: str, strict: bool) -> int:
    unique = list(dict.fromkeys(issues))
    errors = [i for i in unique if i.level == "ERROR"]
    warnings = [i for i in unique if i.level == "AVISO"]
    for i in [*errors, *warnings]:
        print(f"  {i.level}  {i.where}: {i.message}", file=sys.stderr)
    failed = bool(errors) or (strict and bool(warnings))
    stream = sys.stderr if failed else sys.stdout
    print(f"sdd_check ({label}): {len(errors)} error(es), {len(warnings)} aviso(s).", file=stream)
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description="Controles SDD y de trabajo en paralelo de TabES")
    parser.add_argument("--strict", action="store_true", help="los avisos también hacen fallar")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("specs", help="coherencia del árbol de specs")
    sub.add_parser("waves", help="niveles de dependencia entre specs")
    p_lanes = sub.add_parser("lanes", help="valida specs/oleadas.toml")
    p_lanes.add_argument("--oleada", type=int, help="comprueba además que esta oleada se puede lanzar")
    p_lanes.add_argument("--json", action="store_true", help="imprime la oleada para el workflow")
    p_lane = sub.add_parser("lane", help="los cambios pertenecen al carril")
    p_lane.add_argument("--oleada", type=int, required=True)
    p_lane.add_argument("--carril", required=True)
    p_lane.add_argument("--base", default="main")
    p_ac = sub.add_parser("ac", help="cobertura de criterios de aceptación")
    p_ac.add_argument("specs", nargs="*", metavar="NNN")
    p_ac.add_argument("--base", help="ref con la que comparar: la cobertura no puede bajar")
    args = parser.parse_args(argv)

    specs = load_specs()
    if args.cmd == "specs":
        return report(check_specs(specs), "specs", args.strict)
    if args.cmd == "waves":
        return report(cmd_waves(specs), "oleadas posibles", args.strict)
    if args.cmd == "lanes":
        data = load_waves()
        issues = check_lanes(data, specs, args.oleada)
        code = report(issues, "carriles", args.strict)
        if args.json and code == 0:
            if args.oleada is None:
                raise SystemExit("sdd_check: --json necesita --oleada")
            print(wave_as_json(data, specs, args.oleada))
        return code
    if args.cmd == "lane":
        return report(check_lane(load_waves(), args.oleada, args.carril, args.base), "carril", args.strict)
    return report(check_ac(specs, args.specs, args.base), "criterios de aceptación", args.strict)


if __name__ == "__main__":
    sys.exit(main())
