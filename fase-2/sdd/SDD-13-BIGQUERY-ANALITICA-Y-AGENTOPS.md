# SDD-13 — AYNIQ V1: arquitectura analítica BigQuery y AgentOps

| Campo | Valor |
|---|---|
| Versión documental | 0.1 — baseline analítico propuesto |
| Fecha | 2026-11-29 |
| Estado | **Especificación para revisión; no se han creado datasets ni ejecutado pipelines** |
| Repositorio/rama | `JuliusCordova/gestionportafolio_upn` · `fase-2` |
| Dependencias | [SDD-10](SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md), [SDD-11](SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md), [SDD-12](SDD-12-MODELO-DATOS-FIRESTORE.md), [GCP](../04-GCP-FIRESTORE-BIGQUERY.md) |

## 1. Propósito y principios

AYNIQ V1 administrará iniciativas y proyectos. Firestore es **fuente de verdad operacional** para estados, permisos, hitos, tareas, riesgos, decisiones y auditoría; BigQuery almacena hechos históricos, agregados analíticos y señales de ejecución de agentes. La analítica **no autoriza acciones ni modifica el ciclo de vida**.

Objetivos:
- Visualizar evolución de iniciativas, proyectos, hitos, riesgos y decisiones sin distorsionar la historia de estados.
- Medir lead time de evaluación y ejecución, atrasos observables, avance **reportado por PM**, riesgos abiertos y actividad AgentOps.
- Conservar trazabilidad `event_id`, `aggregate_id`, `aggregate_revision`, `occurred_at`, `ingested_at`, `correlation_id` y `schema_version`.
- Reutilizar los contratos AgentOps existentes del producto DataGob en vez de inventar un esquema inconexo.
- Asegurar accesos por ámbito de proyectos, minimización de PII, reconciliación, costos controlados e idempotencia.

**Entorno objetivo:** GCP project ID propuesto `ayniq-datagob-2026` (disponibilidad pendiente de comprobación); ubicación `us-central1`, misma que se documentó para Cloud Run de DataGob. La compatibilidad efectiva de todos los recursos se validará antes de aprovisionar. No significa infraestructura creada.

## 2. Evidencia fuente revisada y divergencias

