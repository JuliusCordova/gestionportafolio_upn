# AYNIQ · Sección de prototipado para Claude

**Estado:** Handoff publicado para iniciar trabajo UX/UI. Ningún prototipo está aprobado ni implementado solo por existir esta carpeta.  
**Repositorio:** `JuliusCordova/gestionportafolio_upn` · **rama base:** `fase-2`  
**Rama de trabajo recomendada:** `feat/ayniq-ux-prototype-claude` (crear a partir de `fase-2`; **aún no creada por este handoff**).  
**Responsable de implementación:** Claude con revisión de arquitectura y producto.

## Comienza aquí

1. Lee [`CLAUDE.md`](CLAUDE.md) completamente: contiene las instrucciones accionables y límites.
2. Lee el [SDD-15 — UX/UI](../sdd/SDD-15-UX-UI-NAVEGACION-Y-PROTOTIPOS.md), fuente funcional obligatoria.
3. Lee [`01-ALCANCE-Y-ENTREGAS.md`](01-ALCANCE-Y-ENTREGAS.md) para entender el alcance de la primera iteración y la segunda.
4. Usa [`02-CRITERIOS-DE-REVISION.md`](02-CRITERIOS-DE-REVISION.md) como checklist de aceptación.
5. Registra decisiones visuales y discrepancias de los SDD en tu rama; pide revisión arquitectónica mediante PR dirigido a `fase-2`.

## Referencias y precedencia

| Orden | Fuente | Para qué |
|---|---|---|
| 1 | [SDD-15](../sdd/SDD-15-UX-UI-NAVEGACION-Y-PROTOTIPOS.md) | Pantallas, experiencia, navegación, estados y criterios UX |
| 2 | [SDD-10](../sdd/SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md) | Procesos y estados de negocio |
| 3 | [SDD-11](../sdd/SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md) | Roles, autorización y segregación |
| 4 | [SDD-14](../sdd/SDD-14-CONTRATOS-API-EVENTOS-Y-ESTADOS.md) | APIs propuestas y decisiones humanas |
| 5 | [SDD-16](../sdd/SDD-16-CONTRATOS-AGENTICOS-Y-GOBIERNO.md) | Propuestas IA, contratos y límites |
| 6 | [SDD-19](../sdd/SDD-19-MASTER-MESH-HARNESS-PROXI-FINOPS.md) | Master Mesh, Harness, PROXI y FinOps |
| 7 | [SmartRoute AI](https://github.com/JuliusCordova/SmartRoute_AI) | Inspiración visual; no copiar identidad ni suponer APIs compartidas |

**Si la implementación sugerida contradice un SDD, documenta el conflicto y conserva el comportamiento contractual**. No actualizar automáticamente los SDD ni alterar backend para hacer coincidir un prototipo.

## Alcance inicial

**Iteración 1: UX-02, UX-06 y UX-07**: (1) Mi espacio / dashboard, (2) listado de proyectos, (3) ficha de proyecto. Crear AppShell responsive y design tokens originales AYNIQ. Los datos del prototipo son **mocks sintéticos claramente rotulados**. No desarrollar APIs ficticias como si estuvieran operativas.

**Iteración 2 (posterior a revisión de iteración 1):** iniciativas, plan/hitos/tareas, cierre y panel contextual IA; FinOps y PROXI en vista de prototipo sin datos reales, respetando permisos y semántica. No representar agentes como ya desplegados.

## Definición de entrega

PR a `fase-2` con: rama/commit, instrucciones de ejecución, componentes y rutas afectadas, capturas desktop/mobile, casos de navegación, fixture/mocks, checklist QA y tabla `pantalla → SDD-15 → API objetivo → estado prototipo`. Sin despliegue GCP, sin merge a `main`.

**No es una solicitud de despliegue ni permiso para modificar producción.**
