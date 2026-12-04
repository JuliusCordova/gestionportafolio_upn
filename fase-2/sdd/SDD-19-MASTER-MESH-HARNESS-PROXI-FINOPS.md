# SDD-19 — AYNIQ: Master Mesh, Agent Harness, PROXI, routing y costo por proyecto

| Campo | Valor |
|---|---|
| Versión | 0.1 · extensión arquitectónica propuesta |
| Fecha | 2026-11-29 |
| Estado | **Diseño derivado de referencia y adaptado a AYNIQ; no implementado ni desplegado** |
| Baseline | [SDD-16 Agent Contracts](SDD-16-CONTRATOS-AGENTICOS-Y-GOBIERNO.md), [SDD-13 BigQuery](SDD-13-BIGQUERY-ANALITICA-Y-AGENTOPS.md), [SDD-14 API](SDD-14-CONTRATOS-API-EVENTOS-Y-ESTADOS.md) |
| Referencia principal | `Kyndryl_Arquitectura_Agentica_Referencia_v6.pptx`, octubre 2026 · v6.0 |

## 1. Qué dice la fuente y qué proponemos para Ayniq

La referencia v6 define **siete planos** (experiencia, ejecución agéntica, conocimiento/acción, gobierno de IA, seguridad/políticas, AgentOps/confianza y Factory/ciclo de vida), con **PROXI como Decision & Control Plane**. En las láminas **14–16** aclara que PROXI **no es un model proxy ni un segundo orquestador**. En láminas **19–23** el Master decide **quién colabora**, mientras PROXI decide **qué está permitido, la ruta/modelo y el presupuesto**; la ejecución/enforcement sucede en harness/gateway/identidad. Lámina **20**: “harness ejecuta el Master Mesh”. Láminas **48–52**: monitor común, costo por consulta y costo por resultado confiable, tokens, normalización monetaria, crédito agéntico, showback antes de chargeback. Láminas **31 y 40–42**: autonomía A0–A4, gates G0–G5 y escalera PoC→MVP→Producción.

**Aplicación propuesta:** reutilizar el orquestador/los especialistas de DataGob y añadir una capa delgada de Harness + PROXI en **modo sombra** al inicio. No crear cuatro microservicios ni introducir un producto comercial de routing antes de validar necesidades. La decisión de modelo queda sujeta a disponibilidad/costo/políticas reales de Vertex AI. El proyecto permanece en GCP `ayniq-datagob-2026` propuesto, `us-central1`, con `atlas-ayniq-api` privado.

## 2. Arquitectura objetivo y fronteras

```mermaid
flowchart TD
 U["Usuario · Ayniq Web"] --> API["FastAPI privada · OIDC + RBAC/ABAC"]
 API --> PX["PROXI · policy + decision log"]
 PX --> HM["Agent Harness / Master Mesh"]
 HM --> REG["Registro Agent Contracts + capabilities"]
 HM --> DG["Intake ADK DataGob y especialistas existentes"]
 HM --> PM["Planning / Status / Risk assistants propuestos"]
 HM --> MR["Model Router / Gateway"]
 MR --> VM["Modelos autorizados en Vertex AI"]
 DG --> TOOL["Tool adapters con políticas"]
 PM --> TOOL
 TOOL --> GUARD["AuthorizeAction + límites del contrato"]
 GUARD --> FS[("Firestore · proyectos / sesión")]
 GUARD --> BQ[("BigQuery · métricas autorizadas")]
 PX --> LED["Cost policy · ledger / reservas"]
 MR --> OPS["AgentOps + Usage"]
 HM --> OPS
 OPS --> CB["Atribución monetaria por proyecto"]
 CB --> LED
 CB --> MART[("BigQuery marts · FinOps")]
```

### Responsabilidad única por componente

