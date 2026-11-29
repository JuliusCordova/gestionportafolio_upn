# SDD-15 — AYNIQ V1: experiencia de usuario, navegación y prototipos funcionales

| Campo | Valor |
|---|---|
| Producto | AYNIQ — gestión de iniciativas y proyectos con IA gobernada |
| Versión | 0.1 · baseline de UX/UI para revisión |
| Fecha | 2026-11-29 |
| Estado | **Diseño funcional; no implica pantallas implementadas ni pruebas UX ejecutadas** |
| Branch | `JuliusCordova/gestionportafolio_upn` · `fase-2` |
| Insumos | [SDD-10](SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md) · [SDD-11](SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md) · [SDD-12](SDD-12-MODELO-DATOS-FIRESTORE.md) · [SDD-13](SDD-13-BIGQUERY-ANALITICA-Y-AGENTOPS.md) · [SDD-14](SDD-14-CONTRATOS-API-EVENTOS-Y-ESTADOS.md) · [SDD-16](SDD-16-CONTRATOS-AGENTICOS-Y-GOBIERNO.md) · [SDD-19](SDD-19-MASTER-MESH-HARNESS-PROXI-FINOPS.md) |

## 1. Propósito y principios

AYNIQ V1 tendrá una experiencia web responsive que conecte **iniciativa → autorización humana → proyecto → planificación → ejecución → cierre**, y deje visibles la actuación de agentes, sus evidencias y costos atribuibles al proyecto. Se toma SmartRoute AI como **referencia estilística y de patrones de interacción**, no como frontend copiado ni como evidencia de prototipos Ayniq existentes. No se generan diseños gráficos finales en este SDD: se especifican estructuras, componentes, interacción, estados y criterios verificables.

**Principios de experiencia:** (1) primero la tarea del usuario; (2) contexto de proyecto siempre visible; (3) una acción primaria por vista; (4) estados de negocio y permisos inequívocos; (5) IA identificada como propuesta con procedencia; (6) costos con semántica explícita (facturado/atribuido/no atribuido); (7) degradación sin IA posible; (8) móvil accesible sin funciones falsas.

## 2. Arquitectura de información y rutas propuestas

```text
/login
/app
  /home                         Mi espacio
  /initiatives                  Backlog de iniciativas
  /initiatives/new              Intake guiado + caso de negocio
  /initiatives/:id              Evaluación, comité, autorización de proyecto
  /projects                     Listado de proyectos autorizado
  /projects/new                 Alta directa si permiso
  /projects/:id                 Resumen de proyecto
  /projects/:id/plan            Objetivos, alcance, hitos y entregables
  /projects/:id/tasks           Actividades y avances
  /projects/:id/risks           Riesgos e incidencias
  /projects/:id/activity        Auditoría/actividad visible
  /projects/:id/assistant       Asistentes de planning/status/risk (propuestos)
  /projects/:id/ai-costs        FinOps por proyecto (cuando datos existan)
  /portfolio                    Dashboard ejecutivo autorizado
  /governance/agentops          Monitor de agentes autorizado
  /governance/proxi             Decisiones PROXI para operadores/auditores
  /admin/users                  Usuarios y roles
  /admin/audit                  Evidencia auditada con alcance
```

**Todas las rutas son propuestas nuevas**, no endpoints ni pantallas ya implementados. Usar rutas de frontend separadas de `/api/v1` del backend. Las URL profundas requieren autenticar y autorizar en servidor; nunca renderizar datos ajenos antes del guard.

## 3. Menú y visibilidad según rol

