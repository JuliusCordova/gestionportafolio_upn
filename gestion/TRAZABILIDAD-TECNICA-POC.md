# Fase 1 — Matriz de trazabilidad de ejecución técnica y evidencia

**Fecha:** 03/12/2026 · **Estado:** matriz de recopilación, no certificado de implementación. **Fuentes:** [SDD](../sdd/00-SDD-MAESTRO.md), [cronograma](PLAN-6-SEMANAS.md), [diagnóstico de brechas](DIAGNOSTICO-CIERRE-CLAUDE-2026-12-03.md) y repositorio técnico [portafoliodatagob](https://github.com/JuliusCordova/portafoliodatagob).

## Evidencias históricas del software archivadas en Fase 1

Se copiaron **8 archivos exactos** desde `portafoliodatagob/main` a [evidencias/software-referencia](../evidencias/software-referencia/README.md), con **SHA de contenido verificado (8/8)**: gate del 09/08/2026 `CONDITIONAL-GO`, paquete piloto de Cloud Run, smokes estándar y autenticado `failed=0` (con acciones mutantes omitidas), aceptación histórica, checkpoint Gemini ADK 18/08/2026 y dos runbooks. Estos artefactos son anteriores a la PoC académica; prueban antecedente reutilizable pero **no acreditan pruebas, cambios de código ni gate de noviembre**. La autenticación histórica fue `header/static`, **no OIDC empresarial**; los últimos runs de CI consultados del 31/08/2026 fallaron.

## Escenario académico de noviembre

Se preparó una [simulación académica de noviembre](../evidencias/simulacion-academica-noviembre/README.md), con matriz de pruebas referencial del 07/11, cronología DEF-01/despliegue y ejercicio de gate del 23/11. **Es un caso didáctico elaborado el 03/12, no una ejecución real de noviembre**, y se conserva separada del archivo histórico original de agosto.

## Preexistencia frente al trabajo de la PoC
El repositorio técnico **existía antes del inicio académico**. Sus especificaciones y software son **base reutilizada**, no evidencia automática de desarrollo del Grupo 5 durante octubre–noviembre. La documentación publicada después tampoco demuestra retroactivamente una corrección antigua.

| ID | Afirmación a sustentar | Evidencia mínima verificable | Estado |
|---|---|---|---|
| SRC-01 | Código/producto preexistente | [8 evidencias históricas archivadas](../evidencias/software-referencia/README.md), SHA cotejados y commit/tag de referencia del 08/10 | **Archivo histórico confirmado**; baseline diferencial del 12/10 aún por conciliar |
| DEV-01 | Incremento 1 de sprint (S2–S3) | Diff de cambios específicos, autoría, pruebas, capturas y demo | Pendiente |
| DEV-02 | Incremento 2 (S4–S5) | Diff, pruebas integradas y UI versionada | Pendiente |
| DEF-01 | Corrección reportada 17/11 | Código/diff o artefacto identificable, incidencia, prueba antes/después | Pendiente |
| SEC-01 | OIDC y seguridad reportados | [Smoke auth de agosto](../evidencias/software-referencia/docs/deployment/evidence/generated/20260809T213945Z/authenticated-smoke.json) acredita `403` para viewer con `header/static`; OIDC empresarial requiere prueba distinta | **Antecedente confirmado; OIDC de PoC pendiente** |
| QA-01 | Ejecución de pruebas reportada 07/11 | Log original CI/test, versión o checksum, número de tests y resultado | Pendiente |
| DEP-01 | Despliegue reportado 19–21/11 | Revisión de Cloud Run, URL, timestamp, image digest, cuenta de servicio y logs | Pendiente |
| GATE-01 | Gate reportado 23/11 | [Gate histórico agosto CONDITIONAL-GO](../evidencias/software-referencia/docs/deployment/evidence/generated/20260809T213945Z/release-candidate-gate.md); para noviembre se requiere acta o decisión académica y evidencias al corte | **Gate heredado confirmado; gate UPN 23/11 pendiente** |
| CIERRE-01 | Cierre reportado 24/11 | Entregables, acta/conformidad y fecha verificable | Pendiente |

## Datos para cada evidencia
Registrar `id`, `fecha del evento`, `fecha de documentación`, `responsable real`, `commit/revisión/run-ID`, `URL`, `prueba`, `alcance del cambio`, `relación con requisito` y `resultado`. Evitar publicar credenciales, tokens, nombres de cuentas privados o datos personales.

## Reglas de integridad
1. Un commit actual de documentación **no demuestra** una modificación de runtime en noviembre.
2. Distinguir reutilización de trabajo nuevo, y trabajo académico de desarrollo de Fase 2 futura.
3. Si solo existe testimonio, registrarlo como **declaración del equipo sin soporte técnico recuperado**.
4. No atribuir contribuciones técnicas individuales sin PR, autoría corroborada, sesiones o constancia equivalente.
5. No confundir un runbook que explica cómo desplegar con una ejecución registrada.
