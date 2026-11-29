# Fase 2 — AYNIQ

**Estado:** línea base documental SDD V1 integrada para iniciar construcción, **condicionada a ratificación de decisiones bloqueantes**; no equivale a arquitectura formalmente aprobada, software implementado, pruebas superadas ni Cloud Run desplegado.

## Objetivo
Construir **AYNIQ**, una variante de ATLAS DataGob con experiencia web renovada, siguiendo el estilo funcional/visual de SmartRoute AI y el patrón **Hexagonal Slice** de DevPattern, reutilizando la lógica, APIs y agentes verificados de `JuliusCordova/portafoliodatagob`. La variante académica vive en `JuliusCordova/gestionportafolio_upn`, rama `fase-2`; no modificar el producto fuente ni la rama `main` sin decisión separada.

## Entregables de Fase 2
1. Matriz de reutilización del backend y contratos: [01](01-MATRIZ-REUTILIZACION.md).
2. Arquitectura objetivo, identidad, aislamiento y despliegue: [02](02-ARQUITECTURA-AYNIQ.md).
3. Backlog técnico verificable, pruebas y criterios de aceptación: [03](03-BACKLOG-Y-GATES.md).
4. Arquitectura GCP/Firestore/BigQuery y región `us-central1`: [04](04-GCP-FIRESTORE-BIGQUERY.md).
5. Alcance extendido a gestión inicial de proyectos: [05](05-ALCANCE-PROYECTOS-V1.md).
6. **SDD-10** — módulos V1, actores, flujos, estados, reglas y criterios de aceptación: [SDD-10](sdd/SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md) (propuesta pendiente de ratificación; no es implementación).
7. **SDD-11** — identidad Google OIDC, RBAC + ABAC, membresías, separación de funciones y pruebas de seguridad: [SDD-11](sdd/SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md) (especificación, no implementación).
8. **SDD-12** — modelo de datos Firestore, compatibilidad DataGob, proyectos, membresías, índices, transacciones, auditoría y outbox: [SDD-12](sdd/SDD-12-MODELO-DATOS-FIRESTORE.md) (diseño, no base creada).
9. **SDD-13** — BigQuery: modelo dimensional, KPIs de proyectos, outbox/ingestión, calidad de datos y AgentOps: [SDD-13](sdd/SDD-13-BIGQUERY-ANALITICA-Y-AGENTOPS.md) (especificación, no datasets creados).
10. **SDD-14** — compatibilidad REST DataGob, endpoints nuevos de gestión de proyectos, autorización de inicio, eventos, estados, idempotencia y contratos de prueba: [SDD-14](sdd/SDD-14-CONTRATOS-API-EVENTOS-Y-ESTADOS.md) (diseño, sin endpoints implementados).
11. **SDD-16** — contratos agénticos de agentes, herramientas, ejecución y gobierno, con JSON Schemas y catálogo: [SDD-16](sdd/SDD-16-CONTRATOS-AGENTICOS-Y-GOBIERNO.md), [contratos](contracts/) (diseño; agentes AYNIQ nuevos no implementados).
12. **SDD-19** — adaptación de la referencia agéntica v6: Master Mesh/Agent Harness, PROXI, model routing, presupuesto y costo atribuible por proyecto: [SDD-19](sdd/SDD-19-MASTER-MESH-HARNESS-PROXI-FINOPS.md) (diseño y controles pendientes).
13. **SDD-15** — experiencia UX/UI: navegación responsive por rol, iniciativas, proyectos, asistentes IA, PROXI, costos, flujos humanos y aceptación: [SDD-15](sdd/SDD-15-UX-UI-NAVEGACION-Y-PROTOTIPOS.md) (diseño funcional; sin prototipos gráficos aún).
14. **Handoff para Claude (prototipado)** — sección de trabajo UX independiente, instrucciones, entregables y checklist de revisión: [Prototipado Claude](prototipado-claude/README.md) y [CLAUDE.md](prototipado-claude/CLAUDE.md). Primer incremento: Mi espacio, listado y detalle de proyectos; **sin código de prototipo aún**.
15. **SDD-17** — operación y despliegue: Cloud Run, IAM, entornos, seguridad, runbooks y rollback: [SDD-17](sdd/SDD-17-OPERACION-DESPLIEGUE-Y-SEGURIDAD.md) (diseño, sin despliegue).
16. **SDD-18** — QA y evals: matriz de pruebas, seguridad adversarial, datasets de evaluación, criterios y evidencias: [SDD-18](sdd/SDD-18-ESTRATEGIA-PRUEBAS-EVALS-Y-CALIDAD.md) (plan, sin tests ejecutados).
17. **Acta de cierre SDD V1** — baseline documental, decisiones de diseño, bloqueos, trazabilidad e integración con Claude/backend: [Acta](sdd/SDD-CIERRE-BASELINE-V1.md) (**cierre documental condicionado; requiere ratificación y QA**).

## Decisiones
- **Marca y Cloud Run:** `atlas-ayniq-web` (Next.js) y `atlas-ayniq-api` (FastAPI). Nombres **reservados/propuestos**, no creados.
- **Persistencia:** Firestore aislado por ambiente (base o colección propia) y cuenta de servicio mínima; no apuntar a demandas del piloto original.
- **Identidad:** acceso Google/OIDC con token verificado en servidor; autorización RBAC + control por recurso y auditoría; no confiar en cabeceras `X-ATLAS-USER`/`X-ATLAS-ROLES` llegadas directamente de internet.
- **Gobierno:** agentes nunca aprueban una demanda ni asignan privilegios sin autorización humana y regla determinista.
- **Implementación incremental:** mantener contratos OpenAPI, empezar por intake/backlog, luego scoring/comité, administración de identidades y observabilidad.
- **DevPattern:** aplicar Hexagonal Slice a capacidades que se modifiquen sin refactor masivo antes de obtener una primera versión operativa.
- **Plazo:** el plan académico vigente del proyecto es de seis semanas; este documento no afirma una nueva fecha de entrega.

## Fuentes
- [ATLAS DataGob — repositorio de software](https://github.com/JuliusCordova/portafoliodatagob)
- [ATLAS OpenAPI 0.8.0](https://github.com/JuliusCordova/portafoliodatagob/blob/main/docs/api/openapi.yaml)
- [ATLAS AuthZ](https://github.com/JuliusCordova/portafoliodatagob/blob/main/apps/api/src/atlas_datagob/services/authz.py)
- [DevPattern Hexagonal Slice](https://github.com/JuliusCordova/DevPattern/tree/main/patterns/architecture/hexagonal-slice)
- [SDD UPN — arquitectura objetivo](../sdd/05-ARQUITECTURA-HEXAGONAL.md)