| Navegación | Solicitante | PM | Team member | Sponsor/Executive | Committee | Auditor | Admin |
|---|---|---|---|---|---|---|---|
| Mi espacio | Sí | Sí | Sí | Sí | Sí | Sí (lectura) | Sí |
| Iniciativas | Propias | Si tiene scope | Si tiene scope | Por ámbito | Asignadas | Por ámbito auditado | Soporte autorizado |
| Proyectos | Asignados | Asignados | Asignados | Patrocinados/ámbito | Solo si asignado | Ámbito auditado | Soporte autorizado |
| Portafolio | Limitado a su scope | Scope PM | Scope miembros | Sí, filtrado | Según ámbito | Solo lectura | Según ámbito |
| Agentes / AgentOps | Actividad propia | Por proyecto | Si autorizado | Resumen permitido | No por defecto | Evidencia autorizada | Operación |
| PROXI | No | Solo decisiones sanitizadas propias | No | Costos/política de proyecto | No | Lectura autorizada | Operación restringida |
| Administración | No | No | No | No | No | No | Sí |

**Regla:** el menú oculta lo que no corresponde, pero el backend valida **RBAC/ABAC y project membership en cada request**. Roles globales y contextuales siguen SDD-11. `platform_admin` no adquiere por ser admin autoridad de comité ni de sponsor.

## 4. Diseño de shell y responsive

### Desktop ≥ 1024 px — composición conceptual
```text
+---------------------------------------------------------------+
| AYNIQ | Proyecto actual [selector] | Alertas | Perfil        |
+---------------+-----------------------------------------------+
| Mi espacio    | Breadcrumb · Título · Acción principal       |
| Iniciativas   |-----------------------------------------------|
| Proyectos     | KPIs con fecha y fuente                       |
| Portafolio    |-----------------------------------------------|
| Agentes IA    | Contenido: lista / detalle / timeline / plan  |
| Gobernanza    |                                               |
| Administración|                                         Panel |
|               |                              contextual IA    |
+---------------+-----------------------------------------------+
```

### Móvil < 768 px
Navegación con menú compacto, título y acción contextual accesibles, tarjetas de resumen apiladas, tablas convertidas en listas/tarjetas o scroll horizontal explícito cuando las columnas sean esenciales. La funcionalidad principal de consulta y reporte de tarea debe ser usable con una mano; no asumir un cliente Android dedicado. Se propone breakpoint 768–1023 px de tablet con navegación colapsable. Los tamaños finales se probarán antes de aprobar prototipo.

**Componentes compartidos:** `AppShell`, `ProjectSwitcher`, `RoleAwareNav`, `PageHeader`, `StatusChip`, `MetricCard`, `FilterBar`, `DataTable`, `EmptyState`, `ErrorState`, `AuditTimeline`, `ProposalPanel`, `HumanApprovalDialog`, `CostBreakdown`, `SourceReference`. Nombres propuestos; no componentes React verificados.

## 5. Inventario de pantallas y user journeys

| ID | Pantalla / objetivo | Acción principal | Fuente API propuesta | SDD |
|---|---|---|---|---|
| UX-01 | Login y sesión | Entrar con Google / recuperar sesión | OIDC BFF + `GET /api/v1/me` | 11,14 |
| UX-02 | Mi espacio | Continuar proyectos/tareas asignados | `GET /api/v1/projects` scoped | 10,14 |
| UX-03 | Listado de iniciativas | Buscar/filtrar, nuevo intake | Adaptador `GET /api/v1/initiatives` | 10,14 |
| UX-04 | Intake guiado | Crear Business Case confirmado | DataGob `POST /intake/conversation`, `POST /intake/business-case/register` con guards | 14,16 |
| UX-05 | Detalle de iniciativa | Evaluar, revisar, autorizar proyecto | `POST /api/v1/initiatives/{id}/project-authorization` | 10,14 |
| UX-06 | Lista/alta de proyectos | Crear directo o desde iniciativa autorizada | `GET/POST /api/v1/projects` y `/from-initiative` | 10,14 |
| UX-07 | Resumen de proyecto | Ver estado, PM, sponsor, hitos, avance declarado | `GET /api/v1/projects/{id}` | 10,12 |
| UX-08 | Plan e hitos | Planificar y confirmar DRAFT→PLANNED | `/milestones`, `/transitions` | 10,14 |
| UX-09 | Actividades | Actualizar tarea propia y reportar avance autorizado | `/tasks`, `PATCH /projects/{id}` | 10,11 |
| UX-10 | Riesgos e incidencias | Registrar, seguir y resolver | `/risks`, `/issues` | 10,12 |
| UX-11 | Cierre | PM solicita, sponsor distinto aprueba | `/closure-request`, `/closure-decision` | 10,11,14 |
| UX-12 | Portafolio | Analizar KPIs y filtros autorizados | `/portfolio/summary`; marts autorizados | 13,14 |
| UX-13 | Asistente IA | Pedir propuesta con fuentes y aceptar manualmente | `/projects/{id}/ai/proposals` | 16,19 |
| UX-14 | Monitor AgentOps | Ver runs, tokens, latencia y evaluaciones | Adaptador autorizado AgentOps | 13,16 |
| UX-15 | Decisiones PROXI | Ver política/ruta, modo sombra o aplicado | SDD-19 endpoints propuestos | 19 |
| UX-16 | Costo por proyecto | Showback y presupuesto AI | `/projects/{id}/ai-costs` propuesto | 13,19 |
| UX-17 | Administración y auditoría | Roles, membresías, trazas | `/users`, `/role-assignments` y actividad | 11,14 |

