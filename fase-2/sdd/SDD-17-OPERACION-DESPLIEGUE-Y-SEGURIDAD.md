# SDD-17 — AYNIQ V1: despliegue, operación, observabilidad y seguridad

| Campo | Valor |
|---|---|
| Versión / fecha | 0.1 · 2026-11-29 |
| Estado | **Especificación de operación, infraestructura NO desplegada ni probada** |
| Base | [SDD-11](SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md) · [SDD-12](SDD-12-MODELO-DATOS-FIRESTORE.md) · [SDD-13](SDD-13-BIGQUERY-ANALITICA-Y-AGENTOPS.md) · [SDD-14](SDD-14-CONTRATOS-API-EVENTOS-Y-ESTADOS.md) · [SDD-16](SDD-16-CONTRATOS-AGENTICOS-Y-GOBIERNO.md) · [SDD-19](SDD-19-MASTER-MESH-HARNESS-PROXI-FINOPS.md) |

## 1. Alcance operativo y decisión de entorno

Se diseña AYNIQ como una aplicación GCP con **Next.js BFF** (`atlas-ayniq-web`), **FastAPI privada** (`atlas-ayniq-api`), Firestore operacional y BigQuery analítico. La región **`us-central1`** se propone por alineamiento con DataGob; antes de aprovisionar validar región real del proyecto fuente, disponibilidad de Firestore, BigQuery, Vertex, latencia, residencia y cuota. El identificador **`ayniq-datagob-2026`** es sugerido y **no se ha verificado libre ni creado**. La base Firestore `ayniq-pilot` es nombre de diseño, no existente.

No confundir la arquitectura propuesta con un entorno desplegado. La referencia técnica se mantiene en `JuliusCordova/gestionportafolio_upn`, rama `fase-2`. Los desarrollos deben pasar por PR y jamás usarse para alterar `portafoliodatagob` fuente sin autorización específica.

## 2. Componentes y matriz de conectividad

```mermaid
flowchart LR
 USER["Browser"] --> WEB["Cloud Run · atlas-ayniq-web"]
 WEB -->|"IAM servicio + identidad usuario verificada"| API["Cloud Run privado · atlas-ayniq-api"]
 API --> FS[("Firestore · ayniq-pilot")]
 API --> GCS["Cloud Storage · evidencias autorizadas"]
 API --> VTX["Vertex AI Gemini · controlado"]
 API --> PB["Outbox Firestore"]
 PB --> DIS["Dispatcher / scheduler opcional"]
 DIS --> BQ[("BigQuery · datasets AYNIQ")]
 API --> LOG["Cloud Logging / Monitoring + trace"]
 WEB --> LOG
 DIS --> LOG
```

| Componente | Regla de exposición | Identidad mínima |
|---|---|---|
| `atlas-ayniq-web` | Ingreso externo con TLS, cookies seguras, CSRF y sesión real | service account `sa-ayniq-web` solo invoke API y recursos propios |
| `atlas-ayniq-api` | **Sin acceso público anónimo**, `run.invoker` explícito; autenticación de usuario final separada de identidad IAM del BFF | `sa-ayniq-api`: Firestore dataset designado, Vertex según necesidad, GCS minimizado, no admin global |
| Firestore `ayniq-pilot` | SDK solo backend, sin acceso directo cliente | IAM por identidad de API, aislamiento de DB |
| BigQuery | Servicio/integración backend; dashboards filtrados en API | `sa-ayniq-analytics` con vistas/datasets mínimos |
| Outbox dispatcher | Ingreso interno/autorizado; identidad separada | `sa-ayniq-dispatcher` con lectura de outbox y escritura analítica limitada |
| GCS evidencia | Sin objetos públicos ni URLs permanentes | Identidad/ACL del caso de uso y retención por política |

Los nombres de cuentas son **candidatos**. Cloud Run IAM protege invocación de servicio; **no acredita usuario final**. Se requiere una aserción de identidad humana verificable de extremo a extremo, con scopes y membresías del SDD-11.

## 3. Entornos y configuración

Entornos `local`, `test`, `staging` y `production` como objetivo; no desplegar los cuatro antes de justificar costo. Recomendación de MVP: **local con mocks/Firestore Emulator** y **staging GCP aislado**. Producción requiere gate y revisión independiente.

