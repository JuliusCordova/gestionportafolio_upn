**ACTUALIZACIÓN PREVALENTE DEL 03/12/2026:** [Informe Final APS Grupo 5 v2](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md) reemplaza la conciliación S02 para el estado de cierre. El Word v2 reporta **cuatro autores**, KolorCroma S. A. ficticia, actas 1–6 (13/10–19/11), gate Go **simulado** 23/11, cierre académico 24/11, y **CPI/SPI 0.97 en S6 → 1.00 en S7** (no el escenario previo 0.80→0.90). El cierre no equivale a firma empresarial real; las horas S7 no están verificadas.

# Fase 1 — Informe de estado final de la PoC académica

**Grupo 5 UPN · Corte documental:** Fase 1, **línea base S1–S6 y semana S7 de nivelación/cierre documental**. **Naturaleza:** informe académico de seguimiento; no equivale a certificación de producción, pagos o aceptación firmada del sponsor.

**Jerarquía documental vigente:** prevalece el **Informe Final APS Grupo 5 v2** para el cierre: cuatro autores, actas N.°1 a 6, Julio líder técnico, KolorCroma ficticia, seis semanas más nivelación S7; el S02 de octubre permanece como registro histórico, pero no como fuente del resultado final. [Fuente prevalente](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md).

## Resumen ejecutivo

El equipo actualizó la línea de costeo de la PoC a un **AC académico aprovisionado de S/ 17,540.38**. Este importe considera dos FTE técnicos equivalentes —Julio como arquitecto (1 FTE) y Jorge y Oliver como AI Engineers (0.5 FTE cada uno)— dentro de un equipo de cuatro integrantes; Nicol mantiene negocio y gestión del cambio sin un FTE técnico adicional valorizado, cargas laborales provisionales, GCP, herramientas IA, inferencia Gemini y S/ 2,000 de capacitación mediante recibo por honorarios.

Las cifras anteriores de **AC S/ 94,300 y CPI 0.975** eran ilustrativas y no deben figurar como resultados reales. La **Tabla 40 del Word final v2** es la serie vigente del escenario: **S6 PV 17,540, EV 16,977, AC 17,540 y CPI/SPI 0.97**; tras S7 de nivelación se declara **PV=EV=AC 17,540 y CPI/SPI 1.00**. Es resultado **académico simulado** con AC provisionado, y **no se valorizó esfuerzo adicional S7**; las horas siguen por confirmar. La simulación anterior 0.80/0.90 está descartada.

**Cronograma actualizado:** seis semanas de línea base y una **S7 de nivelación**; el Informe Final v2 declara **Go simulado el 23/11 y cierre académico el 24/11**, con CA-01–CA-10 aceptados dentro de ese escenario, **no una aprobación empresarial firmada ni prueba independiente de despliegue real**. [Gate documental](actas-cierre/ACTA-GATE-2026-11-23.md).

**Antecedente técnico localizado:** se archivaron en [Fase 1 ocho documentos de evidencia histórica de ATLAS](../evidencias/software-referencia/README.md) (agosto 2026), incluidos gate `CONDITIONAL-GO` y smoke estándar/autenticado con `failed=0`. No acreditan el gate académico del 23/11 ni OIDC empresarial; tampoco implican CI actual verde. Se mantiene pendiente la ejecución verificable de noviembre.

**Uso académico de fechas:** [simulación de validaciones ambientada en noviembre](../evidencias/simulacion-academica-noviembre/README.md), elaborada el 03/12, con cronología y gate didácticos separados de las evidencias originales de agosto. No se afirma que fueron ejecutados en noviembre.

**Modalidad de trabajo declarada por el director del proyecto:** Julio publicó en GitHub documentos que sirvieron de base a Jorge y Oliver; estos desarrollaron en sus respectivos entornos locales y Julio revisó posteriormente los trabajos. Esta modalidad explica por qué las contribuciones individuales pueden no aparecer como commits directos en GitHub. Es una **declaración del director**, pendiente de cotejo con entregables locales y constancias de revisión, no una validación automática de implementación o gate. Véase [trazabilidad técnica](TRAZABILIDAD-TECNICA-POC.md).