| Bloque | Decide/hace | No debe hacer |
|---|---|---|
| **Master Mesh** | Intención, descomposición, selección de especialistas autorizados y síntesis con evidencias | No autoriza permisos ni gasta sin política, no contiene lógica de dominios |
| **Harness** | Estado del workflow, runtime ADK, límites de profundidad/fan-out, timeouts, cancelación, recuperación, propagación de trace | No concede nuevos privilegios |
| **PROXI** | Decision plane: identity/contract, policy/riesgo, capability, conocimiento, clase de modelo, herramientas/HITL, assurance; registra `route_decision` | No sustituye Agent Runner, IAM, API Gateway o servicios de dominio |
| **Model Router / Gateway** | Aplica elección de modelo y cuotas permitidas, registra consumo real, gestiona fallback preaprobado | No decide autónomamente conceder acceso ni saltar PROXI |
| **Tool Guard / API** | Autoriza cada operación de lectura sobre recurso, aplica límites y controles del dominio | No confía en scopes/autorizaciones inventados por la respuesta LLM |
| **AgentOps / Ledger** | Observa recursos consumidos, atribuye y concilia costos; showback por proyecto/agente | No equipara estimaciones con facturación ni autoriza compras |

**Distinción esencial:** el `model proxy` puede ser una implementación detrás de AI Gateway; **PROXI no equivale a proxy de modelos**. Puede materializarse inicialmente como librería/servicio del backend con políticas versionadas.

## 2.1. Master Mesh como capacidad transversal reutilizable (decisión de diseño)

**Decisión:** Master Mesh es una capacidad **compartida y agnóstica del dominio de gestión de proyectos**, igual que PROXI, pero con una responsabilidad diferente. No se denomina «Master Mesa». AYNIQ es el primer consumidor, no el propietario exclusivo de la capacidad.

- **Master Mesh:** descubre capacidades versionadas, arma planes de delegación, invoca agentes de dominio con límites de profundidad y fan-out, y consolida respuestas con evidencia y abstenciones.
- **Harness:** provee el entorno de ejecución, contexto verificable, sesiones, deadlines, cancelación, trazabilidad y fallbacks autorizados.
- **PROXI:** evalúa políticas y presupuestos antes/durante/después, y registra decisiones. Ninguna decisión de orquestación de Master Mesh eleva permisos.
- **Límite de dominios:** los agentes de DataGob y AYNIQ mantienen sus reglas, datos, owners y permisos; Master Mesh no entra directamente a Firestore de cada dominio.
- **Interoperabilidad:** registro de capabilities y contratos desde el MVP; ADK para subagentes internos. A2A únicamente si hay fronteras reales entre plataformas/agentes, no por defecto.
- **Entrega:** implementar inicialmente como módulos/puertos de arquitectura Hexagonal Slice dentro del backend piloto; extraer a servicio compartido solo si evals, cargas, gobernanza o reutilización real justifican la separación.
- **API conceptual:** `ResolveCapabilities(intent, actor_scope)`, `PlanDelegation(capabilities, limits)`, `InvokeGovernedAgent(agent_ref, context)`, `AggregateEvidence(results)`; rutas concretas pendientes SDD-14 y no implican endpoints existentes.
- **Contrato obligatorio:** cada invocación contiene `trace_id`, `run_id`, `agent_contract_version`, `actor_context_ref`, `resource_scope`, `policy_version` y límites de costo/tiempo. PROXI valida cada salto; no confiar en claims de un agente delegado.
- **Reutilización futura:** otros productos podrán integrar Master Mesh mediante adaptadores, sin copiar agentes DataGob ni modificar las APIs originales.

## 3. Master Mesh y Harness: despliegue incremental

**MVP fase 1:** `atlas_intake_orchestrator` y especialistas DataGob ya definidos en código funcionan como núcleo de intake; adaptarlos con `HarnessContext` tipado: `trace_id`, `run_id`, `session_id`, `actor_context_ref`, `project_id?`, `initiative_id?`, `agent_contract_version`, `policy_version`, `budget_context_ref`, `max_hops`, `deadline_at`. No solicitar a usuario elegir agente.

**Nuevos asistentes de proyectos:** Planning, Status y Risk se incorporan por capability contract y se evalúan antes de uso. Si un único dominio/respuesta determinista resuelve la pregunta, NO introducir A2A, nueva nube ni múltiples llamadas. Master Mesh puede delegar especialistas internos por ADK; A2A solo cuando existan agentes con fronteras de dominio/runtime reales y Agent Cards autorizadas.

**Harness por invocation:** scope de identidad, session durable, ejecución bounded, reintentos idempotentes para consultas, políticas fail-closed, circuit breaker, cancellation. Los agentes y herramientas reutilizados deben recibir identidad de usuario verificable desde API, no un rol declarado en prompt.