Variables conceptuales (nombres a ratificar por implementación): `AYNIQ_ENV`, `GCP_PROJECT_ID`, `GCP_REGION`, `FIRESTORE_DATABASE_ID`, `MODEL_POLICY_REF`, `PROXI_MODE=shadow|enforcing`, `AGENTOPS_ENABLED`, `ALLOWED_WEB_ORIGINS`, `AUDIT_POLICY_VERSION`. Cualquier `PROXI_MODE=enforcing` requiere evidencia de test y aprobación; no inferir que está funcionando por la variable configurada.

Secretos: Secret Manager y service identity, nunca `.env` real en Git, JSON keys ni credenciales personales compartidas. Configurar versionado y rotación según política del entorno; forzar backend fail-closed si falta identity provider o política. **Nunca** poner `ATLAS_AUTH_MODE=disabled/header` en un endpoint expuesto.

## 4. Pipeline y release gates

```mermaid
flowchart LR
 PR["PR + code review"] --> SEC["Lint / SAST / secrets / deps"]
 SEC --> UNIT["Unit + contracts + RBAC negatives"]
 UNIT --> EMU["Firestore emulator / concurrency"]
 EMU --> INT["Staging integration / ADK mocks"]
 INT --> EVAL["Agent evals + privacy + cost"]
 EVAL --> APPROVE{"Aprobación gate"}
 APPROVE -->|PASS| REL["Release revision Cloud Run"]
 APPROVE -->|FAIL| FIX["Corregir; no promover"]
 REL --> SMOKE["Smoke + auth negative + rollback check"]
```

| Gate | Evidencia mínima | Bloqueo |
|---|---|---|
| OP-01 Baseline | SHA exacto DataGob, entrypoint FastAPI real, requirements/lock, OpenAPI runtime comparado con YAML | Sin SHA/runtime, AYN-001 no completo |
| OP-02 Build | API y web builds reproducibles, unit tests y lint; SBOM/deps auditadas según herramientas disponibles | No promover si fallan |
| OP-03 Auth | OIDC issuer/aud/exp, service IAM, scopes, revocación, CSRF, cookies y negativas 401/403/404 | No exposición de API |
| OP-04 Data | Named Firestore aislada, índices y pruebas de concurrencia/idempotencia/outbox | No writes reales |
| OP-05 Agent | Contratos y tool allowlists, límites A0/A1, sandbox, QA inyección y evals | No agentes como aprobados |
| OP-06 FinOps | Routing medido, PROXI shadow explícito, showback diferenciado, alertas/quota | No enforcement no ensayado |
| OP-07 Release | Smoke /health, /auth, /projects scoped, observabilidad, canary/rollback probado | No declarar producción |

**No hay pruebas ejecutadas ni PASSES registrados.** Este SDD establece condiciones de entrada/salida. Promoción a producción requiere aprobación explícita y comparación con el código desplegado.

## 5. Monitoreo y SLOs: definición preliminar

Indicadores obligatorios: tasa de errores 4xx/5xx separada por causa, disponibilidad de API/ingreso, latencia p50/p95/p99, fallas Firestore, latencia y error de Gemini, profundidad/fan-out del Harness, decisiones PROXI ALLOW/DENY/shadow, tokens observados, attributed/billed/unattributed, estado del outbox, retraso de BQ y discrepancias DQ. Correlación `correlation_id`, `trace_id`, `run_id`, `project_id` se aplica con scopes y seudonimización cuando corresponda.

No fijar SLO numérico ni alertas arbitrarias como aprobado: medir baseline y ratificar `target`, `window`, `owner`, `severity` y `escalation` antes del primer release. `/health` y `/ready` deben mapearse al entrypoint real (no inventar un ready endpoint publicado). Los monitors deben distinguir operación real de valores mock.

## 6. Runbooks mínimos

| Incidente | Detección | Contención segura | Recuperación / evidencia |
|---|---|---|---|
| OAuth/OIDC caído | login/401 anómalos | negar nuevas sesiones y acciones protegidas | corregir IdP, ejecutar negativas, conservar auditoría |
| API privada sin invocación | 403 IAM en BFF | no abrir API anónimamente | revisar invoker/service identity |
| Firestore degradado | timeouts/5xx | detener mutaciones y preservar idempotencia | reconectar, verificar outbox y conciliación |
| Outbox atrasado | age/attempts crecientes | no inventar cifras en dashboard | reintentos DLQ/replay deduplicado y reconciliation |
| Gemini no disponible | 502/503, fallas AgentRun | degradar a operaciones manuales autorizadas | test de modelo/fallback **aprobado** y trace |
| Prompt injection / tool misuse | hallazgo eval/guard | bloquear agent/tool, mantener core manual | incident ID, revisión de policies y regeneración eval |
| Cuota/costo anómalo | budget telemetry | corte PROXI **solo si enforcement probado**; si no alertar y acción operativa | conciliación y política versionada |
| Exposición cruzada de proyectos | prueba/alerta ABAC | bloquear endpoint/revocar grant | análisis audit scope, remediación y pruebas |
| Error release | smoke falla | rollback a revisión anterior validada | SHA, cloud run revision y pruebas posteriores |

