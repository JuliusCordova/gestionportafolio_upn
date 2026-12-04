# Evaluación de gate — escenario académico 23/11/2026

> **SIMULACIÓN ACADÉMICA — NO ES ACTA DE APROBACIÓN DEL 23/11.** Documento elaborado el 03/12/2026 con resultados históricos de agosto. No hubo reejecución de gate ni aceptación de sponsor por crear este archivo.

**Caso:** PoC ATLAS DataGob del Grupo 5; Fase 1; semana 7 de nivelación (según seguimiento académico).

| Control | Evidencia del producto histórico | Evaluación educativa |
|---|---|---|
| Disponibilidad API/Web | Paquete operativo del 09/08/2026 dice servicios accesibles | **Referencial, no verificado 23/11** |
| Smoke estándar | Histórico `failed=0` | **Referencial** |
| Smoke autenticado | Histórico `failed=0`; viewer recibe HTTP 403 | **Referencial; auth header/static** |
| Persistencia | Firestore indicada en paquete histórico | **Referencial** |
| Disponibilidad operativa | `warning` | **Riesgo a aceptar** |
| Plan de rollback | Check `pass` del gate histórico | **Documentación declarada** |
| CI/API/Web/container | Gate histórico dice `passed`; runs posteriores consultados incluyen fallas | **No inferir estado en noviembre** |
| DEF-01 / corrección | No hay diff de noviembre vinculado | **Pendiente** |
| Evidencia de aprobación académica | No existe firma o acta aprobada verificada | **Pendiente** |

**Decisión histórica de referencia:** `CONDITIONAL-GO` (09/08/2026). **Decisión del ejercicio académico para el 23/11:** *no certificable con el material existente*; puede discutirse un **CONDITIONAL-GO hipotético** sujeto a pruebas, identidad, riesgos y aceptación expresa, pero **no se declara aprobado**.

**No confundir** este caso con el gate del 23/11 mencionado en el informe del curso hasta encontrar su evidencia primaria. Referencias: [gate histórico](../software-referencia/docs/deployment/evidence/generated/20260809T213945Z/release-candidate-gate.md), [aceptación histórica](../software-referencia/docs/releases/atlas-datagob-v1.0-rc1-conditional-go-acceptance.md), [matriz técnica](../../gestion/TRAZABILIDAD-TECNICA-POC.md).