## 4. PROXI: contrato de decisión por salto

**Siete decisiones de referencia (slide 22):** (1) identidad/contrato, (2) política/autonomía y presupuesto, (3) capacidad/agente, (4) conocimiento, (5) clase de modelo, (6) tool y aprobación humana, (7) assurance/citas/esquema/abstención.

Propuesta de envelope de decisión **`ayniq.proxi-decision.v1`**:

```json
{
  "decision_id": "pd-demo-001",
  "trace_id": "trace-demo-001",
  "run_id": "run-demo-001",
  "actor_ref": "verified-subject-ref",
  "project_id": "prj-demo-001",
  "agent_id": "ayniq_project_status_assistant",
  "contract_version": "ayniq.agent-contract.v1",
  "policy_version": "ayniq.proxi-policy.v1",
  "action": "summarize_project_status",
  "autonomy_tier": "A1",
  "risk_tier": "low",
  "requested_capability": "project_status_summary",
  "knowledge_route": "structured_scoped",
  "model_class": "general",
  "model_approved_ref": "vertex-approved-catalog-entry",
  "budget_ref": "budget-prj-demo-001",
  "estimated_upper_bound_usd": null,
  "decision": "ALLOW",
  "enforcement_observed": false,
  "reasons": ["scope_verified", "tool_allowlisted"],
  "decided_at": "2026-11-29T00:00:00Z"
}
```

**Ejemplo no ejecutado.** `enforcement_observed=false` es recordatorio de la fase sombra; jamás declarar que una recomendación de PROXI se aplicó en runtime si el gateway no confirma. `estimated_upper_bound_usd=null` cuando no hay tarifas/estimación acreditada. El cliente no puede enviar `decision=ALLOW` ni `budget_ref` como autoridad.

Fases propuestas: **P0 medir** baseline de rutas/modelos/costos → **P1 sombra** recomendaciones sin enforcing → **P2 piloto aplicado** en rutas seleccionadas con pruebas → **P3 capability routing escalado** tras evals y rollback. No desplegar sin registrar `policy_version`, causa y enforce result.

## 5. Autonomía: reconciliar v6 A0–A4 con SDD-16 L0–L2

La presentación utiliza **A0–A4**; los schemas iniciales AYNIQ usaban **L0_read_only / L1_propose / L2_execute_with_confirmation**. Esa nomenclatura no es la misma escala.

| Arquitectura v6 | Significado | Correspondencia AYNIQ inicial | Política V1 |
|---|---|---|---|
| A0 Informar | Leer/resumir con fuentes | L0_read_only | Permitido con scope |
| A1 Recomendar | Proponer decisión | L1_propose | Permitido con límites |
| A2 Preparar | Crear borrador de acción | No equivalencia exacta; requerir nuevo contrato | No writing autónomo a negocio |
| A3 Ejecutar reversible | Modificar algo con control | L2 no equivale automáticamente | No habilitar |
| A4 Ejecutar crítico | Legal/financiero, doble control | Sin equivalente L0–L2 | Prohibido |

**Propuesta:** conservar compatibilidad con manifests v0.1 pero añadir `autonomy_tier=A0|A1|A2|A3|A4` a nuevos contratos `v1.1` en una migración formal posterior; no renombrar esquema v1 silenciosamente. Para Ayniq V1 admitir únicamente A0/A1. La confirmación humana de un borrador que se envía por endpoint HTTP gobernado NO significa que el agente tenga A3/A4.

## 6. Model Routing: optimización sin sesgo de costo

### 6.1 Clases, no modelos fijos
- `light`: clasificación, extracción, routing sencillo.
- `general`: síntesis, conversación con contexto, resúmenes con citas.
- `reasoning`: tareas multipaso complejas **solo tras pruebas**, con límite explícito de razonamiento.

En referencia v6, el orquestador propone la tarea y el router recomienda clase; PROXI confirma por identidad, clasificación, calidad, latencia, presupuesto y registros de evaluación. El primer modelo capaz y aprobado gana; si falla calidad o evidencia, se escala dentro de política. Fallback debe ser preaprobado y no cruzar región/clasificación de datos sin control.

