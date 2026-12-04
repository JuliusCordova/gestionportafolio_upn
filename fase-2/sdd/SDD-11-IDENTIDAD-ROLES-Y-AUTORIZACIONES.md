# SDD-11 — AYNIQ V1: identidad, roles, autorizaciones y segregación de funciones

| Campo | Valor |
|---|---|
| Producto | AYNIQ — gestión inicial de proyectos con gobierno de iniciativas |
| Versión | 0.1 — especificación de arquitectura y seguridad propuesta |
| Fecha | 2026-11-29 |
| Estado | **Pendiente de ratificación**; no implica código implementado ni seguridad desplegada |
| Antecedentes | [SDD-10](SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md), [Arquitectura](../02-ARQUITECTURA-AYNIQ.md), [GCP](../04-GCP-FIRESTORE-BIGQUERY.md), [authz.py de DataGob](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/authz.py) |

## 1. Objetivo y fronteras de confianza

Especificar cómo un sujeto autenticado utiliza iniciativas, proyectos, tareas, hitos, riesgos, comités, IA, administración y auditoría; aplicar **RBAC** (permiso funcional) + **ABAC** (atributos y estado) + acceso por pertenencia/propiedad de recurso. El frontend no otorga permisos y ocultar botones no es control de acceso.

**Límites:**
- OIDC autentica al usuario; la plataforma AYNIQ decide permisos usando roles persistidos y alcance.
- IAM de GCP protege **servicios y recursos cloud**; roles de AYNIQ protegen **operaciones de negocio**, son modelos separados.
- El BFF web es el único cliente autorizado a invocar el backend Cloud Run privado. El BFF valida sesión; la API valida identidad de la llamada y un contexto de usuario firmado/verificable, con audiencias y emisor controlados. Nunca convertir directamente headers enviados por navegador en roles.
- Firestore operacional es accesible solo mediante cuentas de servicio backend/pipelines; BigQuery es analítico, sin autoridad para conceder permisos.
- Los agentes ADK ejecutan consultas/contexto usando la autoridad del usuario delegada y puertos autorizados; nunca actúan como administradores por defecto.

## 2. Base existente vs extensiones

### Reutilizable de DataGob (existencia verificada en código)
`services/authz.py` define `viewer`, `data_owner`, `data_steward`, `data_architect`, `committee_member`, `executive`, `platform_admin`; incluye `PERMISSIONS_BY_ROLE`, `AuthContext`, `require_permission`, `permission_for_request`, modo `disabled` y modo `header`. `apps/web/src/app/api/_lib/identity.ts` incorpora modos `disabled/static/passthrough` y proxy de `X-ATLAS-USER`/`X-ATLAS-ROLES`. Estos mecanismos permiten pruebas de MVP y **no prueban autenticación real OIDC ni aislamiento de objetos**. No replicar modos permisivos en AYNIQ expuesto.

### Nuevas capacidades AYNIQ propuestas
- Rol global `auditor` de consulta auditada.
- Roles **contextuales de proyecto** `project_manager`, `team_member` y `project_sponsor` (el sponsor puede además tener rol global `executive`; no son equivalentes).
- Gestión persistente y versionada de membresías, otorgamientos y revocaciones; control de pertenencia en cada query/comando.
- Prohibición de autoaprobación de iniciativas y de autocierre de proyectos; doble control del flujo de cierre.
- Identidad Google OIDC real con sesiones y protección de CSRF.
- Auditoría de autorizaciones críticas y pruebas negativas.

## 3. Separación: rol global vs rol contextual

| Rol | Tipo | Ámbito base | Qué representa |
|---|---|---|---|
| `platform_admin` | Global | Proyecto GCP/aplicación AYNIQ, no permisos ilimitados de GCP | Operación y usuarios, con control especial en decisiones |
| `data_owner` | Global con scope de iniciativas | Sus iniciativas o unidades autorizadas | Solicitante |
| `data_steward` | Global con scope | Iniciativas asignadas | Gobierno de calidad |
| `data_architect` | Global con scope | Iniciativas asignadas | Arquitectura y políticas |
| `committee_member` | Global y asignación a comité | Casos designados | Decisión humana gobernada |
| `executive` | Global con alcance definido | Portafolio autorizado | Consulta y patrocinio |
| `viewer` | Global restringido | Recursos explícitamente autorizados | Lectura básica heredada |
| `auditor` | Global, nuevo | Ámbito de auditoría explícito | Evidencia de solo lectura |
| `project_manager` | **Membresía** | Uno o varios `project_id` concretos | Responsable de ejecución |
| `team_member` | **Membresía** | `project_id` concretos y tareas asignadas | Ejecución |
| `project_sponsor` | **Membresía** | `project_id` concretos | Aprueba cierre y cambios reservados |