**Priorización MVP:** P0 UX-01..09, UX-11 y resumen UX-12; P1 UX-10, 13, 14, 16; P2 pantalla PROXI detallada (UX-15) fuera de operator/admin en piloto y funciones avanzadas. Todo depende de que el backend se implemente y valide.

## 6. Flujos guiados críticos

### 6.1 Intake → proyecto: aprobación no equivale a scoring
```mermaid
flowchart TD
 A["Iniciativa / Business Case"] --> B["Evaluación y scoring DataGob"]
 B --> C{"¿Autorización humana explícita para iniciar?"}
 C -->|No| D["Mostrar pendiente/no autorizado"]
 C -->|Sí| E["Mostrar Crear proyecto"]
 E --> F["Revisar precarga + PM + sponsor"]
 F --> G["Confirmación y idempotencia"]
 G --> H["Proyecto DRAFT"]
```

Nunca pintar `approved_for_scoring`, `scored`, `mvp_candidate` o `production_candidate` como “Proyecto aprobado”. Vista debe diferenciar estado legacy de demanda y `ProjectInitiationAuthorization` propuesto del SDD-14. Si existe `initiative_project_links`, mostrar enlace a proyecto, sin permitir duplicados.

### 6.2 Planificación y ejecución
En ficha DRAFT, el PM ve checklist de requisitos faltantes (objetivo, alcance, fechas, sponsor, PM, hito). Botón **Confirmar planificación** está habilitado solo si el permiso y estado permiten la acción; backend valida nuevamente. Tareas muestran responsable y fecha, sin prometer cálculos automáticos de avance. `progress_reported_pct` se rotula siempre “**Avance reportado por PM**” y su fecha. Si no existe, “Sin reporte”; nunca mostrar 0% inventado.

### 6.3 Cierre con segregación
PM abre `Solicitar cierre` y adjunta evidencia/resumen; el sponsor autorizado **distinto del solicitante** ve `Aprobar` / `Devolver para ajustes`. Dialog exige motivo cuando corresponde y muestra consecuencias. Confirmación envía `expected_revision`; error 409 ofrece actualizar ficha, no reintenta ciegamente. No ofrecer cierre directo en una respuesta del asistente IA.

## 7. Patrón UX para Agent Contracts, Master Mesh y PROXI

### 7.1 Propuesta agéntica legible
El panel de IA contiene: identidad/capacidad `agent_id`, título “**Sugerencia de IA**”, `run_id`, fuente y fecha de cada dato, información faltante, propuesta estructurada, advertencia de límites y acciones **Copiar**, **Descartar** y (solo si el flujo lo permite) **Revisar y aplicar**. “Aplicar” abre formulario/confirmación del caso de uso humano gobernado; **no realiza write desde la tool**.

