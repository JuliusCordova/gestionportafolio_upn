# Fase 1 — Evidencias originales del software ATLAS DataGob reutilizado

**Fecha de archivado en la PoC:** 03/12/2026. **Repositorio fuente:** [JuliusCordova/portafoliodatagob](https://github.com/JuliusCordova/portafoliodatagob), rama `main`. **Repositorio destino:** [gestionportafolio_upn · fase-1](https://github.com/JuliusCordova/gestionportafolio_upn/tree/fase-1/evidencias/software-referencia).

## Regla de procedencia
Son **copias exactas de documentos y resultados históricos previos a la PoC académica (octubre–noviembre 2026)**. Verificamos identidad de contenido con SHA de blob Git: **8/8 copias idénticas**. Se conservan la fecha de generación, metadatos y declaraciones del repositorio técnico. **No afirmar** que fueron ejecutadas de nuevo por Grupo 5 en noviembre, ni que acreditan el gate académico reportado el 23/11.

## Inventario de copias con SHA verificados

| Evidencia | Fecha del documento | Resultado declarado en origen | SHA de contenido Git |
|---|---|---|---|
| [Gate RC histórico](docs/deployment/evidence/generated/20260809T213945Z/release-candidate-gate.md) | 09/08/2026 | **CONDITIONAL-GO**, una advertencia operacional | `4decd00dda50b5f02bea6c9a0ef42941d70cc076` |
| [Paquete operativo histórico](docs/deployment/evidence/generated/20260809T213945Z/pilot-operations-evidence.md) | 09/08/2026 | Cloud Run API/Web, Firestore, auth por header/sesión estática, warning readiness | `d46beba185118c15b715d02df12e1d1282cb7584` |
| [Smoke estándar](docs/deployment/evidence/generated/20260809T213945Z/standard-smoke.json) | 09/08/2026 | `failed=0`; demo reset **skipped** | `f197154bc8f7623466a406290481cd91ed53b6d6` |
| [Smoke autenticado](docs/deployment/evidence/generated/20260809T213945Z/authenticated-smoke.json) | 09/08/2026 | `failed=0`; bloqueo `403` al viewer; reset mutante **skipped** | `02ac4d8325eac2ce1e7b75127c4bd57a1e109b37` |
| [Aceptación RC histórica](docs/releases/atlas-datagob-v1.0-rc1-conditional-go-acceptance.md) | 09/08/2026 | CONDITIONAL-GO para MVP controlado, excluye IdP empresarial | `47d42da325c93c7582671bfefc24abe4cf61b812` |
| [Checkpoint Feature 54 Gemini ADK](docs/deployment/evidence/FEATURE_54_CHECKPOINT_2026-08-18.md) | 18/08/2026 | Pruebas/CI y E2E **declarados** para preview de Feature 54 | `1b9c764be03558088c0a77749791d4c5ce9a440d` |
| [Reglas del gate productivo](docs/deployment/production-promotion-gate.md) | Previo a PoC | **Procedimiento**, no nueva ejecución | `2edb9208419ff235f44995f7bd77e153563f5499` |
| [Runbook de piloto Cloud Run](docs/deployment/controlled-cloud-run-pilot-execution.md) | Previo a PoC | **Procedimiento**, no nueva ejecución | `b0f6e87b0fd536cfc1079cd0ffdabcdce031bf5c` |

## Hallazgos defendibles

1. **Capacidad preexistente:** el paquete histórico contiene smoke estándar y autenticado con `failed=0`, 10 demandas demo, API/Web y Firestore consignados.
2. **Limitación de autenticación:** `ATLAS_AUTH_MODE=header`, `ATLAS_WEB_IDENTITY_MODE=static`, `Allow unauthenticated ingress=true` se consignan en el paquete de agosto. **No prueba OIDC empresarial en noviembre**.
3. **Gate histórico:** CONDITIONAL-GO con una advertencia sobre preparación operacional. Aprobación histórica del piloto controlado **no equivale a GO del proyecto UPN**.
4. **Feature 54:** checkpoint previo sobre Gemini ADK, clasificación, políticas y persistencia; afirma CI 4/4 PASS y E2E, pero **no es verificación independiente de una ejecución en la PoC**.
5. **Resultados de CI públicos:** se encontraron 799 registros de GitHub Actions en el repositorio técnico; los runs más recientes consultados (31/08/2026) mostraban `failure` en API tests, Web, container y Deploy scripts. **No concluir estado CI actual verde** por el checkpoint histórico. Para investigar, revisar [ejemplo API tests failed 31/08](https://github.com/JuliusCordova/portafoliodatagob/actions/runs/33404174787) y [Deploy scripts failed 31/08](https://github.com/JuliusCordova/portafoliodatagob/actions/runs/33404175228).
6. **Lo que falta verificar del período académico:** DEF-01 reportado 17/11, ejecución de pruebas 07/11, despliegue 19–21/11, gate 23/11 y cierre 24/11. Obtener reportes CI de esos días si existen en otro repositorio, revisión de Cloud Run, imagen/digest, logs, informe original y responsable.

## Criterio de aceptación de la evidencia
La incorporación de este archivo **cierra la localización y el archivo de evidencias heredadas de producto**, pero **no cierra** el requisito de trazabilidad de modificaciones hechas durante Fase 1. Para el gate académico se necesita una ejecución situada dentro de su período o una constancia retrospectiva explícitamente fechada y sustentada. Refiérase a [matriz técnica académica](../../gestion/TRAZABILIDAD-TECNICA-POC.md).