**Decisión de diseño:** un rol global `executive` no otorga automáticamente capacidad de cerrar *todos* los proyectos; debe existir la atribución contextual `project_sponsor` o delegación formal registrada. `platform_admin` tiene privilegios operativos pero no puede saltar por defecto la separación de funciones para aprobar su propia iniciativa/proyecto.

## 4. Catálogo de permisos (nombres objetivo, NO endpoints ya existentes)

| Permiso | Acción |
|---|---|
| `initiative:create`, `initiative:read`, `initiative:update`, `initiative:submit` | Operaciones sobre propuesta |
| `initiative:evaluate`, `initiative:decide` | Validación y aprobación/rechazo humano |
| `project:create_from_initiative`, `project:create_direct` | Alta según origen |
| `project:read`, `project:update`, `project:plan`, `project:start` | Gestión del proyecto |
| `project:pause`, `project:resume`, `project:cancel` | Transiciones restringidas |
| `project:request_close`, `project:approve_close` | Dos actores distintos para cierre |
| `task:create`, `task:update_assigned`, `task:assign` | Trabajo y asignaciones |
| `milestone:manage`, `risk:manage`, `issue:manage` | Planificación y control |
| `portfolio:read`, `agent:read_context`, `agent:propose` | Consultas, reporting, asistencia IA |
| `user:read`, `role:grant`, `role:revoke`, `audit:read` | Administración y evidencia |

Los permisos heredados `demand:*` y `scoring:calculate` **no se renombran automáticamente**: SDD-14 fijará adaptadores y compatibilidad con rutas y permisos de DataGob.

## 5. Matriz de autorización funcional inicial

Leyenda: **P** permitido por rol *solo con scope + estado + validaciones*; **C** condicionado a asignación contextual explícita; **—** prohibido por defecto. Toda celda P/C requiere validación backend. Si hay conflicto de segregación, prevalece **DENY**.

| Acción | Data Owner | Steward/Arquitecto | Comité | Ejecutivo | PM proyecto | Miembro | Admin | Auditor |
|---|---|---|---|---|---|---|---|---|
| Crear iniciativa | P | — | — | — | — | — | P | — |
| Editar iniciativa propia en DRAFT | P | — | — | — | — | — | C | — |
| Evaluar iniciativa asignada | — | P | C | — | — | — | — | — |
| Decidir iniciativa en comité | — | — | C | — | — | — | — | — |
| Crear proyecto desde iniciativa aprobada | — | — | — | C | C | — | C | — |
| Crear proyecto directo (justificado) | — | — | — | C | C | — | C | — |
| Consultar proyecto | — | — | — | C | C | C | C | C |
| Editar planificación | — | — | — | — | C | — | C* | — |
| Actualizar tarea asignada | — | — | — | — | C | C | — | — |
| Registrar riesgos/incidencias | — | — | — | — | C | C* | — | — |
| Iniciar/pausar/reanudar | — | — | — | — | C | — | C* | — |
| Solicitar cierre | — | — | — | — | C | — | — | — |
| Aprobar cierre | — | — | — | C | — | — | — | — |
| Asignar/revocar roles | — | — | — | — | — | — | P** | — |
| Consultar auditoría | — | — | — | C | C | — | P | C |
| Consultar IA contextual | C | C | C | C | C | C | C | — |

**C\***: el miembro solo registra observaciones y riesgos propios, no cambios globales. **Admin\***: tareas técnicas de recuperación requieren delegación motivada y auditada, nunca facultad general de aprobación. **P\*\***: no puede autoelevar roles privilegiados ni conceder `platform_admin` sin procedimiento de doble control.

## 6. Reglas contextuales (ABAC) obligatorias

```text
ALLOW =
  identity_verified
  AND user.active
  AND token.not_expired
  AND permission_granted_by_server
  AND resource.scope_authorized
  AND resource.state_allows_operation
  AND role_assignment.active
  AND segregation_of_duties_ok
  AND (expected_revision_matches IF mutation)
```

