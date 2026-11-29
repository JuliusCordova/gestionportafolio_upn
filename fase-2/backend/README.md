# AYNIQ Backend — primera slice de solo lectura

**Estado:** API inicial de lectura, adaptador Firestore aislado e inyección de tests sintéticos. **No desplegada en GCP**; no existe integración BFF/IAM real ni persistencia DataGob.

**Actualización:** el entrypoint del servidor requiere expresamente `AYNIQ_STORAGE_BACKEND=firestore`, `AYNIQ_GCP_PROJECT_ID`, `AYNIQ_FIRESTORE_DATABASE_ID` y `AYNIQ_OIDC_CLIENT_ID`. No se conecta a `(default)` ni activa demos anónimas. El principal `users/{sha256(issuer|sub)}` contiene `user_id`, `permissions`, `project_scopes`, `active`; lectura `projects/{project_id}` exige `project_id`, `name`, `status`, `project_manager_id`, `sponsor_id`, `progress_reported_pct`, `revision`. Los usuarios son aprovisionados **externamente por administrador autorizado**; no hay endpoint de autoalta.

**Validación realizada:** pruebas con fake Firestore sin acceso GCP; pruebas de Firestore Emulator y credenciales reales **pendientes**. Es un adaptador de lectura, no prueba de Firestore real en staging. Rama `feat/ayniq-backend-foundation`.

## Qué implementa
- `GET /health` público para health check (sin divulgar infraestructura).
- `GET /api/v1/me` exige bearer Google OIDC validado, más actor registrado y activo.
- `GET /api/v1/projects` limita a `project_scopes` del actor.
- `GET /api/v1/projects/{id}` devuelve 404 para proyecto fuera de ámbito.
- No existen endpoints de escritura, ni autorización mediante `X-ATLAS-USER`/`X-ATLAS-ROLES`.
- DTO tipados, proyecto con progreso reportado opcional; nulo ≠ cero.

## Limitaciones que bloquean producción
La fábrica `create_app()` usa repositorios vacíos por defecto y solo para tests; el servidor exige Firestore explícito y nunca monta mutaciones demo. Persisten pendientes la **provisión real** de usuarios y scopes con auditoría, políticas de roles por recurso en Firestore, paginación cursor, revisión de acceso por memberships activas y protección del BFF/IAM Cloud Run. El adaptador lee scopes persistidos en documento usuario, por lo que **revocación requiere controlar la latencia de actualización y evaluación de membership**. Aunque el bearer sea Google OIDC, la API **no debe exponerse públicamente** hasta probar service-to-service IAM y usuario final en staging.

## Entorno local
```bash
cd fase-2/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

Para levantar el servidor se necesitan variables `AYNIQ_STORAGE_BACKEND=firestore`, `AYNIQ_GCP_PROJECT_ID`, `AYNIQ_FIRESTORE_DATABASE_ID` (no `(default)`) y `AYNIQ_OIDC_CLIENT_ID` de un cliente OIDC válido, más credenciales IAM autorizadas. Sin ellas, el entrypoint no inicia (**fail closed**). No ejecutar servidor en CI sin GCP configurado. No configurar roles o permisos en headers. Para pruebas, `StubVerifier` y repositorios in-memory se inyectan expresamente en `create_app`; no hay modo demo habilitable por variable de producción.

## Instrucciones GitHub Actions
El workflow `.github/workflows/ayniq-backend-ci.yml` se ejecuta al hacer push a `feat/ayniq-backend-foundation` y en pull requests hacia `fase-2`. Reinstala dependencias, comprueba `compileall`, ejecuta pytest y verifica OpenAPI de la app de pruebas. Los resultados se consultan en el PR o la pestaña Actions. No afirmar PASS hasta que GitHub Actions lo confirme.

## Próximo incremento
Congelar SHA origen DataGob, comparar entrypoint runtime y OpenAPI, verificar adapter Firestore con Emulator, autorizar `ProjectInitiationAuthorization`, CAS/transaction/audit, integrar Cloud Run privado/OIDC, pruebas Firestore Emulator y regresión. Ver [SDD-17](../sdd/SDD-17-OPERACION-DESPLIEGUE-Y-SEGURIDAD.md) y [SDD-18](../sdd/SDD-18-ESTRATEGIA-PRUEBAS-EVALS-Y-CALIDAD.md).
