# Acta de cierre documental — SDD AYNIQ V1

**Fecha de corte:** 29 de noviembre de 2026  
**Estado del cierre:** **BASELINE DOCUMENTAL INTEGRADA — CONDICIONADA**. Requiere validación/ratificación de decisiones de negocio y seguridad; **NO** equivale a arquitectura aprobada formalmente, code complete, pruebas PASS, Cloud Run desplegado ni GO productivo.  
**Ubicación:** `JuliusCordova/gestionportafolio_upn`, rama `fase-2`.

## 1. Decisión de cierre

Se establece una **línea base de diseño V1** suficientemente especificada para dividir la construcción en dos frentes independientes (**backend** y **UX Claude**), con contratos y pruebas definidos. La línea base se congela **por referencia a documentos GitHub de rama**, sin impedir revisiones mediante PR y control de cambios.

**No es un acta de aceptación de producto:** no se ha ejecutado evaluación del software AYNIQ, ni se han aprobado formalmente los gates humanos abiertos, ni se ha creado infraestructura. Las decisiones aquí marcadas **recomendación de diseño** siguen pendientes de ratificación del sponsor/PO/seguridad.

## 2. Paquete SDD y cobertura cruzada

| Documento | Alcance cubierto | Estado |
|---|---|---|
| [SDD-10](SDD-10-ALCANCE-FUNCIONAL-Y-FLUJOS.md) | Módulos V1, actores, lifecycle proyectos, avance manual, criterios CA-AYN | Baseline definida |
| [SDD-11](SDD-11-IDENTIDAD-ROLES-Y-AUTORIZACIONES.md) | OIDC, RBAC/ABAC, membresías y separación de funciones | Baseline definida; proveedor/identidad final pendiente |
| [SDD-12](SDD-12-MODELO-DATOS-FIRESTORE.md) | Documentos Firestore, transacciones, unicidad, auditoría/outbox | Baseline definida; extender por SDD-19 |
| [SDD-13](SDD-13-BIGQUERY-ANALITICA-Y-AGENTOPS.md) | Datos analíticos, KPIs, AgentOps, calidad y reconciliación | Baseline definida; extender por SDD-19 |
| [SDD-14](SDD-14-CONTRATOS-API-EVENTOS-Y-ESTADOS.md) | APIs reales verificadas DataGob versus nuevas propuestas AYNIQ, autorización iniciativa | Baseline definida; requiere gate humano |
| [SDD-15](SDD-15-UX-UI-NAVEGACION-Y-PROTOTIPOS.md) | Roles, pantallas, interacción, IA/PROXI y FinOps | Baseline funcional; prototipos aún pendientes |
| [SDD-16](SDD-16-CONTRATOS-AGENTICOS-Y-GOBIERNO.md) | Agent Contract, Tool Contract, ejecución, ADK y evaluación | Baseline definida; schemas declarativos sin runtime |
| [SDD-17](SDD-17-OPERACION-DESPLIEGUE-Y-SEGURIDAD.md) | Cloud Run, entornos, IAM, CI/CD, runbooks, rollback y SRE | Baseline operacional; recursos pendientes |
| [SDD-18](SDD-18-ESTRATEGIA-PRUEBAS-EVALS-Y-CALIDAD.md) | Calidad por capa, evaluación LLM y agentes, ataques, evidencias y gates | Plan de QA; ninguna prueba ejecutada |
| [SDD-19](SDD-19-MASTER-MESH-HARNESS-PROXI-FINOPS.md) | Master Mesh transversal, Harness, PROXI, model routing, costo y presupuesto por proyecto | Extensión arquitectónica; enforcement pendiente |

Numeración SDD conserva el orden de creación, no implica que la implementación de SDD-19 preceda a SDD-17. El índice y enlaces documentales son el source of truth de la línea base.

## 3. Arquitectura objetivo que se conserva

