# SDD-12 — AYNIQ V1: modelo de datos operacional en Firestore

| Atributo | Valor |
|---|---|
| Versión | 0.1 — baseline técnico propuesto |
| Fecha | 2026-11-29 |
| Estado | **Diseño para revisión; no implementado ni desplegado** |
| Rama | `gestionportafolio_upn/fase-2` |
| Dependencias | [SDD-10](SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md), [SDD-11](SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md), [Diseño GCP](../04-GCP-FIRESTORE-BIGQUERY.md) |

## 1. Objetivo, alcance y autoridad de datos

Definir cómo persistir en Firestore Native la operación de **iniciativas y proyectos**: identidades, membresías, proyectos, planificación, tareas, riesgos, incidencias, cierre y evidencias de auditoría. **Firestore es la fuente transaccional de verdad; BigQuery es proyección analítica** y no autoridad de permisos ni estados. El acceso en AYNIQ V1 será exclusivamente por FastAPI/Cloud Run con identidad y autorización verificadas (SDD-11), sin acceso directo del navegador a colecciones operativas.

**Infraestructura proyectada:** proyecto GCP `ayniq-datagob-2026` (ID disponible por verificar), ubicación `us-central1`, base Firestore Native nombrada `ayniq-pilot`, proyecto y cuentas de servicio separados del DataGob original. No se han creado recursos. Verificar ubicación y límites al aprovisionar.

## 2. Contratos fuente comprobados: lo que NO debemos reinterpretar

