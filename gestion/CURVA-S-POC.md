# Fase 1 — Curva S del costo académico aprovisionado (PoC)

**Horizonte financiero:** seis semanas de esfuerzo modelado (S1–S6); **semana S7 adicional de nivelación sin costo incremental confirmado**, que no se representa como un desembolso observado; datos de [costeo aprobado](COSTOS-REALES-POC.md). **No incluye Fase 2 (desarrollo futuro)**; la estimación de cuatro semanas de industrialización es solo un componente preliminar de esa fase.

```mermaid
xychart-beta
    title "Curva S - AC aprovisionado PoC Fase 1 (S/)"
    x-axis ["S0","S1","S2","S3","S4","S5","S6"]
    y-axis "Soles acumulados" 0 --> 18000
    line [0,2590.0625,5180.125,7770.1875,10360.25,12950.3125,17540.375]
```

| Semana | AC semanal (S/) | AC acumulado (S/) |
|---|---:|---:|
| S0 | 0.00 | 0.00 |
| S1 | 2,590.0625 | 2,590.0625 |
| S2 | 2,590.0625 | 5,180.1250 |
| S3 | 2,590.0625 | 7,770.1875 |
| S4 | 2,590.0625 | 10,360.2500 |
| S5 | 2,590.0625 | 12,950.3125 |
| S6 | 4,590.0625 | **17,540.3750** |

El aumento en S6 corresponde a **S/ 2,000 por servicio de capacitación bajo recibo por honorarios**, provisionado para el cierre de la PoC. Los costos restantes se imputan uniformemente por semana, como criterio académico acordado. **No son desembolsos reales registrados semana por semana.**

**Nivelación S7:** el cronograma de seguimiento mantiene una séptima semana, pero se requiere validar si generó horas adicionales antes de agregarla a la serie de AC; **no asignar automáticamente S/ 0 como costo efectivamente observado**. Ver [CR de cronograma](CR-FASE1-CRONO-01.md).

La curva muestra **solo AC académico**; no grafica PV ni EV sin datos comparables. No afirmar un CPI, SPI o variación de cronograma hasta completar esas series. Archivo CSV: [serie de curva S](curva-s-ac-aprovisionado.csv). Indicadores: [Valor ganado](VALOR-GANADO-POC.md).
