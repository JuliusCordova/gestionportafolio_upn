# AYNIQ — Decisión de producto: plataforma inicial de gestión de proyectos (Fase 2)

**Estado:** alcance funcional objetivo, pendiente detalle SDD y validación. **Fecha:** 2026-11-29.

## Decisión
AYNIQ V1 es una **base inicial para gestionar proyectos**, no únicamente una plataforma de evaluación de iniciativas de Datos e IA. Mantiene capacidades de ATLAS DataGob (intake, clasificación, políticas, scoring, comité, agentes ADK) y las amplía con el ciclo de vida posterior a la aprobación.

### Alcance MVP
| ID | Módulo | Capacidades V1 | Origen |
|---|---|---|---|
| PM-01 | Iniciativas | Intake, priorización, validación y aprobación | Reutilizar DataGob |
| PM-02 | Proyectos | Alta a partir de iniciativa aprobada; alta directa gobernada según rol; ficha, código, sponsor y director | Nuevo |
| PM-03 | Planificación | Objetivos, alcance, fechas, responsable, hitos y entregables | Nuevo |
| PM-04 | Ejecución y seguimiento | Tareas simples, avance declarado, estados y comentarios | Nuevo |
| PM-05 | Riesgos/incidencias | Probabilidad, impacto, dueño, tratamiento, estado, acciones | Nuevo |
| PM-06 | Portafolio/dashboard | Indicadores de iniciativas, proyectos, próximos hitos y atrasos | Ampliar DataGob |
| PM-07 | Asistente IA | Apoyo a definición, resumen de estado, riesgos sugeridos; sin mutaciones autónomas | Extender ADK |
| PM-08 | Administración | Google OIDC, RBAC, ownership de proyectos, auditoría y roles | Ampliar seguridad existente |
| PM-09 | Cierre | Informe de resultados, cierre aprobado y lecciones aprendidas básicas | Nuevo |

## Límites de alcance inicial
- No implementar en V1 un reemplazo completo de Microsoft Project/Jira: sin Gantt avanzado, motor CPM/EVM integral, timesheets, facturación, ERP ni gestión multiproyecto compleja.
- No crear un nuevo motor LLM: reutilizar ADK/Gemini verificado y extender herramientas con permisos.
- No permitir que la IA apruebe iniciativas, cambie estados críticos, asigne roles o cierre proyectos sin autorización humana.
- Mantener el plazo académico de seis semanas como restricción del caso UPN; no confundirlo con duración de los proyectos que AYNIQ gestione.

## Modelo conceptual nuevo
```mermaid
erDiagram
    INITIATIVE ||--o| PROJECT : "origina opcionalmente"
    PROJECT ||--o{ MILESTONE : "planifica"
    PROJECT ||--o{ TASK : "contiene"
    PROJECT ||--o{ RISK : "identifica"
    PROJECT ||--o{ ISSUE : "registra"
    PROJECT ||--o{ PROJECT_EVENT : "audita"
    USER ||--o{ PROJECT_MEMBERSHIP : "participa"
    PROJECT ||--o{ PROJECT_MEMBERSHIP : "asigna"
```
- `initiative_id` opcional en proyectos, según política de alta directa; nunca equiparar iniciativa y proyecto.
- Al aprobarse una iniciativa, la creación de proyecto requiere acción explícita de usuario autorizado.
- Relación de origen propuesta: una iniciativa como máximo origina un proyecto V1; reevaluar antes de permitir programas/proyectos hijos.
- Esquemas Firestore y BigQuery son **pendientes**: no dar por implementadas nuevas colecciones.
- Definir owner, sponsor, project_manager, miembros y permisos por proyecto para evitar acceso transversal.

## Primer flujo de proyecto
`INICIATIVA REGISTRADA → EVALUADA → APROBADA → PROYECTO BORRADOR → PLANIFICADO → EN EJECUCIÓN → CERRADO`. Rechazo y reformulación pertenecen al ciclo de la iniciativa. Un proyecto podrá suspenderse o cancelarse según transiciones y autorizaciones aún por especificar.

## SDD por cerrar antes de programar
1. SDD-10: mapa funcional, actores, estados y alcance MVP.
2. SDD-11: RBAC/ABAC y reglas de propiedad de proyecto.
3. SDD-12: esquema Firestore de proyectos, hitos, tareas, riesgos y sesiones.
4. SDD-13: métricas BigQuery, hechos y dimensiones de proyectos.
5. SDD-14: endpoints REST y eventos; conservar contratos heredados.
6. SDD-15: navegación, prototipos y flujos UX.
7. SDD-16..18: extensión ADK, despliegue/seguridad, pruebas y criterios de aceptación.

## Contratos pendientes clave
- Crear proyecto desde iniciativa aprobada sin duplicados.
- Alta directa con permiso específico y justificación.
- CRUD de hitos/tareas/riesgos autorizado y con control de versiones.
- Avance de proyecto: definir fórmula (manual vs ponderación de tareas/hitos) antes de mostrar KPIs.
- Solo project_manager / administradores u otros roles expresamente autorizados pueden cambiar fase o cerrar.
- Audit trail inmutable a nivel de aplicación para toda transición crítica.

## Referencias
- [Fase 2](README.md)
- [Arquitectura AYNIQ](02-ARQUITECTURA-AYNIQ.md)
- [GCP Firestore BigQuery](04-GCP-FIRESTORE-BIGQUERY.md)
- [SDD maestro Fase 1](../sdd/00-SDD-MAESTRO.md)
- [ATLAS DataGob](https://github.com/JuliusCordova/portafoliodatagob)
- [DevPattern](https://github.com/JuliusCordova/DevPattern)