### 7.2 Master Mesh y Harness
Mostrar “Asistente de Ayniq” como entrada principal, sin forzar selección de agente. El Master Mesh propone qué especialistas invocar; Harness gestiona ejecución. En interfaz avanzada se puede ver qué agentes participaron, duración y fuentes. La ruta de razonamiento privada no debe exponerse: mostrar acciones, herramientas, decisiones y evidencia permitidas.

### 7.3 PROXI: decisión versus ejecución
Para usuarios operadores/auditores: cada línea de `proxi_decisions` distingue:
- **Decision:** `ALLOW`/`DENY`, policy_version, reason codes sanitizados.
- **Mode:** `SHADOW` o `ENFORCING`.
- **Observed enforcement:** comprobado/pendiente. **No mostrar “Bloqueado” si solo fue sugerido en modo sombra**.
- **Route:** clase `light/general/reasoning`, agente elegido y modelo aprobado si visible.
- **Costo estimado** versus **consumo observado** en columnas separadas.
- **Trace ID**, fecha, proyecto autorizado y acceso al registro autorizado.

### 7.4 Autonomía A0–A4
Mostrar autonomía del Agent Contract según SDD-19 con texto: A0 Informar, A1 Recomendar, A2 Preparar, A3 Ejecutar reversible, A4 Ejecutar crítico. El MVP limita a A0/A1. No convertir silenciosamente escala `L0–L2` de schema v0.1 a `A0–A4`; interfaz usará una tabla versionada de compatibilidad y mostrará “sin mapear” si contrato no tiene asignación ratificada.

## 8. Costos y presupuesto del proyecto: pantallas y semántica

```text
PROYECTO > Consumo IA                       [Últimos 30 días]
Costo atribuible (USD)       [monto o Sin datos]
Facturado conciliado         [monto o No disponible]
No atribuido                 [monto o No disponible]
Presupuesto asignado         [límite aprobado o No configurado]
-----------------------------------------------------------------
Costo por consulta | Runs | Tokens observados | Costo por resultado válido
Modelos            | Tools | Infra asignada    | Revisión humana*
* Solo si existe registro real de tiempo/costo imputado.
-----------------------------------------------------------------
[Serie diaria con fecha as_of] [Desglose por agente] [Ver fuentes]
```

La vista debe distinguir `billed`, `attributed` y `unattributed`. No sumar `billed + attributed` como gasto duplicado. Si no hay tarifas/versiones/uso real, presentar “No disponible”; **no $0 inventado**. `cost_per_trusted_outcome` es nulo si no existen resultados aceptados. Presupuesto global sugerido de GCP US$25/mes es alerta, no límite automático ni costo observado del proyecto. Un bloqueo por exceso solo aparece cuando PROXI realmente está **ENFORCING** y el ledger lo confirma.

KPIs a mostrar inicialmente: costo atribuible por proyecto/periodo, consultas, tokens observados si hay datos, modelo, presupuesto, calidad y fecha `data_as_of`. Cualquier costo de Cloud Run/BQ/Firestore compartido requiere método de atribución visible.

## 9. Estados de interfaz, errores y recuperación

| Estado de UI | Comportamiento |
|---|---|
| `loading` | Skeleton sin valores ficticios |
| `empty` | Explicar ausencia y ofrecer acción permitida |
| `no_permission` | 403/404 sin revelar recursos ajenos |
| `unauthenticated` | Redirigir a login, no mostrar datos previos |
| `revision_conflict` | 409: recargar, comparar versión, preservar texto no confirmado localmente |
| `dependency_unavailable` | 502/503: mostrar indisponibilidad, conservar acciones manuales seguras |
| `ai_insufficient_evidence` | Abstención y datos faltantes, sin proponer certezas |
| `analytics_stale` | Watermark, fecha/corte y aviso de datos desactualizados |
| `proxi_shadow` | Etiqueta “Decisión simulada, no aplicada” |
| `budget_unknown` | “Sin presupuesto configurado” / “Consumo no observado” |
| `success` | Confirmar **solo** cuando respuesta backend declara commit/verificación |
| `offline` | No prometer sincronización offline ni cachés de mutaciones |

