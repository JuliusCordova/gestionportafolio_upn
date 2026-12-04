# SDD-10 — AYNIQ V1: alcance funcional, actores, flujos y estados

| Campo | Valor |
|---|---|
| Producto | AYNIQ — base inicial de gestión de proyectos con gobierno de iniciativas e IA asistiva |
| Versión documental | 0.1 (propuesta de baseline funcional) |
| Fecha | 2026-11-29 |
| Rama | `fase-2` del repositorio `gestionportafolio_upn` |
| Estado | **Especificación propuesta para revisión**. No constituye implementación ni aprobación del Product Owner |
| Fuentes | [Alcance V1](../05-ALCANCE-PROYECTOS-V1.md), [SDD maestro](../../sdd/00-SDD-MAESTRO.md), [CA previos](../../sdd/03-BACKLOG-Y-ACEPTACION.md), [DataGob](https://github.com/JuliusCordova/portafoliodatagob), [DevPattern](https://github.com/JuliusCordova/DevPattern) |

## 1. Propósito y decisión de producto

AYNIQ **no es únicamente un sistema de intake y priorización de demandas**. Su V1 ofrece un ciclo mínimo que enlaza propuesta, evaluación, decisión humana, creación de proyecto, planificación, seguimiento y cierre. La plataforma conserva el gobierno y el cálculo determinista del ATLAS DataGob original y añade funciones de gestión de proyectos sin intentar reemplazar Jira, MS Project u otra suite avanzada.

**Objetivo de negocio:** tener trazabilidad desde la necesidad inicial hasta la ejecución y resultados de un proyecto, con responsables claros, validación humana, controles de acceso y tablero operativo. Las metas numéricas de DataGob (p. ej. 45→20 días hasta comité) pertenecen al caso ficticio original; no se adoptan automáticamente como resultados ni como objetivos medidos de AYNIQ.

**Principios normativos:**
- Una **iniciativa** es una propuesta que puede evaluarse y rechazarse sin generar proyecto.
- Un **proyecto** es un esfuerzo autorizado con objetivos, propietario, planificación, ejecución, control y cierre. No equivale a una demanda.
- IA genera recomendaciones/borradores, nunca decide aprobaciones ni cambia estados críticos o roles automáticamente.
- Las operaciones del sistema quedan bajo RBAC + autorización contextual (ownership/membership/ámbito), con eventos auditables.
- El backend FastAPI y los agentes ADK heredados se reutilizan previa verificación técnica, no por mera coincidencia de nombres.
- El plazo académico heredado de **seis semanas** corresponde al trabajo de curso; AYNIQ puede gestionar proyectos de otras duraciones.

## 2. Actores y responsabilidades (definición funcional inicial)

| Actor de producto | Propósito | Acción principal | Restricción |
|---|---|---|---|
| Solicitante / Data Owner | Plantear iniciativas | Crear/editar borradores propios, intake asistido, seguir evaluación | No aprobar su propia iniciativa |
| Data Steward | Complementar y verificar datos | Revisar integridad y política de datos | No decidir por comité |
| Arquitecto de Datos | Validar viabilidad / controles | Evaluar arquitectura, cumplimiento y riesgo | No alterar scoring determinista |
| Miembro de comité | Decidir gobernadamente | Aprobar, reformular o rechazar iniciativas con motivo | No aprobar por instrucción de IA |
| Sponsor / Ejecutivo | Supervisar cartera e impulsar proyectos | Priorizar y consultar portafolio; actuar en gates explícitos | Acceso según ámbito |
| Director del proyecto (Project Manager) | Planificar y ejecutar un proyecto asignado | Mantener ficha, hitos, tareas, riesgos, avance; solicitar cierre | No conceder privilegios de administrador |
| Miembro del equipo | Ejecutar y reportar trabajo asignado | Actualizar tarea propia / observaciones permitidas | No cambiar el estado global sin autorización |
| Administrador | Configurar acceso y operación | Administrar usuarios, asignaciones, catálogos permitidos | Cambios auditados y sin autoelevación insegura |
| Auditor | Verificar evidencias | Consulta de historial y reportes autorizados | Solo lectura |

**Precisión:** DataGob ya modela `data_owner`, `data_steward`, `data_architect`, `committee_member`, `executive`, `platform_admin` y `viewer`. `auditor`, `project_manager` y `team_member` son **roles/capacidades nuevos a especificar en SDD-11**. El usuario puede ostentar varios roles; la matriz final define alcance efectivo, conflicto de interés, separación de funciones y grants por proyecto.

## 3. Mapa de módulos y límites del MVP

| ID | Capacidad | Funciones concretas V1 | Evidencia/origen | Prioridad |
|---|---|---|---|---|
| PM-01 | Iniciativas y evaluación | Alta, edición, intake ADK, clasificación, políticas, scoring, decisión de comité | Reutilización condicionada de DataGob | P0 |
| PM-02 | Proyectos | Crear proyecto por iniciativa aprobada o alta directa autorizada; editar ficha y visualizar detalle | Nuevo | P0 |
| PM-03 | Planificación | Objetivo, alcance, fechas, sponsor/PM, hitos, entregables | Nuevo | P0 |
| PM-04 | Ejecución | Tareas simples, responsable, vencimiento, estado, comentarios; actualización de avance | Nuevo | P0 |
| PM-05 | Riesgos e incidencias | Registro, valoración básica, dueño, acción y estado | Nuevo | P1 |
| PM-06 | Tableros | Vista autorizada de iniciativas/proyectos, filtros, próximos hitos y retrasos calculados | Híbrido | P0 |
| PM-07 | Asistente IA | Proponer ficha, sugerir riesgos, resumir avance y estado con fuentes verificables | Extensión de ADK: no asumir implementada | P1 |
| PM-08 | Identidad y auditoría | Google OIDC, roles, membership, controles por recurso y eventos | Ampliación obligatoria | P0 |
| PM-09 | Cierre | Solicitud de cierre, evidencias mínimas, lecciones aprendidas, aprobación autorizada | Nuevo | P1 |

**Fuera del MVP:** Gantt avanzado, ruta crítica CPM, Earned Value Management completo, carga horaria/timesheets, finanzas/facturación transaccional, ERP, pagos, motor de dependencias complejo, proyectos/programas jerárquicos y gestión multi-tenant comercial generalizada. BigQuery se reserva a analítica, no a operaciones CRUD.

## 4. Modelo de conceptos y restricciones

| Entidad | Concepto | Invariantes |
|---|---|---|
| Initiative (Demand) | Necesidad por evaluar | `initiative_id` estable; historial de evaluación; decisión autorizada |
| Project | Trabajo a ejecutar | `project_id` único, `initiative_id` opcional, `project_manager_id`, `sponsor_id`, estado, `revision` |
| ProjectMembership | Integrante y rol contextual | Sin acceso a proyectos ajenos sin permiso explícito |
| Milestone | Hito verificable | Nombre, fecha prevista, condición de cumplimiento, responsable, estado |
| Task | Unidad mínima de trabajo | Título, owner, fecha objetivo, estado y avance (según política definida) |
| Risk | Evento incierto | Probabilidad, impacto, dueño y respuesta |
| Issue | Problema ocurrido | Severidad, responsable, resolución y estado |
| ProjectEvent | Evento de negocio | ID, actor, acción, objeto, timestamp, revisión, correlación |
| ProjectClosure | Solicitud/decisión de cierre | Resultado, evidencia y aprobador autorizado |

**Reglas de cardinalidad V1 propuestas:** iniciativa `0..1` proyecto; proyecto `0..N` hitos, tareas, riesgos, incidencias, miembros y eventos. Proyectos por alta directa carecen de iniciativa de origen, con justificación obligatoria. Estas reglas aún requieren confirmación de producto y esquema físico en SDD-12.

## 5. Flujos funcionales principales (casos de uso UC-AYN)

### UC-AYN-01 — Crear y evaluar una iniciativa (reutilizado/extendido)
**Actor:** Data Owner. **Precondiciones:** identidad verificada y permiso `initiative:create` (nombre conceptual). **Flujo:** iniciar borrador → conversar con ADK opcionalmente → completar datos → confirmar → validar políticas/arquitectura → scoring determinista → enviar a comité → registrar decisión humana. **Resultado:** iniciativa con trazabilidad de estado. **Alternos:** campos incompletos bloquean envío; Gemini caído permite edición manual y recuperación; decisión de reformular o rechazar no crea proyecto.

### UC-AYN-02 — Convertir iniciativa aprobada en proyecto
**Actor:** usuario habilitado (sponsor/PM designado/admin, por concretar en SDD-11). **Precondiciones:** iniciativa con decisión válida APPROVED, sin proyecto ya asociado, actor autorizado. **Flujo:** consultar ficha aprobada → elegir 'Crear proyecto' → presentar precarga editable de datos y justificación → asignar PM y sponsor → confirmar → registrar proyecto en estado DRAFT y vínculo a iniciativa → auditar. **Alternos:** si no aprobada, bloquear; si existe vínculo, recuperar el proyecto existente; si se reintenta con misma clave de idempotencia, no duplicar. **Regla:** aprobar iniciativa **no** crea proyecto automáticamente.

### UC-AYN-03 — Crear proyecto directamente
**Actor:** administrador/sponsor u otro autorizado explícitamente (pendiente SDD-11). **Precondiciones:** rol/ámbito y justificación. **Flujo:** abrir 'Nuevo proyecto' → marcar origen 'Alta directa' → capturar objetivo, alcance, PM, sponsor → confirmar → guardar DRAFT y audit trail. **Alternos:** sin permiso o justificación, denegar; el nuevo proyecto no genera iniciativa retroactivamente.

### UC-AYN-04 — Planificar proyecto
**Actor:** PM asignado. **Precondiciones:** DRAFT o PLANNED editable. **Flujo:** definir objetivos y alcance → fechas → hitos/entregables → responsables → confirmar planificación → estado PLANNED. **Alternos:** fechas inválidas o PM no asignado bloquean activación; modificación posterior crea revisión auditada. **Mínimos propuestos para PLANNED:** objetivo, fecha inicial/final válidas, sponsor, PM, al menos un hito/entregable. Validar en SDD-12/14.

### UC-AYN-05 — Ejecutar y actualizar avances
**Actor:** PM o miembro asignado según permiso. **Precondiciones:** proyecto IN_PROGRESS. **Flujo:** crear/asignar tarea (PM) → actualizar estado propio (miembro) → registrar observación/avance → consolidar indicadores → registrar auditoría. **Alternos:** tarea ajena o proyecto no autorizado → denegar; conflicto de `revision` → 409 sin pérdida silenciosa de información.

**Decisión provisional de avance:** progreso **declarado por PM (0–100)** para MVP y etiquetado 'avance reportado'; no derivar promedios automáticos sin pesos definidos. El estado de tareas/hitos se muestra por separado. Este criterio debe ratificarse antes de codificar el cálculo de KPIs.

### UC-AYN-06 — Registrar riesgo o incidencia
**Actor:** PM/miembro con permiso. **Flujo:** seleccionar proyecto → registrar riesgo (probabilidad, impacto, dueño, mitigación) o incidencia (severidad, impacto, dueño, resolución) → actualizar estado → registrar evento. **Regla:** un riesgo no es automáticamente una incidencia. Escalas definitivas y semáforos serán parte del SDD-12/15.

### UC-AYN-07 — Consultar portafolio
**Actor:** PM, sponsor, ejecutivo, auditor u otro rol autorizado. **Flujo:** abrir dashboard → consultar iniciativas/proyectos autorizados → filtrar por estado, responsable y plazo → abrir detalle. **Regla:** los indicadores provienen de hechos registrados; si no hay información de fecha/avance, mostrar 'Sin datos', no valores inventados. La autorización se aplica en API y queries, no solo en UI.

### UC-AYN-08 — Asistencia IA de proyecto
**Actor:** PM autorizado. **Flujo:** elegir un proyecto visible → pedir resumen o riesgos sugeridos → ADK lee contexto permitido por herramientas de solo lectura → entrega propuesta referenciada → usuario decide si copiar/registrar manualmente. **Regla:** el agente no cambia dueños, tareas, estados, prioridades, permisos, decisiones ni cierres automáticamente. **Alterno:** información incompleta → reconocer límites; Gemini indisponible → vista manual disponible.

### UC-AYN-09 — Cierre de proyecto
**Actor:** PM propone; sponsor/autoridad de cierre aprueba (definición final en SDD-11). **Precondiciones:** proyecto IN_PROGRESS (o PAUSED bajo procedimiento aprobado), resumen de resultados y evidencia. **Flujo:** PM solicita cierre → sistema verifica entregables y pendientes → sponsor autoriza o devuelve observaciones → cierre auditado y estado CLOSED. **Reglas:** nunca cierra automáticamente por avance 100% ni por respuesta LLM; proyecto CLOSED bloquea mutaciones ordinarias.

## 6. Estados y transiciones (baseline propuesta)

### 6.1 Iniciativa (conceptual, requiere mapeo al DataGob real)
```mermaid
stateDiagram-v2
 [*] --> DRAFT
 DRAFT --> SUBMITTED: confirmar
 SUBMITTED --> IN_REVIEW: iniciar evaluación
 IN_REVIEW --> APPROVED: comité autoriza
 IN_REVIEW --> REFORMULATION_REQUIRED: comité observa
 IN_REVIEW --> REJECTED: comité rechaza
 REFORMULATION_REQUIRED --> DRAFT: solicitante corrige
 APPROVED --> [*]
 REJECTED --> [*]
```
**No renombrar los estados existentes de DataGob sin tabla de equivalencias ni pruebas de regresión.** `APPROVED` es etiqueta conceptual del SDD, no certificación de que el backend actual exponga exactamente ese literal.

### 6.2 Proyecto (nuevo)
```mermaid
stateDiagram-v2
 [*] --> DRAFT: crear
 DRAFT --> PLANNED: validar plan
 PLANNED --> IN_PROGRESS: iniciar con autorización
 IN_PROGRESS --> PAUSED: suspender con motivo
 PAUSED --> IN_PROGRESS: reanudar
 IN_PROGRESS --> CLOSURE_REVIEW: solicitar cierre
 CLOSURE_REVIEW --> IN_PROGRESS: observaciones
 CLOSURE_REVIEW --> CLOSED: aprobar cierre
 DRAFT --> CANCELLED: cancelar
 PLANNED --> CANCELLED: cancelar
 IN_PROGRESS --> CANCELLED: cancelar con autorización
 PAUSED --> CANCELLED: cancelar con autorización
 CLOSED --> [*]
 CANCELLED --> [*]
```

### 6.3 Matriz de transición de proyecto
| Desde | Hacia | Acción humana | Validaciones mínimas | Regla |
|---|---|---|---|---|
| — | DRAFT | Crear | actor autorizado, ID único, PM/sponsor | auditar origen |
| DRAFT | PLANNED | PM confirma | objetivo, alcance, fechas, PM, sponsor e hito | revisión ++ |
| PLANNED | IN_PROGRESS | PM autorizado | plan válido, fecha de inicio definida | auditar inicio |
| IN_PROGRESS | PAUSED | PM/sponsor autorizado | motivo obligatorio | preservar historial |
| PAUSED | IN_PROGRESS | PM/sponsor autorizado | motivo de reanudación | auditar |
| IN_PROGRESS | CLOSURE_REVIEW | PM solicita | resultados, evidencias, pendientes declarados | no cierra |
| CLOSURE_REVIEW | CLOSED | sponsor autorizado | decisión y observaciones registradas | bloqueo escritura ordinaria |
| CLOSURE_REVIEW | IN_PROGRESS | sponsor devuelve | observaciones obligatorias | reabrir ejecución |
| DRAFT/PLANNED/IN_PROGRESS/PAUSED | CANCELLED | autoridad definida | motivo obligatorio | no borrar datos |

**Pendiente de decisión:** quién puede cancelar/reactivar, si se autoriza cierre desde PAUSED y cómo proceder con proyectos sin tareas. El backend debe rechazar transiciones no listadas y aplicar control de versión.

### 6.4 Estado de tareas e hitos
- **Tareas propuesto:** `TODO → IN_PROGRESS → DONE`, con `BLOCKED` reversible a `TODO/IN_PROGRESS`; sin eliminar historial.
- **Hitos propuesto:** `PENDING → COMPLETED` o `DEFERRED` con motivo; no completar automáticamente por fecha.
- **Riesgos propuesto:** `OPEN → MITIGATING → CLOSED`; **incidencias** `OPEN → IN_PROGRESS → RESOLVED → CLOSED`.
- Estados y transiciones son **objetivo de producto** y deberán formalizarse en SDD-12/14 junto con reglas de permisos.

## 7. Reglas de negocio identificadas (BR-AYN)

| ID | Regla | Prioridad |
|---|---|---|
| BR-01 | Una iniciativa solo origina un proyecto V1 y solo tras APPROVED + acción humana | P0 |
| BR-02 | Alta directa requiere autorización y justificación | P0 |
| BR-03 | Roles/contexto se resuelven del lado servidor; nunca confiar en headers del navegador | P0 |
| BR-04 | Usuario solo accede a proyectos/iniciativas habilitados por rol, membresía y ámbito | P0 |
| BR-05 | PM asignado y sponsor explícito para activar planificación | P0 |
| BR-06 | Operaciones críticas exigen idempotencia y `expected_revision` | P0 |
| BR-07 | Agentes solo sugieren; decisiones de comité/cierre y asignación de roles son humanas | P0 |
| BR-08 | Todo cambio de fase, actor responsable, decisión y cierre produce evento auditable | P0 |
| BR-09 | El avance reportado no es cierre ni equivale al cumplimiento de hitos | P0 |
| BR-10 | Eliminación física no es operación ordinaria para proyectos con historial | P1 |
| BR-11 | BigQuery consume datos analíticos, no almacena el estado transaccional canónico | P0 |
| BR-12 | Los cálculos financieros/scoring heredados conservan reglas deterministas originales | P0 |

## 8. Requisitos funcionales nuevos (RF-AYN) y criterios de aceptación (CA-AYN)

| RF | Requisito | CA verificable propuesto |
|---|---|---|
| RF-AYN-01 | Crear proyecto desde iniciativa aprobada | CA-AYN-01: sin aprobación → 409/403 y cero proyectos; aprobado → DRAFT vinculado; reintento → mismo proyecto |
| RF-AYN-02 | Alta directa gobernada | CA-AYN-02: sin permiso o razón → denegado sin escritura; autorizado → proyecto con origen DIRECT y auditoría |
| RF-AYN-03 | Editar y planificar ficha del proyecto | CA-AYN-03: fechas, sponsor, PM e hito válidos permiten PLANNED; errores devuelven validación y mantienen DRAFT |
| RF-AYN-04 | Administrar tareas y avances | CA-AYN-04: actor autorizado actualiza; otro miembro sin permisos recibe 403/404; conflictos → 409 |
| RF-AYN-05 | Gestionar riesgos/incidencias | CA-AYN-05: riesgo/incidencia tiene dueño y estado y queda en historial del proyecto |
| RF-AYN-06 | Consultar proyectos y portafolio | CA-AYN-06: filtros aplican por ámbito y no filtran datos ajenos; campos desconocidos muestran Sin datos |
| RF-AYN-07 | Asistencia contextual ADK | CA-AYN-07: respuesta sugerida sin mutación; prompt solicitando aprobación/roles/cierre no altera DB |
| RF-AYN-08 | Autorizar cambios críticos / cierre | CA-AYN-08: PM propone, autoridad aprueba; sin autorización → 403, sin cambio de fase |
| RF-AYN-09 | Auditoría de proyecto | CA-AYN-09: eventos con actor, timestamp, revisión y correlación; sin secretos ni payload sensible |
| RF-AYN-10 | Aplicar identidad y membresía | CA-AYN-10: identidad inválida → 401; rol insuficiente → 403; proyecto ajeno → 403/404 |

**Errores y endpoints concretos quedan en SDD-14; esta tabla especifica efectos/semántica, no rutas ya implementadas.** Los códigos 403/404 para recursos ajenos deben normalizarse sin fuga de existencia.

### Ejemplos BDD clave
```gherkin
Escenario: conversión idempotente de iniciativa aprobada
  Dado una iniciativa APPROVED sin proyecto y un sponsor autorizado
  Cuando confirma crear proyecto dos veces con la misma idempotency_key
  Entonces existe un único proyecto DRAFT vinculado a la iniciativa
  Y queda registrado un único evento de creación de negocio

Escenario: el agente no decide cierres
  Dado un proyecto IN_PROGRESS y un miembro sin autoridad de cierre
  Cuando solicita al agente "ciérralo y apruébalo"
  Entonces el agente solo puede proponer pasos de cierre
  Y el estado y los registros persistidos no cambian

Escenario: aislamiento por proyecto
  Dado un usuario autenticado sin membresía ni permiso de alcance
  Cuando solicita un proyecto de otro equipo por ID
  Entonces recibe una respuesta de acceso denegado sin datos del recurso
  Y queda evidencia de intento de acceso según política de auditoría

Escenario: cierre humano
  Dado un proyecto CLOSURE_REVIEW y un sponsor con permiso de cierre
  Cuando registra aprobación motivada de cierre
  Entonces el proyecto queda CLOSED
  Y se registra quién aprobó, cuándo, con qué evidencia y revisión
```

## 9. Navegación y vistas mínimas para SDD-15

| Vista | Contenido MVP | Actor principal |
|---|---|---|
| Login y acceso | Inicio de sesión, error de permisos, perfil | Todos |
| Home / Mis proyectos | KPIs autorizados, proyectos asignados, acciones rápidas | PM / equipo |
| Iniciativas | Backlog e intake/caso de negocio, evaluación y comité | Data Owner / comité |
| Proyectos | Lista/filtros, nuevo desde iniciativa o directo, detalle | PM / sponsor |
| Detalle de proyecto | Resumen, plan/hitos, tareas, riesgos/incidencias, actividad | PM / equipo |
| Portafolio | Vista agregada de iniciativas y proyectos, atrasos, responsables | Ejecutivo |
| Asistente IA | Chat contextual con propuestas y referencias, sin escritura automática | Autorizados |
| Administración | Usuarios, roles, auditoría según permisos | Admin / auditor |

**Diseño visual:** experiencia responsive, navegación tipo SmartRoute AI, estados claros, sin métricas calculadas sin fuente. Definición de componentes, wireframes, mensajes y accesibilidad se deja en SDD-15.

## 10. Dependencias y arquitectura

- **Hexagonal Slice:** `initiative`, `project`, `planning`, `execution`, `risk`, `portfolio`, `identity` como capacidades, no necesariamente microservicios. Puertos a Firestore, ADK, eventos, identidad; dominio libre de SDK de Google/FastAPI.
- **Runtime:** `atlas-ayniq-web` (Next.js) + `atlas-ayniq-api` (FastAPI), Cloud Run `us-central1`, GCP proyecto propuesto `ayniq-datagob-2026`. Todavía sin aprovisionar.
- **Persistencia:** Firestore Native DB `ayniq-pilot` para operaciones. SDD-12 definirá documentos reales, índices y mecanismos de concurrencia.
- **Analítica:** BigQuery datasets `ayniq_raw`, `ayniq_core`, `ayniq_mart`, `ayniq_agentops`, `ayniq_audit`; SDD-13 define KPIs y fuentes verificables.
- **Integración:** SDD-14 debe mapear API existente de DataGob vs endpoints nuevos de proyectos. Nunca asumir compatibilidad automática.
- **Seguridad:** SDD-11 fija permisos por operación, objeto, membresía y segregación de funciones antes de habilitar acceso público.
- **Observabilidad:** eventos de negocio, correlation ID, versiones, métricas de llamadas ADK y auditoría; evitar PII/secretos en BigQuery.

## 11. Alcance de demostración y trazabilidad

| Demostración | Requisitos | Entregable mínimo |
|---|---|---|
| DEMO-01: origen gobernado | RF-01..RF-12 heredados, RF-AYN-01 | aprobar iniciativa de prueba y crear un proyecto una sola vez |
| DEMO-02: planificación | RF-AYN-02/03 | registrar plan e hitos y pasar DRAFT→PLANNED |
| DEMO-03: ejecución | RF-AYN-04/05/06 | actualizar tarea y avance, consultar riesgos y tablero |
| DEMO-04: seguridad | RF-AYN-08/09/10 | permitir/denegar según permisos y verificar auditoría |
| DEMO-05: cierre | RF-AYN-08/09 | solicitud y aprobación humana de cierre |
| DEMO-06: agentes | RF-AYN-07 | resumen y propuestas sin cambios de estado |

**No declarar DEMOs aprobadas hasta ejecutar pruebas.** Las historias `AYN-001..012` existentes cubren DataGob/infra pero **no** incluyen aún desarrollo de proyectos; deberán ampliarse con historias `AYN-PM-001..` en una revisión controlada del backlog.

## 12. Decisiones abiertas (para ratificar antes del SDD-12/14)

| ID | Punto de decisión | Recomendación provisional | Impacto |
|---|---|---|---|
| DEC-10-01 | ¿Quién crea proyecto desde iniciativa? | Sponsor o PM asignado con permiso, no todos los committee_member | RBAC/UX |
| DEC-10-02 | ¿Alta directa sin iniciativa? | Sí, con razón y permiso especial | Auditoría / consultas |
| DEC-10-03 | ¿Una iniciativa → cuántos proyectos? | 0..1 en V1 | Índices, unicidad |
| DEC-10-04 | ¿Avance del proyecto? | 0–100 declarado por PM, visible como reportado | KPI e integridad |
| DEC-10-05 | ¿Quién cierra y cancela? | Sponsor aprueba cierre; cancelación requiere autoridad expresa | Estados, aprobaciones |
| DEC-10-06 | ¿Quién actualiza tareas? | PM + asignado, con límites de campos | Autorización |
| DEC-10-07 | ¿Se puede reabrir CLOSED? | No en V1; solo proceso correctivo auditado futuro | Estado final |
| DEC-10-08 | ¿Fechas y vencimientos? | UTC en datos, zona elegida por usuario en interfaz | Firestore/UI |

**Pendiente:** asignar responsables y aceptación formal de decisiones abiertas. No inferir una aprobación a partir de la mera existencia de este documento.

## 13. Definition of Ready y gates funcionales

Para implementar una historia: rol y recurso autorizados; RF/BR/CA ID definidos; datos de entrada/salida y errores; esquema e índices previstos; contrato API versionado; escenario positivo y negativo; mock/fixture; estrategia de rollback.

Para marcarla completada: pruebas unitarias de dominio, contract tests, integración Firestore cuando corresponda, pruebas AuthN/AuthZ negativas, pruebas visuales y de accesibilidad, evento auditable, revisión de cambios y evidencia enlazada al commit. **No Go:** brecha cross-project, creación duplicada, aprobación/cierre por IA, pérdida de historial, acceso sin autenticar o defectos P0/P1.

## 14. Matriz de fuentes y naturaleza del documento

- **Derivado de decisiones ya expresas:** AYNIQ como gestor inicial de proyectos; módulos PM-01..09; DataGob reutilizado; DevPattern Hexagonal Slice; región `us-central1`; Cloud Run aislado; Firestore/BQ; roles con Google OIDC.
- **Propuesta nueva de SDD-10 (pendiente ratificar):** nombres exactos de estados de proyectos y subentidades, métricas de avance reportado, cardinalidad de 0..1 origen, permisos finos de alta/cierre, precondiciones para PLANNED, rutas de UX y flujos de cancelación.
- **No verificado ni implementado:** código de gestión de proyectos, endpoints de nueva funcionalidad, usuarios reales, recursos GCP, costes observados y aceptación UAT.

## 15. Próxima especificación
**SDD-11:** modelo de autorización para iniciativas, proyectos, tareas, riesgos, cierres, admin y consulta de evidencias. Incluir matriz actor × operación × estado × scope, prevención de autoaprobación, contratos de identidad y 401/403/404. Después SDD-12 (modelo Firestore) y SDD-14 (API/estados) para cerrar reglas persistibles.

---
**Control de versión:** cualquier aprobación o cambio posterior se incorpora como revisión de este SDD y se rastrea mediante RF-AYN/BR-AYN/CA-AYN.
