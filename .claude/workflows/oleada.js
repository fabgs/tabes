// SPDX-License-Identifier: AGPL-3.0-or-later
// Workflow de una oleada de TabES. Lo lanza /sdd-wave, que es quien integra después.
// Entrada (args): la salida de `python scripts/sdd_check.py lanes --oleada N --json`.
// No fusiona nada: devuelve, por carril, el informe del trabajador y el del verificador.
export const meta = {
  name: 'oleada',
  description: 'Oleada de TabES: un agente por carril en su worktree y una verificación independiente de cada carril',
  whenToUse: 'Solo desde /sdd-wave, pasando como args la salida de `python scripts/sdd_check.py lanes --oleada N --json`.',
  phases: [
    { title: 'Implementar', detail: 'un lane-worker por carril, cada uno en su worktree' },
    { title: 'Verificar', detail: 'un spec-verifier por carril, con la spec y el diff' },
  ],
}

const MAX_CARRILES = 4
const CONTROL = { type: 'string', enum: ['pasa', 'falla', 'no ejecutado'] }

const INFORME_CARRIL = {
  type: 'object',
  properties: {
    estado: { type: 'string', enum: ['hecho', 'parcial', 'bloqueado'] },
    rama: { type: 'string' },
    commit: { type: 'string', description: 'SHA de la punta de la rama del carril; vacío si no hay commits' },
    worktree: { type: 'string', description: 'salida de git rev-parse --show-toplevel' },
    tareas_hechas: { type: 'array', items: { type: 'string' } },
    tareas_pendientes: { type: 'array', items: { type: 'string' }, description: 'tarea y motivo' },
    ficheros: { type: 'array', items: { type: 'string' } },
    controles: {
      type: 'object',
      properties: { poe_check: CONTROL, carril: CONTROL, fugas: CONTROL, salida: { type: 'string' } },
      required: ['poe_check', 'carril', 'fugas'],
    },
    peticiones_integrador: { type: 'array', items: { type: 'string' }, description: 'fichero y cambio exacto' },
    desviaciones: { type: 'array', items: { type: 'string' } },
    bloqueo: { type: 'string' },
  },
  required: ['estado', 'rama', 'commit', 'worktree', 'tareas_hechas', 'tareas_pendientes', 'controles', 'peticiones_integrador'],
}

const INFORME_VERIFICACION = {
  type: 'object',
  properties: {
    veredicto: { type: 'string', enum: ['apto', 'apto con reparos', 'no apto'] },
    criterios: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          ac: { type: 'string' },
          test: { type: 'string' },
          estado: { type: 'string', enum: ['cumple', 'parcial', 'no cumple', 'sin test'] },
          nota: { type: 'string' },
        },
        required: ['ac', 'estado'],
      },
    },
    fuera_de_carril: { type: 'array', items: { type: 'string' } },
    controles: {
      type: 'object',
      properties: { poe_check: CONTROL, carril: CONTROL, ac: CONTROL, salida: { type: 'string' } },
      required: ['poe_check', 'carril', 'ac'],
    },
    huecos: { type: 'array', items: { type: 'string' }, description: 'priorizados, con fichero y línea' },
  },
  required: ['veredicto', 'criterios', 'controles', 'huecos'],
}

const entrada = typeof args === 'string' ? JSON.parse(args) : args
if (!entrada || !Array.isArray(entrada.carriles) || !entrada.carriles.length || !entrada.base) {
  throw new Error('Faltan args: pasa la salida de `python scripts/sdd_check.py lanes --oleada N --json`.')
}
if (entrada.carriles.length > MAX_CARRILES) {
  throw new Error(`La oleada tiene ${entrada.carriles.length} carriles; el máximo es ${MAX_CARRILES}.`)
}
const { oleada, base, carriles } = entrada

const encargo = c => `Oleada ${oleada}, carril ${c.id}: ${c.nombre}

- Spec(s): ${c.specs.join(', ')} (${c.carpetas.join(', ')})
- Tareas: ${c.tareas.join(', ')}
- Ficheros propios (solo puedes tocar estos): ${c.ficheros.join(', ')}
- Commit base: ${base}
- Verificación del carril: ${c.verificacion}

Implementa esas tareas siguiendo tus instrucciones de trabajador de carril y devuelve tu informe.`

const revision = (c, r) => `Revisa el carril ${c.id} de la oleada ${oleada} (${c.nombre}).

- Spec(s): ${c.specs.join(', ')} (${c.carpetas.join(', ')})
- Tareas que debía hacer: ${c.tareas.join(', ')}
- Commit base: ${base}
- Commit a revisar: ${r.commit} (rama ${r.rama})
- Worktree donde ejecutar los controles, sin editar nada: ${r.worktree}
- Verificación del carril: ${c.verificacion}

Comprueba cada AC de esas tareas contra el diff ${base}...${r.commit} y devuelve tu informe.`

log(`Oleada ${oleada}: ${carriles.length} carril(es) desde ${base.slice(0, 8)}`)

const resultados = await pipeline(
  carriles,
  c => agent(encargo(c), {
    label: `carril ${c.id} · ${c.specs.join('+')}`,
    phase: 'Implementar',
    agentType: 'lane-worker',
    isolation: 'worktree',
    schema: INFORME_CARRIL,
  }),
  (informe, c) => {
    if (!informe || !informe.commit || informe.estado === 'bloqueado') {
      log(`Carril ${c.id}: sin nada que verificar (${informe ? informe.estado : 'el agente no terminó'})`)
      return { carril: c.id, informe, verificacion: null }
    }
    return agent(revision(c, informe), {
      label: `verifica ${c.id}`,
      phase: 'Verificar',
      agentType: 'spec-verifier',
      schema: INFORME_VERIFICACION,
    }).then(verificacion => ({ carril: c.id, informe, verificacion }))
  },
)

return {
  oleada,
  base,
  carriles: carriles.map((c, i) => resultados[i] || { carril: c.id, informe: null, verificacion: null }),
}