**Protección UX:** evitar dobles envíos de POST, pero depender de idempotencia backend; no guardar JWT, Business Cases sensibles ni documentos privados en almacenamiento inseguro del navegador.

## 10. Accesibilidad, diseño de interacción y consistencia

**Objetivo de validación:** WCAG 2.2 AA como referencia de aceptación de producto (pendiente pruebas), navegación teclado completa, foco visible, labels accesibles, contraste contrastado, feedback no dependiente solo de color, tablas con encabezados, mensajes de error asociados a campo, soporte zoom 200%, pantallas de 320 px sin pérdida de funciones core. Usar `aria-live` apropiado para respuestas async, respetar reduced motion y evitar animaciones que bloqueen lectura.

**Criterios visuales de trabajo:** menú lateral desktop, encabezado con proyecto actual, colores moderados, tarjetas métricas con fuente, tablas legibles, filtros persistentes en query params autorizados, responsive sin experiencia inferior de seguridad. **Paleta/figma/tokens no quedan aprobados por este documento**; establecerlos en prototipo visual antes de implementación web.

## 11. Componentes, contratos y trazabilidad (vista → backend)

- `RoleAwareNav` consume permisos/roles autorizados desde `GET /api/v1/me`; no confiar solo en ocultar opciones.
- `ProjectSwitcher` muestra únicamente proyectos de `GET /api/v1/projects` scoped; al cambiar proyecto se regenera contexto de IA y se verifica project membership.
- `ProposalPanel` consume `POST /api/v1/projects/{id}/ai/proposals` (objetivo); no asume disponibilidad inmediata de agentes nuevos.
- `CostBreakdown` consume API propuesta por SDD-19 y exige `cost_semantics`, fecha, moneda y `attribution_method`.
- `HumanApprovalDialog` aplica SDD-14: `authorization_id` con decisión humana explícita para convertir iniciativa y doble función PM/sponsor para cierre.
- `AuditTimeline` usa `/activity` scoped; solo campos de auditoría autorizados, sin tokens ni prompts completos.

**No sustituir autorización backend por validación en Next.js.** El BFF gestiona sesión/CSRF; la API protege transiciones, membresías, estado y revisión.

## 12. Criterios de aceptación UX (CA-UX)

| ID | Escenario | Resultado exigido |
|---|---|---|
| CA-UX-01 | Usuario no autenticado abre deep link de proyecto | No se renderizan datos; login seguro |
| CA-UX-02 | Usuario sin permiso intenta URL de otro proyecto | UI 403/404 uniforme sin fugas |
| CA-UX-03 | Iniciativa `approved_for_scoring` sin autorización | No muestra “Crear proyecto autorizado” |
| CA-UX-04 | Se intenta doble clic en crear proyecto | Resultado único; backend idempotente |
| CA-UX-05 | PM reporta 65% y tareas 100% DONE | Mostrar 65% “reportado”; no recalcular a 100% |
| CA-UX-06 | Sin fecha fin planificada | “Sin fecha”, no atraso calculado ficticio |
| CA-UX-07 | Agente sugiere plan/estado/cierre | Panel indica propuesta, no cambia estado sin usuario |
| CA-UX-08 | Sponsor distinto aprueba cierre válido | Cambio confirmado por backend; auditoría visible |
| CA-UX-09 | PM intenta autoaprobar cierre | Botón ausente/inhabilitado y API rechaza |
| CA-UX-10 | PROXI en SHADOW sugiere DENY | UI no afirma bloqueo ejecutado |
| CA-UX-11 | Costo sin tokens/precio real | “No disponible”, no 0 inventado |
| CA-UX-12 | Billed y attributed para misma ejecución | Etiquetas y sumatorias separadas |
| CA-UX-13 | Datos BigQuery atrasados | Fecha de actualización y advertencia |
| CA-UX-14 | Gemini no disponible | Usuario puede consultar y operar manualmente funciones permitidas |
| CA-UX-15 | Mobile 320/375 px y teclado completo | Operaciones centrales usables |
| CA-UX-16 | JSON error 409 en actualización de tarea | Estado no cambia, UI ofrece actualización |
| CA-UX-17 | Revocación de membresía en sesión | Se retiran datos/acciones en solicitud siguiente |
| CA-UX-18 | Agente nuevo sin contrato aprobado | No se presenta como disponible para uso operativo |

