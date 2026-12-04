# Conciliación de registros heredados de main hacia fase-1

**Fecha de revisión:** 03/12/2026. **Origen:** rama [main](https://github.com/JuliusCordova/gestionportafolio_upn/tree/main). **Destino:** rama [fase-1](https://github.com/JuliusCordova/gestionportafolio_upn/tree/fase-1). **Método:** comparación de SHA de blobs mediante GitHub Contents para rutas explícitas. La rama `fase-1` ya contiene la base documental de `main` como herencia del árbol de Git; **no se generan duplicados ni se reescribe documentación mejorada**.

## Registros verificados con contenido idéntico

| Ruta | SHA de contenido en main y fase-1 | Resultado |
|---|---|---|
| `entregas/S01_Taller1.md` | `e030ca79a1f72c83a521260f6f5bfe5e4974f7a3` | Idéntico |
| `entregas/S02_Taller2.md` | `84a49ae79ee7193104efcc161437a30b195f2de3` | Idéntico |
| `gestion/PLAN-6-SEMANAS.md` | `a4002f6df61ef4dfc7f80cd75fa32209c41747be` | Idéntico; contiene baseline S6, **no** S7 real |
| `sdd/00-SDD-MAESTRO.md` | `9472dd96a8fdf0ca16c8a87d938ba4a1821ecc92` | Idéntico |
| `sdd/01-ARQUITECTURA-AGENTICA.md` | `d486eb6ddde1e2dd8fc6153f086ef0abf888fb9c` | Idéntico |
| `sdd/02-CONTRATOS-Y-DATOS.md` | `3b9ee4508b04f610b2913384d9eb5cf2fccd4fe5` | Idéntico |
| `sdd/03-BACKLOG-Y-ACEPTACION.md` | `1edbd34b07467c4a6c5c89aa76e852ecc9f30b4f` | Idéntico |
| `sdd/04-VALIDACION-Y-OPERACION.md` | `6986701666178b03563477c3e040dfa3f8469d62` | Idéntico |
| `sdd/05-ARQUITECTURA-HEXAGONAL.md` | `170ac6b0a3d57a9ebe34f1577a7b92b510b5b9f0` | Idéntico |
| `sdd/06-ARQUITECTURA-COMPONENTES-GCP.md` | `6159744a09ee971f6c4f3891de59fbab6cc6e8c3` | Idéntico |
| `sdd/07-ADR-ESTANDARES.md` | `873393d569165b53727087f418225a9518629c97` | Idéntico |
| `sdd/08-ADK-AGENTES-Y-ORQUESTACION.md` | `28ecbf859a2c82b833bf5e5013b2d3319c956945` | Idéntico |
| `sdd/09-MODELOS-DATOS-Y-METADATOS.md` | `080f9d53f97a3fc8c617465ba291fb0712aab9e1` | Idéntico |
| `modelos/canonical/data_dictionary.json` | `fbb7abf7e38ef6d07f849e317e3d0ec5bd342dad` | Idéntico |
| `modelos/agentops/agentops_contract_v1.json` | `d9205a75107a7d400481da18cf341bb5ff4eb9b0` | Idéntico |

## Registros con diferencias justificadas — no sobreescribir

| Ruta | SHA main | SHA fase-1 al cotejo | Tratamiento |
|---|---|---|---|
| `README.md` | `f6143873976439d89dcdbebe33f3fc2f69ced755` | `da95ff94ec23aae1a47d0dd75e7d768fcc172c76` | Conservar `fase-1`: contiene enlaces de costos, seguimiento y cierre |
| `gestion/TRAZABILIDAD-UPN.md` | `593ca06befe50d77b703eed0dbb9862e8a979a71` | `e29f9bb524e127954541c07d54483c3e6bc827e4` | Conservar `fase-1`: incluye sección adicional de cierre |

Estos SHA son identificadores de **contenido**, no evidencia de ejecución de actividades en fechas posteriores. Las diferencias en README/trazabilidad no acreditan por sí solas pruebas, aprobaciones ni firma de actas.

## Pendientes que NO se solucionan copiando main

1. S03 a S06: no se han verificado archivos de talleres originales que puedan transferirse desde `main`; solo S01 y S02 están confirmados.
2. Evidencia de DEF-01, gate, despliegues y correcciones de noviembre: se necesita enlace a commits/código, Cloud Run revisions, bitácoras o evidencias auténticas.
3. El cambio real del cronograma a semana 7 debe quedar en CR validado, sin editar retrospectivamente el Gantt original como si hubiera sido la línea base.
4. Acta de entrega, métricas UAT y aprobaciones deben corresponder a informes/evidencias comprobables.
5. Videos 22.1/22.2, GitHub Projects 14.1, Anexo 4, responsabilidad social 23.1 y revisión cruzada conservan los pendientes del [diagnóstico de cierre](DIAGNOSTICO-CIERRE-CLAUDE-2026-12-03.md).
6. **Actualización posterior de la rama fase-1 (03/12/2026):** se ajustó la nómina académica a cuatro integrantes y se reasignaron referencias de responsabilidad técnica como pendientes de designación. La tabla de SHA superior refleja el **cotejo histórico realizado antes** de esta actualización y no el SHA actual de todos los archivos; para una nueva comparación debe obtenerse otro snapshot.

## Resultado

**Conciliación de rutas revisadas completada y registrada.** Los registros de `main` inspeccionados ya estaban heredados por `fase-1`. **No hay archivos ausentes entre las rutas comparadas**; se preservan las ampliaciones de `fase-1` y se evita hacer commits de copias duplicadas. Esta comprobación no equivale a una auditoría exhaustiva de todos los directorios del repositorio.
