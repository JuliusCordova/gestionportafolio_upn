# AYNIQ — Inventario y matriz de reutilización

**Naturaleza de la evidencia:** módulos y rutas **presentes en el código fuente** de `portafoliodatagob/main` al examinar el repositorio. Existencia en código no equivale a prueba de producción o disponibilidad en un despliegue.

| Capacidad | Fuente verificada en DataGob | Tratamiento AYNIQ | Verificación pendiente |
|---|---|---|---|
| Entrada conversacional ADK | `agents/agent.py`, `services/adk_intake_runtime.py`, `api/feature54_app.py` | Reusar runtime y agente; adaptar presentación | Sesión, errores y Gemini con credenciales de AYNIQ |
| Extracción de hechos / caso de negocio | `agents/business_fact_extractor_agent.py`, `services/business_case_document.py`, `services/business_case_registration.py` | Reusar y exponer vía nueva UI | Documento DOCX, confirmación e idempotencia |
| Clasificación/validación | `services/classifier.py`, `services/policy_architecture_validation.py`, `services/architecture_compliance.py` | Reusar reglas; no depositarlas en prompts/UI | Casos favorables, brechas, revisión humana |
| Demanda/backlog/ciclo de vida | `services/demand_backlog.py`, `services/demand_lifecycle.py` | Reusar lógica, exponer lista/detalle/edición | Transiciones, ownership, concurrencia |
| Scoring/finanzas | `services/scoring.py`, `services/financial_scoring.py` | Reusar cálculo determinista | Pruebas de regresión de prioridades y métricas |
| Comité y gobierno | `services/operative_committee.py`, `services/governance_completion_guard.py` | Reusar y agregar permisos de aprobación | Decisiones solo de roles autorizados |
| Políticas y metadata | `services/governance_catalog.py`, `services/canonical_catalog.py`, `data/canonical/*`, `data/governance/*` | Reusar catálogos/versiones | Origen, carga y acceso a catálogos |
| Persistencia | `services/demand_repository.py`, `services/persistence_config.py` | Reusar contrato y adaptador Firestore **con aislamiento** | Base/colección separada, IAM, concurrencia |
| Observabilidad | `agentops/adk_telemetry.py`, `services/agentops_read_model.py` | Reusar con identidad de sistema/ambiente diferenciada | Telemetría activa, permisos y datos sin PII |
| Roles/permisos | `services/authz.py` | Reusar matriz de permisos, **sustituir confianza en headers** | Identidad OIDC real, deny-by-default, auditoría |
| BFF y contratos | `apps/web/src/app/api/*`, `docs/api/openapi.yaml` | Reusar patrón de proxy, no copiar cabeceras sin validar | Contract tests y propagación segura |
| Despliegue | `scripts/cloud_run/deploy_api.sh`, `deploy_web.sh` | Derivar scripts con nombres AYNIQ | Build, smoke test y rollback sin tocar DataGob |
| UI actual | `apps/web/src/app/*` | Reusar tipos/flujos útiles; rediseñar componentes visuales | Responsive, accesibilidad, navegabilidad |

## Estrategia de migración
1. Fijar una versión SHA del código fuente DataGob antes de copiar o derivar.
2. Reusar módulos con su licencia y atribuciones aplicables; no compartir por defecto configuración de producción.
3. Mantener pruebas de regresión del backend; generar adaptadores que respeten el contrato OpenAPI 0.8.0.
4. Aplicar Hexagonal Slice de forma progresiva: `domain` no depende de SDK, API ni agentes; `application` orquesta; `adapters` traducen HTTP, ADK, Firestore, Vertex.
5. No declarar porcentajes de funcionalidad reutilizada sin pruebas comparativas. Esta es una valoración cualitativa.

## Contratos API existentes útiles
`GET /health`; `POST /intake/conversation`; `POST /intake/business-case/document`; `POST /intake/business-case/register`; `GET /demands/backlog`; `GET /demands/{demand_id}`; `PATCH /demands/{demand_id}`; `GET /agent-governance/overview`. Revisar el contrato y permisos de cada endpoint antes de integrarlo.

**Importante:** `api/main.py` se identifica como API 0.7.0, mientras que la extensión `api/feature54_app.py` eleva la versión a 0.8.0. Se debe comprobar el punto de entrada del contenedor y el OpenAPI efectivo antes de afirmar que todos los endpoints estarán disponibles.