## Revisión cruzada — declaración de cierre B11 (opción 2)

> **«La revisión cruzada con otro equipo no se realizó; se aplicó autorrevisión de Jorge Caballero (calidad)».**

Esta es la declaración expresa seleccionada por el equipo para cerrar **documentalmente B11**, sin afirmar participación, comentarios, conformidad ni firma de revisores externos. Se debe incorporar literalmente al **informe final Word v2** antes de la siguiente entrega académica, dado que este Markdown no modifica automáticamente el archivo DOCX. [Registro de cierre](B11-DECLARACION-AUTORREVISION.md).

## Estado por área

| Dimensión | Situación al corte | Evidencia |
|---|---|---|
| Costos de ejecución académica | AC **aprovisionado S/ 17,540.38** | [Modelo financiero](COSTOS-REALES-POC.md) |
| Serie temporal financiera | AC provisionado y PV/EV de la **Tabla 40 del Word v2** en curva S y CSV; modelo académico, no medidas contables | [Curva S](CURVA-S-POC.md) |
| Desempeño de valor ganado | **Informe v2, escenario académico:** CPI/SPI S6 **0.97**, S7 **1.00** (AC S7 sin horas extras valorizadas) | [Análisis EVM](VALOR-GANADO-POC.md) |
| Sprint 1 (S2–S3) | Hito previsto, aceptación específica por comprobar | [Gantt S1–S6](PLAN-6-SEMANAS.md) |
| Sprint 2 (S4–S5) | Hito previsto, aceptación específica por comprobar | [Gantt S1–S6](PLAN-6-SEMANAS.md) |
| Gate base S6 → nivelación S7 | Ajuste documentado; evidencia de gate/cierre reportados 23–24/11 pendiente de cotejar | [CR de nivelación](CR-FASE1-CRONO-01.md) |
| GitHub Projects y captura | Board y URL confirmados; publicación de capturas pendiente | [Issue #2](https://github.com/JuliusCordova/gestionportafolio_upn/issues/2) |
| Actas del equipo | **Seis actas N.° 1–6 documentadas en §3.1 del Word v2 (13/10–19/11)**; agendas adicionales de cierre siguen como borradores no verificados | [Actas](actas-cierre/README.md) |
| Responsabilidad social: organización y fecha | Pendiente de confirmación con Nicol/equipo | [Issues #3 y #4](https://github.com/JuliusCordova/gestionportafolio_upn/issues/3) |
| Curso autoinstructivo | Capturas individuales pendientes | [Issue #6](https://github.com/JuliusCordova/gestionportafolio_upn/issues/6) |

## Control económico

- **AC académico PoC de ejecución S1–S6:** S/ 17,540.38 aprovisionados. **S7** es nivelación; no se han confirmado horas o costo adicional, por lo que **no se atribuye costo cero observado ni se incrementa el AC**.
- **Fase 2 — desarrollo futuro:** presupuesto aún por definir; se estima únicamente un bloque referencial de industrialización de cuatro semanas por S/ 11,327.00, fuera del AC y de la entrega de Fase 1.
- **Suma parcial orientativa (Fase 1 + bloque estimado de Fase 2):** S/ 28,867.38, **no es presupuesto total aprobado de Fase 2 ni costo ejecutado íntegramente**.
- **Capacitación:** S/ 2,000 provisionados; resultados de asistencia 14/16 y satisfacción 4.4/5 continúan **ilustrativos** hasta disponer de registros.
- **Sponsor, PO y Seguridad:** aprobaciones simuladas por diseño del curso, no firmas reales.
- **BAC histórico de S/ 110,000:** permanece documentado, pendiente de conciliación con el alcance de PoC para cualquier comparación de costo.

**Conclusión:** expediente **conciliado con el informe Word final v2** (CPI/SPI 0.97→1.00, seis actas, cierre académico simulado); siguen pendientes las evidencias externas de Projects, curso, RS, videos y horas efectivas S7. No confundir costos aprovisionados con facturas pagadas.
