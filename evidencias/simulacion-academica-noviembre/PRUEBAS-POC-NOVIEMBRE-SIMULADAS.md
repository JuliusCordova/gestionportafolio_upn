# Matriz didáctica de pruebas — escenario 07/11/2026

> **SIMULACIÓN ACADÉMICA (elaborada 03/12/2026)**. Fecha del escenario: 07/11/2026. **Los resultados de referencia proceden de ejecuciones históricas registradas el 09/08/2026 y del checkpoint del 18/08/2026. Ninguna prueba de esta matriz fue reejecutada por esta documentación el 07/11.**

| ID | Verificación ilustrativa | Resultado documentado en fuente histórica | Limitación |
|---|---|---|---|
| QA-01 | API health | `ok=true`, versión 0.6.4 | Referencia de agosto |
| QA-02 | 10 demandas demo | `ok=true`, `count=10` | Referencia de agosto |
| QA-03 | Web root/session | `ok=true`, sesión `static` | No prueba OIDC empresarial |
| QA-04 | Proxy Web → API | `ok=true`, `count=10` | Referencia de agosto |
| QA-05 | Permisos permitidos | `ok=true` | Auth por header, no integración IdP |
| QA-06 | Denegar reset a viewer | `ok=true`, HTTP 403 | Control negativo en agosto |
| QA-07 | Readiness | `status=warning` | Advertencia no eliminada |
| QA-08 | Demo reset mutante | `skipped` | **No ejecutado** |
| QA-09 | Feature 54 Gemini ADK | Checkpoint reporta 133 tests y CI 4/4 PASS en agosto | No verifica CI de noviembre |
| QA-10 | Gate RC | `CONDITIONAL-GO`, un warning | No equivale a GO del 23/11 |

**Fuentes:** [standard-smoke.json](../software-referencia/docs/deployment/evidence/generated/20260809T213945Z/standard-smoke.json), [authenticated-smoke.json](../software-referencia/docs/deployment/evidence/generated/20260809T213945Z/authenticated-smoke.json), [pilot-operations-evidence.md](../software-referencia/docs/deployment/evidence/generated/20260809T213945Z/pilot-operations-evidence.md), [Feature 54](../software-referencia/docs/deployment/evidence/FEATURE_54_CHECKPOINT_2026-08-18.md).

**Criterio de evaluación:** el alumno debe distinguir resultados históricos de evidencia contemporánea. Para afirmar un PASS durante la PoC hay que anexar log/run-ID, commit o captura con fecha original, entorno y responsable.
