# AYNIQ — Fase 2: diseño de GCP, Firestore y BigQuery
**Estado:** diseño objetivo; no se ha creado proyecto ni servicios GCP. **Fecha:** 2026-11-29. **Decisión de región:** usar la misma que figura en configuración y evidencia de DataGob original: `us-central1` (Iowa). No verificado todavía contra despliegue GCP en vivo.

## 1. Naming y proyecto
- Nombre visible: **AYNIQ — AI Governance Platform**
- Project ID propuesto: `ayniq-datagob-2026` (**disponibilidad global pendiente de comprobación**); fallback: `ayniq-governance-2026` si está libre.
- Región objetivo: **`us-central1` (Iowa, Estados Unidos)**, igual que la configuración/evidencia registrada del ATLAS DataGob original. Cloud Run, Firestore Native y datasets BigQuery se diseñan en esa región; verificar requisitos de residencia, disponibilidad exacta de Vertex AI/Gemini y precios antes de aprovisionar.
- Entorno: `pilot`, segregado del proyecto original ATLAS DataGob y de SmartRoute.
- Cloud Run web: `atlas-ayniq-web`. Cloud Run API: `atlas-ayniq-api`. Pipeline propuesto: `atlas-ayniq-events`.
- Firestore Native DB: `ayniq-pilot`; no usar ninguna colección de producción del piloto original.
- BigQuery datasets: `ayniq_raw`, `ayniq_core`, `ayniq_mart`, `ayniq_agentops`, `ayniq_audit` en la región elegida.

## 2. Vista de arquitectura
```mermaid
flowchart TB
  U[Usuarios] --> AUTH[Google OIDC]
  U --> WEB[Cloud Run: atlas-ayniq-web / Next.js]
  WEB -->|token servicio verificado| API[Cloud Run PRIVADO: atlas-ayniq-api / FastAPI]
  API --> RBAC[OIDC, RBAC, ABAC, ownership, auditing]
  RBAC --> UC[Hexagonal Slice: application + domain]
  UC --> FS[(Firestore Native / ayniq-pilot)]
  UC --> ADK[ADK + Vertex AI Gemini]
  UC --> CATALOG[Catalogos y modelos versionados]
  FS -->|eventos asíncronos| EVENTS[Eventarc + Cloud Run: atlas-ayniq-events]
  EVENTS --> RAW[(BQ ayniq_raw)]
  RAW --> CORE[(BQ ayniq_core)]
  CORE --> MART[(BQ ayniq_mart)]
  API --> OPS[(BQ ayniq_agentops)]
  RBAC --> AUD[(BQ ayniq_audit)]
```

**Restricción:** no hacer consultas transaccionales de negocio a BigQuery ni tratar BigQuery como sistema de registro de autorizaciones. Dashboards operativos consultan Firestore a través de API; analítica histórica, BigQuery.

## 3. Modelo Firestore, colecciones iniciales
| Colección | ID sugerido | Atributos principales | Reglas |
|---|---|---|---|
| `users` | UID de proveedor | identity_subject, email, display_name, status, created_at | No almacenar tokens; alta administrativa |
| `role_assignments` | UUID | user_id, role, scope, valid_from, valid_to, granted_by | Solo admin; registrar toda modificación |
| `demands` | demand_id | owner_user_id, title, status, current_stage, revision, created_at, updated_at | Backend enforcement RBAC/ownership |
| `business_cases` | case_id | demand_id, requester, version, readiness_state, confirmed_at | Confirmación humana e idempotencia |
| `committee_decisions` | UUID | demand_id, decision, actor, role, rationale, occurred_at | Inmutabilidad lógica y autorización |
| `agent_sessions` | session_id | user_id, state_ref, status, updated_at, expires_at | Definir TTL; nunca registrar secretos |
| `audit_events` | event_id | actor, resource_type, resource_id, action, outcome, occurred_at, correlation_id | Append-only de aplicación; replicar para analítica |

Campos son **propuesta**, no el esquema real confirmado del backend. Antes de implementar, realizar mapping contra `data/canonical/data_dictionary.json` y `services/demand_lifecycle.py` de DataGob. Evitar duplicar estado/autoridad entre `demands` y `business_cases`. Para Firebase web, no exponer Firestore directamente como bypass del backend; si se usa SDK cliente, definir reglas además de IAM.

### Índices y consistencia
- Definir índices compuestos según filtros reales (`owner_user_id + status + updated_at`, `status + updated_at`, `demand_id + occurred_at`).
- Actualizaciones de demanda con transacción, `revision` optimista e idempotency key en comandos.
- No usar sin control `FirestoreDemandRepository.replace_all`: puede eliminar documentos no incluidos.
- Versionar esquema y migraciones; separar fixtures sintéticos de operaciones reales.
- Firestore no reemplaza archivo de evidencia inmutable; GCS puede incorporarse para artefactos/documentos.

## 4. BigQuery — capas y esquema
| Dataset | Tablas/vistas objetivo | Granularidad |
|---|---|---|
| `ayniq_raw` | `firestore_change_events`, `agent_events_raw` | Evento / versión fuente, con deduplicación |
| `ayniq_core` | `dim_demand`, `fact_demand_state_change`, `fact_committee_decision` | Demanda y evento consolidado |
| `ayniq_mart` | `portfolio_daily`, `committee_cycle_times`, `governance_coverage` | Snapshot diario / métrica |
| `ayniq_agentops` | `agent_runs`, `model_invocations`, `tool_calls` | Ejecución, llamada a modelo/herramienta |
| `ayniq_audit` | `access_events`, `change_events` | Evidencia controlada y acceso |