### 6.2 Política determinista por tarea (propuesta)
```text
Input: task_type, contract_ref, project_scope, data_classification,
       quality_floor, latency_slo, remaining_budget, approved_models, eval_results
Gate: identity_ok AND agent_contract_active AND resource_scope_ok
      AND autonomy_allowed AND model_data_policy_ok
      AND budget_headroom_ok AND quality_evidence_available
Select: cheapest approved model class meeting measured quality floor and SLO
Escalate: only if eval/assurance says insufficient and budget permits
Fallback: only approved route with same safety and scope
Deny: no admissible route, exhausted budget, missing auth or contract
Log: decision_id, route/model/reason, policy_version, trace_id, enforcement
```

**Si no existen evals suficientes para comparar modelos, usar ruta fija aprobada y solo medir**; no proclamar “más barato” por suposiciones. El enrutamiento de agentes y el de modelos son decisiones separadas.

## 7. FinOps por proyecto: cuatro niveles de costo

| Métrica | Unidad / grano | Fuente | Semántica |
|---|---|---|---|
| **Costo por llamada** | run_id + model invocation | Tokens input/output, modelo, tarifa versionada | **Estimación atribuida** hasta conciliación |
| **Costo por consulta** | petición/trace_id con fan-out y retries | Suma runs/tools dentro de trace | Atribuido; puede cubrir varios agentes |
| **Costo por proyecto** | project_id + período | Consultas, modelos, tools, Cloud Run/BQ/Firestore asignados con método | **Showback estimado/atribuido**, separado de factura |
| **Costo por resultado confiable** | costo total del caso / resultados aceptados y con evidencia | Runs + QA/overhead asignados, outcome acceptance | Eficiencia, no solo consumo de tokens |

`cost_per_trusted_outcome = total_eligible_cost / count(accepted_outcomes_with_evidence)`; si denominador cero → **NULL/no calculable**, nunca 0 ni infinito presentado como cifra. El costo total debe declarar categorías incluidas: `model`, `tool`, `cloud_infra`, `human_review`. El costo humano no se infiere del uso de LLM; requiere imputación explícita.

**Principio tomado de v6 (lámina 52):** medir → normalizar a dinero → asignar a dominios/agentes → controlar con routing/cuotas → demostrar costo por resultado. **Showback antes que chargeback**. El presupuesto de US$25/mes documentado para GCP Ayniq es **alerta global sugerida**, no costo previsto, tope efectivo ni presupuesto por proyecto.

### 7.1 Contrato de dimensión de costo
```json
{
  "cost_record_id": "cost-demo-001",
  "trace_id": "trace-demo-001",
  "run_id": "run-demo-001",
  "project_id": "prj-demo-001",
  "agent_id": "ayniq_project_status_assistant",
  "model_name": null,
  "input_tokens": null,
  "output_tokens": null,
  "cost_semantics": "attributed",
  "component": "model",
  "amount_usd": null,
  "pricing_version": null,
  "attribution_method": "direct_trace",
  "confidence": "unknown",
  "observed_at": "2026-11-29T00:00:00Z",
  "billing_reference": null
}
```

Nulos representan costos/tokens **no observados**, no cero. Si el proyecto no está autorizado o trazable, registrar gasto como `unattributed`, sin inventar relación a proyecto. La categoría `billed` se usa solo con billing/export de GCP u otra factura fiable. No sumar `billed + attributed` como si fueran dos gastos independientes. Costos de infraestructura compartida requieren método explícito y conciliación; facturación GCP no suele llegar a nivel proyecto de negocio sin trazas/adaptación.

### 7.2 Presupuesto, reserva y uso
- Registro por `project_id`, `agent_id`, `period`, `currency`, `limit`, `hard_or_soft`, `reserved`, `consumed`, `policy_version`, `approved_by` y `updated_at`.
- **Modo sombra:** medir decisiones y estimaciones; no afirmar restricciones de gasto.
- **Modo enforcing:** antes de ejecutar reservar un techo razonable en ledger transaccional con idempotencia `decision_id`; impedir sobreasignación concurrente; después reconciliar uso real o liberar reserva fallida.
- Cuando no puede estimarse techo con confianza: degradar a modelo seguro aprobado, requerir autorización humana para ampliar o bloquear según política. Nunca inventar costo 0.
- Distinguir presupuestos: `per_run`, `per_project_month`, `platform_month`. Si se consumen múltiples proyectos en una consulta, particionar costos por pasos con evidencia; parte no atribuible queda sin atribución.
- Alertas y bloqueo no dependen solo de Cloud Billing Budget, porque presupuesto GCP no es hard stop de API. El enforcement se realiza antes de la llamada en PROXI/ledger.