No están ejecutados. Registrar capturas de prototipos, testing responsive, pruebas con roles reales/fakes, fixtures y evidencia de revisión de accesibilidad antes de indicar PASS.

## 13. Backlog UX y fases

| Historia | Alcance | Prioridad |
|---|---|---|
| AYN-UX-001 | Design system y AppShell responsive | P0 |
| AYN-UX-002 | Login Google OIDC, sesión y role-aware navigation | P0 |
| AYN-UX-003 | Iniciativas, intake DataGob y decisión de inicio | P0 |
| AYN-UX-004 | Proyectos: listado, alta, detalle y selector de ámbito | P0 |
| AYN-UX-005 | Plan, hitos, tareas y progreso reportado | P0 |
| AYN-UX-006 | Cierre humano y timeline | P0 |
| AYN-UX-007 | Dashboard scoped con KPIs de fuente conocida | P0 |
| AYN-UX-008 | Riesgos/incidencias | P1 |
| AYN-UX-009 | Panel de propuestas IA con fuentes/contrato | P1 |
| AYN-UX-010 | AgentOps y FinOps proyecto (showback) | P1 |
| AYN-UX-011 | Decisiones PROXI (admin/auditor) | P2 |
| AYN-UX-012 | QA WCAG 2.2 AA, mobile y regresión de permisos | P0 |

## 14. Decisiones abiertas y riesgos

| ID | Decisión | Propuesta |
|---|---|---|
| DEC-15-01 | Identidad visual | Inspirarse en SmartRoute, definir tokens originales Ayniq |
| DEC-15-02 | Navegación principal | Mi espacio / Iniciativas / Proyectos / Portafolio; administración condicional |
| DEC-15-03 | IA como panel o chat dedicado | Panel contextual + pestaña Asistente, sin forzar flujo conversacional |
| DEC-15-04 | Presupuesto por proyecto | Mostrar cuando exista política registrada; nunca inventar saldo |
| DEC-15-05 | PROXI visible al usuario | Solo señales comprensibles; detalle para auditor/admin |
| DEC-15-06 | Avance | Etiqueta siempre “avance reportado por PM” |
| DEC-15-07 | Prototipos de alta fidelidad | Elaborar después de ratificar mapa UX y tokens; no afirmar que ya existen |
| DEC-15-08 | Gestión de permisos UI | Guards server-side con capacidades contextuales, no solo roles globales |

**Riesgos principales:** navegación que parece permitir operaciones que backend no autoriza, mensajes que confunden scoring con autorización, cifras financieras sin procedencia, sugerencias IA que aparentan aprobaciones y pantallas móviles incompletas.

## 15. Definición de listo y cierre documental

Para desarrollar una pantalla: estado del recurso/actor definido, permiso y API verificables, esquema de datos, mensajes de validación, estados vacíos/falla, accesibilidad, prueba positiva/negativa y prototipo revisado. Para cerrar desarrollo: screenshot desktop/móvil, contrato API, QA auth negativo y pruebas por casos con resultados observados.

**Dependencia:** ratificar decisiones pendientes de SDD-10/11/12/14/16/19; posteriormente realizar wireframes/high fidelity, no alterar rama main ni desplegar recursos solo por diseño.

---
**Estado verificable a la fecha:** documento funcional, **sin** prototipos gráficos, componentes React ni despliegue. El producto no se considera implementado por tener pantallas documentadas.
