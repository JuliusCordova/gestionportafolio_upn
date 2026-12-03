# Fuente prevalente vigente — Informe final APS Grupo 5 v2

**Fuente aportada por el equipo:** `2026-2_ISC-Informe_Proyecto_Final_APS_Grupo5_Final_v2.docx` (70 páginas; recibida el 03/12/2026). **Jerarquía:** este informe final v2 prevalece sobre el Taller S02 y anteriores conciliaciones para el **estado final académico declarado**. El Word S02 sigue como fuente histórica del Taller 2; no se reescribe su entrega original.

## Datos de la versión final vigente

| Tema | Valor del Word final v2 | Ubicación |
|---|---|---|
| Caso | ATLAS DataGob en **KolorCroma S. A.**, empresa **ficticia** de pinturas | Resumen p.7; diagnóstico pp.8–9 |
| Autores y porcentajes | Julio César Córdova Díaz **35 %**; Oliver Jhonatan Cueva López **21.7 %**; Jorge Luis Caballero Andrada **21.7 %**; Nicol Grijaldo Chicana Chicana **21.7 %** | Portada y §3.4 pp.1,17 |
| Roles académicos | Julio: GP, Scrum facilitador y **líder técnico/arquitectura GCP**; Oliver: análisis funcional; Jorge: calidad/UAT; Nicol: negocio y cambio | §3.4 pp.17–19; matriz RACI Tabla 47 p.56 |
| Trabajo de equipo | **Actas 1–6** descritas en §3.1, fechas 13/10, 22/10, 29/10, 05/11, 12/11 y 19/11; con participantes y acuerdos | pp.10–15 |
| Inicio y fin planeados | **12/10–20/11/2026**, seis semanas, 30 días hábiles | §XII pp.41–42 |
| Desviación y nivelación | DEF-01 reportado 16/11; UAT 18/11; smoke 21/11; **gate simulado 23/11**; **acta de cierre académica 24/11**; 2 días hábiles de desviación | §12.1 pp.42–43 |
| Presupuesto del caso de negocio | **S/ 110,000** total; costos 91,900 + contingencia 10,100 = **línea base 102,000**, más reserva de gestión 8,000 | Tabla 28 p.44 |
| Costo PoC del modelo académico | **S/ 17,540.38** AC aprovisionado, distinto del presupuesto comercial; 2 FTE técnicos equivalentes | Tabla 30 p.45 |
| EVM presentado en el informe | **S6 PV 17,540 / EV 16,977 / AC 17,540 / CPI 0.97 / SPI 0.97**; **S7 PV=EV=AC 17,540 / CPI=SPI 1.00** (redondeado, modelado) | Tabla 40 p.51; Tabla 41 p.52 |
| Evidencia técnica | Smoke y gate **agosto 2026**; informe dice **nueva ejecución 176 pruebas sin fallos el 03/12/2026** sobre commit `77d684a`; los hitos de noviembre se presentan como **escenario académico simulado** | §V p.28; Tabla 46 p.55; Resumen p.7 |
| EVM S7 | El informe modela S7 **sin costo incremental imputado**, pero reconoce que las **horas adicionales están por confirmar** | Tabla 41 p.52 |
| Tablero Projects | `[Pegar el enlace y una captura del tablero de GitHub Projects.]` | §14.1 p.47 |
| Responsabilidad social | Taller virtual propuesto de 90 minutos con emprendedores; **nombre de organización/contacto y fecha no completados**, resultados/evidencias luego de realizar | Tabla 51 p.60 |
| Curso autoinstructivo | Anexo 4 referido; requiere evidencias individuales originales | Anexo 4 pp.68–69 |
| Videos | Secciones 22.1 y 22.2; cotejar URLs y disponibilidad | p.59 |
| Aceptación | Sponsor y PO **ficticios**, decisión Go **simulada**; líneas de conformidad permanecen en blanco en el acta | §25.3 p.63 |

## Prevalencia y contradicciones corregidas

1. **La conciliación anterior con S02 no es la referencia final vigente.** En octubre el S02 original contenía una nómina histórica diferente; la portada y participación del informe v2 acreditan que el **informe final se presenta por cuatro autores**, sin atribuir a la fuente de octubre una corrección retrospectiva.
2. **RACI final:** el Word v2 da a **Julio** responsabilidad de arquitectura y sprints; **Jorge** es R de QA y copartícipe en despliegue/gate; **Oliver** es R de specs; **Nicol** R de capacitación y guías. Los rótulos AI Engineer para Jorge y Oliver proceden del **modelo de valorización posterior declarado por dirección**, no sustituyen los roles académicos del informe.
3. **EVM:** se retira como serie vigente la simulación anterior EV=80/90% y CPI/SPI=0.80/0.90. La **serie de la Tabla 40 del Word v2 prevalece como resultado declarado del ejercicio académico** (ver CSV). No equiparar ese ejercicio con una medición financiera auditada.
4. **Gates y pruebas:** respetar la declaración del informe (Go simulado del 23/11, cierre simulado del 24/11); **no confundirla** con el gate histórico CONDITIONAL-GO de agosto. La prueba declarada del 03/12 es posterior al cierre y requiere su reporte/log para considerarla verificación independiente.
5. **Actas:** §3.1 incluye seis actas de 13/10 a 19/11. Las fichas de regularización que se crearon antes para otras fechas siguen siendo documentos de seguimiento **no acreditados**; no desplazan las seis actas transcritas en el Word.
6. **Datos ausentes:** no inventar URL de Projects, organización social, fecha del taller, capturas del curso, videos, revisión cruzada, aprobación manuscrita ni registro de horas S7.
7. **Control de calidad editorial del propio Word:** la p.10 aún dice «cinco integrantes» al describir el equipo, pese a su portada y §3.4 de cuatro; la Tabla 7 del acta en p.29 también conserva «5 integrantes a tiempo parcial» en restricciones. La nómina **final de cuatro** prevalece para autoría. Señalar estas frases como erratas pendientes de una posible corrección del **DOCX**, sin alterar un archivo externo sin instrucción.

## Aclaración definitiva sobre aportes y capacidad técnica

El Word final §3.4 p.17 asigna **Julio 35 %, Oliver 21.7 %, Jorge 21.7 % y Nicol 21.7 %** de aporte **académico**, mientras que la Tabla 30 p.45 valoriza **2 FTE técnicos equivalentes (480 h de provisión)**. No son la misma métrica: la participación de Nicol en diagnóstico, adopción y capacitación **sí existe aunque no se hayan asignado sus horas a la partida técnica**. El modelo de costos deberá calificarse como **parcial** si se usa para medir el costo económico de todo el trabajo humano; nunca decir que Nicol trabajó cero horas. [Detalle](COSTOS-REALES-POC.md).

**RACI de cierre:** Julio asume dirección y liderazgo técnico/arquitectura; Oliver specs, Jorge QA/UAT y Nicol negocio/cambio. El RACI vigente se concilia en [S02 Markdown de cierre](../entregas/S02_Taller2.md) sin modificar el Word de octubre.

## Regla de uso

- **Word final v2:** fuente prioritaria del **relato académico de cierre**.
- **GitHub histórico técnico:** respaldo de software/ejecuciones en las fechas originales.
- **GitHub académica fase-1:** seguimiento, evidencia documental y suplementos etiquetados.
- **Actas/gates simulados:** ejercicios del curso, no firmas institucionales ni aprobaciones de una empresa real.

No se afirma que este documento de conciliación sustituya el Word final depositado en Blackboard.