# SDD-14 — AYNIQ V1: contratos REST, eventos y transiciones gobernadas

| Campo | Valor |
|---|---|
| Versión | 0.1 — contrato objetivo para revisión |
| Fecha | 2026-11-29 |
| Estado | **Diseño propuesto, no implementado ni probado** |
| Rama | `gestionportafolio_upn/fase-2` |
| Relación | [SDD-10 funcional](SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md) · [SDD-11 seguridad](SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md) · [SDD-12 Firestore](SDD-12-MODELO-DATOS-FIRESTORE.md) · [SDD-13 BigQuery](SDD-13-BIGQUERY-ANALITICA-Y-AGENTOPS.md) |

## 1. Objetivo, alcance y compatibilidad

Definir el contrato HTTP y de eventos que utilizarán `atlas-ayniq-web` (Next.js/BFF) y `atlas-ayniq-api` (FastAPI privada), sin alterar la interfaz existente de DataGob sin pruebas. Las capacidades heredadas conservan sus rutas y payloads cuando se reutilicen; las funciones nuevas de gestión de proyectos se exponen bajo **`/api/v1`**, un **namespace propuesto** que todavía no existe en el backend original. Toda ruta nueva requiere OpenAPI y tests de contrato antes de utilizarse.

**Separación de autoridad:** usuario humano autenticado → sesión del BFF → API privada protegida por identidad de servicio + identidad de usuario verificable → caso de uso → autorización RBAC/ABAC y estados deterministas → Firestore, auditoría y outbox. BigQuery consume eventos de lectura analítica y **no decide estados ni permisos**.

## 2. Contratos originales realmente revisados (código fuente DataGob `main`)