- `initiative:read`: solicitante propio, revisor asignado, comité vinculado o ámbito explícito; nunca todos los Data Owners globalmente.
- `project:read`: membresía activa, sponsor asignado, admin de soporte con motivo registrado o ámbito de auditoría explícito.
- `task:update_assigned`: el integrante debe estar en membresía vigente y ser responsable de la tarea, salvo PM asignado.
- `project:approve_close`: proyecto en `CLOSURE_REVIEW`; actor con membresía `project_sponsor` activa; **actor distinto del solicitante de cierre**; decisión motivada y evidencia.
- `initiative:decide`: comité en caso asignado, estado válido y actor no solicitante de la iniciativa.
- `role:grant`: administrador activo, grant permitido por política; bloqueada autoelevación; doble autorización para funciones privilegiadas, sujeto a gate de diseño.
- `project:cancel`: en V1, reservado a sponsor contextual con motivo + notificación al PM; si el sponsor también creó el proyecto, exigir segundo autorizador en operaciones críticas según matriz final.
- Campos de perfil sensibles, trazas AgentOps y auditoría requieren redacción y scope; acceso solo lectura no implica poder consultar secretos o prompts.

## 7. Flujo de inicio de sesión, sesión y confianza

```mermaid
sequenceDiagram
  actor U as Usuario
  participant ID as Google OIDC
  participant WEB as Next.js BFF (atlas-ayniq-web)
  participant API as FastAPI privada (atlas-ayniq-api)
  participant DB as Firestore (usuarios y asignaciones)
  U->>WEB: Iniciar sesión
  WEB->>ID: Flujo OIDC Authorization Code + PKCE
  ID-->>WEB: Código de autorización
  WEB->>ID: Intercambiar código y verificar tokens
  WEB-->>U: Cookie sesión Secure / HttpOnly / SameSite
  U->>WEB: Operación con cookie + control CSRF
  WEB->>WEB: Verificar sesión y expiración
  WEB->>API: ID token de servicio para IAM + contexto usuario verificable
  API->>API: Verificar llamada de servicio y contexto usuario
  API->>DB: Resolver usuario, roles y scope vigentes
  DB-->>API: Asignaciones y membresías
  API->>API: Evaluar RBAC + ABAC + SoD
  API-->>WEB: Resultado permitido o denegado
  WEB-->>U: Respuesta sin datos ajenos
```

**Elección abierta de implementación:** Google Identity Platform vs proveedor Google OIDC directo con biblioteca de sesión backend. El mecanismo de contexto usuario BFF→API debe detallarse en SDD-14: usar aserción interna firmada, con `iss/aud/sub/iat/exp/jti`, TTL breve, claves gestionadas y validación por API; o equivalente con delegación autenticada. El token IAM de servicio **por sí solo no identifica al usuario final**. Debe evitarse usar un header arbitrario como identidad confiable.

Controles: rate limiting de login, CSRF en operaciones con cookie, protección XSS, validación issuer/audience/nonce/state, rotación de sesiones, revocación cuando se desactiva usuario, protección del refresh token, logout y expiración. API no debe exponer `/docs` ni OpenAPI público inadvertidamente en entornos no-demo.

## 8. Diseño de persistencia de identidad (modelo lógico, SDD-12 detalla físico)

```mermaid
erDiagram
 USER ||--o{ ROLE_ASSIGNMENT : "tiene"
 USER ||--o{ PROJECT_MEMBERSHIP : "participa"
 PROJECT ||--o{ PROJECT_MEMBERSHIP : "asigna"
 USER ||--o{ AUTH_AUDIT_EVENT : "produce"
 PROJECT ||--o{ AUTH_AUDIT_EVENT : "se refiere"
```

| Entidad lógica | Campos clave | Restricciones |
|---|---|---|
| `users` | `user_id` (OIDC subject), `status`, `display_name`, `created_at` | UID estable, no usar email como PK, no almacenar tokens |
| `role_assignments` | `assignment_id`, `user_id`, `role`, `scope_type`, `scope_id`, `valid_from/to`, `granted_by` | Unicidad de asignación vigente, revocación auditada |
| `project_memberships` | `membership_id`, `user_id`, `project_id`, `role`, `status`, `granted_by` | Separación por recurso y revocación |
| `audit_events` | `event_id`, `actor_id`, `resource_id`, `action`, `decision`, `reason`, `trace_id`, `occurred_at` | Append-only lógico; no secretos, payload filtrado |

El origen de verdad de roles es **Firestore de AYNIQ**, no claims editables del navegador. Cachés de permisos solo con TTL pequeño e invalidación/revocación. IAM administra acceso de service accounts a Firestore, no reglas de proyecto.

## 9. Puertos y casos de uso — DevPattern Hexagonal Slice

```text
features/identity/
  domain/
    actor.py, role.py, permission.py, authorization_policy.py
  application/
    verify_identity.py, authorize_action.py, manage_role_assignment.py
  ports/
    oidc_verifier.py, role_repository.py, membership_repository.py, audit_port.py
  adapters/
    inbound/http_auth.py, inbound/agent_context_guard.py
    outbound/google_oidc.py, outbound/firestore_roles.py, outbound/audit_logger.py
```

