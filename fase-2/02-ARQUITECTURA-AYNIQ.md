# AYNIQ — Arquitectura, RBAC y despliegue objetivo

## Topología objetivo
```mermaid
flowchart TB
 U[Usuario] --> ID[Google OIDC / proveedor de identidad]
 U --> WEB[Cloud Run atlas-ayniq-web / Next.js]
 WEB --> BFF[BFF: sesión validada, proxy server-side]
 BFF -->|identidad servicio a servicio| API[Cloud Run atlas-ayniq-api / FastAPI]
 API --> AUTH[AuthN OIDC + AuthZ RBAC y ownership]
 AUTH --> UC[Use cases Hexagonal Slice]
 UC --> ADK[Google ADK / Gemini]
 UC --> FS[(Firestore aislado AYNIQ)]
 UC --> CAT[Catálogos versionados]
 UC --> AUD[Audit / Cloud Logging]
```

**Servicio `atlas-ayniq-api`:** Cloud Run **privado**. No asumir que CORS reemplaza autenticación. Permitir invocación solo desde identidad del BFF por IAM. Validar usuario/sesión en BFF, transmitir contexto confiable al backend mediante mecanismo protegido (no fiarse de headers enviados por navegador). Los endpoints API deben aplicar autorización por recurso independientemente del menú mostrado.

## Matriz de roles (objetivo de AYNIQ)
| Rol de producto | Rol fuente DataGob | Alcance |
|---|---|---|
| Administrador | `platform_admin` | Usuarios/roles, configuración controlada y auditoría |
| Solicitante / Data Owner | `data_owner` | Crear demandas, revisar **las propias** y confirmar caso de negocio |
| Data Steward | `data_steward` | Gestionar calidad/registro y preparar información |
| Arquitecto de Datos | `data_architect` | Validación de arquitectura y cumplimiento |
| Miembro de Comité | `committee_member` | Evaluación y decisión documentada, según competencia |
| Ejecutivo / Sponsor | `executive` | Portafolio e indicadores de alcance autorizado |
| Auditor | **nuevo** `auditor` | Acceso solo lectura a trazas y decisiones autorizadas |

`viewer` ya existe como rol técnico en DataGob y puede conservarse para acceso limitado; no confundirlo con auditor. **RBAC no basta para aislamiento:** aplicar controles de pertenencia, acceso por demanda, ámbito y estado; un Data Owner no debe ver arbitrariamente las demandas de otros. Segregar funciones: el autor de la demanda no la aprueba por el solo hecho de crearla.

## Hallazgo de seguridad del origen
En DataGob `services/authz.py` se permiten `ATLAS_AUTH_MODE=disabled|header`; en `apps/web/src/app/api/_lib/identity.ts` existe `ATLAS_WEB_IDENTITY_MODE=disabled|static|passthrough`. Son mecanismos de MVP o demo, no autenticación Google/OIDC completa. AYNIQ **no** habilitará `disabled` ni cabeceras de usuario/roles sin verificación de origen en despliegue externo. El frontend no será autoridad de roles.

## Datos y sesiones
- `ATLAS_DEMAND_REPOSITORY=firestore`, `ATLAS_FIRESTORE_PROJECT`, `ATLAS_FIRESTORE_DATABASE` y `ATLAS_FIRESTORE_COLLECTION` deben resolverse hacia recursos de AYNIQ, **no** a la colección de DataGob original.
- Revisar `replace_all` de `FirestoreDemandRepository` porque reemplaza el conjunto y elimina documentos obsoletos: operaciones de reset solo en demo aislada, nunca con datos operativos.
- Persistir usuarios, asignaciones de roles y trazabilidad con reglas de acceso; estado ADK durable en entorno Cloud Run y sin credenciales dentro del repositorio.
- Deshabilitar datos sintéticos/reset para identidades normales.

## Responsabilidades DevPattern
- `features/identity`: `VerifyIdentity`, `AuthorizeAction`, `ManageAssignments`; puertos `IdentityProviderPort`, `UserRoleRepository`, `AuditPort`.
- `features/intake`: sesión conversacional, caso de negocio, confirmación; agentes como adaptadores, no como motor de permisos.
- `features/portfolio`: consultas filtradas por permisos/propiedad, scoring y decisiones separadas.
- Mantener pruebas unitarias en dominio/aplicación con fakes, contratos en adaptadores, integraciones GCP aisladas.

## Cloud Run
- `atlas-ayniq-web` y `atlas-ayniq-api` son nombres **propuestos, no desplegados**.
- Cuentas de servicio separadas con IAM mínimo, Secret Manager, logging sin secretos y políticas de acceso.
- Publicar solo tras aprobar pruebas de identidad, invocación web→API, permisos por demanda, regresión y rollback.
- No crear recursos ni desplegar automáticamente por la existencia de este diseño.
