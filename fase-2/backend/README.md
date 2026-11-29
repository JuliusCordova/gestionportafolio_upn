# AYNIQ Backend — primera slice de solo lectura

**Estado:** implementación inicial para QA con fixtures sintéticas, no desplegada en GCP. **No** está integrado aún con Firestore, ni con un BFF OIDC real, ni con la persistencia DataGob. Rama `feat/ayniq-backend-foundation`.

## Qué implementa
- `GET /health` público para health check (sin divulgar infraestructura).
- `GET /api/v1/me` exige bearer Google OIDC validado, más actor registrado y activo.
- `GET /api/v1/projects` limita a `project_scopes` del actor.
- `GET /api/v1/projects/{id}` devuelve 404 para proyecto fuera de ámbito.
- No existen endpoints de escritura, ni autorización mediante `X-ATLAS-USER`/`X-ATLAS-ROLES`.
- DTO tipados, proyecto con progreso reportado opcional; nulo ≠ cero.

## Limitaciones que bloquean producción
Por defecto los repositorios de proyectos y usuarios están **vacíos**: es un contrato operativo de lectura seguro para tests, no un backend conectado a datos. Falta un repositorio durable de identidades, autorización contextual en Firestore, un adaptador Firestore para proyectos, paginación cursor y la protección del BFF/IAM Cloud Run. Aunque el bearer sea Google OIDC, la API **no debe exponerse públicamente** hasta probar service-to-service IAM y usuario final en staging.

## Entorno local
```bash
cd fase-2/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

Para levantar el servidor sin datos se necesita `AYNIQ_OIDC_CLIENT_ID` de un cliente OIDC válido; sin ella el entrypoint no inicia (**fail closed**). No configurar roles o permisos en headers. Para pruebas, `StubVerifier` y repositorios in-memory se inyectan expresamente en `create_app`; no hay modo demo habilitable por variable de producción.

## Instrucciones GitHub Actions
El workflow `.github/workflows/ayniq-backend-ci.yml` se ejecuta al hacer push a `feat/ayniq-backend-foundation` y en pull requests hacia `fase-2`. Reinstala dependencias, comprueba `compileall`, ejecuta pytest y verifica OpenAPI de la app de pruebas. Los resultados se consultan en el PR o la pestaña Actions. No afirmar PASS hasta que GitHub Actions lo confirme.

## Próximo incremento
Congelar SHA origen DataGob, comparar entrypoint runtime y OpenAPI, construir adapter Firestore named database, autorizar `ProjectInitiationAuthorization`, CAS/transaction/audit, integrar Cloud Run privado/OIDC, pruebas Firestore Emulator y regresión. Ver [SDD-17](../sdd/SDD-17-OPERACION-DESPLIEGUE-Y-SEGURIDAD.md) y [SDD-18](../sdd/SDD-18-ESTRATEGIA-PRUEBAS-EVALS-Y-CALIDAD.md).