- Particionar fact/event tables por `DATE(occurred_at)`; clusterizar por `demand_id`, `actor_id` o `agent_system_id` según consultas reales.
- Guardar `event_id`, `schema_version`, `source_commit`, `ingested_at` y `correlation_id` en pipelines, evitando PII innecesaria.
- Fact tables append-only; las vistas de estado actual aplican deduplicación y orden de versiones.
- Agregar políticas de retención, TTL, control de consultas y exclusión de payloads sensibles.
- AgentOps: adaptar contratos fuente `data/agent_governance/agentops_contract_v1.json` y `bigquery_schema_v1.sql`, no inventar señales de tokens ni costos que no produzca la instrumentación.

## 5. Ingestión de Firestore a BigQuery
**Decisión inicial:** Eventarc para eventos de Firestore, consumidor Cloud Run `atlas-ayniq-events`, normalización y carga controlada a BigQuery (opción inicial, pendiente PoC). Diseñar para al-menos-una-vez, deduplicar con event ID + versión, reconciliar con snapshots periódicos y DLQ/reintentos. Verificar compatibilidad de eventos con base de datos nombrada y región antes de desplegar.
**Alternativa evaluable:** extensión Stream Firestore to BigQuery / kit de migración; revisar estado de soporte y planes de mantenimiento antes de instalar. No presentar Firestore y BigQuery como sincronización nativa sin pipeline.

## 6. IAM y autenticación
- Usuario inicia sesión con Google OIDC; BFF valida sesión. `atlas-ayniq-api` no público, requiere identidad servicio a servicio verificada.
- Roles de aplicación: `platform_admin`, `data_owner`, `data_steward`, `data_architect`, `committee_member`, `executive`, `auditor` (nuevo) y posible `viewer` técnico.
- Asignación de roles almacenada en Firestore, resuelta por API; negar por defecto y evaluar ownership/recurso; no aceptar roles enviados por navegador.
- Service accounts propuestas: `ayniq-web-sa` (invoke API), `ayniq-api-sa` (Firestore/Vertex/acceso catálogos), `ayniq-events-sa` (fuente de eventos y BigQuery); nombres IAM exactos y permisos se definirán al aprovisionar.
- Secret Manager; evitar llaves JSON de SA. IAM mínimo, Audit Logs, alertas y revisión de permisos.
- Deshabilitar auth de demo `disabled/static` del código fuente en servicios públicos o internos, con verificación negativa 401/403.

## 7. Gobierno del costo
- Presupuesto sugerido **US$25/mes** para prueba controlada, con alertas 50%, 80%, 100%; **no** es estimación de gasto ni tope automático.
- Cloud Run min-instances 0, limits CPU/mem, escala y concurrencia según resultados; BigQuery dataset expiración de staging y controles de bytes procesados; Firestore límite de tamaño de documentos y lecturas costosas; Vertex token caps y cuotas de pruebas.
- Requiere estimación detallada por número de sesiones, demandas, llamadas ADK/Gemini, lecturas Firestore y consultas BigQuery.
- Costos regionales deben validarse con la calculadora oficial antes del despliegue.

## 8. Gates de despliegue
1. Confirmar Project ID disponible y facturación/autorización de creación.
2. Confirmar residencia y disponibilidad regional de cada API/modelo.
3. Proyecto separado con APIs habilitadas e IAM restringido.
4. Pruebas backend/roles: ID token inválido, expirado, suplantación header, cross-owner, auditor read-only, acciones administrativas.
5. Firestore: operaciones CRUD y aislamiento del original; concurrent writes y resiliencia ante fallos.
6. BigQuery: eventos correctos, deduplicación, conciliación con Firestore, PII/retención, costo de consultas.
7. Web y API Cloud Run: `/health`, invocation auth, smoke E2E y rollback.
8. Evidencias de CI, commit y gasto observado antes de afirmar despliegue completado.

## 9. Evidencia de selección de región
- [DataGob: variables de despliegue de Cloud Run](https://github.com/JuliusCordova/portafoliodatagob/blob/main/docs/deployment/cloud-run.env.example) contiene `ATLAS_GCP_REGION="us-central1"`.
- [DataGob: evidencia Feature 54](https://github.com/JuliusCordova/portafoliodatagob/blob/main/docs/deployment/evidence/FEATURE_54_CHECKPOINT_2026-08-18.md) registra `Region: us-central1`.
- Esta evidencia es documental en GitHub, no una consulta actual a la infraestructura GCP.

## 10. Referencias
- [Project ID / Google Cloud](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects)
- [Cloud Run locations](https://docs.cloud.google.com/run/docs/locations)
- [Firestore Native locations](https://docs.cloud.google.com/firestore/native/docs/locations)
- [BigQuery locations](https://docs.cloud.google.com/bigquery/docs/locations)
- [Firestore BigQuery extension / migration](https://firebase.google.com/docs/extensions/users/migrate-self-created)
- [Google Cloud service account security](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts)
- [DataGob — persistence config](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/persistence_config.py)
- [DataGob — data model](https://github.com/JuliusCordova/portafoliodatagob/tree/main/data/canonical)
- [DevPattern](https://github.com/JuliusCordova/DevPattern)