```mermaid
flowchart LR
 UX["Ayniq Web · UI Claude"] --> BFF["Next.js BFF · OIDC"]
 BFF --> API["Cloud Run privado · FastAPI AYNIQ"]
 API --> GUARD["AuthZ + Application/Domain"]
 API --> PX["PROXI · Policy shadow→enforcing por gate"]
 PX --> HM["Harness + Master Mesh transversal"]
 HM --> ADK["Agentes DataGob existentes / AYNIQ propuestos"]
 HM --> ROUTER["Model Router / Gateway"]
 GUARD --> FS[("Firestore · operacional")]
 GUARD --> OB["Outbox + audit"]
 OB --> BQ[("BigQuery marts")]
 HM --> AOPS["AgentOps"]
 ROUTER --> AOPS
 AOPS --> COST["Ledger/showback por proyecto"]
```

- Frontend en rama/entrega Claude: presentación y mocks **sin** auth real ni Firestore cliente.
- Backend Hexagonal Slice con rutas `/api/v1` nuevas y compatibilidad de DataGob; API privada con identidad de servicio y usuario final verificados.
- Firestore como autoridad de estado, BigQuery como analítica derivada; `project_id` fuente para atribución costo.
- Modelos/Agentes: DataGob ADK existente como fuente verificable, AYNIQ Planning/Status/Risk **propuestos**, A0/A1 V1.
- PROXI **decision & control plane**, no proxy de modelos ni segundo orquestador; Master Mesh selecciona delegados, Harness ejecuta.
- FinOps: diferenciar `billed`, `attributed`, `unattributed` y costo por outcome solo con resultados aceptados.

## 4. Decisiones ya establecidas como **recomendación de diseño**

| ID | Recomendación | Restricción |
|---|---|---|
| ARCH-01 | Mantener DataGob original independiente y reutilizar compatibilidad selectiva | No editar el repo fuente ni `main` |
| ARCH-02 | Usar patrón DevPattern Hexagonal Slice | Domain nunca depende de FastAPI/Firestore/ADK |
| ARCH-03 | Navegador→BFF→API privada; no SDK Firestore en browser | Autorización por backend |
| ARCH-04 | Progreso manual `progress_reported_pct` 0..100 | Nunca inferir 100% de tareas |
| ARCH-05 | 0..1 proyecto por demanda V1 | Vínculo determinista transaccional |
| ARCH-06 | Inicio y cierre de proyecto con gates humanos y SoD | Prohibir autorizar por estado `approved_for_scoring` |
| ARCH-07 | Agentes informan/recomiendan A0/A1 | No grants, approvals ni cierre por LLM |
| ARCH-08 | Master Mesh y PROXI transversales, Harness reutilizable | Modular inicial, no microservicios innecesarios |
| ARCH-09 | PROXI inicia en modo sombra | No mostrar enforcing no observado |
| ARCH-10 | Sin costo inventado; showback antes de chargeback | Tokens `NULL` ≠ cero, billed no se suma a attributed |
| ARCH-11 | UX Claude en rama separada; backend en `feat/ayniq-backend-foundation` | Integración por PR y QA |

Estos son acuerdos técnicos expresados en SDD, no decisiones de compliance, presupuesto o autoridad empresarial formalmente firmadas.

## 5. Bloqueos reales antes de implementar casos críticos