### Contratos existentes DataGob
1. [AgentOps JSON — `atlas.agentops.v1`, v1.1.0](https://github.com/JuliusCordova/portafoliodatagob/blob/main/data/agent_governance/agentops_contract_v1.json). Define `AgentSystem`, `GovernedAgent`, `GovernanceProfile`, `ObservedDeployment`, `DeploymentBinding`, `AgentRun`, `AgentRunStep`, `LLMUsage`, `Artifact`, `EvaluationEvidence`, `Finding`, `Alert`, `HealthSnapshot` y `CostAttribution`. Identificación: `agent_system_id`, `agent_id`, `environment`; correlación: `deployment_id`, `run_id`, `trace_id`, `session_id`. Política por defecto: no persistir prompts/respuestas completos; preferir referencias y hashes.
2. [SQL de referencia BigQuery AgentOps](https://github.com/JuliusCordova/portafoliodatagob/blob/main/data/agent_governance/bigquery_schema_v1.sql). Crea **8 tablas**, `agent_runs`, `agent_run_steps`, `agent_llm_usage`, `agent_artifacts`, `agent_evaluation_evidence`, `agent_alerts`, `agent_health_snapshots`, `agent_cost_attribution`. Ya incorpora particionamiento temporal y clustering. **No** incluye `model_invocations` ni `tool_calls` como tablas independientes con esos nombres: `agent_llm_usage` y `agent_run_steps` son las fuentes canónicas preferidas.
3. [SDD-12 operacional](SDD-12-MODELO-DATOS-FIRESTORE.md) define `demands` con compatibilidad del runtime DataGob, `projects` y subcolecciones, `audit_events`, `initiative_project_links`, `idempotency_keys` y `outbox_events` de entrega asíncrona.
4. El modelo canónico DataGob v0.3.0 contempla demanda 1:N clasificación, 1:N scoring, 1:N comité. **No se debe inferir que esas entidades viven físicamente como colecciones separadas en el backend original.**
5. La primera propuesta GCP listaba `ayniq_raw`, `ayniq_core`, `ayniq_mart`, `ayniq_agentops`, `ayniq_audit` y eventos Firestore→Eventarc→Cloud Run; este SDD detalla sus contratos analíticos y añade el outbox transaccional definido en SDD-12.

### Aclaración sobre permisos
Una fila en BigQuery puede representar un hecho verídico pero **no** concede acceso al recurso original. Reportes operativos de usuario deben obtener el ámbito permitido desde el backend autorizado. Los reportes agregados deben aplicar seguridad por filas/vistas autorizadas o hacerse mediante backend, sin exponer datasets a usuarios finales.

## 3. Arquitectura lógica de ingestión

```mermaid
flowchart TD
 A["FastAPI — casos de uso con guard RBAC/ABAC"] --> F[("Firestore ayniq-pilot")]
 A --> O["Transacción: cambio + auditoría + outbox"]
 O --> F
 F --> E["Productor de eventos / dispatcher"]
 E --> Q["Canal durable y reintentos (evaluar Pub/Sub)"]
 Q --> W["Cloud Run atlas-ayniq-events"]
 W --> R[("BQ ayniq_raw")]
 W --> X["Control de entregas, idempotencia, DLQ"]
 R --> C[("BQ ayniq_core")]
 C --> M[("BQ ayniq_mart")]
 A --> T["Telemetría ADK y modelo"]
 T --> G[("BQ ayniq_agentops")]
 F --> AU[("BQ ayniq_audit — proyección filtrada")]
```

**Decisión de diseño recomendada:** patrón **transactional outbox** para eventos de negocio críticos. El caso de uso escribe cambio de agregado, evento de auditoría y outbox dentro de una transacción Firestore; un dispatcher independiente publica/proyecta con reintentos y confirmación. Eventarc puede servir como disparador de baja latencia, pero no sustituye la garantía de que exista un evento de negocio persistente. Evaluar Pub/Sub para buffer/DLQ; no dar por implementado. Los triggers Firestore y los consumidores pueden entregar más de una vez: deduplicar por `event_id` + versión y diseñar reconciliación. Si un evento llega fuera de orden, preservar todas las versiones y derivar la última por `aggregate_revision`.

**Estrategia inicial de MVP:** captura y transformación incremental a `ayniq_raw`; tablas `core` mediante MERGE o consultas incrementales; marts diarios por lotes, no prometer tiempo real. Registrar latencia efectiva. El historial de eventos de DataGob incrustado en documentos no deberá duplicarse indiscriminadamente como nuevos eventos: diseñar backfill idempotente con identificadores estables.

## 4. Datasets y modelo físico objetivo

| Dataset | Zona/uso | Tablas y vistas objetivo | Fuente primaria |
|---|---|---|---|
| `ayniq_raw` | Registro técnico de ingestión | `business_events`, `firestore_change_events` opcional, `ingestion_failures` | Outbox y cambios Firestore filtrados |
| `ayniq_core` | Historia limpia y conforme | `dim_initiative`, `dim_project`, `dim_project_member` *(pseudónima)*, `fact_initiative_state_change`, `fact_committee_decision`, `fact_project_state_change`, `fact_task_state_change`, `fact_milestone_event`, `fact_risk_event`, `fact_project_progress` | Eventos deduplicados + snapshots reconciliados |
| `ayniq_mart` | KPI publicados | `portfolio_daily`, `project_status_daily`, `milestone_delivery_daily`, `committee_cycle_times`, `risk_exposure_daily` | `ayniq_core` |
| `ayniq_agentops` | Observabilidad, calidad, costo IA | **8 tablas canónicas** del SQL DataGob; vistas adicionales solo cuando justificado | Telemetría ADK y registros homologados |
| `ayniq_audit` | Historial analítico restringido | `change_events`, `access_events` cuando haya logs reales, `pipeline_reconciliation` | `audit_events` y fuentes de auditoría |

**Nombres propuestos, no tablas creadas.** Las dimensiones de estado actual son **derivadas** (no otra autoridad de mutación). `dim_project_member` se restringirá fuertemente y, en MVP, se preferirá omitirla de marts para no exponer membresía nominativa.

### 4.1 Grano explícito de tablas centrales

| Tabla | Grano / clave lógica | Campos mínimos sugeridos |
|---|---|---|
| `raw.business_events` | 1 evento recibido (`event_id`, `delivery_attempt`) | `event_id`, `event_type`, `aggregate_type`, `aggregate_id`, `aggregate_revision`, `occurred_at`, `ingested_at`, `schema_version`, `correlation_id`, `payload_safe`, `source` |
| `core.fact_project_state_change` | 1 cambio de estado único de proyecto (`event_id`) | `project_id`, `from_status`, `to_status`, `actor_ref`, `occurred_at`, `revision`, `event_id` |
| `core.fact_project_progress` | 1 registro de avance reportado (`event_id`) | `project_id`, `reported_pct`, `reported_by_ref`, `reported_at`, `event_id`; **no equivaler a trabajo ganado** |
| `core.fact_task_state_change` | 1 transición de tarea (`event_id`) | `project_id`, `task_id`, `status_before`, `status_after`, `occurred_at`, `event_id` |
| `core.fact_milestone_event` | 1 cambio relevante de hito (`event_id`) | `project_id`, `milestone_id`, `due_at`, `completed_at`, `status`, `occurred_at` |
| `core.fact_risk_event` | 1 cambio del riesgo (`event_id`) | `project_id`, `risk_id`, `probability`, `impact`, `risk_score`, `status`, `occurred_at` |
| `core.fact_committee_decision` | 1 decisión humana (`decision_id` / `source_event_id`) | `demand_id`, `decision`, `committee_type`, `decided_at`, `event_id` |
| `core.dim_project` | 1 proyecto vigente en proyección | `project_id`, `initiative_id`, `origin`, `status`, `planned_start_at`, `planned_end_at`, `actual_start_at`, `actual_end_at`, `revision`, `last_ingested_at` |
| `mart.project_status_daily` | 1 proyecto por día UTC | `snapshot_date`, `project_id`, `status`, `progress_reported_pct`, `is_overdue`, `milestones_open`, `risks_open`, `data_as_of` |

**Convención**: conservar `event_id` estable y `schema_version`; mantener ID de proyecto/demanda sin PII. `source_revision` permite reconstruir estado. Para origen DataGob, no imponer etiqueta `APPROVED`: la aprobación para creación de proyecto será una decisión de negocio explícita, aún por mapear en SDD-14. Las tablas basadas en eventos requieren cambios instrumentados; sin ellos, la vista reporta `no disponible` y no inventa historia.

## 5. Métricas ejecutivas: contrato, fórmula y fuente

| ID | Indicador | Fórmula y filtros | Fuente | Frecuencia propuesta |
|---|---|---|---|---|
| KPI-01 | Proyectos activos | `COUNT DISTINCT project_id` con estado `IN_PROGRESS` en fecha de corte | `project_status_daily` | Diario |
| KPI-02 | Proyectos planificados | Conteo con `status=PLANNED` | `project_status_daily` | Diario |
| KPI-03 | Proyectos cerrados | Conteo de proyectos con transición a `CLOSED` durante periodo, no conteo acumulado por snapshots | `fact_project_state_change` | Diario |
| KPI-04 | Proyectos vencidos | `status NOT IN (CLOSED,CANCELLED)`, `planned_end_at < as_of`; si fecha falta, excluir y reportar sin fecha | `dim_project` + snapshot | Diario |
| KPI-05 | Avance reportado | `progress_reported_pct` último **registrado por PM**, no promedio de tareas ni progreso automático | `fact_project_progress` / snapshot | Diario |
| KPI-06 | Hitos vencidos | Hitos no completados cuya `due_at < as_of`; denominar y reportar denominador observado | `fact_milestone_event` + estado reconstruido | Diario |
| KPI-07 | Riesgos abiertos | Conteo de riesgos activos `OPEN/MITIGATING`; exposición `probability * impact` según SDD-12 | `fact_risk_event` + último estado | Diario |
| KPI-08 | Tiempo a decisión | Duración entre **envío validado** y primera decisión humana válida; definir según eventos reales; mediana, percentiles si n suficiente | Iniciativas/decisiones deduplicadas | Diario |
| KPI-09 | Proyectos originados de iniciativas | Conteo `origin=INITIATIVE` / total proyectos visibles | `dim_project` | Diario |
| KPI-10 | Proyectos por PM | Conteo por referencia seudonimizada y ámbito autorizado | `dim_project` | Diario |
| KPI-11 | Disponibilidad de datos | % registros esperados con atributos obligatorios, separados por entidad y fecha | DQ en raw/core | Diario |
| KPI-12 | Latencia analítica | Diferencia `ingested_at - occurred_at`; p50/p95 por canal, solo cuando timestamps válidos | `raw.business_events` | Diario |

**No combinar sin etiqueta métricas por corte (stock) y métricas por período (flujo).** Valores faltantes se reportan `NULL / sin datos`, nunca cero. Un porcentaje de avance **reportado** no prueba ejecución física ni éxito del proyecto. Los KPIs de comité deben emplear la semántica real de DataGob y no el nombre conceptual `APPROVED`. El detalle del cálculo de ROI/VAN/TIR no se traslada automáticamente a gestión de proyectos: conservar fuentes y supuestos.

### 5.1 Reglas de cálculo de atrasos

- Proyecto vencido: al corte `as_of`, fecha final planificada anterior al corte y estado no terminal; si el proyecto está `PAUSED`, incluir pero distinguir `paused_overdue` para no sugerir retraso operativo equivalente.
- Hito vencido: fecha esperada anterior al corte y sin evento efectivo de completado **a esa fecha**. Si se cambia fecha, conservar historia de versiones para reconstruir cortes pasados.
- Indicadores de tareas: conteos por estado, no estimación de porcentaje de cumplimiento del proyecto.
- Toda vista agrega `data_as_of`, `pipeline_watermark_at` y `quality_status` en contexto o metadata para comunicar frescura.

## 6. Modelo AgentOps y compatibilidad

### 6.1 Tablas **reutilizables sin renombrar** (SQL real DataGob)

| Tabla fuente | Grano | Señales existentes |
|---|---|---|
| `agent_runs` | Ejecución `run_id` | `agent_system_id`, `agent_id`, `deployment_id`, `status`, `started_at`, `duration_ms` |
| `agent_run_steps` | Paso de `run_id+step_id` | `step_type`, `tool_name`, `execution_mode`, `duration_ms`, `status` |
| `agent_llm_usage` | Registro de uso observacional | `model_provider`, `model_name`, `input_tokens`, `output_tokens`, `total_tokens`, `latency_ms`, `observed_at` |
| `agent_artifacts` | Artefacto `artifact_id` | `artifact_type`, `uri`, `checksum` |
| `agent_evaluation_evidence` | Evaluación `evaluation_id` | `profile_type`, `metric_name`, `metric_value`, `status` |
| `agent_alerts` | Alerta `alert_id` | `severity`, `source`, `acknowledged` |
| `agent_health_snapshots` | Chequeo de componente | `component`, `status`, `latency_ms` |
| `agent_cost_attribution` | Registro `cost_record_id` | `cost_semantics` (`billed/attributed/unattributed`), `amount`, `currency`, `attribution_method` |

**Diferencia importante:** el contrato JSON v1.1.0 define más entidades que las ocho tablas SQL, incluidas `Finding` y perfiles de gobierno, por lo que **no existe** equivalencia física 1:1. El MVP reutiliza estas ocho tablas y se agregan nuevas tablas únicamente con historia aprobada. `LLMUsage` no prueba costo facturado; `CostAttribution` separa explícitamente gasto facturado, estimado/asignado y sin atribución. `requested_by` requiere seudonimización y control de acceso.

### 6.2 Indicadores AgentOps

| ID | Indicador | Cálculo definido | Precaución |
|---|---|---|---|
| AG-01 | Ejecuciones | Count distinct `agent_system_id + run_id` por período | Duplicados por reintentos |
| AG-02 | Tasa de ejecución con éxito | `success_runs / completed_runs`; mostrar ambos y estado de terminalidad | No asumir catálogo universal de status |
| AG-03 | Latencia | p50/p95 `duration_ms` en runs concluidos | Excluir null/errores de timestamp |
| AG-04 | Consumo observado | Sum `input_tokens`, `output_tokens`, `total_tokens` si presentes | `NULL` no es cero |
| AG-05 | Herramientas y fallos | Count por `tool_name/status` en `agent_run_steps` | Validar tipo `execution_mode` |
| AG-06 | Calidad de agentes | Evidencias por `profile_type/metric_name/status` | No inferir score sin evaluaciones |
| AG-07 | Incidentes | Alertas abiertas por severidad y `acknowledged` | Alertas no son todos los incidentes |
| AG-08 | Costo | Sum importes **separando** `cost_semantics`, moneda, período y método | No sumar billed y attributed como una misma facturación |
| AG-09 | Costo por proyecto | Solo si existe enlace de atribución `project_id/run_id` gobernado, no deducir de sesión | Pendiente instrumentación |
| AG-10 | Salud | Último `agent_health_snapshots` por componente y fecha | No inferir uptime histórico de un snapshot |

## 7. Diseño SQL ilustrativo para tablas nuevas de negocio

El SQL siguiente es **DDL propuesto sin ejecutar**. La DDL real de AgentOps se reutilizará desde `bigquery_schema_v1.sql` previa validación de permisos y costos. Para tablas de negocio, ilustración mínima:

```sql
CREATE TABLE IF NOT EXISTS `ayniq-datagob-2026.ayniq_raw.business_events` (
  event_id STRING NOT NULL,
  delivery_attempt INT64 NOT NULL,
  aggregate_type STRING NOT NULL,
  aggregate_id STRING NOT NULL,
  aggregate_revision INT64,
  event_type STRING NOT NULL,
  schema_version STRING NOT NULL,
  occurred_at TIMESTAMP NOT NULL,
  ingested_at TIMESTAMP NOT NULL,
  correlation_id STRING,
  payload_safe JSON
)
PARTITION BY DATE(occurred_at)
CLUSTER BY aggregate_type, aggregate_id, event_type;

CREATE TABLE IF NOT EXISTS `ayniq-datagob-2026.ayniq_core.fact_project_state_change` (
  event_id STRING NOT NULL,
  project_id STRING NOT NULL,
  from_status STRING,
  to_status STRING NOT NULL,
  revision INT64 NOT NULL,
  occurred_at TIMESTAMP NOT NULL,
  actor_ref STRING
)
PARTITION BY DATE(occurred_at)
CLUSTER BY project_id, to_status;
```

**Importante:** `NOT NULL` no declara unicidad y BigQuery no aplica unicidad física por `event_id`. Deduplicar lógicamente con staging y `ROW_NUMBER`/`MERGE`, monitorear duplicados y reconciliar con outbox. Validar que la tabla `raw` incluya idempotencia de entregas. El uso directo del ID de proyecto propuesto está sujeto a que el ID global esté disponible; antes de ejecución comprobar nombre, región y billing.

## 8. Contrato del evento común

Evento de negocio normalizado que produce outbox y llega a raw:

```json
{
  "event_id": "evt-demo-001",
  "schema_version": "ayniq-event-v1",
  "event_type": "ProjectStatusChanged",
  "aggregate_type": "project",
  "aggregate_id": "prj-demo-001",
  "aggregate_revision": 3,
  "occurred_at": "2026-11-29T00:00:00Z",
  "correlation_id": "trace-demo-001",
  "actor_ref": "subject-pseudonym-001",
  "payload_safe": {
    "from_status": "PLANNED",
    "to_status": "IN_PROGRESS"
  }
}
```

**Solo ejemplo**, no evento real. Los eventos SDD-12 de riesgo/tarea/hito y cierre necesitan catálogo estable (`ProjectCreated`, `ProjectStatusChanged`, `ProjectProgressReported`, `TaskStatusChanged`, `MilestoneChanged`, `RiskChanged`, `ProjectClosureApproved`, `InitiativeDecisionRecorded`). SDD-14 define semántica/versionado y fallos. No emitir evento con texto confidencial, token o prompt completo.

## 9. Pipeline: ingestión, conciliación y recuperación

1. El caso de uso escribe el agregado Firestore, un audit event y un `outbox_events/{event_id}` en transacción.
2. Dispatcher de `outbox_events` selecciona pendientes; publicación idempotente con `event_id`. Establecer leasing/estado de entrega para procesadores concurrentes.
3. Consumidor en `atlas-ayniq-events` valida firma/identidad de productor, `schema_version`, schema, campos permitidos y tamaño; envía registros a `raw` con fecha de llegada.
4. Proceso incremental separa duplicados, eventos fuera de orden y estados inválidos; transforma a `core` con reglas deterministas.
5. Procesos de marts por fecha de corte reconstruyen estado, agregan métricas y registran watermark + resultado de calidad.
6. Reconciliación compara eventos esperados y consumidos por periodo/versión; brechas se reprocesan por ID; eventos no conformes a cola de error/tabla de fallos sin PII.
7. Backfill de demandas legacy solo con estrategia de claves e IDs estables documentados; no generar eventos de negocio ficticios sobre estados pasados desconocidos.

**Nota:** Debe comprobarse compatibilidad de Firestore nombrado, Eventarc y la identidad del dispatcher. La arquitectura y soporte exacto no se encuentran probados. Elegir finalmente Eventarc/PubSub/Cloud Run tras PoC con costos y resiliencia evaluados.

## 10. Calidad de datos, DQ y gobernanza

| Regla | Condición requerida | Evidencia |
|---|---|---|
| DQ-01 Unicidad lógica | `event_id + aggregate_revision` no produce más de una fila lógica vigente de `core` | Query duplicados y reconciliación |
| DQ-02 Integridad | Todos los `project_id` de hechos derivan de proyecto existente o referencia reconstruible | Conteo de huérfanos |
| DQ-03 Secuencia | Progresión de `aggregate_revision` consistente; desorden permitido pero alertado | Gap/revision check |
| DQ-04 Temporalidad | `occurred_at <= ingested_at` salvo clock skew documentado; no usar `ingested_at` como fecha negocio | Control timestamp |
| DQ-05 Privacidad | Sin JWT, claves, email innecesario, payloads crudos de prompt/respuesta | Validación por contrato/schemas |
| DQ-06 Estados | Estados de iniciativa mapeados al runtime real DataGob; estados de proyecto según SDD-10 | Enumeraciones versionadas |
| DQ-07 Frescura | Watermark y retrasos visibles por tabla/vista | Metadata de refresh |
| DQ-08 Consistencia métricas | Recalcular KPI desde hechos deduplicados; comparar contra Firestore al corte | Prueba de conciliación |
| DQ-09 Uso IA | Tokens e importes opcionales `NULL` cuando no observados; costo distinguido por semántica | Auditoría de definiciones |
| DQ-10 Replay | Reprocesar mismos eventos no altera resultados ni multiplica hechos | Test de idempotencia |

**Requisitos de calidad:** bloquear publicación de marts con datos inconsistentes; documentar umbrales de tolerancia y severidad antes del primer pase. Un KPI sin fuente suficiente debe mostrar `Sin datos` y el `as_of` disponible.

## 11. Seguridad, acceso y FinOps

- Mantener los cinco datasets en **la misma ubicación** `us-central1`; no cruzar datasets/regiones accidentalmente en jobs.
- Controles IAM por service account: `ayniq-events-sa` escritura acotada raw/AgentOps; transformador escribe core/mart; lectores de aplicación solo vistas autorizadas. **No** usar `roles/bigquery.admin` como rol de runtime.
- Reportes y dashboards por proyecto deben obtener scope de forma server-side y filtrar/autorizar cada project ID; autorización en BigQuery mediante row access policies/authorized views **solo si** su diseño implementa exactamente el scope requerido. Para MVP, preferir acceso de servicios y vistas acotadas tras validación.
- PII bajo minimización y seudonimización; si audit records identifican personas, restringir tabla/vistas, documentar finalidades y retención. Evitar exportar prompts completos/secretos.
- Configurar `maximum_bytes_billed` en trabajos analíticos, particiones por fecha, filtros de partición, clustering, cuotas de jobs y alertas. Evaluar límites de costo en carga/transformación y ejecución de consultas.
- Propuesta inicial de presupuesto del proyecto US$25/mes: **alerta de gasto, no tope**, no se garantiza suficiencia. Estimar con carga real de Firestore, Cloud Run, Vertex/Gemini y BigQuery.
- Retención de raw, core, audit y AgentOps: definir según política de organización, no fijar plazos arbitrarios en SDD.

## 12. Casos de prueba y criterios de aceptación (CA-BQ)

| ID | Escenario | Resultado esperado |
|---|---|---|
| CA-BQ-01 | Reprocesar 2 veces mismo `event_id` | 1 hecho lógico en core; delivery attempts trazables en raw |
| CA-BQ-02 | Llega revisión 4 antes que revisión 3 | Estado actual determinado por revisión 4, historia preservada |
| CA-BQ-03 | Proyecto PAUSED con fin planificado pasado | Indicador distingue pausa y atraso sin ocultarlo |
| CA-BQ-04 | Proyecto sin `planned_end_at` | No contado como vencido; métrica sin fecha explicita |
| CA-BQ-05 | Avance reportado 80 y todas tareas DONE | KPI muestra 80 reportado, no 100 supuesto |
| CA-BQ-06 | Sesión LLM sin `total_tokens` | `NULL`/no disponible; no atribuir cero como consumo |
| CA-BQ-07 | CostAttribution con billed y attributed mismo run | No sumar ambos como una sola factura |
| CA-BQ-08 | Usuario A consulta dashboard proyecto B | Cero filas de B sin scope, y no aprende existencia |
| CA-BQ-09 | Evento contiene token/email confidencial | Rechazo o redacción con auditoría; nunca almacenar payload sin filtro |
| CA-BQ-10 | Replay completo del periodo | Reconciliación sin hechos extra ni pérdidas |
| CA-BQ-11 | Corte diario sin eventos desde fuente | Mostrar watermark/quality_status y advertir desactualización |
| CA-BQ-12 | Comparar outbox y raw/core | Brechas detectadas y reprocesables |
| CA-BQ-13 | Query plan sobre gran volumen | Verificar particiones, bytes procesados y costo dentro de presupuesto |
| CA-BQ-14 | Source contract AgentOps válido | Poblar ocho tablas canónicas sin renombrar atributos |
| CA-BQ-15 | Origen DataGob sin evento de aprobación explícita | No inferir aprobación ni crear hecho falso |

**Evidencia para marcar PASS:** pruebas SQL/fixtures sintéticos controlados, integración con pipeline aislado, resultados de queries/particiones, cobertura de autenticación/autorización y capturas de costos observados, no estimados. **No se han ejecutado estas pruebas**.

## 13. Historias de implementación y dependencias

| Historia | Alcance | Dependencia | Prioridad |
|---|---|---|---|
| AYN-BQ-001 | Crear 5 datasets, IAM y DDL versionada (sin credenciales en Git) | Proyecto GCP aprobado | P0 |
| AYN-BQ-002 | Adaptador outbox + dispatcher + reintentos | SDD-12/14 | P0 |
| AYN-BQ-003 | Raw, deduplicación y reconciliación con Firestore | Contratos de evento | P0 |
| AYN-BQ-004 | `core` de proyecto/hitos/tareas/riesgos | Eventos de gestión V1 | P0 |
| AYN-BQ-005 | Marts de portafolio, KPIs y frescura | Datos core y DQ | P1 |
| AYN-BQ-006 | Portar SQL AgentOps v1 y conectar telemetría | Instrumentación real | P1 |
| AYN-BQ-007 | Gobernanza de accesos, anonimización y costos | RBAC/ABAC + IAM | P0 |
| AYN-BQ-008 | Pruebas negativas, reconciliación y observabilidad | Pipeline instalado | P0 |

## 14. Decisiones por cerrar (registrar antes de desarrollar)

| ID | Tema | Recomendación propuesta |
|---|---|---|
| DEC-13-01 | Orquestación del pipeline | Outbox transaccional + dispatcher; Eventarc opcional; validar Pub/Sub/DLQ en PoC |
| DEC-13-02 | Periodicidad | Batch diario para marts; raw incremental; no garantizar real time |
| DEC-13-03 | Modelo de historia legacy | Migración solo donde hay historial real y stable keys |
| DEC-13-04 | Métrica avance | Avance **reportado** por PM; no inferir entrega de tarea |
| DEC-13-05 | Aprobación iniciativa | Mapeo explícito de decisión humana en SDD-14 |
| DEC-13-06 | Asociación LLM→proyecto | Crear `project_id` correlacionado en telemetría autorizada; no suponerlo disponible en v1 |
| DEC-13-07 | Seguridad para usuarios finales | BigQuery backend-only con vistas scoped/aggregates |
| DEC-13-08 | Política de retención y umbrales DQ | Se acuerda con seguridad/negocio antes del primer despliegue |

## 15. Trazabilidad y siguiente especificación

| Origen | Salida analítica | Pruebas |
|---|---|---|
| RF-AYN-01, CA-DATA-02/03 | Iniciativa/proyecto de origen + evento único | CA-BQ-01/15 |
| RF-AYN-03/04, CA-DATA-04 | Estado proyecto, progreso reportado, tareas | CA-BQ-02/05 |
| RF-AYN-05 | Riesgos/incidencias e historial | CA-BQ-10/12 |
| RF-AYN-06 | Marts de portafolio scoped y frescos | CA-BQ-03/04/08/11 |
| RF-AYN-07 | AgentOps v1.1.0 / SQL de referencia | CA-BQ-06/07/14 |
| RF-AYN-09/10 | Audit history minimizado | CA-BQ-08/09 |
| SDD-12 outbox | Raw/core reconciliado | CA-BQ-01/02/10/12 |

**Próximo SDD-14:** contratos API REST/eventos, tabla de equivalencias de estados reales DataGob, idempotencia, errores, acciones de conversión iniciativa→proyecto y permisos. **SDD-15:** UX responsive, dashboards y prototipos.

---
**Control de versión:** documento de diseño; ningún dataset, tabla, gasto, flujo ni indicador se ha ejecutado o certificado. Cambios requieren revisión conjunta SDD-12/13/14.