Referencias examinadas:
- [`apps/api/src/atlas_datagob/api/main.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/api/main.py)
- [`apps/api/src/atlas_datagob/api/feature54_app.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/api/feature54_app.py)
- [`docs/api/openapi.yaml` 0.8.0](https://github.com/JuliusCordova/portafoliodatagob/blob/main/docs/api/openapi.yaml)
- [`services/demand_lifecycle.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/demand_lifecycle.py)
- [`services/authz.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/authz.py)

### 2.1 Rutas heredadas presentes en código

| Método | Ruta real | Origen | Uso previsto AYNIQ |
|---|---|---|---|
| GET | `/health` | main | Probe técnico |
| GET | `/auth/permissions` | main | Read model de permisos; **adaptar OIDC real** |
| GET | `/ops/readiness` | main | Readiness interna |
| POST | `/intake/classify` | main | Clasificación de demanda |
| POST | `/intake/policy-architecture-validate` | main | Evaluación de políticas/arquitectura |
| POST | `/demands/validate-and-create` | main | Creación gobernada de demanda |
| GET | `/demands/backlog` | main | Listado original, actualmente `status` opcional |
| GET | `/demands/{demand_id}` | main | Detalle original |
| PATCH | `/demands/{demand_id}` | main | Actualización original |
| PATCH | `/demands/{demand_id}/status` | main | Transición del estado legacy |
| POST | `/demands/{demand_id}/score` | main | Scoring |
| GET | `/policies` | main | Políticas |
| POST | `/scoring/calculate` | main | Cálculo determinista |
| GET | `/metadata/domains`, `/metadata/data-dictionary`, `/metadata/er-model` | main | Catálogos/metadatos |
| POST | `/metadata/validate` | main | Validación |
| POST | `/intake/conversation` | feature54 | Turno ADK (no crea demanda) |
| GET | `/intake/governance-catalog` | feature54 | Resumen de catálogo |
| POST | `/intake/business-case/document` | feature54 | Genera DOCX sin registro |
| POST | `/intake/business-case/register` | feature54 | Registra caso de negocio confirmado |
| GET | `/agent-governance/overview` | feature54 | Lectura AgentOps |

**Exclusión de superficies públicas:** `/demo/cases`, `/demo/reset`, `/synthetic-data/generate` están en el backend fuente, pero **NO** son rutas de operación regular AYNIQ. Requieren restricción severa o deshabilitación en despliegues expuestos.

### 2.2 Divergencia OpenAPI vs aplicación real

El YAML estático v0.8.0 **no enumera todo lo que main.py registra en runtime**: por ejemplo el backlog y operaciones `/demands/{id}` están en código pero no aparecen como rutas en el YAML consultado. Las rutas Feature54 se agregan a `app = main_api.app`; su disponibilidad depende del **entrypoint real de Cloud Run**, que se verificará en AYN-001 antes de garantizar una API unificada.

**Gate obligatorio:** generar y comparar el `/openapi.json` efectivo del entrypoint seleccionado contra el YAML fuente; tomar snapshots de contratos, identificar modelos/respuestas concretos y no asumir que los ejemplos de este SDD son el shape actual de DataGob.

## 3. Semántica de aprobación: hallazgo y decisión requerida

**Runtime legado:** `DEMAND_RECORD_SCHEMA_VERSION=demand-record-v1.0` y estados reales:
`draft`, `intake_validated`, `operative_committee_review`, `reformulation_required`, `approved_for_scoring`, `scored`, `rejected`, `closed`, `archived`, `mvp_candidate`, `production_candidate`.

`approved_for_scoring` significa habilitado para scoring, **no autorizado para proyecto**. `mvp_candidate` y `production_candidate` significan candidatos y **no prueban la aprobación del sponsor para ejecutar**. El campo `decision` y los datos de comité forman parte del record original, pero su semántica de aprobación final **no está probada solo leyendo enums de estado**. La ruta `PATCH /demands/{id}/status` admite campos `status`, `decision`, `comment`, `actor`, pero en el diseño original no representa por sí sola un gate de separación de funciones de AYNIQ. **No reutilizarla como aprobación final sin endurecimiento.**

### 3.1 Gate explícito AYNIQ — propuesta bloqueante

Se define el concepto de aplicación **`ProjectInitiationAuthorization`** (nombre y contrato **nuevos**), registrado por un actor humano autorizado y distinto del solicitante de iniciativa. Opciones de almacenamiento: evento de decisión gobernada en `demands` + referencia verificable, o documento de autorización exclusivo; **SDD-12 debe ajustarse si se crea nueva colección**.

Criterios mínimos:
- `demand_id` existente y visible; evidencia de evaluación completada; revisión/versiones coherentes.
- `authorization_id`, `authorization_status=AUTHORIZED`, `decision_actor_id`, `decided_at`, `rationale`, `evidence_refs`, `source_demand_revision`.
- Actor con permiso `initiative:authorize_project` y asignación correspondiente, con regla anti-autoaprobación.
- No se acepta generación de esta autorización por herramienta ADK, por sola coincidencia de estado ni por valores de header controlados por cliente.
- Una revocación/suspensión previa a la conversión debe bloquear la operación; política de revocación posterior a conversión se define como procedimiento de cambio de proyecto (no borrado histórico).

**Distinción:** este gate es **propuesta funcional nueva**, no existe hoy como endpoint de DataGob. La aprobación de iniciativa del SDD-10 es conceptual hasta implementar/ratificar este vínculo.

## 4. Convenciones REST propuestas para AYNIQ

- Base nuevas rutas: `/api/v1`; JSON UTF-8, campos snake_case (consistentes con backend Python); IDs opacos no reutilizables.
- Fecha/hora API: ISO-8601 UTC; Firestore: Timestamp. `schema_version` del recurso y `event_schema_version` independientes.
- Mutaciones POST/PATCH críticas: cabecera `Idempotency-Key` para creación y transiciones de valor único; `expected_revision` en body o precondición `If-Match` — elegir **una** convención canónica antes del OpenAPI definitivo. Para v0.1 se usa `expected_revision` en body y header de idempotencia.
- Identidad: cookie HttpOnly/Secure/SameSite y CSRF en BFF; identidad verificada server-side por API y Google Cloud Run IAM. La API **no** debe confiar en `actor_id`, `roles`, `requester`, `X-ATLAS-USER` o `X-ATLAS-ROLES` del JSON/cliente.
- Respuestas de lista paginadas `items`, `next_cursor`, `as_of`; filtros siempre intersectados con el scope permitido.
- Campos controlados por servidor: `created_by`, `updated_by`, `revision`, `decided_by`, `approved_by`, `audit_event_id`. No permitir mass assignment.

### 4.1 Errores tipados (objetivo)

```json
{
  "error": {
    "code": "PROJECT_REVISION_CONFLICT",
    "message": "El proyecto cambió desde su última lectura.",
    "correlation_id": "corr-demo-01",
    "details": {}
  }
}
```

| HTTP | Causa | Semántica |
|---|---|---|
| 400 | Request malformado | JSON/tipo no procesable |
| 401 | Identidad inválida/ausente | Ninguna escritura |
| 403 | Permiso/acción prohibidos en recurso visible | Sin detalles privados |
| 404 | Recurso inexistente o no visible (estrategia uniforme) | No revelar existencia ajena |
| 409 | Conflicto de estado, unicidad o `expected_revision` | No actualizar parcialmente |
| 422 | Validación semántica: faltan datos, fecha incorrecta | Errores por campo no sensibles |
| 429 | Límite de tráfico/cuotas | `Retry-After` si aplica |
| 502/503 | Fallo dependencia Gemini/Firestore | No afirmar operación realizada |
| 500 | Error inesperado | Correlación, sin stacktrace al cliente |

## 5. Catálogo de contratos HTTP NUEVOS (no implementados)

| ID | Método/ruta objetivo | Rol + scope | Entrada esencial | Respuesta esperada |
|---|---|---|---|---|
| API-AYN-01 | GET `/api/v1/me` | Usuario verificado | sesión | `user_id, roles, project_scopes` filtrados |
| API-AYN-02 | GET `/api/v1/initiatives` | scope iniciativa | filtros/cursor | lista autorizada / adaptación DataGob |
| API-AYN-03 | POST `/api/v1/initiatives/{id}/project-authorization` | aprobador humano | `decision, reason, evidence_refs, expected_revision` | autorización auditable |
| API-AYN-04 | POST `/api/v1/projects/from-initiative` | `project:create_from_initiative` | `initiative_id, authorization_id, name, project_manager_id, sponsor_id` | proyecto DRAFT o replay |
| API-AYN-05 | POST `/api/v1/projects` | `project:create_direct` | `origin_reason, name, objective, project_manager_id, sponsor_id` | proyecto DRAFT |
| API-AYN-06 | GET `/api/v1/projects` | `project:read` + scope | filtros/cursor | lista paginada |
| API-AYN-07 | GET `/api/v1/projects/{id}` | `project:read` + scope | ID | proyecto y permisos disponibles |
| API-AYN-08 | PATCH `/api/v1/projects/{id}` | PM autorizado | patch allowlist + revisión | versión nueva |
| API-AYN-09 | POST `/api/v1/projects/{id}/transitions` | permiso por transición | `action, reason, expected_revision` | nuevo estado + evento |
| API-AYN-10 | GET/POST `/api/v1/projects/{id}/milestones` | lector / PM | datos de hito | lista / creado |
| API-AYN-11 | PATCH `/api/v1/projects/{id}/milestones/{mid}` | PM | patch + revisión | hito actualizado |
| API-AYN-12 | GET/POST `/api/v1/projects/{id}/tasks` | miembro / PM | datos de tarea | lista / creada |
| API-AYN-13 | PATCH `/api/v1/projects/{id}/tasks/{tid}` | PM/asignado | campos allowlist + revisión | tarea actualizada |
| API-AYN-14 | GET/POST/PATCH `/api/v1/projects/{id}/risks[/{rid}]` | PM/equipo acotado | riesgo + revisión | lista / recurso |
| API-AYN-15 | GET/POST/PATCH `/api/v1/projects/{id}/issues[/{iid}]` | PM/equipo acotado | incidencia + revisión | lista / recurso |
| API-AYN-16 | GET/POST/PATCH `/api/v1/projects/{id}/memberships[/{mid}]` | administración delegada | rol contextual + alcance | asignaciones auditadas |
| API-AYN-17 | POST `/api/v1/projects/{id}/closure-request` | PM asignado | resumen, evidencias, revisión | CLOSURE_REVIEW |
| API-AYN-18 | POST `/api/v1/projects/{id}/closure-decision` | sponsor distinto del PM solicitante | `decision, reason, expected_revision` | CLOSED o IN_PROGRESS |
| API-AYN-19 | GET `/api/v1/projects/{id}/activity` | lector autorizado | cursor | timeline filtrado |
| API-AYN-20 | GET `/api/v1/portfolio/summary` | ámbito autorizado | fecha/filtros | agregados operativos sin inventar ETA/KPI |
| API-AYN-21 | POST `/api/v1/projects/{id}/ai/proposals` | `agent:propose` + scope | `question, session_id` | sugerencia sin mutación |
| API-AYN-22 | GET/PATCH `/api/v1/users[/{id}]` | admin según operación | filtros/estado/revisión | perfil sin tokens |
| API-AYN-23 | POST `/api/v1/role-assignments` | grant aprobado | rol, scope, justificación | grant auditado |
| API-AYN-24 | POST `/api/v1/role-assignments/{id}/revoke` | revoke autorizado | razón/revisión | revocación auditada |

**Importante:** las rutas con combinaciones GET/POST/PATCH representan endpoints concretos separados a desglosar en OpenAPI. `GET /api/v1/initiatives` será un adapter que aplique scope a la consulta, **no** alias ciego a `/demands/backlog`, que en DataGob simplemente devuelve el conjunto por estado. Para V1, no habilitar operaciones heredadas por bypass sin los nuevos guards.

## 6. Contratos JSON de ejemplos (objetivo, no shapes heredados)

### 6.1 Crear proyecto desde iniciativa autorizada

```http
POST /api/v1/projects/from-initiative
Idempotency-Key: demo-unique-key-01
Content-Type: application/json
```

```json
{
  "initiative_id": "DEM-2026-0001",
  "authorization_id": "auth-demo-001",
  "name": "Mejora del catalogo de datos",
  "project_manager_id": "user-pm-demo",
  "sponsor_id": "user-sponsor-demo"
}
```

**Respuesta propuesta:** `201 Created` (primera creación), `200 OK` con mismo `project_id` si replay idéntico y vigente, `409` si la autorización no es válida, fue revocada o la iniciativa ya vinculó un proyecto distinto. **No aceptar un valor libre `approved=true` en el request**.

```json
{
  "project_id": "prj-demo-001",
  "initiative_id": "DEM-2026-0001",
  "status": "DRAFT",
  "revision": 1,
  "created_at": "2026-11-29T00:00:00Z",
  "audit_event_id": "evt-demo-001"
}
```

### 6.2 Reportar avance con revisión

```http
PATCH /api/v1/projects/prj-demo-001
Content-Type: application/json
```

```json
{
  "expected_revision": 3,
  "changes": {
    "progress_reported_pct": 65
  }
}
```

**Reglas:** solo PM autorizado; número entre 0 y 100, fuente `reported_by` del contexto verificado, evento `ProjectProgressReported`; mostrar **avance declarado**, no inferir de tareas. Si `revision` actual distinta de 3 → `409` sin cambios.

### 6.3 Solicitar y decidir cierre

```json
{
  "expected_revision": 9,
  "summary": "Entregables y resultados documentados",
  "evidence_refs": ["evidence-demo-01"]
}
```

El POST `/closure-request` crea `closures` y mueve proyecto a `CLOSURE_REVIEW` (si estado y roles válidos); el POST `/closure-decision` exige `decision=APPROVE` o `RETURN`, motivo y sponsor contextual distinto del solicitante. El backend determina `decided_by`. Un agente no puede efectuar la decisión.

## 7. Matriz de transiciones de proyecto (SDD-10 + SDD-11)

| Estado origen | Acción en `/transitions` o ruta especializada | Estado destino | Autoridad | Precondición |
|---|---|---|---|---|
| — | create | DRAFT | sponsor/PM con grant explícito | unicidad, idempotencia |
| DRAFT | plan | PLANNED | PM contextual | objetivo, alcance, fechas, sponsor, PM, hito |
| PLANNED | start | IN_PROGRESS | PM contextual | plan validado |
| IN_PROGRESS | pause | PAUSED | PM/sponsor según política | motivo |
| PAUSED | resume | IN_PROGRESS | PM/sponsor | motivo |
| IN_PROGRESS | request_close | CLOSURE_REVIEW | PM | resumen y evidencia |
| CLOSURE_REVIEW | approve_close | CLOSED | sponsor distinto de solicitante | decisión y evidencia |
| CLOSURE_REVIEW | return_close | IN_PROGRESS | sponsor | observaciones |
| DRAFT/PLANNED/IN_PROGRESS/PAUSED | cancel | CANCELLED | sponsor habilitado | motivo + política de separación |

Los estados de proyecto son nuevos y **no sustituyen** los estados del registro DataGob. `CLOSED` y `CANCELLED` son terminales para mutaciones ordinarias. Acciones de cierre tienen rutas especializadas; no permitir bypass usando `/transitions` sin el mismo workflow de cierre (idealmente no ofrecer las acciones `approve_close`/`request_close` como transiciones genéricas).

## 8. Compatibilidad de estado de iniciativa vs autorización para proyecto

| Dato real de DataGob | Significado demostrado por código | ¿Da permiso para crear proyecto? |
|---|---|---|
| `draft` | Borrador | No |
| `intake_validated` | Intake validado | No |
| `operative_committee_review` | Revisión del comité operativo | No |
| `reformulation_required` | Reformulación requerida | No |
| `approved_for_scoring` | Avanza a scoring | **No** |
| `scored` | Scoring realizado | **No** |
| `mvp_candidate` | Candidata MVP | **No automáticamente** |
| `production_candidate` | Candidata producción | **No automáticamente** |
| `rejected`, `closed`, `archived` | Estados terminales/archivo para demanda | No por estado |

**Regla nueva candidata BR-AYN-AUTH-01:** una iniciativa solo es convertible si existe `ProjectInitiationAuthorization(status=AUTHORIZED)` válida, aprobada por persona con permiso y sin conflicto de funciones. Esto no autoriza una transición retroactiva del registro original ni altera su estado legacy.

### 8.1 Flujo de conversión (transacción única, SDD-12)
```mermaid
sequenceDiagram
 actor S as Sponsor
 participant WEB as Ayniq Web
 participant API as Ayniq API
 participant D as Firestore
 participant B as BigQuery (asíncrono)
 S->>WEB: Selecciona iniciativa autorizada
 WEB->>API: POST /api/v1/projects/from-initiative
 API->>API: Valida actor, rol, autorización y idempotencia
 API->>D: Transacción: demanda + autorización + link + proyecto + membresía + audit/outbox
 alt sin enlace y autorización válida
  D-->>API: Commit
  API-->>WEB: 201 + project_id
  D-->>B: Outbox/dispatcher → eventos y facts
 else ya existe mismo request
  D-->>API: Vínculo existente
  API-->>WEB: 200 + mismo project_id
 else inválido o no autorizado
  API-->>WEB: 403/404/409 sin escritura
 end
```

El ejemplo de transacción exige **lecturas antes de escrituras** y número acotado de documentos. Registrar `initiative_project_links/{demand_id}` con ID determinista y `idempotency_keys/{key_hash}`. Si la fuente de autorización se mantiene en `demands`, verificar revisión y decisión actual bajo misma transacción. Firestore no garantiza unicidad por consulta a un índice: **garantía por documento vínculo transaccional**.

## 9. Catálogo de eventos v1 (outbox → BigQuery)

**Envelope único**:
```json
{
  "event_id": "evt-demo-001",
  "schema_version": "ayniq-event-v1",
  "event_type": "ProjectCreated",
  "aggregate_type": "project",
  "aggregate_id": "prj-demo-001",
  "aggregate_revision": 1,
  "occurred_at": "2026-11-29T00:00:00Z",
  "correlation_id": "corr-demo-001",
  "actor_ref": "subject-pseudonym",
  "payload_safe": {"origin": "INITIATIVE", "initiative_id": "DEM-2026-0001"}
}
```

**Ningún token, email privado, prompt íntegro, texto de caso de negocio ni secretos en `payload_safe`.** Para datos sensibles utilizar referencias opacas y consultas autorizadas. El productor crea `audit_events` y `outbox_events` junto con el recurso cuando es transaccionalmente posible.

| Evento | Productor | Datos permitidos mínimos | Consumidor |
|---|---|---|---|
| `InitiativeProjectAuthorized` | decisión humana con grant | demand_id, authorization_id, source_revision | trazabilidad core/audit |
| `ProjectCreated` | CreateProject | project_id, origin, initiative_id? | proyecto core |
| `ProjectStatusChanged` | TransitionProject | from/to, project_id | historia/mart |
| `ProjectProgressReported` | UpdateProject | project_id, reported_pct | KPI avance reportado |
| `TaskCreated` / `TaskStatusChanged` | Task use case | project_id, task_id, status | hechos de tarea |
| `MilestoneChanged` | Milestone use case | project_id, milestone_id, due_at, status | hitos |
| `RiskChanged` | Risk use case | project_id, risk_id, score, status | riesgo |
| `IssueChanged` | Issue use case | project_id, issue_id, severity, status | incidencias |
| `ProjectClosureRequested` | RequestClosure | project_id, closure_id | timeline |
| `ProjectClosureApproved` | ApproveClosure | project_id, closure_id, approver_ref | cierre |
| `ProjectCancelled` | CancelProject | project_id, reason_code | control |
| `MembershipChanged` | ManageMembership | project_id, role, action | auditoría acotada |
| `RoleAssignmentChanged` | ManageRoles | subject_ref, scope, action | auditoría restringida |

Los nombres son **contratos propuestos**. DataGob puede tener eventos legados denominados de otra forma; traducir por adaptador con esquema/versionado y sin fabricar historia. En BigQuery deduplicar `event_id`, considerar `aggregate_revision` y registrar `ingested_at` separado de `occurred_at`.

## 10. Manejo de reintentos, consistencia y concurrencia

- `Idempotency-Key`: la misma clave y payload dentro de alcance devuelve el resultado anterior; misma clave con payload distinto → 409. El backend crea hash seguro y guarda referencia de respuesta/resultado sin tokens.
- `expected_revision`: validar dentro de transacción; revisiones consecutivas y actualización del aggregate + audit + outbox atómica. Revisión distinta → 409.
- `ProjectInitiationAuthorization` y `initiative_project_links` deben ser consultados en transacción para impedir proyectos duplicados bajo concurrencia.
- Creación de memberships sponsor/PM con IDs deterministas; nunca asignar roles globales implícitamente.
- Si Firestore confirma commit pero el BFF pierde respuesta, replay idempotente devuelve misma entidad.
- Eventos de outbox al menos una vez; consumidor tolera duplicados, reordenamiento, errores y recuperaciones. DLQ/conciliación según SDD-13.
- Fallo de Gemini durante intake: retornar error recuperable, sin crear proyecto ni demanda si no hubo confirmación.

## 11. Políticas de seguridad aplicables a todas las rutas

1. Validación OIDC + sesión BFF, Cloud Run invoker para API privada, aserción confiable de usuario final. **Service account web no equivale a usuario final**.
2. `AuthorizeAction(actor, operation, resource, state)` para acceso por rol, ownership, membership y segregación.
3. Filtros de scope antes de paginar y agregar, tanto en Firestore como en lecturas de BigQuery. No compartir dashboards sin scopes.
4. Auditoría de accesos críticos, aprobaciones, grants/revokes, cancelación y cierre. No loguear tokens/JWT.
5. Autoridad de cierre distinta del PM solicitante; la IA no puede aprobar proyectos, asignar roles ni saltar guards.
6. Denegar parámetros de administración en cualquier endpoint legacy sin guard, incluyendo demo/reset; revisar entrypoint/paths no mapeados por `permission_for_request` antes de exponer.

## 12. Pruebas de contrato y aceptación (CA-API)

| ID | Prueba | Resultado exigido |
|---|---|---|
| CA-API-01 | OpenAPI generado desde entrypoint DataGob seleccionado | Inventario real de rutas/payloads, sin omisiones |
| CA-API-02 | Cliente de DataGob realiza intake legacy sin modificación | Respuesta compatible, sin regresión |
| CA-API-03 | `approved_for_scoring` sin autorización de proyecto | Conversión rechazada |
| CA-API-04 | Autorización emitida por actor no habilitado o solicitante | Rechazada y sin persistencia |
| CA-API-05 | Dos POST idénticos de conversión | Un único `project_id` y evento de creación |
| CA-API-06 | Misma Idempotency-Key con body distinto | 409, sin duplicación |
| CA-API-07 | Revisión antigua al actualizar | 409; ningún campo modificado |
| CA-API-08 | Intento cross-project | 403/404 uniforme sin datos ajenos |
| CA-API-09 | Team member intenta aprobar cierre | 403; permanece CLOSURE_REVIEW |
| CA-API-10 | Agente intenta emitir proyecto/cierre/rol | DENY por mismos casos de uso que HTTP |
| CA-API-11 | Proyecto CLOSED recibe escritura ordinaria | Denegado sin cambiar auditoría de negocio |
| CA-API-12 | Pérdida de respuesta tras commit de proyecto | Replay recupera mismo proyecto |
| CA-API-13 | Evento publicado dos veces o fuera de orden | Core mantiene un único hecho por ID y revisión |
| CA-API-14 | Header de roles falsificado | No altera permisos server-side |
| CA-API-15 | Usuario revocado y sesión vigente | Backend niega operación |
| CA-API-16 | Listado de proyectos/portafolio | Solo resultados de scope autorizado |
| CA-API-17 | Gemini indisponible | Error seguro, sin write no confirmado |
| CA-API-18 | Entry point expone demo/reset | Gate de despliegue falla si rutas accesibles sin autorización fuerte |

Pruebas a ejecutar con fakes, pytest, HTTP contract tests, Firestore Emulator e integración aislada, y QA de API privada en Cloud Run. **No declarar PASS hasta tener evidencia y SHA del código ejecutado**.

## 13. Organización técnica DevPattern (objetivo)

```text
features/
  identity/     application/authorize_action.py  adapters/inbound/http_auth.py
  initiative/   application/authorize_project.py  adapters/inbound/api.py
  project/      application/create_project.py     adapters/inbound/api.py
  planning/     application/update_milestone.py   adapters/inbound/api.py
  execution/    application/update_task.py        adapters/inbound/api.py
  closure/      application/request_close.py      adapters/inbound/api.py
  portfolio/    application/list_scoped.py        adapters/inbound/api.py
  shared/       contracts/events.py               contracts/errors.py
```

Domain y Application no importan FastAPI, SDK de Firestore, ADK, BigQuery ni Google auth. Adapters llaman casos de uso y repositorios; agentes ADK son adapters de entrada/autorizados, sin bypass a Firestore. Es una organización de referencia, **no carpeta ya creada**.

## 14. Decisiones pendientes y dependencias de desarrollo

| ID | Pendiente | Riesgo / decisión provisional |
|---|---|---|
| DEC-14-01 | Modelo y almacenamiento de `ProjectInitiationAuthorization` | Nuevo registro/gate humano; ajustar SDD-12 y SDD-11 |
| DEC-14-02 | Evidencia de decisión original DataGob | Inspeccionar payload de decisiones reales y aprobar mapping antes de migrar |
| DEC-14-03 | Entry point de API Feature54 | Validar FastAPI real y OpenAPI generado |
| DEC-14-04 | Convención de concurrencia API | `expected_revision` en JSON + Idempotency-Key en header |
| DEC-14-05 | Estructura de respuesta de listados | Paginar con cursor y `as_of`, sin romper contrato legacy |
| DEC-14-06 | Política de roles para aprobar autorización | Sponsor/comité facultado y distinto del solicitante, validar con PO |
| DEC-14-07 | Policy para demo/reset de DataGob | Deshabilitar en AYNIQ expuesto y test negativo |
| DEC-14-08 | Roles/grants de cierre | Sponsor contextual distinto del solicitante según SDD-11 |
| DEC-14-09 | Reglas de publicación/compatibilidad de eventos | Catálogo `ayniq-event-v1` y control de schemas/versiones |
| DEC-14-10 | Contrato explícito de revocación de autorización | Rechazar antes de conversión; cambio auditado después |

## 15. Definición de listo y secuencia recomendada

Antes de programar una slice:
1. Congelar SHA de DataGob y enumerar rutas/payloads/entrypoint reales (AYN-001).
2. Ratificar roles y separación de aprobaciones (SDD-11) y gate de inicio de proyecto.
3. Ajustar esquema de autorización/vínculo en SDD-12.
4. Publicar OpenAPI específico AYNIQ con IDs de requisitos, pruebas positivas/negativas y migration policy.
5. Construir **slice vertical mínima**: autorización humana de iniciativa → creación idempotente de proyecto DRAFT → lectura scoped → auditoría/outbox.
6. Añadir planificación, tareas, seguimiento, cierre y agentes incrementales bajo mismos guards.

**Siguiente documento SDD-15:** UX/UI, navegación por rol, estados de carga/error, wireframes y flujo visual inspirado en SmartRoute AI. Los prototipos no sustituyen contratos ni autorización.

---
**Control de versiones:** SDD objetivo. El nuevo endpoint de autorización, los contratos `/api/v1`, los eventos y los proyectos **todavía no se han implementado**.