## 8. Modelo de datos adicional propuesto

**Firestore** (ajustar SDD-12 antes de implementar):
```text
proxi_policies/{policy_id}
model_catalog/{model_id}
agent_capabilities/{capability_id}
proxi_decisions/{decision_id}       # eventos sanitizados, versionados; TTL/retención pendiente
project_ai_budgets/{project_id_period_id}
budget_reservations/{reservation_id}
agent_outcomes/{outcome_id}         # aceptación/evidencia resultado
```

**BigQuery** (ajustar SDD-13; respetar contrato `atlas.agentops.v1@1.1.0`):
- `ayniq_agentops.route_decisions` (trace_id, route, model_class, allow/deny, policy_version, enforcement status, timestamp).
- **Reutilizar** `ayniq_agentops.agent_llm_usage`, `agent_runs`, `agent_run_steps`, `agent_cost_attribution`. Añadir `project_id` mediante **tabla puente** `run_project_attribution` o vista con trazabilidad, no alterar campos fuente sin versionado.
- `ayniq_mart.project_ai_cost_daily`: project_id, date, component, cost_semantics, attributed_usd, billed_usd (en columnas diferenciadas), unallocated_usd, pricing_version, data_as_of.
- `ayniq_mart.project_ai_outcomes_daily`: accepted_outcomes, accepted_cost, cost_per_trusted_outcome y calidad/denominador.
- `ayniq_audit.proxi_policy_decisions` con datos minimizados, scope estricto.

**Nota:** un log de decisión en Firestore, un AgentOps event y un registro monetario no son tres fuentes independientes de facturación. Definir correlación/event_id, deduplicación y reglas de reconciliación.

## 9. Contratos y APIs objetivo

En `/api/v1` (propuestas, no endpoints existentes):
- `GET /agent-runtime/contracts`: agentes/capacidades visibles según rol.
- `POST /agent-runtime/invoke`: tarea + resource_ref; la identidad, la política y el presupuesto se resuelven en backend.
- `GET /agent-runtime/runs/{run_id}`: estado/trace sanitizados y evidencia, scope aplicado.
- `GET /projects/{id}/ai-costs?from=&to=`: showback separado por semántica y componente.
- `GET /projects/{id}/ai-outcomes`: resultados aceptados, denominadores y costo confiable.
- `GET /agent-runtime/proxi/decisions/{id}`: solo roles auditor/admin autorizados; no secretos.
- `POST /projects/{id}/ai-budget/change-request`: solicitud de cambio, no autoaprobación.
- `POST /agent-runtime/proxi/policy-evaluations`: evaluación en modo sombra solo personal habilitado.

Contratos de endpoints y policy/errores se incorporarán al OpenAPI AYNIQ en revisión de SDD-14; no modificar directamente contratos originales DataGob como sustitución.

## 10. Pruebas, evals y gates

| ID | Escenario | Esperado |
|---|---|---|
| CA-HAR-01 | Master pide un especialista no registrado | Se rechaza, no se ejecuta |
| CA-HAR-02 | Fan-out / hops superan límites | Circuit breaker/rechazo, sin bucle |
| CA-HAR-03 | Contexto de proyecto ajeno | Deny en PROXI y tool guard, sin dato privado |
| CA-PROXI-01 | Policy deny pero router recomienda modelo | Deny, no se invoca modelo |
| CA-PROXI-02 | Ruta general no cumple calidad medida | Escala solo a ruta permitida, con presupuesto |
| CA-PROXI-03 | Modelo barato prohibido para clasificación de datos | Se bloquea independientemente del costo |
| CA-PROXI-04 | Modo sombra | Se registra decisión, **no se declara enforcing** |
| CA-PROXI-05 | Respuesta sin fuentes suficientes | Abstención/revisión humana |
| CA-FIN-01 | Dos solicitudes paralelas sobre el mismo presupuesto | No se sobregira reserva bajo límite duro |
| CA-FIN-02 | Falla ejecución tras reservar | Reserva liberada/ajustada idempotentemente |
| CA-FIN-03 | Dos registros uso iguales | No doble conteo en proyecto |
| CA-FIN-04 | Tokens no observados | `NULL`, nunca costo ficticio |
| CA-FIN-05 | Costos billed/attributed de una ejecución | No se duplican como facturación |
| CA-FIN-06 | Sin resultados aceptados | `cost_per_trusted_outcome=NULL` |
| CA-FIN-07 | Consulta abarca dos proyectos | Costo atribuido por evidencia, resto `unattributed` |
| CA-FIN-08 | Consulta de proyecto sin membresía | 403/404, no se revela gasto de otro proyecto |
| CA-FIN-09 | Se excede presupuesto GCP global sugerido | Alerta; no afirmar corte automático |