**Invariantes:** domain/app no importan `google.cloud`, FastAPI, ADK ni framework web. `AuthorizeAction` recibe actor verificado, acción, recurso, estado y contexto; devuelve `ALLOW/DENY` con razón interna y correlación. Un adapter HTTP decide respuesta externa sin filtrar detalles del recurso. Herramientas de agente pasan por el **mismo** caso de uso de autorización; no consultan Firestore directamente usando permiso elevado de runtime.

## 10. Flujos críticos de autorización

**Concluir iniciativa:** comité asignado → consulta evidencias → verificaciones de estado y no autoaprobación → decisión humana → operación transaccional → audit event. Rechazar intentos fuera de scope.

**Crear proyecto desde aprobación:** sponsor/PM con grant → verificar iniciativa aprobada y vínculo inexistente → crear proyecto `DRAFT` con idempotencia → asignar roles contextuales → auditar. No crear automáticamente tras aprobación.

**Actualizar tarea:** comprobar membresía activa, asignación de tarea, fase `IN_PROGRESS`, campos autorizados y revisión → persistir con evento.

**Aprobar cierre:** PM solicita → estado `CLOSURE_REVIEW` → sponsor distinto del solicitante verifica evidencias → aprueba/rechaza con motivo → evento auditable. No permitir uso de `platform_admin` como bypass de doble control.

**Administrar roles:** administrador propone → validación de política y eventualmente segundo aprobador para roles altos → registrar grant/revoke, vigencia y actor → invalidar permisos/cache → evento.

## 11. Contratos de autorización (objetivo, no API ya implementada)

**`VerifiedActor` interno:** `subject_id`, `session_id`, `identity_provider`, `authenticated_at`, `scopes`, `roles_resolved_at`, `correlation_id`.

**`AuthorizeCommand`:** `actor`, `action`, `resource_type`, `resource_id`, `resource_state`, `resource_owner_id`, `attributes`, `expected_revision`.

**Respuesta interna:** `allowed: bool`, `decision_code`, `policy_version`, `audit_correlation_id`. No revelar nombres de otros usuarios, existencia de recursos ajenos ni detalles secretos en respuesta 403/404.

**Semántica HTTP prevista:** 401 identidad ausente/inválida; 403 rol insuficiente para acción conocida; 404 recurso inexistente o no visible, política uniforme; 409 conflicto de versión/estado para actor autorizado; 422 datos inválidos. 429 cuotas si aplica. Documentación final en SDD-14.

## 12. Casos de prueba de seguridad y aceptación

| CA | Escenario | Resultado esperado |
|---|---|---|
| CA-SEC-01 | Sin token, token expirado, issuer/audience incorrectos | 401; sin escritura ni información sensible |
| CA-SEC-02 | Token IAM válido pero aserción de usuario falsa o ausente | 401/403; no elevar privilegios |
| CA-SEC-03 | Usuario A pide proyecto de usuario B sin membresía | 404 o 403 uniforme; cero campos del proyecto |
| CA-SEC-04 | Miembro edita tarea de otro sin permiso | 403/404; revisión sin cambios |
| CA-SEC-05 | PM intenta aprobar el cierre solicitado por sí mismo | 403; estado sigue `CLOSURE_REVIEW` |
| CA-SEC-06 | Autor de iniciativa se asigna comité y aprueba | DENY; no se persiste decisión |
| CA-SEC-07 | Agente intenta `role:grant` o `project:approve_close` | DENY; no mutación |
| CA-SEC-08 | Admin intenta autoasignarse rol privilegiado | DENY o flujo de doble control, nunca autoescalamiento unilateral |
| CA-SEC-09 | Rol revocado utiliza sesión aún válida | Permisos rechazados tras revocación; documentar latencia de propagación |
| CA-SEC-10 | Reintentos de alta vinculada a iniciativa | Un único proyecto/membership sin duplicados |
| CA-SEC-11 | Proyecto `CLOSED` recibe PATCH de tarea | 409/403; no mutación |
| CA-SEC-12 | Usuario intenta cambiar `roles` en JSON/header/cookie | No cambia autorización efectiva |
| CA-SEC-13 | Usuario recibe vista de cartera | Solo proyectos del scope; agregados sin fugas |
| CA-SEC-14 | Consulta de auditoría | Solo auditor/admin habilitado y datos minimizados |
| CA-SEC-15 | Usuario desactivado inicia nueva acción | 401/403 y evento de bloqueo sin información sensible |