Revisión directa de:
- [Diccionario canónico DataGob v0.3.0](https://github.com/JuliusCordova/portafoliodatagob/blob/main/data/canonical/data_dictionary.json): **4 entidades** `Demand Request`, `Intake Classification`, `Scoring Assessment`, `Committee Decision`. Identificadores `demand_id`, `classification_id`, `assessment_id`, `decision_id`; atributos concretos definidos por el JSON.
- [Relaciones canónicas v0.3.0](https://github.com/JuliusCordova/portafoliodatagob/blob/main/data/canonical/entity_relationship_model.json): `Demand Request 1:N Intake Classification`, `Demand Request 1:N Scoring Assessment`, `Demand Request 1:N Committee Decision`.
- [Demand lifecycle Python](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/demand_lifecycle.py): `DEMAND_RECORD_SCHEMA_VERSION=demand-record-v1.0`, estados reales en **minúscula** `draft`, `intake_validated`, `operative_committee_review`, `reformulation_required`, `approved_for_scoring`, `scored`, `rejected`, `closed`, `archived`, `mvp_candidate`, `production_candidate`. Conjunto de transiciones regulado por `ALLOWED_DEMAND_TRANSITIONS`.
- [Repositorio Firestore fuente](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/demand_repository.py) tiene `load_all`, `replace_all`, `append_many`. **Atención:** `replace_all` borra documentos ausentes; `append_many` usa `set` sobre ID, no garantiza create-only. **No reutilizar esas mutaciones tal cual** para altas idempotentes, escritura concurrente, auditoría o datos de proyectos.
- `REQUIRED_DEMAND_RECORD_FIELDS` del runtime contiene `request`, `classification`, `architecture`, `committee`, `agent_trace`, `events` y otros campos, no una descomposición real en colecciones canónicas. El diccionario v0.3.0 es contrato de metadata; el runtime `demand-record-v1.0` es otro contrato. No describir una normalización 1:N del diccionario como si ya estuviera físicamente implementada.

**Decisión de compatibilidad:** preservar los payloads `demands` del adaptador fuente como unidad de persistencia en un primer corte, con atributos AYNIQ adicionales versionados; conservar `decision` y `status` reales sin forzar nombre `APPROVED` de SDD-10. El concepto de **habilitación para crear proyecto** debe derivarse de una decisión de negocio humana verificada y explícita (p. ej. una decisión/approval gate, no de `approved_for_scoring`, `mvp_candidate` ni de otro status por sí solo). SDD-14 cerrará ese mapping antes de permitir conversión.

## 3. Principios de modelado

1. Documentos con IDs **estables y opacos**; `user_id` = identificador OIDC (`sub` + issuer/provider si hay federación), no email. `project_id` y `demand_id` no se reutilizan.
2. Para toda entidad mutable: `schema_version`, `created_at`, `updated_at`, `revision` entero creciente y `created_by`/`updated_by` cuando corresponda. Utilizar **Firestore Timestamp** en datos persistidos, serialización UTC ISO-8601 en API.
3. Actualizaciones condicionales/transaccionales: `expected_revision` y verificación de estado; side effects (eventos/auditoría/idempotencia) en una transacción o con outbox robusto.
4. No guardar enormes listas crecientes de tareas, miembros, eventos o trazas dentro del documento proyecto; utilizar colecciones/subcolecciones y paginación. Mantener documentos alejados del límite de tamaño de Firestore (1 MiB).
5. Referencias lógicas por IDs; **Firestore no impone claves foráneas**: caso de uso comprueba existencia, scope, consistencia y unicidad.
6. Acceso por backend con IAM mínimo y policy guards de aplicación; **IAM de service account no reemplaza RBAC/ABAC**.
7. Datos sensitivos, prompts, tokens y PII sin necesidad funcional no se almacenan en eventos ni logs; archivos voluminosos en GCS con metadata/referencia de acceso.

## 4. Topología de colecciones propuesta (modelo físico v0.1)

```text
Firestore Native: ayniq-pilot
  users/{user_id}
  role_assignments/{assignment_id}
  projects/{project_id}
    milestones/{milestone_id}
    tasks/{task_id}
    risks/{risk_id}
    issues/{issue_id}
    memberships/{membership_id}
    closures/{closure_id}
  demands/{demand_id}                    # formato legacy DataGob con versión AYNIQ
  business_cases/{case_id}              # referencia/versiones; evaluar duplicación
  committee_decisions/{decision_id}     # proyección/informe, no segunda fuente de verdad
  agent_sessions/{session_id}
  audit_events/{event_id}               # eventos transversales sin payload sensible
  idempotency_keys/{key_hash}
  outbox_events/{event_id}              # proyección asíncrona hacia BigQuery
```

**Colecciones previstas, no creadas.** `memberships` es subcolección canónica para permisos sobre un proyecto. Si el acceso habitual requiere búsqueda transversal por usuario, usar **collection group query** con `user_id` e índices adecuados, o proyección materializada por usuario **sin** convertirla en segunda autoridad. `committee_decisions` no reemplaza los campos `committee`/`events` del legacy; antes de almacenarla definir un proceso único de escritura + proyección.

### 4.1 Recuento de colecciones y trazabilidad

| Ruta | Entidad / uso | Origen | Autoridad |
|---|---|---|---|
| `demands/{demand_id}` | Demand/iniciativa | Adaptador DataGob + extendido | Canonical runtime para demanda |
| `business_cases/{case_id}` | Caso de negocio ligado a demanda/sesión | DataGob funcional + propuesta AYNIQ | Registro versionado solo si no duplicado |
| `committee_decisions/{decision_id}` | Decisión humana, historial | Diccionario v0.3.0 + extensión | Proyección gobernada; elegir single-writer |
| `projects/{project_id}` | Proyecto | **Nuevo AYNIQ** | Canónico del ciclo de proyecto |
| `projects/{id}/milestones/{mid}` | Hitos | Nuevo | Proyecto |
| `projects/{id}/tasks/{tid}` | Tareas | Nuevo | Proyecto |
| `projects/{id}/risks/{rid}` | Riesgos | Nuevo | Proyecto |
| `projects/{id}/issues/{iid}` | Incidencias | Nuevo | Proyecto |
| `projects/{id}/memberships/{uid-or-id}` | Rol/membresía contextual | SDD-11 nuevo | Fuente de permisos contextual |
| `projects/{id}/closures/{cid}` | Solicitud y aprobación de cierre | SDD-10/11 nuevo | Proyecto |
| `users/{user_id}` | Identidades | Nuevo AYNIQ | Perfil/estado, no IdP |
| `role_assignments/{aid}` | Rol global y scope | Nuevo AYNIQ | Autorización global |
| `agent_sessions/{sid}` | Sesión lógica ADK | Adaptación nueva | Estado de sesión bajo control de backend |
| `audit_events/{eid}` | Trazabilidad transversal | Nuevo | Historial de auditoría de aplicación |
| `idempotency_keys/{hash}` | Reintentos semánticos | Nuevo | Control de escritura |
| `outbox_events/{eid}` | Eventos de proyección | Nuevo | Entrega eventual a analítica |

## 5. Modelo entidad-relación lógico

```mermaid
erDiagram
 DEMAND_REQUEST ||--o{ INTAKE_CLASSIFICATION : "clasificada"
 DEMAND_REQUEST ||--o{ SCORING_ASSESSMENT : "evaluada"
 DEMAND_REQUEST ||--o{ COMMITTEE_DECISION : "decidida"
 DEMAND_REQUEST ||--o| PROJECT : "origina_opcionalmente"
 PROJECT ||--o{ MILESTONE : "tiene"
 PROJECT ||--o{ TASK : "contiene"
 PROJECT ||--o{ RISK : "identifica"
 PROJECT ||--o{ ISSUE : "registra"
 PROJECT ||--o{ PROJECT_MEMBERSHIP : "autoriza"
 PROJECT ||--o{ PROJECT_CLOSURE : "revisa"
 USER ||--o{ PROJECT_MEMBERSHIP : "participa"
 USER ||--o{ ROLE_ASSIGNMENT : "tiene"
 PROJECT ||--o{ AUDIT_EVENT : "audita"
```

Las tres primeras relaciones son del **JSON canónico de DataGob v0.3.0**; las demás son **propuesta AYNIQ**, no afirmaciones del esquema fuente. La cardinalidad `DEMAND_REQUEST → PROJECT` 0..1 requiere un índice de unicidad lógico (ver sección 9).

## 6. Diccionario de campos propuesto por entidad

### 6.1 `projects/{project_id}` (aggregate root)

| Campo | Tipo Firestore | Requerido | Regla |
|---|---|---|---|
| `project_id` | string | Sí | Igual al ID del documento, inmutable |
| `schema_version` | string | Sí | `ayniq-project-v1` |
| `initiative_id` | string/null | No | Solo si proviene de demanda; inmutable tras creación |
| `origin` | string | Sí | `INITIATIVE` / `DIRECT` |
| `origin_reason` | string/null | Condicional | Obligatorio para DIRECT |
| `name` | string | Sí | 3..160 caracteres (propuesto) |
| `description` | string | No | Texto limitado |
| `objective` | string | Sí para PLANNED | Objetivo verificable |
| `scope_summary` | string | Sí para PLANNED | Alcance |
| `project_manager_id` | string | Sí | Debe ser usuario activo y membership PM |
| `sponsor_id` | string | Sí | Debe tener membership sponsor |
| `status` | string | Sí | Enum SDD-10: `DRAFT/PLANNED/IN_PROGRESS/PAUSED/CLOSURE_REVIEW/CLOSED/CANCELLED` |
| `progress_reported_pct` | number/null | No | 0..100, **avance declarado por PM**, no calculado |
| `planned_start_at`, `planned_end_at` | timestamp/null | Para PLANNED | inicio <= fin |
| `actual_start_at`, `actual_end_at` | timestamp/null | Según estado | Nunca inferir cierre por porcentaje |
| `revision` | int | Sí | Entero >=1, incrementado transaccionalmente |
| `created_at`, `updated_at` | timestamp | Sí | Asignados por servidor |
| `created_by`, `updated_by` | string | Sí | Usuario autenticado |
| `last_event_id` | string/null | No | Referencia a evento, no toda la historia embebida |

**No guardar** `tasks[]`, `memberships[]`, `events[]` de crecimiento ilimitado en el documento `project`. Las vistas agregadas pueden contener contadores derivados como campos de lectura `_summary` pero deben indicar fuente y `calculated_at`, jamás tomar decisiones con ellos.

### 6.2 `projects/{id}/milestones/{milestone_id}`

`milestone_id` string; `title` string; `description` opcional; `due_at` timestamp; `status` enum `PENDING/COMPLETED/DEFERRED`; `owner_user_id`; `completed_at` opcional; `completion_evidence_ref` opcional; `revision`, timestamps y actor. `DEFERRED` exige motivo. El cumplimiento no se dispara solo por fecha.

### 6.3 `projects/{id}/tasks/{task_id}`

`task_id`, `title`, `description`, `assignee_user_id`, `status` enum `TODO/IN_PROGRESS/BLOCKED/DONE`, `due_at`, `completed_at` nullable, `block_reason` condicional, `revision`, timestamps, `updated_by`. `assignee_user_id` debe ser miembro vigente; al revocar membership bloquear nuevas escrituras y definir política de reasignación.

### 6.4 `projects/{id}/risks/{risk_id}` y `issues/{issue_id}`

**Riesgo:** `risk_id`, `title`, `description`, `probability` y `impact` (escala ordinal 1..5 propuesta), `risk_score` calculado de forma determinista `probability * impact` (indicador simple, no métrica financiera), `mitigation_plan`, `owner_user_id`, `status` `OPEN/MITIGATING/CLOSED`, `revision`, timestamps.

**Incidencia:** `issue_id`, `title`, `description`, `severity` (escala propuesta 1..5), `owner_user_id`, `resolution`, `status` `OPEN/IN_PROGRESS/RESOLVED/CLOSED`, `revision`, timestamps. Un riesgo materializado puede vincularse a una incidencia, sin transformar la misma entidad.

### 6.5 `projects/{id}/memberships/{membership_id}`

`membership_id`, `project_id`, `user_id`, `role` enum `project_manager/project_sponsor/team_member`, `status` `ACTIVE/REVOKED`, `assigned_by`, `assigned_at`, `revoked_at`, `revision`. Preferible ID determinista por `user_id + role` normalizado/hasheado **para evitar membresías duplicadas**, considerando que un usuario puede tener varios roles en el mismo proyecto.

### 6.6 `users/{user_id}` y `role_assignments/{assignment_id}`

**User:** `user_id` (ID estable del proveedor, evitar email como PK), `identity_issuer`, `identity_subject`, `display_name`, `email` si necesario (PII), `status` `ACTIVE/DISABLED`, `created_at/updated_at`, `revision`. No guardar ID/refresh tokens.

**Role assignment:** `assignment_id`, `user_id`, `role`, `scope_type`, `scope_id`, `valid_from`, `valid_to`, `status`, `granted_by`, `revoked_by`, timestamps y `revision`. Para permisos de proyecto usar `memberships`, **no duplicar en `role_assignments`**. Una misma asignación vigente de rol/ámbito debe ser única.

### 6.7 `business_cases/{case_id}`, `committee_decisions/{decision_id}`, `agent_sessions/{session_id}`

**BusinessCase:** `case_id`, `demand_id`, `source_session_id`, `version`, `readiness_state`, `confirmed_by`, `confirmed_at`, `snapshot_ref`, `revision` y timestamps. **Su necesidad física se ratifica tras revisar el snapshot ya persistido por DataGob**: si duplica el payload canónico sin uso independiente, mantener referencia/versión únicamente.

**CommitteeDecision:** `decision_id`, `demand_id`, `committee_type`, `decision`, `decided_at`, `decided_by`, `rationale`, `source_event_id`, `schema_version`. Requiere single-writer o proyección derivada desde demanda; **evitar dos fuentes de aprobación en conflicto**. Un proyecto no se activa simplemente por un status `approved_for_scoring`.

**AgentSession:** `session_id`, `user_id`, `scope_id`, `state_ref`, `status`, `created_at/updated_at/expires_at`. El contrato de ADK y el backend real de sesiones deben confirmarse: **no asumir** que una colección Firestore de sesiones se integra con ADK automáticamente.

### 6.8 `closures`, `audit_events`, `idempotency_keys`, `outbox_events`

**Closure:** `closure_id`, `project_id`, `requested_by`, `requested_at`, `summary`, `evidence_refs`, `status` `REQUESTED/APPROVED/RETURNED`, `decided_by`, `decided_at`, `rationale`, `revision`. `decided_by != requested_by`; sponsor contextual autorizado.

**AuditEvent:** `event_id`, `schema_version`, `resource_type`, `resource_id`, `action`, `actor_id`, `outcome`, `occurred_at`, `correlation_id`, `before_hash`, `after_hash`, `reason_code`, `policy_version`. **Append-only lógico**; IAM/políticas deben limitar mutaciones; para garantías fuertes considerar exportación protegida y retención independiente.

**IdempotencyKey:** ID = hash de `principal+operation+client_key`; `request_hash`, `response_ref`, `status`, `created_at`, `expires_at`. Mismo key con payload diferente → conflicto; no registrar el token secreto como ID o texto.

**OutboxEvent:** `event_id`, `aggregate_type`, `aggregate_id`, `aggregate_revision`, `event_type`, `occurred_at`, `payload_safe`, `delivery_state`, `attempts`, `correlation_id`. Crear en transacción junto con cambio de estado; consumos at-least-once, deduplicación y reconciliación.

## 7. Ejemplo JSON lógico (la persistencia usa Firestore Timestamp)

```json
{
  "project_id": "prj-example-001",
  "schema_version": "ayniq-project-v1",
  "initiative_id": "DEM-2026-0001",
  "origin": "INITIATIVE",
  "origin_reason": null,
  "name": "Mejora del catálogo de datos",
  "objective": "Contar con catálogo validado y trazable",
  "scope_summary": "Piloto de metadatos",
  "project_manager_id": "usr-pm-demo",
  "sponsor_id": "usr-sponsor-demo",
  "status": "DRAFT",
  "progress_reported_pct": null,
  "planned_start_at": null,
  "planned_end_at": null,
  "revision": 1,
  "created_at": "2026-11-29T00:00:00Z",
  "updated_at": "2026-11-29T00:00:00Z",
  "created_by": "usr-sponsor-demo",
  "updated_by": "usr-sponsor-demo"
}
```

**Datos ilustrativos, no recursos existentes ni evidencia de negocio real.** El ejemplo muestra el shape lógico serializado de API, no un export de Firestore.

## 8. Consultas de acceso críticas y modelo de lectura

| Vista / operación | Consulta propuesta | Protección |
|---|---|---|
| Mis proyectos | `collectionGroup(memberships)` por `user_id,status=ACTIVE` → resolución de IDs y lectura de `projects` paginada | Scope y roles validados por API |
| Portafolio ejecutivo | `projects` por ámbito autorizado + filtros `status,planned_end_at`; paginar/cursor | Nunca consultar todos y filtrar permisos solo en navegador |
| Mis tareas | `collectionGroup(tasks)` por `assignee_user_id,status` | Validar membership y scope al hidratar |
| Riesgos de un proyecto | `projects/{id}/risks` por status/severidad | Leer proyecto autorizado primero |
| Actividad | `audit_events` por `resource_id,occurred_at` | Redactar PII; permiso auditor/PM |
| Demanda → proyecto | `projects` por `initiative_id` o documento vínculo único | Scope + aprobación válida |

**Consistencia:** usar paginación por cursor y orderBy estable con desempate por ID; índices compuestos reales serán determinados según consultas del frontend SDD-15, no indiscriminadamente. Queries por `collectionGroup` pueden exigir índices de ámbito de colección.

## 9. Transacciones, idempotencia, unicidad y borrado

### 9.1 Crear proyecto desde iniciativa (caso crítico)
1. Verificar actor (SDD-11), decisión de negocio aprobada vigente y que la iniciativa sea visible.
2. En una transacción Firestore leer `demands/{id}`, un **documento lock/vínculo** `initiative_project_links/{demand_id}` (colección técnica adicional propuesta), `idempotency_keys/{hash}` y escrituras necesarias.
3. Si existe vínculo, devolver el mismo `project_id` para reintento equivalente, o conflicto si operación/payload difiere.
4. Si no existe, crear `projects/{project_id}`, vínculo único, memberships PM/sponsor, audit event, outbox event e idempotency record de manera atómica dentro de límites y modelo de transacciones.
5. Si cambió revisión o aprobación, abortar sin escrituras parciales; reintentar conflicto transitorio con límite.

**Corrección al inventario sección 4:** agregar `initiative_project_links/{demand_id}` como índice de unicidad transaccional, y reflejarlo en índices/SDD-14. Un índice Firestore por sí solo **no** garantiza unicidad arbitraria de `initiative_id` entre proyectos; sí se puede asegurar con documento de ID determinista + transacción.

### 9.2 Escrituras a subrecursos
- Edición de proyecto/tarea/hito/riesgo: verificar `revision`, pertenencia activa, estado y campos mutables, actualizar, generar auditoría y outbox en transacción según presupuesto de escrituras.
- Transiciones `DRAFT→PLANNED→IN_PROGRESS→CLOSURE_REVIEW→CLOSED` usan máquina SDD-10, con estados especiales `PAUSED,CANCELLED`.
- Un proyecto `CLOSED/CANCELLED` no admite CRUD ordinario; correcciones excepcionales por proceso auditado.
- No eliminar subcolecciones asumiendo cascada automática: borrado físico de documentos padres no borra subcolecciones en Firestore; V1 usa cierre/cancelación y retención, no hard-delete.
- No implementar `replace_all` ni `append_many` del repositorio DataGob como comandos de proyecto; requieren puertos específicos, control de versiones y create-only.

## 10. Índices candidatos (pendientes de verificación de consultas)

| Colección / grupo | Campos en orden de filtrado/orden | Vista |
|---|---|---|
| `projects` | `status ASC, planned_end_at ASC` | Portafolio por estado y vencimiento |
| `projects` | `project_manager_id ASC, updated_at DESC` | Mis proyectos PM |
| `projects` | `initiative_id ASC` | Vínculo funcional (no unicidad por índice) |
| Group `memberships` | `user_id ASC, status ASC` | Proyectos por participante |
| Group `tasks` | `assignee_user_id ASC, status ASC, due_at ASC` | Mis tareas |
| `audit_events` | `resource_id ASC, occurred_at DESC` | Timeline de recurso |
| `role_assignments` | `user_id ASC, status ASC, scope_type ASC` | Resolver permisos |
| `outbox_events` | `delivery_state ASC, occurred_at ASC` | Procesamiento/reintentos |

No se declara creado ningún índice. Evitar indexación innecesaria de grandes textos, payloads y campos de TTL; perfilar queries reales antes de desplegar índices definitivos.

## 11. Seguridad, retención y auditoría

- `ayniq-api-sa` accede exclusivamente al recurso operacional AYNIQ según IAM; `ayniq-events-sa` accede a outbox/BigQuery con permisos mínimos y preferiblemente lectura limitada/colecciones definidas.
- No exponer credenciales, JWT, contraseñas ni prompts íntegros en Firestore o eventos BigQuery. PII en `users.email` requiere controles de propósito, acceso y retención.
- Firestore Security Rules **no protegen** por sí mismas accesos de servidor con Admin SDK/Google Cloud IAM: la autorización de negocio debe ser aplicada por FastAPI. Evaluar reglas explícitas de denegación de SDK cliente.
- `audit_events` y `outbox_events` no deben ser editables por usuarios. Auditoría de negocio append-only como contrato; copias en BigQuery/almacenamiento con acceso segregado para defensa en profundidad.
- Para retención: configurar TTL solo en documentos efímeros (`agent_sessions`, `idempotency_keys`) con `expires_at` verificado; **TTL no es borrado inmediato**. Políticas de conservación de datos de auditoría, casos y proyectos pendientes de decisión legal/negocio.
- Firestore por defecto no asegura respaldo de histórico de negocio: planificar backups/exports según RPO/RTO y pruebas de recuperación antes de producción.
- BigQuery: cargar únicamente eventos filtrados, suprimir PII innecesaria, versionar schema/event_id, garantizar conciliación. El diseño definitivo está en SDD-13.

## 12. Contratos de puertos y hexágonos (objetivo DevPattern)

```python
from typing import Protocol

class ProjectRepository(Protocol):
    def get(self, project_id: str): ...
    def save_if_revision(self, project, expected_revision: int): ...
    def create_from_approved_initiative(self, command, context): ...

class ProjectMembershipRepository(Protocol):
    def active_roles(self, project_id: str, subject_id: str): ...
    def assign(self, assignment, expected_revision: int): ...

class AuditEventPort(Protocol):
    def append(self, event): ...

class EventOutboxPort(Protocol):
    def enqueue(self, event): ...
```

Las interfaces anteriores son **borradores conceptuales**, no código ejecutable ni firmas finales. Casos de uso `CreateProjectFromInitiative`, `CreateDirectProject`, `PlanProject`, `UpdateTask`, `RequestClosure`, `ApproveClosure` coordinan puertos. La implementación de transacciones debe permitir atomicidad entre aggregate + audit + outbox, sin acoplar reglas de dominio a `google.cloud.firestore`.

## 13. Criterios de aceptación verificables (CA-DATA)

| ID | Prueba | Resultado requerido |
|---|---|---|
| CA-DATA-01 | Migrar/cargar demanda válida legacy `demand-record-v1.0` | Permanece válida, estados no reinterpretados ni campos borrados |
| CA-DATA-02 | Crear 2 veces proyecto para misma iniciativa | Un único vínculo/proyecto, con reintento seguro |
| CA-DATA-03 | Crear proyecto con iniciativa sin decisión aprobatoria | Operación denegada y ninguna escritura parcial |
| CA-DATA-04 | Conflicto `expected_revision` en tarea/proyecto | 409 y datos intactos |
| CA-DATA-05 | Miembro intenta acceso a otro proyecto | Sin datos ajenos, 403/404 uniforme |
| CA-DATA-06 | Revocar membership | Nuevas operaciones rechazadas sin plazo excesivo de caché |
| CA-DATA-07 | Completar cierre aprobado | Evento y estado transaccional consistentes |
| CA-DATA-08 | Agente solicita cambiar rol o estado | Rechazo; sin escritura en Firestore |
| CA-DATA-09 | Exportación evento repetido a BigQuery | Una sola representación lógica por event_id/revision |
| CA-DATA-10 | Eliminar/cancelar proyecto | No se pierden subcolecciones/evidencias; retención aplicada |
| CA-DATA-11 | Lectura de `users` y `audit_events` | PII minimizada y scope verificado |
| CA-DATA-12 | Firestore caído o write parcial simulado | Transacción revierte; error trazable sin marcar operación exitosa |
| CA-DATA-13 | Se intenta usar `replace_all` en operación runtime AYNIQ | Operación prohibida/aislada; no hay borrado de demandas |
| CA-DATA-14 | Sesión ADK expirada | Acceso denegado sin pérdida de negocio persistido |

**Evidencias requeridas:** tests unit/contract con fakes, integración Firestore Emulator cuando sea posible, pruebas aisladas contra `ayniq-pilot` tras aprovisionar, pruebas IAM/AuthZ y reconciliación BigQuery, sin declarar 'PASS' antes de ejecución.

## 14. Decisiones abiertas / bloqueantes antes de implementar

| ID | Decisión pendiente | Propuesta inicial | Impacto |
|---|---|---|---|
| DEC-12-01 | Fuente única de decisión de comité | Un writer en `demands` y vista/proyección separada | Integridad |
| DEC-12-02 | Mapping 'aprobado para proyecto' | Gate humano explícito, **no** status `approved_for_scoring` | Seguridad de negocio |
| DEC-12-03 | Origen único de BusinessCase | Snapshot versionado sin duplicar mutable en 2 colecciones | Consistencia |
| DEC-12-04 | Ubicación de membresías | Subcolecciones y collectionGroup o índice inverso derivado | Consultas/coste |
| DEC-12-05 | Cómo calcular avance | `progress_reported_pct` manual de PM para MVP, no automático | Dashboard |
| DEC-12-06 | Cierre/cancelación y retención | Estados finales, historial conservado, purga bajo política | Cumplimiento |
| DEC-12-07 | Sesiones ADK | Adaptador real y TTL tras validar runtime original | Integración |
| DEC-12-08 | Multi-organización futura | V1 una organización, IDs/scope explícitos | Crecimiento |

**Riesgo mayor detectado:** los estados reales del DataGob original no tienen un literal genérico `APPROVED`. El proyecto no debe basar la conversión de iniciativa en ese nombre inventado; SDD-14 debe especificar una decisión humana válida y determinista.

## 15. Trazabilidad / próximo paso

| Requisito origen | Diseño de persistencia | Prueba |
|---|---|---|
| RF-AYN-01 / BR-01 | `demands`, `initiative_project_links`, `projects`, `idempotency_keys` | CA-DATA-02/03 |
| RF-AYN-02 / BR-02 | `projects.origin=DIRECT`, `origin_reason` | CA-DATA-04/12 |
| RF-AYN-03/04 / BR-05/06 | `projects`, `milestones`, `tasks`, `revision` | CA-DATA-04 |
| RF-AYN-05 | `risks`, `issues` | CA-DATA-12 |
| RF-AYN-06 | `projects`, membership query y proyecciones | CA-DATA-05/09 |
| RF-AYN-08/09/10 | `closures`, `users`, `role_assignments`, `audit_events` | CA-DATA-05/06/07/11 |
| Extensión analítica | `outbox_events` → `ayniq_raw` → datasets analíticos | CA-DATA-09 |

**Próximos documentos:** SDD-13 (BigQuery, eventos y métricas), SDD-14 (contratos REST y transición entre DataGob/Ayniq), SDD-15 (UX/UI). Cambios al esquema exigen revisión de SDD, datos de prueba, índices y migraciones. Este documento **no acredita implementación**.
