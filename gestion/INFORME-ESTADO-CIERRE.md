**ACTUALIZACIÓN PREVALENTE DEL 03/12/2026:** [Informe Final APS Grupo 5 v2](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md) reemplaza la conciliación S02 para el estado de cierre. El Word v2 reporta **cuatro autores**, KolorCroma S. A. ficticia, actas 1–6 (13/10–19/11), gate Go **simulado** 23/11, cierre académico 24/11, y **CPI/SPI 0.97 en S6 → 1.00 en S7** (no el escenario previo 0.80→0.90). El cierre no equivale a firma empresarial real; las horas S7 no están verificadas.

# Fase 1 — Informe de estado final de la PoC académica

**Grupo 5 UPN · Corte documental:** Fase 1, **línea base S1–S6 y semana S7 de nivelación/cierre documental**. **Naturaleza:** informe académico de seguimiento; no equivale a certificación de producción, pagos o aceptación firmada del sponsor.

**Jerarquía documental:** prevalece el Word `S02_Grupo5_Taller2 (2).docx` v1.1 del 24/10/2026 para hechos históricos (cinco integrantes y líder técnico original, seis semanas y presupuesto S/110,000). Las referencias posteriores a cuatro integrantes, S7 y AC de PoC corresponden a ajustes documentales distintos y **no reemplazan el Word original**. [Conciliación](CONCILIACION-WORD-S02-FASE1-2026-12-03.md).

## Resumen ejecutivo

El equipo actualizó la línea de costeo de la PoC a un **AC académico aprovisionado de S/ 17,540.38**. Este importe considera dos FTE técnicos equivalentes —Julio como arquitecto (1 FTE) y Jorge y Oliver como AI Engineers (0.5 FTE cada uno)— dentro de un equipo de cuatro integrantes; Nicol mantiene negocio y gestión del cambio sin un FTE técnico adicional valorizado, cargas laborales provisionales, GCP, herramientas IA, inferencia Gemini y S/ 2,000 de capacitación mediante recibo por honorarios.

Las cifras anteriores de **AC S/ 94,300 y CPI 0.975** eran ilustrativas y no deben figurar como resultados reales. Se completó un **escenario académico ilustrativo** con PV presupuestado y EV simulado en la misma base de S/ 17,540.375: **CPI y SPI S6 = 0.80** en el ejercicio. **No equivalen a indicadores medidos**; faltan evidencias de aceptación y un AC verificado de S7 para calcular resultados reales.

**Cronograma actualizado:** seis semanas de línea base y una **S7 de nivelación**, preservada por decisión del equipo y descrita en [CR-FASE1-CRONO-01](CR-FASE1-CRONO-01.md). El gate del 23/11 y cierre del 24/11 están **reportados** pero su evidencia primaria aún debe cotejarse. **No se declara aprobación final.**

**Antecedente técnico localizado:** se archivaron en [Fase 1 ocho documentos de evidencia histórica de ATLAS](../evidencias/software-referencia/README.md) (agosto 2026), incluidos gate `CONDITIONAL-GO` y smoke estándar/autenticado con `failed=0`. No acreditan el gate académico del 23/11 ni OIDC empresarial; tampoco implican CI actual verde. Se mantiene pendiente la ejecución verificable de noviembre.

**Uso académico de fechas:** [simulación de validaciones ambientada en noviembre](../evidencias/simulacion-academica-noviembre/README.md), elaborada el 03/12, con cronología y gate didácticos separados de las evidencias originales de agosto. No se afirma que fueron ejecutados en noviembre.

**Modalidad de trabajo declarada por el director del proyecto:** Julio publicó en GitHub documentos que sirvieron de base a Jorge y Oliver; estos desarrollaron en sus respectivos entornos locales y Julio revisó posteriormente los trabajos. Esta modalidad explica por qué las contribuciones individuales pueden no aparecer como commits directos en GitHub. Es una **declaración del director**, pendiente de cotejo con entregables locales y constancias de revisión, no una validación automática de implementación o gate. Véase [trazabilidad técnica](TRAZABILIDAD-TECNICA-POC.md).

## Estado por área

| Dimensión | Situación al corte | Evidencia |
|---|---|---|
| Costos de ejecución académica | AC **aprovisionado S/ 17,540.38** | [Modelo financiero](COSTOS-REALES-POC.md) |
| Serie temporal financiera | AC provisionado, PV modelado y EV **simulado** en curva S y CSV; no son medidas de avance real | [Curva S](CURVA-S-POC.md) |
| Desempeño de valor ganado | **Escenario académico:** CPI y SPI S6 = 0.80; valor ganado real pendiente de aceptación y AC S7 no verificado | [Análisis EVM](VALOR-GANADO-POC.md) |
| Sprint 1 (S2–S3) | Hito previsto, aceptación específica por comprobar | [Gantt S1–S6](PLAN-6-SEMANAS.md) |
| Sprint 2 (S4–S5) | Hito previsto, aceptación específica por comprobar | [Gantt S1–S6](PLAN-6-SEMANAS.md) |
| Gate base S6 → nivelación S7 | Ajuste documentado; evidencia de gate/cierre reportados 23–24/11 pendiente de cotejar | [CR de nivelación](CR-FASE1-CRONO-01.md) |
| GitHub Projects y captura | Pendiente IMP-03 | [Issue #2](https://github.com/JuliusCordova/gestionportafolio_upn/issues/2) |
| Actas de reuniones posteriores al 19/11 | Borradores no verificados | [Actas](actas-cierre/README.md) |
| Responsabilidad social: organización y fecha | Pendiente de confirmación con Nicol/equipo | [Issues #3 y #4](https://github.com/JuliusCordova/gestionportafolio_upn/issues/3) |
| Curso autoinstructivo | Capturas individuales pendientes | [Issue #6](https://github.com/JuliusCordova/gestionportafolio_upn/issues/6) |

## Control económico

- **AC académico PoC de ejecución S1–S6:** S/ 17,540.38 aprovisionados. **S7** es nivelación; no se han confirmado horas o costo adicional, por lo que **no se atribuye costo cero observado ni se incrementa el AC**.
- **Fase 2 — desarrollo futuro:** presupuesto aún por definir; se estima únicamente un bloque referencial de industrialización de cuatro semanas por S/ 11,327.00, fuera del AC y de la entrega de Fase 1.
- **Suma parcial orientativa (Fase 1 + bloque estimado de Fase 2):** S/ 28,867.38, **no es presupuesto total aprobado de Fase 2 ni costo ejecutado íntegramente**.
- **Capacitación:** S/ 2,000 provisionados; resultados de asistencia 14/16 y satisfacción 4.4/5 continúan **ilustrativos** hasta disponer de registros.
- **Sponsor, PO y Seguridad:** aprobaciones simuladas por diseño del curso, no firmas reales.
- **BAC histórico de S/ 110,000:** permanece documentado, pendiente de conciliación con el alcance de PoC para cualquier comparación de costo.

**Conclusión:** base de costos de Fase 1 corregida; expediente de cierre con pendientes de evidencia. No confundir costos aprovisionados con facturas pagadas.
