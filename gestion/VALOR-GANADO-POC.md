# Fase 1 — Valor ganado conforme al informe final Word v2

**Fuente prevalente:** `2026-2_ISC-Informe_Proyecto_Final_APS_Grupo5_Final_v2.docx`, **Tabla 40 (p. 51)** y Tabla 41 (p. 52), recibido 03/12/2026. [Registro de conciliación](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md). Este documento **sustituye el ejercicio anterior EV 80%/90%** con la serie del informe final. Se conserva el carácter **académico/simulado** del escenario y la distinción respecto a pagos observados.

## Bases económicas diferentes

| Concepto | S/ | Naturaleza |
|---|---:|---|
| Presupuesto total de la implantación simulada | 110,000 | Presupuesto del proyecto del Word v2 |
| Línea base comercial (costos + contingencia) | 102,000 | 91,900 + 10,100; reserva de gestión 8,000 fuera de la línea base |
| **BAC adoptado para el EVM acotado al ejercicio de PoC** | **17,540.38** | Base modelada en el **Word v2**, no rebaselining del presupuesto comercial |
| **AC académico al cierre** | **17,540.38** | Provisión académica acumulada; no pagos contables certificados |
| AC incremental S7 | **No imputado en el modelo; horas sin confirmar** | No equivale a afirmar que nadie trabajó en S7 |

La Tabla 30 p.45 del Word usa dos capacidades equivalentes: **AI Engineer 240 h / S/4,500** y **Arquitecto 240 h / S/6,000**. Roles académicos en el mismo documento: **Julio GP y líder técnico/arquitectura**, **Oliver análisis funcional**, **Jorge QA**, **Nicol negocio y cambio**. Cualquier reparto nominal AI Engineer del costeo operativo anterior se interpreta como **asignación presupuestaria posterior**, no como reemplazo del rol del informe.

## Serie prevalente (Tabla 40 del Word final)

| Corte | PV S/ (modelo) | EV S/ (modelo) | AC S/ aprovisionado (redondeado) | CPI* | SPI* |
|---|---:|---:|---:|---:|---:|
| Semana 1 | 3,285 | 3,285 | 2,590 | 1.27 | 1.00 |
| Semana 2 | 5,814 | 5,814 | 5,180 | 1.12 | 1.00 |
| Semana 3 | 8,005 | 8,005 | 7,770 | 1.03 | 1.00 |
| Semana 4 | 10,195 | 10,298 | 10,360 | 0.99 | 1.01 |
| Semana 5 | 14,400 | 14,400 | 12,950 | 1.11 | 1.00 |
| **Semana 6** | **17,540** | **16,977** | **17,540** | **0.97** | **0.97** |
| **Semana 7 (cierre)** | **17,540** | **17,540** | **17,540** | **1.00** | **1.00** |

*CPI=EV/AC; SPI=EV/PV, calculados sobre valores no redondeados cuando están disponibles. Los PV/EV del Word se publican en soles enteros; AC en CSV tiene provisión decimal. Diferencias de céntimos son redondeo.*  

El Word atribuye el desvío S6 al defecto **DEF-01 (P2)** y los 2 días de nivelación posterior. **CPI=SPI=0.97** en S6, **CPI=SPI=1.00** en S7 **solo bajo la convención del reporte de no imputar costo adicional**. Horas realmente dedicadas a nivelación y la evidencia de ejecución están pendientes de confirmar.

## Pronósticos del Word (Tabla 41, p.52)

- EAC por desempeño constante: **S/ 18,122** (redondeado).
- EAC si el desvío fue puntual: **S/ 18,103**.
- ETC en ese último escenario: **S/ 563**.
- VAC correspondiente: **−S/ 563**.
- AC final modelado: **S/ 17,540**, sin añadir horas S7; el propio Word reconoce que, si se valorizan, CPI podría acercarse a 0.97.

## Procedencia y aceptación

El Word indica **Go simulado el 23/11** y acta de cierre académica el **24/11**. Las pruebas del producto de agosto son **históricas**; el Word reporta una nueva ejecución el **03/12/2026 de 176 pruebas sin fallos sobre commit `77d684a`** (p.28 y Tabla 46). Este archivo reproduce lo **declarado** en el Word, sin convertirlo por sí mismo en CI/log independiente de la ejecución. La simulación educativa anterior 80/90% deja de ser vigente.

El CSV [curva-s-ac-aprovisionado.csv](curva-s-ac-aprovisionado.csv) incluye exactamente el PV/EV en soles enteros de la Tabla 40 y el AC aprovisionado con precisión de subcéntimos. S7 registra AC estable como **convención del informe** (no como gasto adicional observado).