| Prioridad | ID/Gate | Decisión pendiente | Dueño propuesto | Qué se requiere |
|---|---|---|---|---|
| **Bloqueante** | B-01 / DEC-14-01/02 | Cómo se registra y verifica `ProjectInitiationAuthorization` | PO + comité + backend | Decisión humana, identidad, campo/schema, revocación y fuente única |
| **Bloqueante** | B-02 / DEC-11-01/02 | OIDC/IdP, firma de identidad BFF→API, lifecycle de sesión | Seguridad + arquitecto | Contrato ratificado y test de rechazo |
| **Bloqueante** | B-03 / AYN-001 | SHA exacto, entrypoint y OpenAPI runtime DataGob | Backend | Snapshot reproducible y mapa de dependencias |
| **Bloqueante** | B-04 / DEC-12-01/02 | Evitar doble fuente de verdad para comité / iniciativa | PO + Data | Single writer y transacción |
| **Bloqueante** | B-05 / OP-03 | IAM y políticas para API privada, demo/reset deshabilitados | Seguridad + Ops | Tests negativos y evidencia |
| **Antes de Agent UI real** | B-06 / DEC-16-02/04 + DEC-19-04 | Mapeo versionado L0–L2 a A0–A4 y modelo/limits | Arquitectura IA | Contratos y evals, A0/A1 objetivo |
| **Antes de costo real** | B-07 / DEC-19-05/07/08 | Presupuesto, precio, atribución y outcome confiable | FinOps + PO | Baseline medido y reglas de conciliación |
| **Antes de QA release** | B-08 / SDD-17/18 | GCP proyecto/región/servicio/quotas, retención, SLO, rollback | Ops + seguridad | Deploy aislado y pruebas |
| **Antes de merge UX** | B-09 / DEC-15-01/07 | Identidad visual, prototipos y requisitos móviles | UX + PO | PR con screenshots y CA-UX |

**Los bloqueos de autorización e identidad NO se cierran por escribir un documento:** se ratifican y se implementan con control de calidad. Pueden desarrollarse mocks/lecturas aisladas mientras tanto.

## 6. Matriz de entrega por responsable

| Frente | Rama / ubicación | Primer entregable | Estado |
|---|---|---|---|
| UX prototipado Claude | [Handoff](../prototipado-claude/README.md); rama recomendada `feat/ayniq-ux-prototype-claude` | UX-02 Mi espacio, UX-06 Proyectos, UX-07 Detalle | **Encargo publicado, prototipos pendientes** |
| Backend y seguridad | [Plan AYN-001](https://github.com/JuliusCordova/gestionportafolio_upn/blob/feat/ayniq-backend-foundation/fase-2/backend-foundation/AYN-001-BASELINE-Y-PLAN-TECNICO.md), rama `feat/ayniq-backend-foundation` | Baseline DataGob y API de lectura scoped | **Rama/análisis publicados, implementación pendiente** |
| Agentes/Data/FinOps | SDD-16/19/13 | Contratos y rutas de medición con QA | **Diseño, runtime pendiente** |
| QA/Release | SDD-17/18 | Framework de evidencias y negative tests | **Plan, ejecución pendiente** |

## 7. Política de cambios después del cierre

Un cambio que altere lifecycle, permiso, modelo físico Firestore, contratos API, autonomía, PROXI o costos requiere **ADR** versionado/registro de decisiones y PR contra `fase-2`, con matriz de impacto en SDDs y regresión. El diseño UX puede evolucionar libremente solo dentro de los contratos y restricciones de seguridad.

### Checklist de revisión de cambios
- [ ] Referencia SDD afectada y descripción de decisión.
- [ ] Contratos y versiones compatibles o migración propuesta.
- [ ] Impacto en roles y límites de autorización.
- [ ] Cambios en Firestore/BigQuery/AgentOps y costos.
- [ ] Evidencia de prueba o estado PENDING indicado claramente.
- [ ] Revisión técnica, revisión de PO cuando altere negocio y seguridad si cambia acceso.
- [ ] PR enlazado; sin merge a `main` por este acta.

## 8. Estado de aceptación y firmas

| Revisión | Estado |
|---|---|
| Integridad documental de SDD-10..19 | **El paquete existe en GitHub; cierre documental propuesto** |
| Validación arquitectónica de todas las decisiones | **Pendiente de revisión formal** |
| Aprobación de producto / sponsor | **Pendiente** |
| Seguridad / privacidad | **Pendiente** |
| Presupuesto / FinOps | **Pendiente** |
| Pruebas y evaluación | **Pendiente — sin ejecuciones** |
| Despliegue y aceptación operacional | **Pendiente** |

**Conclusión:** **SDD V1 cerrado a nivel de elaboración de línea base** para iniciar construcción en ramas separadas. **No cerrado como arquitectura ratificada ni como producto funcional**. Avances posteriores quedan sujetos a los gates expresos de SDD-17 y SDD-18.
