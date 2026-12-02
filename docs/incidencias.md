# Guía de incidencias en un torneo

Qué hacer cuando algo falla con un torneo en marcha. Está pensada para abrirla ese día: la leen el equipo de tab y la persona de guardia técnica.

> El proyecto está en planificación. Esta guía fija **qué se hace y quién decide**. Los comandos concretos de despliegue, vuelta atrás y restauración se escribirán en `deploy/` cuando exista la base de la plataforma (spec 000), y esta guía enlazará a ellos.

## 1. La regla

**El torneo va primero; el arreglo del código, después.** Un torneo puede seguir en papel una ronda. No puede esperar una hora a que alguien programe.

## 2. Qué tipo de incidencia es

Antes de hacer nada, se clasifica:

| Tipo | Ejemplos | Qué se hace | Quién |
|---|---|---|---|
| **A. Dato mal metido** | Un resultado tecleado al revés, un juez en la sala equivocada, algo publicado antes de tiempo | Se corrige desde la herramienta: versión nueva de la boleta, editar el emparejamiento o los jueces, retirar la publicación. Queda en el registro de auditoría. | Tab |
| **B. Fallo con rodeo** | El emparejamiento automático propone algo raro, una pantalla da error pero el dato se puede meter de otra forma | Se usa el rodeo y se sigue. Todo lo automático es una propuesta que se edita a mano. Se apunta (§9) y se arregla después del torneo. | Tab; avisa a guardia |
| **C. Fallo que bloquea** | No se puede confirmar ninguna boleta, la clasificación sale mal calculada, no se puede generar la ronda | La ronda sigue en papel (§4) y, a la vez, arreglo urgente (§5). | Tab y guardia |
| **D. No hay servicio** | El servidor no responde, la sede se queda sin internet | Plan B en papel (§4) y recuperación (§6). | Tab y guardia |

Si hay duda entre B y C: es B si el torneo puede continuar sin que ningún resultado quede mal.

Una clasificación mal calculada es siempre C, aunque la pantalla funcione: no se publica nada hasta comprobarla a mano.

## 3. Quién decide

Dos personas, decididas antes del torneo y con el teléfono de la otra:

- **Responsable de tab**: decide si se sigue en papel, si se retrasa una ronda y qué se dice a los participantes.
- **Guardia técnica** (quien mantiene la plataforma): decide si se despliega un arreglo, si se vuelve a la versión anterior y si se restaura una copia. Está localizable durante todo el torneo, con portátil y acceso al servidor.

Nadie más toca el servidor ni la base de datos.

## 4. Seguir en papel (plan B)

Lo que hace falta está preparado antes de cada ronda:

1. **Emparejamiento impreso** de la ronda, con salas y jueces, en cuanto se confirma.
2. **Exportación del torneo** descargada antes de cada ronda.
3. **Actas en papel** en cada sala, como siempre.

Con eso, una ronda se debate y se juzga sin la plataforma. Cuando vuelve:

- Se teclean las actas de esa ronda y se confirman como cualquier otra.
- Si hubo que emparejar la ronda siguiente a mano, se introduce ese emparejamiento tal cual se hizo, no se regenera.
- No se publica nada hasta que el responsable de tab ha comprobado que lo que hay en la plataforma coincide con el papel.

## 5. Arreglo urgente (tipo C)

Solo cuando no hay rodeo. Pasos:

1. La guardia reproduce el fallo con un **test que falla**. Sin test no se toca el código, tampoco con prisa.
2. Corrige lo mínimo y pasa todos los controles.
3. PR y fusión, como siempre.
4. Despliegue al entorno de pruebas y comprobación del caso que fallaba.
5. **Copia de seguridad** justo antes de tocar producción.
6. Despliegue a producción **entre rondas**. Nunca con una ronda en curso ni con boletas a medio introducir.
7. Comprobación en producción y aviso al responsable de tab.

Si el arreglo sale mal, se vuelve a la versión anterior, que sigue guardada, y la ronda continúa en papel.

Lo que no se hace:

- **No se cambian datos a mano en la base de datos.** Si no hay otra salida: copia antes, un solo cambio, y se apunta en el registro de incidencias qué se cambió y por qué.
- No se aprovecha el arreglo para cambiar nada más.
- No se saltan los controles ni las comprobaciones de fugas.

## 6. No hay servicio (tipo D)

En este orden, porque lo primero es lo más frecuente:

1. **¿Es la red de la sede?** Probar con los datos del móvil. Si con datos funciona, el tab sigue con el móvil como punto de acceso y los participantes ven la proyección o el papel.
2. **¿Responde el servidor?** Si no, reiniciar los servicios.
3. **¿Va lento con todo el mundo dentro?** Aplicar el refuerzo previsto para el Nacional ([arquitectura](arquitectura.md), §6).
4. **¿Se han perdido o dañado datos?** Restaurar la última copia. En días de torneo hay una cada hora: se pierde como mucho una hora, que se recupera tecleando las actas en papel ([arquitectura](arquitectura.md), §8).

Mientras tanto, plan B (§4).

## 7. Si GitHub no responde

El camino normal de un arreglo pasa por GitHub (PR, controles, construcción de la imagen). Si GitHub está caído ese día, ese camino no existe. Por eso:

- Tiene que poder **construirse y desplegarse desde el equipo de la guardia**, sin GitHub. Se ensaya antes del torneo.
- Lo desplegado así se sube a GitHub por el camino normal en cuanto vuelva, para que `main` y producción no se separen.
- La protección de `main` no tiene excepciones. Desactivarla un momento es una decisión del dueño del repositorio, no de un agente.

## 8. Datos reales al investigar

Hay menores entre los participantes.

- Para reproducir un fallo se intenta primero con datos inventados o con el simulador de torneos.
- Si hace falta una copia de los datos reales, se usa solo en el equipo de la guardia y se borra al terminar.
- Nunca entra en el repositorio, en un PR, en una incidencia pública ni en una conversación con un servicio externo. El repositorio es público.

## 9. Registro de incidencias

Una hoja por torneo, que lleva el responsable de tab. No va al repositorio.

| Hora | Ronda | Qué pasó | Tipo | Qué se hizo | Pendiente |
|---|---|---|---|---|---|
| | | | | | |

Se apunta todo, también lo que se resolvió en un minuto.

## 10. Después del torneo

Cada línea del registro acaba en una de estas tres cosas ([flujo de trabajo](flujo-de-trabajo.md), §7):

- un test y un arreglo, si el código no hacía lo que dice la spec;
- un cambio en la spec, si faltaba un caso;
- un cambio en esta guía, si lo que falló fue el procedimiento.

## 11. Preparación

Además de la lista de [PLAN.md](../PLAN.md) §6:

- [ ] Responsable de tab y guardia técnica decididos, con sus teléfonos.
- [ ] El equipo de tab ha leído esta guía y ha hecho una ronda del simulacro en papel.
- [ ] Vuelta a la versión anterior ensayada en el entorno de pruebas.
- [ ] Despliegue sin GitHub ensayado.
- [ ] Hoja de registro de incidencias preparada.
- [ ] Impresora en la sede, con papel y tinta.
