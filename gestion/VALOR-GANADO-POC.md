# Fase 1 — Valor ganado (EVM) con PV académico y escenario EV

**Actualización:** 03/12/2026. **Alcance:** PoC Grupo 5 UPN, S1–S6 de línea base y S7 de nivelación. **Modelo técnico de recursos:** arquitecto Julio (1 FTE equivalente); AI Engineers Jorge y Oliver (0.5 FTE equivalente cada uno); Nicol = negocio/cambio, no un FTE técnico adicional. **Fase 2 es desarrollo futuro y no se incluye.**

> **Advertencia metodológica:** se pueden computar PV y EV **en el mismo marco académico**, pero **el EV utilizado aquí es una simulación didáctica de porcentaje de avance**, no una medición de aceptación real. El AC de S1–S6 es **académico aprovisionado**, no gasto contable auditado. Los indicadores resultantes **no son CPI/SPI reales certificados**.

## 1. Dos bases que no deben mezclarse

| Dato | Valor | Uso correcto |
|---|---:|---|
| BAC histórico del charter | S/ 110,000.00 | Línea base original del caso de negocio de S02; sin autorización de rebaselining para el EVM reducido |
| **BAC de referencia del ejercicio EVM acotado a costeo PoC** | **S/ 17,540.375** | **Supuesto académico de modelación**, no sustitución formal del BAC original |
| AC académico S6 | S/ 17,540.375 | Provisión del ejercicio durante seis semanas, no pagos verificados |
| AC S7 incremental | Desconocido | No atribuir S/ 0 observado; se mantiene sin dato hasta conocer horas reales |
| PV en S6 y S7 | S/ 17,540.375 | Presupuesto programado del escenario EVM acotado, completamente planificado para S6 |
| EV en S6 (escenario) | S/ 14,032.3000 | Simulación didáctica: 80 % de alcance ganado |
| EV en S7 (escenario) | S/ 15,786.3375 | Simulación didáctica: 90 % de alcance ganado tras nivelación |

**Prevalencia documental:** el Word S02 v1.1 es la **fuente primaria** del BAC del charter (**S/ 110,000**) y del plazo original (**seis semanas**). El BAC de S/17,540.375 y EV del 80 %/90 % son **exclusivamente hipótesis del modelo educativo posterior**. El Word **no contiene aprobación de una nueva línea base EVM ni avance certificado**. Véase [conciliación Word](CONCILIACION-WORD-S02-FASE1-2026-12-03.md).

**El BAC original permanece en el charter.** El supuesto BAC del ejercicio de S/ 17,540.375 se elige exclusivamente para comparar PV/EV con el AC académico provisional de **igual perímetro**. Para un EVM contractual real es imprescindible aprobar formalmente alcance, presupuesto rebaselined, ponderaciones de EDT y criterios de aceptación.

## 2. Regla de cálculo

- `PV_t` = costo programado acumulado de la PoC en el escenario académico; adopta la provisión semanal S1–S6, con S/ 2,000 de capacitación en S6. **Que PV coincida numéricamente con AC de la provisión es un supuesto del ejercicio, no una medición independiente.**
- `EV_t` = BAC del escenario × porcentaje acumulado **hipotético** de avance ganado. Porcentaje ilustrativo elegido para demostrar nivelación y cálculo; **no proviene de UAT, pruebas o actas**.
- `CPI_t = EV_t / AC_t`, `CV_t = EV_t − AC_t`, `SPI_t = EV_t / PV_t`, `SV_t = EV_t − PV_t`.
- `AC_S7` está **pendiente**, por lo cual no hay un CPI observado en S7. Puede mostrarse un **CPI condicional** en la hipótesis explícita de no incurrir en costo adicional.
- Se calculan con precisión interna de cuatro a seis decimales; los totales publicados se redondean a céntimos.

## 3. Curva de PV y EV del escenario

| Semana | AC aprovisionado acumulado (S/) | PV académico acumulado (S/) | EV simulado acumulado (S/) | % EV simulado |
|---|---:|---:|---:|---:|
| S0 | 0.0000 | 0.0000 | 0.0000 | 0 % |
| S1 | 2,590.0625 | 2,590.0625 | 1,754.0375 | 10 % |
| S2 | 5,180.1250 | 5,180.1250 | 3,858.8825 | 22 % |
| S3 | 7,770.1875 | 7,770.1875 | 6,139.13125 | 35 % |
| S4 | 10,360.2500 | 10,360.2500 | 9,647.20625 | 55 % |
| S5 | 12,950.3125 | 12,950.3125 | 12,278.2625 | 70 % |
| S6 | **17,540.3750** | **17,540.3750** | **14,032.3000** | **80 %** |
| S7 — nivelación | **No confirmado** | **17,540.3750** | **15,786.3375** | **90 %** |

El **porcentaje de EV es únicamente una trayectoria de simulación**, no un grado de finalización demostrado. El [CSV de curva S](curva-s-ac-aprovisionado.csv) contiene `pv_pen` y `ev_pen` con los valores del escenario, una columna de porcentaje y estados.

## 4. Indicadores del escenario didáctico

| Indicador | S6 (modelo) | S7 (solo hipótesis sin costo incremental) | Interpretación |
|---|---:|---:|---|
| CPI = EV/AC | **0.8000** | **0.9000 condicional** | Valor académico de práctica, no desempeño contable validado |
| CV = EV−AC | **−S/ 3,508.08** | **−S/ 1,754.04 condicional** | Diferencia ilustrativa, no sobrecosto real |
| SPI = EV/PV | **0.8000** | **0.9000** | Retraso de alcance en el escenario simulado |
| SV = EV−PV | **−S/ 3,508.08** | **−S/ 1,754.04** | Diferencia del escenario |
| EV ganado | S/ 14,032.30 | S/ 15,786.34 | 80 % → 90 % solo para el ejercicio |

**Nota:** el CPI de S7 supone de manera explícita `AC_S7=AC_S6`; no se ha verificado esta condición. **No reportarlo como CPI real**. No se obtiene la conclusión de que solo falte un 10 % real de la PoC. El estado de entrega depende de las evidencias y del gate reales.

## 5. Evidencia para reemplazar la simulación por EV verificable

Registrar entregable EDT, ponderación del presupuesto, fecha, aceptación demostrada, fuente UAT/PR/acta, responsable y `EV = peso_presupuestario × % aceptado`. La [matriz de brechas](BRECHAS-CIERRE-FASE1.md) mantiene abiertos los videos, DEF-01, pruebas de noviembre, aprobación del gate, Anexo 4 y responsabilidad social. **Una prueba heredada de agosto no demuestra avance realizado por el Grupo 5 en noviembre.**

**Resultado:** valores PV/EV y CPI/SPI **disponibles para la práctica educativa**, con base académica consistente y documentación del supuesto. La medición real de valor ganado permanece pendiente y **no se sustituye el BAC histórico de S/ 110,000** por un presupuesto formalmente aprobado.
