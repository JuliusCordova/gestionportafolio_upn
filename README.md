# ATLAS DataGob | UPN — Administración de Proyectos de Software

Proyecto académico del **Grupo 5**, VIII ciclo, Universidad Privada del Norte. Implantación simulada de una plataforma agéntica para gestionar demandas de datos, analítica e IA.

**Línea base única (24/10/2026): 6 semanas · S/ 110,000 (est.) · payback 1.5 años (est., hipótesis académica).** La organización piloto, sponsor y cifras del negocio son **ficticios**. No se atribuyen aprobaciones ni firmas reales.

## Documentos
- [S01: Caso de negocio, enfoque, FAE/APO](entregas/S01_Taller1.md).
- [S02: Acuerdo, acta, interesados, alcance, EDT, RACI y recursos](entregas/S02_Taller2.md).
- [SDD maestro de desarrollo agéntico asistido](sdd/00-SDD-MAESTRO.md).
- [Agentes, reglas y controles](sdd/01-ARQUITECTURA-AGENTICA.md).
- [API, datos y eventos](sdd/02-CONTRATOS-Y-DATOS.md).
- [Épicas, historias y criterios](sdd/03-BACKLOG-Y-ACEPTACION.md).
- [Pruebas y controles de entrega](sdd/04-VALIDACION-Y-OPERACION.md).
- [Matriz de trazabilidad académica y técnica](gestion/TRAZABILIDAD-UPN.md).
- [Plan de seis semanas y dependencias](gestion/PLAN-6-SEMANAS.md).

## Relación con el producto de referencia
**Fuente técnica, no copiada a este repositorio:** https://github.com/JuliusCordova/portafoliodatagob

El repositorio UPN es la **fuente de verdad de la gestión académica y del alcance del piloto de seis semanas**. El repositorio técnico contiene el software existente, documentación de arquitectura, políticas, pruebas y guías operativas que se reutilizan como referencias. No se afirma que todas las capacidades estén implantadas ni que exista certificación productiva.

## Equipo
- Julio César Córdova Díaz — gerente del proyecto y líder técnico/arquitectura GCP.
- Oliver Jhonatan Cueva López — analista funcional.
- Jorge Luis Caballero Andrada — calidad.
- Nicol Grijaldo Chicana Chicana — negocio y gestión del cambio.

## Pendientes de evidencia
URL de carpeta compartida; evidencia del curso autoinstructivo individual; revisión cruzada por otro equipo; aceptación simulada documentada del sponsor; métricas observadas de la prueba piloto.

## Arquitectura estandarizada
- [Arquitectura de software Hexagonal Slice (ADR-002)](sdd/05-ARQUITECTURA-HEXAGONAL.md)
- [Arquitectura de componentes y despliegue GCP (ADR-003)](sdd/06-ARQUITECTURA-COMPONENTES-GCP.md)
- [Decisiones y estándares: ADR-002 a ADR-006](sdd/07-ADR-ESTANDARES.md)

Patrones fuente: [DevPattern Hexagonal Slice](https://github.com/JuliusCordova/DevPattern/blob/main/patterns/architecture/hexagonal-slice/README.md) y [DevPattern GCP](https://github.com/JuliusCordova/DevPattern/blob/main/agentic-reference-architectures/gcp.md). El backend UPN se especifica como arquitectura **objetivo**; no se declara que el código del repositorio técnico ya haya sido refactorizado.

## ADK, modelos de datos y metadatos canónicos
- [SDD 08 — Agentes programados en Google ADK y diagramas Mermaid](sdd/08-ADK-AGENTES-Y-ORQUESTACION.md)
- [SDD 09 — Modelo canónico/ER y metadatos AgentOps](sdd/09-MODELOS-DATOS-Y-METADATOS.md)
- [Diccionario JSON DataGob v0.3.0](modelos/canonical/data_dictionary.json)
- [Catálogo de dominios](modelos/catalogos/domains.json), [políticas](modelos/catalogos/policies.json) y [patrones GCP](modelos/catalogos/architecture_patterns.json)
- [Contrato AgentOps JSON v1.1.0](modelos/agentops/agentops_contract_v1.json) y [SQL analítico de referencia](modelos/agentops/bigquery_schema_v1.sql)
- [Relaciones canónicas en el repositorio fuente](https://github.com/JuliusCordova/portafoliodatagob/blob/main/data/canonical/entity_relationship_model.json) (referenciadas y diagramadas en SDD 09; archivo sin duplicar).

**ADK confirmado** en el código del producto original; UPN conserva definiciones y diagramas. Las 8 capacidades del mapa conceptual no se presentan como 8 subagentes implementados.

## Carpeta docente UPN — evidencia B13

La carpeta compartida del grupo se identifica como **`202602 / AdmiProy / g5`** en el OneDrive del docente. [Abrir carpeta g5](https://comunidadupnedu-my.sharepoint.com/:f:/r/personal/jesws_rodriguez_upn_pe/_layouts/15/onedrive.aspx?id=%2Fpersonal%2Fjesws%5Frodriguez%5Fupn%5Fpe%2FDocuments%2F202602%2FAdmiProy%2Fg5&share=cgp9ivBBCBxySIhgN7OessBMEgUDBOfjXu7hQdGLP517FhB9nA). La invitación de edición y las subcarpetas EF/T1/T2 están respaldadas por las capturas aportadas; el acceso de terceros no fue probado independientemente. [Registro de evidencias](gestion/B13-EVIDENCIA-CARPETAS-ONEDRIVE.md).

## GitHub Projects — B06 / IMP-03

[Registro de evidencia B06](gestion/B06-EVIDENCIA-GITHUB-PROJECTS.md) · [Project #1](https://github.com/users/JuliusCordova/projects/1). Board nativo, nueve issues Done y URL constatados; #2 cerrado. Publicación de los binarios de las capturas, permisos del Project privado y Word §14.1 pendientes.
