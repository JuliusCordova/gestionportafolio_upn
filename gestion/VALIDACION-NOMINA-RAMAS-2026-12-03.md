# Validación de eliminación de referencias nominales — ramas activas

**Fecha de validación:** 03/12/2026 · **Repositorio:** `JuliusCordova/gestionportafolio_upn`

## Solicitud atendida
Actualizar la **documentación publicada en las tres ramas** para reflejar **cuatro integrantes vigentes**. En las referencias al Taller S02 histórico se usa la expresión neutra **«quinto integrante retirado»**, sin publicar el nombre personal. El informe final Word v2 sigue siendo la fuente prioritaria para la lista actual del equipo y la asignación RACI.

| Rama | Archivos blob existentes en árbol HEAD y leídos | Coincidencias del nombre observado tras los cambios |
|---|---:|---:|
| `fase-1` | 94 | **0** |
| `main` | 21 | **0** |
| `fase-2` | 52 | **0** |
| **Total de archivos examinados por rama** | **167** | **0** |

El control consistió en recuperar la lista recursiva de GitHub para cada rama, leer todos los archivos existentes en su última versión (Markdown, JSON, CSV y SQL) y buscar, sin distinción de mayúsculas y minúsculas, el nombre de pila que motivó la observación. Se localizaron y corrigieron referencias en S01, S02, README, SDD, actas, seguimiento y conciliación histórica. **No hubo reescritura del historial antiguo de Git**: versiones previas de commits y comparaciones diffs antiguos pueden conservar texto anterior. Tampoco se alteraron documentos Word ajenos a este repositorio ni la identidad real de los autores de commits.

**Criterio para el profesor:** la documentación **vigente en las ramas** usa únicamente los cuatro integrantes definidos en el Informe Final v2 (Julio, Oliver, Jorge y Nicol). Toda mención histórica al quinto participante es anónima. Esta actualización no implica falsificar asistencia, autoría o aportes académicos.
