# Fase 1 — Curva S de AC académico, PV y EV simulado

**Línea base:** seis semanas S1–S6 de PoC; **S7 de nivelación**. **BAC del escenario EVM:** S/ 17,540.375, supuesto pedagógico acotado a la PoC; **BAC histórico del charter:** S/ 110,000, conservado sin modificación. **AC:** provisión académica no auditada. **PV:** programación supuesta equivalente al patrón de distribución presupuestaria del AC. **EV:** trayectoria **100 % SIMULADA**, no progreso certificado por UAT o gate.

```mermaid
xychart-beta
    title "Curva S didactica PoC Fase 1 — PV/EV/AC (S/)"
    x-axis ["S0","S1","S2","S3","S4","S5","S6","S7"]
    y-axis "Soles acumulados" 0 --> 18000
    line [0,2590.0625,5180.125,7770.1875,10360.25,12950.3125,17540.375,17540.375]
    line [0,1754.0375,3858.8825,6139.13125,9647.20625,12278.2625,14032.3,15786.3375]
```

**Línea 1:** PV académico acumulado del escenario. **Línea 2:** EV simulado acumulado. La serie de **AC aprovisionado S0–S6 coincide numéricamente con PV por convención de modelación**; para S7 no se dibuja nuevo punto AC como costo observado porque su incremento es desconocido.

| Semana | AC aprovisionado acumulado S/ | PV acumulado S/ (modelo) | EV acumulado S/ (simulación) | Avance ilustrativo |
|---|---:|---:|---:|---:|
| S0 | 0 | 0 | 0 | 0 % |
| S1 | 2,590.0625 | 2,590.0625 | 1,754.0375 | 10 % |
| S2 | 5,180.1250 | 5,180.1250 | 3,858.8825 | 22 % |
| S3 | 7,770.1875 | 7,770.1875 | 6,139.13125 | 35 % |
| S4 | 10,360.2500 | 10,360.2500 | 9,647.20625 | 55 % |
| S5 | 12,950.3125 | 12,950.3125 | 12,278.2625 | 70 % |
| S6 | 17,540.3750 | 17,540.3750 | 14,032.3000 | 80 % |
| S7 nivelación | **No determinado** | 17,540.3750 | 15,786.3375 | 90 % |

**Indicadores didácticos:** en S6, CPI = 0.80, SPI = 0.80, CV = SV = −S/ 3,508.08. En S7, SPI simulado = 0.90; **CPI = 0.90 solamente si AC no aumentó durante S7**, hipótesis no verificada. El retraso supuesto no sustituye pruebas reales ni acta de aceptación.

La capacitación de S/ 2,000 está imputada como provisión a S6. Los importes de S7 no se consideran automáticamente cero ni permiten afirmar desembolsos observados. El CSV contiene PV y EV con estados claros: [curva-s-ac-aprovisionado.csv](curva-s-ac-aprovisionado.csv). Desarrollo futuro Fase 2 excluido.

**Metodología completa:** [VALOR-GANADO-POC.md](VALOR-GANADO-POC.md).