## 7. Seguridad de datos y retención

Clasificar entradas y referencias según políticas; minimización de logs, nunca registrar JWT, credenciales, Business Cases íntegros ni prompts/respuestas completos por defecto; consultar `atlas.agentops.v1@1.1.0` y SDD-13. El gobierno debe definir retención/TTL por categoría: sesiones ADK, agent traces, auditoría legal, datos de prueba, objetos GCS y facturas; no fijar TTL sin validar finalidad y legislación aplicable.

Firestore operativo es fuente del estado; BigQuery es analítica derivada y **no autoriza** cambios. Backup/restore solo se declara listo después de restauración ensayada en entorno aislado. Auditoría es append-only lógico, con medidas IAM y export protegido si se requiere resistencia a alteraciones.

## 8. FinOps y política de presupuesto

Métricas por proyecto `project_id` y actividad: tokens de modelo, herramientas, overhead distribuido y revisión humana solo cuando exista costo/hora registrado. PROXI compara `cost_budget` o presupuesto del proyecto contra gasto observado/estimado; un presupuesto GCP no es bloqueo de gasto por sí solo. La separación `billed` / `attributed` / `unattributed` es obligatoria. **No generar costos $0 por falta de métricas**. Presupuesto, límite duro, soft y thresholds se acuerdan tras medir.

## 9. Contratos de infraestructura y CI como código

Objetivos de repositorio (nombres sugeridos, no existentes): `infra/terraform`, `.github/workflows/ayniq-api-ci.yml`, `docs/runbooks`, `docs/qa`, scripts de smoke con identidad service-account de test. Recursos mínimos: Cloud Run private API, Firestore named DB, service accounts IAM, Secret Manager, Cloud Logging, datasets BQ y GCS si hay evidencias reales. **No crear proyecto GCP ni cambiar billing por el SDD**.

## 10. Plan de QA operacional

| ID | Prueba esperada | Evidencia |
|---|---|---|
| CA-OPS-01 | Sin IAM invoker en API, acceso denegado | HTTP 403 y config IAM |
| CA-OPS-02 | BFF invoker correcto pero usuario final inválido | 401/403, no información |
| CA-OPS-03 | `ATLAS_AUTH_MODE=disabled` en ambiente expuesto | gate CI/deploy falla |
| CA-OPS-04 | Rotación o revocación de secretos/roles | no accesos tras revocación |
| CA-OPS-05 | Caída de Firestore en operación crítica | sin persistencia parcial; error útil |
| CA-OPS-06 | Reproceso outbox/rollback | no duplicado lógico en BQ |
| CA-OPS-07 | Cloud Run nueva revisión falla smoke | rollback verificable |
| CA-OPS-08 | Logs y trazas | sin tokens, prompts íntegros ni datos de otro proyecto |
| CA-OPS-09 | Dato AgentOps sin tokens observados | dashboard muestra no disponible |
| CA-OPS-10 | PROXI modo sombra | decision registrada, enforcement no afirmado |
| CA-OPS-11 | Restore Firestore en aislamiento | datos íntegros, referencia de prueba |
| CA-OPS-12 | Presupuesto Cloud Billing alcanzado | alerta, no afirmar hard stop automático |

**Todos pendientes** hasta implementación y ejecución con evidencias.

## 11. Dependencias bloqueantes antes de cierre productivo

- [ ] AYN-001: congelar SHA exacto y runtime OpenAPI de DataGob.
- [ ] Aprobar configuración de identidad humana, sesión BFF y protección privada de API.
- [ ] Ratificar región/ID de proyecto, cuotas, IAM, Firestore named database y facturación.
- [ ] Cerrar semántica `ProjectInitiationAuthorization` y roles autorizadores del SDD-14.
- [ ] Resolver contratos de Agent Contracts/PROXI antes de asignar autonomía mayor a A1.
- [ ] Ejecutar QA y registrar evidencia, sin declaración ficticia de servicios operativos.

**Salida:** esta especificación completa el diseño operacional para un primer prototipo, **no acredita aptitud de producción**.