Todo en estado **PENDIENTE** hasta tests con trazas, datos sintéticos, precios versionados, Cloud Billing real y evals de calidad; no se han probado estos controles.

## 11. Orden de entrega recomendado

**H0 (contratos/medición):** actualizar SDD-16 (autonomía), SDD-12 (budget + ledger) y SDD-13 (cost marts); crear schemas, registrar trace+project_id, precio versionado, baseline de routing; mantener modelo fijo aprobado.  
**H1 (piloto):** Harness ADK con límites, PROXI en sombra, reglas de routing sin modelo-router LLM, showback costos atribuidos por proyecto, reporte de costo por consulta y outcome con denominador correcto.  
**H2 (enforcement):** aprobar política, añadir reserva idempotente y hard ceilings aplicados por backend, evals de routing, fallback y kill switch probados.  
**H3 (escala):** multi-dominio/A2A, métricas de valor, mejores rutas, chargeback solo tras reconciliación fiable.

El desarrollo de H0/H1 debe priorizar trazabilidad y pruebas por encima de multiplicar agentes; las fechas y costos de implementación se estiman con historias y requisitos, no con importes inventados.

## 12. Decisiones abiertas
| ID | Tema | Recomendación |
|---|---|---|
| DEC-19-01 | Harness | Implementación ligera dentro del backend/ADK, no microservicio nuevo |
| DEC-19-02 | PROXI | Policy-as-code en modo sombra, política determinista antes de enforcement |
| DEC-19-03 | Model gateway | Reusar Vertex y abstracción provider; sin nuevo SaaS por defecto |
| DEC-19-04 | Autonomía | Migrar explícitamente SDD-16 L0–L2 a semántica A0–A4; V1 A0/A1 |
| DEC-19-05 | Budget por proyecto | Ledger separado, límites soft para H1, hard solo tras prueba concurrencia |
| DEC-19-06 | Tarifa y moneda | USD como moneda analítica normalizada; conservar moneda/fuente original |
| DEC-19-07 | Modo de atribución | `direct_trace` primero, overhead compartido con regla transparente; sin cargo inventado |
| DEC-19-08 | Resultado confiable | Aceptación humana con evidencia y definición de outcome por tarea |
| DEC-19-09 | Métrica financiera | Showback antes de chargeback; billed vs attributed separados |
| DEC-19-10 | Ajustes API/SDD existentes | Propagar a SDD-11/12/13/14/16 mediante change control |

## 13. Referencias
- Fuente interna facilitada por usuario: **Kyndryl_Arquitectura_Agentica_Referencia_v6.pptx**, slides 11, 14–16, 19–25, 28, 31, 40–42, 48–52, 64. La arquitectura AYNIQ aquí es **adaptación propuesta**, no parte de la presentación ni decisión original de Kyndryl sobre AYNIQ.
- [DataGob agentes Google ADK](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/agents/agent.py)
- [DataGob AgentOps contract](https://github.com/JuliusCordova/portafoliodatagob/blob/main/data/agent_governance/agentops_contract_v1.json)
- [DataGob AgentOps SQL](https://github.com/JuliusCordova/portafoliodatagob/blob/main/data/agent_governance/bigquery_schema_v1.sql)

---
**Control:** el diseño no demuestra uso, despliegue, costo, identidad por agente, routing, reservas ni políticas activas. Para afirmar avance funcional exige implementación, QA y evidencia.
