# AYN-001 — Baseline de reutilización y plan de backend AYNIQ

**Fecha:** 2026-11-29  
**Rama aislada:** `feat/ayniq-backend-foundation` (derivada de `fase-2`).  
**Estado:** inspección de código fuente y preparación técnica **documentadas**; código de backend y tests **pendientes**.  
**Objetivo:** permitir trabajo de UX paralelo de Claude, sin choque de archivos ni permisos simulados confundidos con seguridad real.

## 1. Fuente y verificación de código

Repositorio fuente: [portafoliodatagob](https://github.com/JuliusCordova/portafoliodatagob). Se inspeccionaron directamente en la rama por defecto del repositorio (verificación de archivos y contenido en fecha de este reporte):

| Archivo original | Hecho verificado | Acción AYNIQ |
|---|---|---|
| [`services/demand_lifecycle.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/demand_lifecycle.py) | Estados de demanda reales `draft`, `approved_for_scoring`, `scored`, `mvp_candidate`, etc. | Reutilizar reglas, **no** confundir scoring con autorización de proyecto |
| [`services/demand_repository.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/demand_repository.py) | Hay `replace_all` y `append_many` en repositorios legacy; `replace_all` puede borrar registros ausentes | No importarlos como mutación transaccional de proyectos; crear repositorios por aggregate |
| [`services/authz.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/authz.py) | Uso de `ATLAS_AUTH_MODE` con modalidad demo `disabled` o `header`; existe `permission_for_request` | Nueva identidad OIDC verificada + default deny, roles y memberships scoped |
| [`api/main.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/api/main.py) | FastAPI con `/health`, intake, demandas, scoring, metadata y rutas `/demo/reset`, `/synthetic-data/generate` | Congelar contrato y no exponer rutas demo al piloto productivo |
| [`api/feature54_app.py`](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/api/feature54_app.py) | Extiende `app = main_api.app`; añade intake ADK, Business Case confirmado y AgentOps | Validar entrypoint efectivo y OpenAPI; evitar pérdida de endpoints por import errado |

**Importante:** los enlaces `main` son referencias fuente, no SHA de baseline inmutable. **Pendiente congelar SHA completo** del commit DataGob utilizado antes de la primera copia/adaptación de código; no declarar AYN-001 cerrado hasta registrar ese SHA, lockfile y test reproducible.

## 2. Frontera de trabajo con Claude

**Claude** trabaja en `feat/ayniq-ux-prototype-claude` (recomendación del handoff), siguiendo `fase-2/prototipado-claude/`: AppShell, UX-02, UX-06, UX-07, diseño visual y mocks. **No tocar sus carpetas/código de UI** desde esta rama.

**Backend/arquitectura** trabaja en `feat/ayniq-backend-foundation`: revisión source, contratos, scaffolding backend, ports/domain, mocks de API y pruebas unitarias. No alterar la UI ni sobrescribir SDDs de forma concurrente sin merge.

**Contrato de integración:** Claude implementa una abstracción de lectura/mocks sustituible por `GET /api/v1/me`, `GET /api/v1/projects` y `GET /api/v1/projects/{id}`, todos **aún no implementados**; estos contratos se estabilizarán y probarán aquí antes de conectar.

## 3. Arquitectura de la primera slice (objetivo, no código)

```mermaid
flowchart LR
 WEB["Next.js BFF — Claude"] --> AUTH["AuthN servicio + usuario final verificado"]
 AUTH --> API["FastAPI /api/v1"]
 API --> UC["Application Use Cases"]
 UC --> GUARD["RBAC/ABAC + Membership + estado"]
 GUARD --> DOM["Domain Project"]
 DOM --> PORT["ProjectRepository ports"]
 PORT --> EM["Adapter en memoria para tests"]
 PORT --> FS["Firestore ayniq-pilot — pendiente"]
 UC --> EVT["Audit + Outbox — pendiente"]
```

Se propone construir primero **API de solo lectura autorizada** para `me`, listado scoped y detalle scoped con in-memory fixtures en pruebas, **sin** necesidad de GCP para tests. Luego completar identidad OIDC y Firestore aislado antes de exponer la API a internet. No usar headers confiables enviados por el navegador como identidad real.

## 4. Requisitos de entrada y orden de implementación

| Gate | Historia | Entregable | Evidencia exigida |
|---|---|---|---|
| G0 | AYN-001 | SHA, mapa dependencias, entrada FastAPI, OpenAPI real e inventario de mutaciones de DataGob | commit/hash, snapshot OpenAPI, comparativa de rutas |
| G1 | AYN-002 | Scaffold `atlas-ayniq-api` mediante Hexagonal Slice con health local | pytest/build sin GCP |
| G2 | AYN-003 | Identidad OIDC real en BFF/API + IAM Cloud Run | positivos/negativos issuer/audience/exp |
| G3 | AYN-004/005 | Roles y scopes/membresías de proyectos; default deny; revocación | matriz allow/deny y 403/404 |
| G4 | AYN-PM-001 | `GET /me`, `GET /projects`, `GET /projects/{id}` | tests de scope y contratos |
| G5 | AYN-010 | Firestore aislado `ayniq-pilot` con repositorio seguro, revisión e idempotencia | pruebas emulator y rollback |
| G6 | AYN-011 | Audit/outbox, AgentOps; PROXI en modo sombra | tracing/QA reproducible |

**No implementar** autorización de iniciativa→proyecto hasta cerrar `ProjectInitiationAuthorization` (SDD-14). No habilitar asistentes IA con capacidad de escritura antes de implementar tool guard SDD-16/19.

## 5. Contratos de lectura propuestos para integración UX (shape ilustrativo)

**`GET /api/v1/me`**
```json
{
  "user_id": "opaque-subject-demo",
  "permissions": ["project:read"],
  "project_scopes": ["prj-demo-001"]
}
```

**`GET /api/v1/projects?limit=20&cursor=...`**
```json
{
  "items": [{"project_id":"prj-demo-001","name":"Proyecto sintético","status":"DRAFT","progress_reported_pct":null,"revision":1}],
  "next_cursor": null,
  "as_of": "2026-11-29T00:00:00Z"
}
```

**`GET /api/v1/projects/prj-demo-001`**
```json
{
  "project_id":"prj-demo-001",
  "name":"Proyecto sintético",
  "status":"DRAFT",
  "project_manager_id":"opaque-pm-demo",
  "sponsor_id":"opaque-sponsor-demo",
  "progress_reported_pct":null,
  "revision":1
}
```

Todas las respuestas son **ficticias** y su estructura definitiva depende del OpenAPI ratificado. En UI `progress_reported_pct=null` → “Sin reporte”. La paginación y el filtro de ámbito deben ejecutarse en backend; no enviar toda la cartera al navegador y filtrar localmente.

## 6. Pruebas negativas que bloquean integración

| ID | Entrada | Resultado |
|---|---|---|
| BE-01 | Sin identidad autenticada | 401, ninguna respuesta con datos |
| BE-02 | Firma, issuer o audience OIDC falsos | 401 |
| BE-03 | Solo identidad de service account, sin usuario final verificado | 401/403 |
| BE-04 | Usuario ajeno solicita `/projects/{id}` | 404/403 uniforme, sin filtrar información |
| BE-05 | Usuario con rol `viewer` sin membership | No recibe otro proyecto |
| BE-06 | Query de lista con otro `user_id` inyectado | No cambia ámbito del actor |
| BE-07 | Usuario desactivado o grant revocado | Sin nuevas lecturas protegidas |
| BE-08 | Ruta no mapeada a permiso en middleware | Default deny |
| BE-09 | `/demo/reset` u operaciones sintéticas en deploy expuesto | Bloqueadas o no instaladas |
| BE-10 | Documento proyecto sin progreso reportado | Campo nulo, no 0 artificial |
| BE-11 | Firestore `replace_all` intenta mutación de proyecto | No existe ese método en adaptador nuevo |
| BE-12 | PR UI usa mocks y backend real no está desplegado | La UI no afirma integración real |

Todos los casos **PENDIENTES**. Sin ejecutar tests ni desplegar, no declarar aprobación del gate.

## 7. Plan de integración con SDD-16/19 y FinOps

Master Mesh/Harness y PROXI son **capacidades transversales**, no dependientes del módulo Proyectos. Para V1 construir contract registry y contexto tipado con `run_id, trace_id, user_scope, project_id?`; en **modo sombra** PROXI registra una recomendación y distingue `decision` de `enforcement_observed`. Los nuevos agentes AYNIQ serán A0/A1, sin crear proyectos ni autorizar cierre. Extender AgentOps con tabla puente `run_project_attribution` y calcular `attributed/billed/unattributed` por separado: **no estimar costos reales a partir de fixtures**.

## 8. Próximos artefactos técnicos a crear en esta rama

- Inventario de dependencias y comparación OpenAPI generado vs YAML estático (requiere código ejecutado).
- `apps/api` o directorio de servicio nuevo elegido tras inspeccionar estructura, módulos y scripts existentes.
- Implementaciones `Project` domain + `ProjectReadService` + `ProjectRepository` port + `InMemoryProjectRepository` en tests.
- Pytest de lectura scoped, identidad ausente y default deny.
- Spec OpenAPI `/api/v1` versionada y snapshots de respuesta.
- Riesgos/decisiones en PR hacia `fase-2`, sin modificar rama `main`.

**Estado verificable:** únicamente este análisis de fuente y su registro en GitHub. Se requiere ejecutar build/tests y congelar SHA antes de marcar AYN-001 completado.