**Pruebas BDD de referencia:**
```gherkin
Escenario: un miembro no puede cerrar proyecto
  Dado un proyecto en CLOSURE_REVIEW y un miembro asignado
  Cuando invoca la acción de aprobar cierre
  Entonces la API rechaza la petición
  Y el proyecto permanece en CLOSURE_REVIEW

Escenario: un actor no puede falsificar sus roles
  Dado un usuario autenticado únicamente como team_member
  Cuando envía un header X-ATLAS-ROLES con platform_admin
  Entonces la autorización se evalúa usando roles persistidos
  Y no se ejecuta ninguna operación administrativa

Escenario: el sponsor aprueba cierre sin conflicto
  Dado un proyecto en CLOSURE_REVIEW y un sponsor designado distinto al solicitante
  Cuando aprueba con fundamento y evidencia válidos
  Entonces se registra CLOSED
  Y existe evento de auditoría con actor, versión y correlación
```

## 13. Historias de implementación asociadas

| Historia | Alcance | Dependencias | Prioridad |
|---|---|---|---|
| AYN-003 | OIDC/session y validación de aserción BFF→API | Definir proveedor y configuración | P0 |
| AYN-004 | RBAC/ABAC + ownership de iniciativas/proyectos | Modelos de roles y Firestore | P0 |
| AYN-005 | Administración de asignaciones, revocación y auditoría | SDD-12 identidad | P0 |
| AYN-PM-001 | Membresía contextual sponsor/PM/equipo | SDD-12/14 | P0 |
| AYN-PM-002 | Permisos para tareas/hitos/riesgos/transiciones | SDD-10 y SDD-14 | P0 |
| AYN-PM-003 | Segregación de aprobación y cierre | Motor de estado SDD-14 | P0 |

**Definition of Done:** unit tests por política, integración con Firestore fakes, pruebas de negativos E2E, prueba de API privada y autorización por servicio, auditoría, SAST y revisión de permisos. Ninguna historia será "hecha" por documentarse aquí.

## 14. Riesgos y decisiones pendientes

| ID | Decisión | Propuesta | Quién ratifica |
|---|---|---|---|
| DEC-11-01 | Proveedor de identidad | Google OIDC / Identity Platform; elegir tras comprobar requisitos de sesión y costos | Responsable de arquitectura/seguridad |
| DEC-11-02 | Contexto usuario BFF→API | Aserción firmada corta + service identity, no headers arbitrarios | Arquitectura/seguridad |
| DEC-11-03 | Administración privilegiada | Doble aprobación para grants de `platform_admin`, emergencias con audit trail | Sponsor y seguridad |
| DEC-11-04 | Roles de proyecto | Membership por recurso, sin elevar todo usuario a PM global | Dueño de producto |
| DEC-11-05 | Cierre y cancelación | PM solicita, sponsor distinto aprueba; cancelación motivo y autoridad | Dueño de producto |
| DEC-11-06 | Alcance del auditor | Solo ámbitos designados y vistas redactadas | Seguridad |
| DEC-11-07 | Multi-tenancy | Proyecto piloto de una sola organización, con `scope_id`; producto multi-tenant comercial fuera de V1 | Producto/arquitectura |

**Riesgos:** revocación lenta por caché, service identity confundida con identidad humana, fuga al hacer búsquedas globales, escalamiento de privilegios al reutilizar `authz.py`, acceso total de cuentas de servicio y aprobación por agentes. Mitigar con controles negativos, IAM mínimo, políticas por recurso y code review.

## 15. Trazabilidad y próximos documentos
- Base: [SDD-10](SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md) (UC-AYN-01..09, BR-01..12, RF-AYN-01..10).
- Seguridad heredada: [DataGob authz.py](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/authz.py). Extensiones **no implementadas**.
- Infraestructura: [GCP Firestore BigQuery](../04-GCP-FIRESTORE-BIGQUERY.md), servicios `atlas-ayniq-web` / `atlas-ayniq-api`, región `us-central1`.
- **SDD-12** definirá estructura de `users`, `role_assignments`, `project_memberships`, transacciones, índices y reglas de acceso.
- **SDD-14** fijará autenticación/identidad de extremo a extremo, rutas de autorización, contratos y códigos de error, con tabla de compatibilidad DataGob.
- **SDD-15** expresará visibilidad por rol y flujos UI accesibles. La interfaz nunca reemplazará el guard de la API.

**Esta especificación sigue siendo propuesta de diseño y no constituye una evaluación técnica de controles ya desplegados.**
