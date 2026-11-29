# AYNIQ — Backlog priorizado y puertas de calidad

**Convención:** todos los elementos aparecen **PENDIENTES**, salvo la creación de esta rama y documentación. No se atribuyen pruebas ni despliegues que no se hayan ejecutado.

| ID | Orden | Historia técnica | Aceptación verificable | Estado |
|---|---:|---|---|---|
| AYN-001 | 1 | Congelar SHA de DataGob y mapear código/contratos | Commit origen registrado, dependencias, entrypoint, endpoints disponibles | Pendiente |
| AYN-002 | 2 | Crear scaffold Ayniq basado en módulos reutilizables | Build local API, health, pruebas de regresión sin servicios reales | Pendiente |
| AYN-003 | 3 | Implementar identidad Google/OIDC segura | Token válido funciona; expirado, falso y sin token → 401 | Pendiente |
| AYN-004 | 4 | RBAC + ABAC/ownership por demanda | Matriz con allow/deny; acceso ajeno → 403 o 404; admin auditado | Pendiente |
| AYN-005 | 5 | Usuarios y roles persistidos | Alta/edición/desactivación auditada; nadie autoasigna admin | Pendiente |
| AYN-006 | 6 | Nuevo frontend Next.js estilo SmartRoute | Login, navegación por rol, diseño responsive, accesibilidad | Pendiente |
| AYN-007 | 7 | Intake ADK + caso negocio | Conversación, sesión, DOCX, confirmación y registro E2E | Pendiente |
| AYN-008 | 8 | Dashboard y backlog | KPIs derivados de API, filtros, detalle, ownership | Pendiente |
| AYN-009 | 9 | Scoring, comité y decisiones | Cálculo regresión + aprobación solo comité; historial auditado | Pendiente |
| AYN-010 | 10 | Aislamiento Firestore y sesiones | Datos AYNIQ separados, IAM mínimo, pruebas de concurrencia | Pendiente |
| AYN-011 | 11 | Observabilidad AgentOps y auditoría | Correlación por traza sin secretos, fallos visibles, evidencia | Pendiente |
| AYN-012 | 12 | Despliegue en Cloud Run y QA | `atlas-ayniq-web` + `atlas-ayniq-api`, smoke, rollback | Pendiente |

## Orden de implementación
**Primer incremento vertical:** AYN-001, AYN-002, AYN-003, AYN-004 y AYN-006: login real + dashboard mínimo y backlog de solo lectura. Luego completar intake, scoring, comité, administración y telemetría. En paralelo aislar persistencia y sesiones antes de pruebas con escritura.

## Definition of Done
- Comportamiento verificable en tests automatizados, con evidencia de ejecución y commit.
- No regresiones de contratos OpenAPI ni de scoring/demanda.
- Ningún endpoint de escritura confía en rol declarado por navegador; controles de permisos en API.
- PR revisable hacia `fase-2` o commits claramente trazados; **no merge a `main`** hasta aprobación expresa.
- Despliegue marcado **PENDIENTE** hasta observar URL y smoke test `/health` 200, autenticación negativa y flujos reales.
- Evidencia académica vinculable a la entrega sin declarar funcionamiento no probado.

## Riesgos de inicio
1. Backend original puede tener configuraciones demo permisivas; activar AuthN/AuthZ antes de exponer endpoints.
2. Firestore `replace_all` y reset pueden borrar datos: usar ambiente aislado y restricciones adicionales.
3. ADK requiere credenciales, sesiones y cuota: pruebas con mocks primero, integración controlada después.
4. La nueva UX no debe alterar reglas de evaluación, comité ni scoring definidas en backend.
5. El backend no dispone necesariamente de registro real de usuarios: construir adaptador e historial de roles.

## Primer trabajo de programación
Implementar **AYN-001** (baseline reproducible del backend) y **AYN-002** (scaffold/build) en esta rama. La documentación actual no constituye implementación.
