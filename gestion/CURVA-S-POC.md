# Fase 1 — Curva S según el Informe Final v2

**Fuente prevalente:** `2026-2_ISC-Informe_Proyecto_Final_APS_Grupo5_Final_v2.docx`, Tabla 40 y Figuras 9–10 (pp.51–52). Los valores de PV y EV proceden del **modelo académico declarado en el Word**, no de las antiguas progresiones hipotéticas 80%/90%. AC corresponde a la **provisión académica**, no a desembolsos auditados.

```mermaid
xychart-beta
    title "Curva S Fase 1 — PV y EV segun Word v2 (S/)"
    x-axis ["S0","S1","S2","S3","S4","S5","S6","S7"]
    y-axis "Soles acumulados" 0 --> 18000
    line [0,3285,5814,8005,10195,14400,17540,17540]
    line [0,3285,5814,8005,10298,14400,16977,17540]
```

La **primera línea** es PV y la **segunda** EV. El AC se encuentra en la tercera serie del [CSV](curva-s-ac-aprovisionado.csv), representada mediante provisiones acumuladas.

| Semana | PV (S/) | EV (S/) | AC aprovisionado (S/) | CPI del modelo | SPI del modelo |
|---|---:|---:|---:|---:|---:|
| S0 | 0 | 0 | 0 | — | — |
| S1 | 3,285 | 3,285 | 2,590.06 | 1.27 | 1.00 |
| S2 | 5,814 | 5,814 | 5,180.13 | 1.12 | 1.00 |
| S3 | 8,005 | 8,005 | 7,770.19 | 1.03 | 1.00 |
| S4 | 10,195 | 10,298 | 10,360.25 | 0.99 | 1.01 |
| S5 | 14,400 | 14,400 | 12,950.31 | 1.11 | 1.00 |
| **S6** | **17,540** | **16,977** | **17,540.38** | **0.97** | **0.97** |
| **S7** | **17,540** | **17,540** | **17,540.38*** | **1.00** | **1.00** |

**S6:** DEF-01 ocasiona desvío en la semana 6; el Word reporta `SV≈−S/563`. **S7:** el informe presenta la nivelación y el cierre académico el 24/11. *AC S7 **no incluye horas adicionales**: ese es un supuesto declarado en el Word, cuyas horas aún requieren verificación.* El BAC del ejercicio es S/17,540.38, **distinto** del presupuesto global de S/110,000 (línea base comercial S/102,000).

**Interpretación:** Esta es la curva de cierre narrada en el **informe académico v2**, no certificación financiera de pagos reales ni sustitución de evidencia de UAT/gate real. [Metodología y pronósticos](VALOR-GANADO-POC.md); [fuente y contradicciones](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md).
