# Escenario académico de noviembre de 2026 — Fase 1

> **SIMULACIÓN ACADÉMICA / NO ES UN REGISTRO HISTÓRICO DE EJECUCIÓN.** Documento preparado el 03/12/2026. Las fechas de noviembre son **fechas del caso práctico** y no sustituyen las fechas originales de los archivos de ATLAS DataGob de agosto de 2026. Las pruebas descritas son **casos de estudio basados en evidencia histórica**, no una nueva ejecución observada.

## Relación de fuentes con escenario

| Documento del escenario (fecha de referencia) | Antecedente histórico verificable | Interpretación académica |
|---|---|---|
| [07/11 — Matriz de pruebas](PRUEBAS-POC-NOVIEMBRE-SIMULADAS.md) | [Smokes originales del 09/08](../software-referencia/README.md) y checkpoint Feature 54 del 18/08 | Ejemplo de QA con resultados históricos como **datos de referencia**, no prueba ejecutada el 07/11 |
| [17/11 — Corrección DEF-01](CRONOLOGIA-ACADEMICA-NOVIEMBRE.md) | El repositorio académico reporta DEF-01, pero no se ha vinculado diff verificable | Hito del escenario **sin evidencia de implementación asociada** |
| [19–21/11 — Despliegue](CRONOLOGIA-ACADEMICA-NOVIEMBRE.md) | Paquete Cloud Run del 09/08 y runbook de despliegue controlado | Simulación de control de despliegue, no revisión de Cloud Run de noviembre |
| [23/11 — Gate](GATE-ACADEMICO-2026-11-23-SIMULADO.md) | Gate RC histórico 09/08 **CONDITIONAL-GO** | Ejercicio de evaluación de gate de la PoC, **sin aprobación real de 23/11** |
| [24/11 — Cierre](CRONOLOGIA-ACADEMICA-NOVIEMBRE.md) | Acta académica en preparación, sin conformidad | Fecha del caso práctico, cierre sujeto a evidencias |

## Uso correcto
1. En el capítulo de metodología se puede afirmar: «Se elaboró una **simulación académica de validaciones situada en noviembre** sobre el producto de referencia, tomando como insumo resultados históricos de agosto».
2. No afirmar que los registros de agosto fueron **generados**, **ejecutados** o **aprobados** en noviembre.
3. Mantener los archivos fuente originales sin modificar, con sus fechas y SHA en [software-referencia](../software-referencia/README.md).
4. La semana S7 sigue siendo **nivelación** de Fase 1, conforme a [CR-FASE1-CRONO-01](../../gestion/CR-FASE1-CRONO-01.md).
5. No utilizar simulaciones para cerrar la brecha de CI/CD, OIDC, despliegue, DEF-01 o aceptación con evidencia **real**. Para esa finalidad se requiere información primaria.
