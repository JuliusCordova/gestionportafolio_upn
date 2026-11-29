# CLAUDE.md — Instrucciones para el prototipado de AYNIQ

Eres el colaborador encargado de **prototipar la interfaz AYNIQ**. Trabaja exclusivamente sobre el repositorio `JuliusCordova/gestionportafolio_upn`, desde la rama base `fase-2`. El producto es una plataforma de gestión de iniciativas y proyectos; los documentos fuente residen en `fase-2/sdd/`. Este handoff fue preparado para que puedas trabajar con autonomía **en la UX**, sin alterar decisiones de arquitectura.

## Misión

Entregar una experiencia visual profesional, navegable, responsive y accesible, con componentes React/Next.js reutilizables y **datos de demostración sintéticos**. Prioriza un primer incremento de tres pantallas: **Mi espacio**, **Lista de proyectos** y **Detalle de proyecto**. Usa el diseño de SmartRoute AI como inspiración de calidad visual y patrones de navegación, **sin copiar su identidad gráfica, su código ni sus datos**.

## Pasos de trabajo

1. Inspecciona la estructura del repositorio y los componentes web existentes; **no asumas** que ya hay app Next.js lista. Documenta el inventario antes de agregar archivos.
2. Lee [SDD-15](../sdd/SDD-15-UX-UI-NAVEGACION-Y-PROTOTIPOS.md), [SDD-10](../sdd/SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md), [SDD-11](../sdd/SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md) y [SDD-14](../sdd/SDD-14-CONTRATOS-API-EVENTOS-Y-ESTADOS.md). Para vistas IA/FinOps lee [SDD-16](../sdd/SDD-16-CONTRATOS-AGENTICOS-Y-GOBIERNO.md) y [SDD-19](../sdd/SDD-19-MASTER-MESH-HARNESS-PROXI-FINOPS.md).
3. Crea una rama `feat/ayniq-ux-prototype-claude` desde `fase-2`, salvo que ya exista y tenga cambios relevantes: en tal caso informa antes de sobrescribir.
4. Produce tokens de diseño, AppShell responsive, fixtures sintéticas etiquetadas, páginas y componentes. Usa mocks aislados por adaptador que puedan sustituirse por las APIs futuras, **no hardcodees el backend en los componentes de presentación**.
5. Prueba navegación, responsive desktop 1440px / tablet 768px / móvil 375px y 320px, teclado, contraste, foco visible, etiquetas y estados empty/loading/error/forbidden. Adjunta evidencias, no declares PASS sin ejecutarlas.
6. Crea PR hacia `fase-2`; **no hagas merge ni despliegue** sin revisión.

## Pantallas prioritarias: alcance exacto

- **Mi espacio /app/home:** proyectos visibles, actividades asignadas y resumen; estado vacío si no hay datos. No exponer proyectos fuera del scope.
- **Proyectos /app/projects:** lista filtrable, estado, responsable, fechas, acciones por permiso, paginación/cursor simulado en mocks. Distinguir “Crear desde iniciativa autorizada” de “Crear directo con justificación”.
- **Detalle /app/projects/:id:** breadcrumb, estado, PM, sponsor, objetivo, hitos recientes, tareas, riesgos e incidencias, actividad y panel contextual; `progress_reported_pct` **siempre** “Avance reportado por PM”; ausencia = “Sin reporte”.

Componentes sugeridos por SDD-15: `AppShell`, `ProjectSwitcher`, `RoleAwareNav`, `PageHeader`, `StatusChip`, `MetricCard`, `FilterBar`, `DataTable`, `EmptyState`, `ErrorState`, `AuditTimeline`, `ProposalPanel`, `HumanApprovalDialog`, `CostBreakdown`, `SourceReference`. No es obligatorio implementarlos todos en la primera iteración.

## Reglas de negocio innegociables

- **No confundir scoring y aprobación:** `approved_for_scoring`, `scored`, `mvp_candidate` y `production_candidate` NO equivalen por sí solos a autorización para crear proyecto. El gate propuesto es una autorización humana independiente `ProjectInitiationAuthorization`.
- **No aparentar permisos por UI:** ocultar/desactivar botones no constituye control. Usa permisos ficticios para demostrar UX, etiqueta explícitamente el estado simulación; la autorización real corresponde a API según SDD-11.
- **No inventar progreso:** mostrar “Avance reportado por PM” y la fecha si la fixture la trae; si no, “Sin reporte”. No calcular 100% por tareas completadas.
- **No inventar datos reales:** indicadores, fechas, usuarios, proyectos y costos del prototipo son sintéticos, identificados visualmente como “Datos de demostración”.
- **IA nunca ejecuta decisiones críticas:** Master Mesh coordina, Harness ejecuta, PROXI decide/aplica política vía enforcement; la propuesta IA tiene fuentes, faltantes, incertidumbre y botón “Revisar y aplicar” que abre diálogo humano en simulación, sin escritura.
- **PROXI shadow ≠ bloqueo real:** distinguir modo `SHADOW` y `ENFORCING`; no mostrar denegación aplicada si es solo evaluación.
- **FinOps:** mostrar separados `billed`, `attributed`, `unattributed`; nulo = “No disponible”, nunca US$0 fabricado. No sumar facturado+atribuido como costo adicional.
- **No duplicar tecnología de backend:** no añadir Firestore directo desde navegador, ni credenciales, Google OIDC real, Vertex/Gemini, Cloud Run, un gateway LLM nuevo o un servicio PROXI en fase de prototipo.
- **Seguridad del demo:** no exponer tokens ni correos reales; no simular autenticación real usando roles confiables enviados en headers.

## Límites y exclusiones

No modificar `main`, DataGob fuente, SmartRoute AI ni despliegues existentes. No conectar a bases reales, no escribir endpoints de negocio para que “funcione” el prototipo, no afirmar aprobación del comité, agentes ejecutados, datos analíticos reales o pruebas superadas sin evidencias. No usar formulaciones que confundan “diseño funcional” con “implementado”.

## Entregables solicitados

- Layout y componentes con nombres consistentes y buen aislamiento entre UI y mocks.
- Tres pantallas navegables con estados principal, vacío y sin permiso; diálogo de confirmación **solo simulado**.
- README de instalación/ejecución local con requisitos de Node, comandos **verificados** y notas de build.
- Design tokens (tipografía, espaciado, componentes, colores) y nota de decisiones.
- Capturas de desktop y móvil si dispones de navegador/screenshot, sin inventar evidencia.
- Matriz de trazabilidad UX-02, UX-06 y UX-07 frente al SDD-15 y APIs objetivo del SDD-14.
- Checklist `02-CRITERIOS-DE-REVISION.md` cumplimentado como PASS/FAIL/PENDING con prueba/evidencia.
- PR revisable contra `fase-2`; sin merge.

## Primera respuesta esperada de Claude

Antes de generar código, comunica brevemente: (a) carpetas actuales y framework verificados, (b) rama de trabajo, (c) plan de componentes y tres pantallas, (d) qué queda solo simulado y (e) riesgos de integración. Después implementa el prototipo.
