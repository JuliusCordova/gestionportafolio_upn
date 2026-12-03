# Fase 1 — Análisis de valor ganado de la PoC académica

**Fecha de actualización:** 03/12/2026. **Alcance:** PoC con 6 semanas de costo modelado (S1–S6) y **S7 de nivelación/cierre documental** sin costo incremental confirmado. **Base:** [Costos reales aprovisionados](COSTOS-REALES-POC.md). **Estado:** costos aprobados como provisión académica; EV y PV pendientes de conciliación.

## Indicadores corregidos

| Indicador | Valor anterior | Valor para Fase 1 | Tratamiento |
|---|---|---|---|
| AC | S/ 94,300, ilustrativo | **S/ 17,540.38** | Costo académico **aprovisionado**, no pagos auditados |
| CPI | 0.975, ilustrativo | **Pendiente: EV / 17,540.38** | No conservar indicador antiguo |
| CV | Ilustrativo | **Pendiente: EV − 17,540.38** | Requiere EV comparable |
| PV | Sin conciliación de alcance | **Pendiente** | Presupuesto programado por semana |
| EV | Sin conciliación de alcance | **Pendiente** | Avance efectivamente ganado por entregable |
| SPI / SV | No verificables | **Pendientes** | Requieren EV y PV |
| BAC | S/ 110,000, línea histórica académica | **No modificar sin control de cambios** | Alinear alcance, corte y presupuesto |

El AC académico de S/ 17,540.38 incluye remuneraciones de dos FTE técnicos equivalentes (Julio: arquitecto 1 FTE; Jorge y Oliver: AI Engineers 0.5 FTE cada uno; Nicol: negocio/cambio fuera de valorización técnica) (S/ 10,500), carga laboral provisionada al 40% (S/ 4,200), GCP (S/ 562.50), herramientas IA (S/ 258.75), Gemini (S/ 19.125) y capacitación por honorarios (S/ 2,000). La **Fase 2 corresponde al desarrollo futuro**; solo su posible bloque de industrialización de **4 semanas y S/ 11,327** está estimado. No representa toda Fase 2 y no forma parte del AC de Fase 1.

## Costo académico aprovisionado por semana

| Semana | AC semanal S/ | AC acumulado S/ | Referencia |
|---|---:|---:|---|
| S1 | 2,590.0625 | 2,590.0625 | Planificación / specs |
| S2 | 2,590.0625 | 5,180.1250 | Sprint 1 inicia |
| S3 | 2,590.0625 | 7,770.1875 | Sprint 1 termina |
| S4 | 2,590.0625 | 10,360.2500 | Sprint 2 inicia |
| S5 | 2,590.0625 | 12,950.3125 | Sprint 2 termina |
| S6 | 4,590.0625 | 17,540.3750 | Cierre + capacitación RPH S/ 2,000 |

Las semanas distribuyen costos mediante una **regla de provisión académica**, no mediante fechas de pagos observadas.

**Nota de cronograma:** S7 se mantiene por decisión del equipo como nivelación, documentada en [CR-FASE1-CRONO-01](CR-FASE1-CRONO-01.md). El AC acumulado hasta S6 es S/ 17,540.38; **no existen horas incrementales verificadas para calcular AC de S7**. No prolongar la curva con un desembolso supuesto ni tratar S7 como un tercer sprint.

## Validación del valor ganado

La comparación directa del BAC histórico S/ 110,000 con AC S/ 17,540.38 podría inducir a un ahorro aparente que **no se ha demostrado**. Se debe conciliar BAC/PV/EV de la misma PoC de seis semanas antes de informar CPI y SPI o un porcentaje de ahorro. Fórmulas: `CPI=EV/AC`, `CV=EV-AC`, `SPI=EV/PV`, `SV=EV-PV`.

**Resultado publicable:** Se actualiza el **AC de Fase 1 a S/ 17,540.38 aprovisionados** y se retiran las cifras ilustrativas como indicadores reales. Los indicadores de eficiencia y variación siguen sin cálculo sustentado. Ver [Curva S](CURVA-S-POC.md).
