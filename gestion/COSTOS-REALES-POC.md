**FUENTE VIGENTE — INFORME FINAL WORD v2:** [Conciliación](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md). La Tabla 30 p.45 contiene un presupuesto académico de **AI Engineer 240 h (S/4,500) + Arquitecto 240 h (S/6,000)** y total **S/17,540.38**; la Tabla 28 p.44 conserva **S/110,000** total y **S/102,000** de línea base comercial. En roles académicos, Julio = GP y líder técnico, Oliver = analista funcional, Jorge = calidad, Nicol = negocio/cambio. La asignación nominal de *capacidad equivalente* de este archivo es una adaptación presupuestaria y no se debe confundir con el RACI del informe. EVM vigente S6 CPI/SPI 0.97, S7 1.00 modelado (horas adicionales por confirmar).

# Fase 1 — costos académicos aprovisionados de la PoC y estimación referencial del desarrollo futuro

**Proyecto académico:** ATLAS DataGob / UPN Grupo 5 (alcance de PoC y futura evolución AYNIQ).  
**Fecha de elaboración:** 03/12/2026. **Versión:** 1.2 — línea base académica de costos aprovisionados, validada como criterio de presentación por el equipo.  
**Fuente de horizonte académico:** [PLAN-6-SEMANAS](PLAN-6-SEMANAS.md) y [S02 Taller 2](../entregas/S02_Taller2.md).  
**Control de evidencia:** [GitHub Issue FIN-AC #7](https://github.com/JuliusCordova/gestionportafolio_upn/issues/7).

> **Criterio aprobado para la PoC académica.** El equipo adopta los importes de este documento como **costos académicos aprovisionados del escenario de PoC**, sin reemplazar el presupuesto de S/110,000 del Word ni constituir evidencia de devengo efectivo sobre su dotación, tarifas mensuales y partidas declaradas. No son importes inventados de un caso genérico: son la **línea de costeo acordada** para la PoC. **Aprovisionado no significa pagado o facturado**: GCP, tokens, licencias, carga laboral del 40% y capacitación se presupuestan como costos devengables del escenario académico, sin afirmar que exista un comprobante o una transferencia. Para el análisis del curso se podrá utilizar **AC académico aprovisionado = S/ 17,540.38** al cierre de S6, etiquetado siempre con este alcance. El **AC contable/cobrado o efectivamente pagado** queda sin verificar.

## 1. Objeto y límites del alcance

Establecer el costo económico atribuible a la **PoC ejecutada de seis semanas** y una estimación **separada** para cuatro semanas futuras de industrialización, manteniendo la línea base académica de seis semanas del cronograma S1–S6.

Se diferencia el costo de recursos y servicios imputado al proyecto del **presupuesto original prevalente del Word S02 v1.1: S/ 110,000 (simulación académica)**. El Word **S02 histórico** registraba cinco personas y un RACI diferente, pero el **Informe Final v2 prevalece** para la nómina definitiva de cuatro y los roles académicos de cierre. El costeo técnico siguiente es una **hipótesis de capacidad equivalente separada del aporte de los cuatro autores**. [Fuente vigente](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md). No reemplazar automáticamente el BAC o la línea base originalmente aprobada: el análisis de valor ganado compara PV/EV/AC con igual alcance y fecha de corte.

## 2. Setup de recursos y tarifas — base de costeo acordada

| Parámetro | Valor | Calidad del dato |
|---|---:|---|
| Participantes que distribuyen esfuerzo | 4 personas | Nómina vigente de fase-1 actualizada a cuatro integrantes; validar horas nominales |
| Capacidad total | 2 FTE equivalentes | Declaración del equipo |
| AI Engineer | 1 FTE, distribuido | Confirmado como capacidad equivalente |
| Arquitecto de Soluciones | 1 FTE equivalente, Julio César Córdova Díaz | Rol confirmado; horas reales por contrastar |
| Responsable de arquitectura | Julio César Córdova Díaz | 1 FTE equivalente presupuestario |
| Participantes en AI Engineering | Jorge Luis Caballero Andrada y Oliver Jhonatan Cueva López | Identificados por el equipo; comparten 1 FTE equivalente |
| Jornada de costeo | 40 h/semana por FTE | Supuesto explícito, por contrastar con horas registradas |
| Mes de valorización | 4 semanas = 160 h/FTE | Convención de presupuesto |
| Tarifa AI Engineer | S/ 3,000/mes = S/ 18.75/h | Tarifa mensual declarada |
| Tarifa Arquitecto | S/ 4,000/mes = S/ 25.00/h | Tarifa mensual declarada |
| Carga laboral adicional | 40% sobre remuneración base | **Supuesto provisionado**, NO tasa legal verificada ni carga comprobada |
| Tipo de cambio | 1 USD = S/ 3.75 | Supuesto presupuestario; NO TC bancario/tributario observado |

### Conciliación entre aportes académicos y costeo técnico (Informe Final v2)

| Integrante | Rol académico y aporte documental del Word v2 (§3.4, p.17) | Capacidad técnica presupuestaria posterior | Diferencia explicada |
|---|---|---|---|
| Julio César Córdova Díaz | GP, facilitador, líder técnico/GCP · **35 %** del aporte académico | Arquitectura 1 FTE equivalente; 240 h estimadas | Lidera diseño, desarrollo y gate según RACI final |
| Oliver Jhonatan Cueva López | Análisis funcional · **21.7 %** del aporte académico | 0.5 FTE AI Engineering equivalente; 120 h estimadas | El rol académico de specs no cambia por la partida presupuestaria |
| Jorge Luis Caballero Andrada | Calidad/UAT · **21.7 %** del aporte académico | 0.5 FTE AI Engineering equivalente; 120 h estimadas | QA se conserva en el RACI; horas no equivalen a commits/pruebas observadas |
| Nicol Grijaldo Chicana Chicana | Negocio/cambio, capacitación y guías · **21.7 %** del aporte académico | **Sin horas técnicas imputadas en las 480 h de 2 FTE** | **No equivale a cero horas de trabajo ni a cero contribución**; sus aportes se documentan en el Word, pero el modelo acotado no valoriza su dedicación ni autoriza inventar una tarifa |

**Principio:** los porcentajes de aporte del informe son una **valoración académica del trabajo y entregables**, no la distribución de horas ni del costo. 35 + 21.7×3 = 100.1 % por redondeo: el Word explica que el resto 65 % se distribuye en tercios (21.666… %). La provisión técnica 240+120+120=480 h es **capacidad presupuestaria**, no partes de asistencia reales. Para un costo integral del esfuerzo del equipo, estimar y aprobar **separadamente** horas/tarifa de Nicol (y tareas de gestión de los demás si están fuera de los 2 FTE), con cuidado de no duplicar partidas. No se alteran los S/17,540.38 acordados en el ejercicio.

**Prevalencia:** [Informe Final v2](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md) para RACI/participación de cierre; [Tabla 30](VALOR-GANADO-POC.md) para costeo PoC; roles de capacidad equivalente son una convención posterior y **no se sustituyen por cargos oficiales de Oliver/Jorge**.

**Regla de no duplicidad:** el equipo académico tiene cuatro integrantes, pero el modelo valoriza solamente **1 FTE equivalente de arquitectura (Julio) + 1 FTE equivalente de AI Engineering (Jorge y Oliver)**. Nicol mantiene negocio y cambio; no es arquitecta ni AI Engineer ni se añade su dedicación como tercer FTE técnico. Sus horas y eventual costo adicional requieren respaldo independiente.

### Distribución individual provisional (no parte de horas)

| Participación | Rol | Porcentaje de su FTE de rol | Horas/semana *estimadas* | Seis semanas *estimadas* |
|---|---|---:|---:|---:|
| Julio César Córdova Díaz | Arquitectura | 100% del FTE de arquitectura | 40 | 240 |
| Jorge Luis Caballero Andrada | AI Engineering / QA | 50% del FTE de AI Engineering | 20 | 120 |
| Oliver Jhonatan Cueva López | AI Engineering / análisis funcional | 50% del FTE de AI Engineering | 20 | 120 |
| Nicol Grijaldo Chicana Chicana | Negocio y gestión del cambio | Fuera del costeo FTE técnico | No estimadas | No estimadas |
| **Total valorizado** | **2 FTE técnicos** | 1 FTE arquitectura + 1 FTE AI Engineering | **80** | **480** |

**Modalidad de trabajo según declaración del director:** Julio publicó especificaciones y documentación en GitHub; Jorge y Oliver trabajaron con esos insumos en entornos locales y Julio revisó después sus trabajos. Se registró en [trazabilidad técnica](TRAZABILIDAD-TECNICA-POC.md), con entregables y constancias de revisión aún por cotejar. Esta modalidad no transforma las horas supuestas en horas acreditadas.

La distribución de 240 h para Julio y de 120 h para cada AI Engineer (Jorge y Oliver) es **provisión presupuestaria**, no registro de horas efectivamente trabajadas. Nicol conserva negocio y cambio sin horas de arquitectura; no sumar costo de Nicol sin valorización separada y sustentada.

## 3. Costos de personal — PoC de seis semanas

| Partida | Fórmula | Importe S/ |
|---|---|---:|
| Horas AI Engineer | 6 semanas × 40 h | 240 h |
| Horas Arquitecto de Soluciones | 6 semanas × 40 h | 240 h |
| Remuneración AI Engineer imputada | 240 h × S/ 18.75 | 4,500.00 |
| Remuneración Arquitectura imputada | 240 h × S/ 25.00 | 6,000.00 |
| **Subtotal base laboral** | | **10,500.00** |
| Carga laboral provisionada (40%) | 10,500 × 0.40 | 4,200.00 |
| **Costo de personal valorizado** | | **14,700.00** |

La carga del 40% es una **hipótesis de presupuesto**. EsSalud, CTS, gratificaciones, vacaciones y otras partidas dependerán del régimen real y de cómo se interpreten las tarifas (remuneración bruta, honorarios o tarifa de servicio). Evitar contabilizar beneficios de planilla si las tarifas ya los incluyen o si son honorarios.

## 4. Infraestructura y herramientas IA — PoC de seis semanas

| Partida | Tarifa o volumen | Periodo / cálculo | USD | S/ a TC 3.75 | Base |
|---|---|---|---:|---:|---|
| Infraestructura GCP de PoC | USD 100/mes | 1.5 meses de 4 semanas | 150.00 | 562.50 | Presupuesto acordado, no factura |
| Herramientas IA para desarrollo | USD 23/mes/FTE × 2 FTE | 1.5 meses | 69.00 | 258.75 | Presupuesto de licencias; verificar facturas y usuarios |
| Gemini de pruebas PoC | 500 solicitudes × 3 llamadas × 3,000 tokens entrada + 1,000 salida por llamada | Escenario de pruebas | 5.10 | 19.125 | Consumo hipotético; no facturación |
| **Total infraestructura e IA** | | | **224.10** | **840.375** | **Estimación** |

**Escenario Gemini utilizado** (no medido): precios de referencia presupuestarios Gemini 2.5 Flash: USD 0.30 por millón de tokens de entrada y USD 2.50 por millón de salida, sin descuentos ni cargos adicionales. Cada llamada con 3,000 tokens de entrada y 1,000 de salida cuesta USD 0.0034; 1,500 llamadas cuestan USD 5.10. Validar tarifa/modelo vigente, caching, razonamiento, grounding e impuestos contra factura antes de tratarlo como costo real.

### Capacitación bajo recibo por honorarios (RPH)

El equipo declaró **S/ 2,000** para el servicio de capacitación. Se reconoce como **servicio contratado a un tercero / costo directo** (partida presupuestaria de PoC), **no** como sueldo adicional de los cuatro integrantes ni como carga laboral de planilla: **no aplicar nuevamente el factor 40%** sobre este importe. La capacitación está asociada al entregable de transición y formación de la semana 6 (EDT 5.1–5.3). Falta verificar prestador, alcance/fecha efectiva del taller, recibo RPH, conformidad y constancia de pago; según corresponda puede haber retención de cuarta categoría, que debe tratarse de acuerdo con el comprobante, sin sumar automáticamente una carga adicional al costo contractual. **No confundir este presupuesto de capacitación con los indicadores académicos ilustrativos de asistencia 14/16 y satisfacción 4.4/5: esos resultados siguen sin evidencia.**

## 5. Consolidado de PoC — costo de ejecución valorizado

| Partida | S/ |
|---|---:|
| Personal base | 10,500.00 |
| Carga laboral provisional (40%) | 4,200.00 |
| GCP PoC | 562.50 |
| Herramientas IA desarrollo | 258.75 |
| Gemini PoC pruebas estimadas | 19.125 |
| Capacitación por servicios (recibo por honorarios) | 2,000.00 |
| **TOTAL SIN REDONDEAR** | **17,540.375** |
| **TOTAL PRESENTABLE** | **17,540.38** |

**Estado:** **AC académico aprovisionado de la PoC = S/ 17,540.38** al cierre de S6, calculado con parámetros acordados. Los pagos y consumos reales medidos por proveedor **no se afirman**; queda pendiente la conciliación documental si se exige AC contable.

## 6. Distribución semanal y curva acumulada de costo valorizado

Para facilitar la curva S y la comparación financiera, los **costos técnicos recurrentes** se distribuyen uniformemente en las seis semanas. La **capacitación por recibo por honorarios (S/ 2,000)** se imputa **provisionalmente a S6**, cuando está previsto el hito de formación y cierre; su devengo/pago efectivo y la fecha de impartición están pendientes de evidencia. Es una asignación propuesta, no registro de desembolsos ni trabajo medido.

| Semana | AI Eng. base | Arquitectura base | Carga 40% | GCP | IA desarrollo | Gemini | Capacitación RPH | Costo semanal S/ | Acumulado S/ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S1 | 750.00 | 1,000.00 | 700.00 | 93.75 | 43.125 | 3.1875 | 0.00 | 2,590.0625 | 2,590.0625 |
| S2 | 750.00 | 1,000.00 | 700.00 | 93.75 | 43.125 | 3.1875 | 0.00 | 2,590.0625 | 5,180.1250 |
| S3 | 750.00 | 1,000.00 | 700.00 | 93.75 | 43.125 | 3.1875 | 0.00 | 2,590.0625 | 7,770.1875 |
| S4 | 750.00 | 1,000.00 | 700.00 | 93.75 | 43.125 | 3.1875 | 0.00 | 2,590.0625 | 10,360.2500 |
| S5 | 750.00 | 1,000.00 | 700.00 | 93.75 | 43.125 | 3.1875 | 0.00 | 2,590.0625 | 12,950.3125 |
| S6 | 750.00 | 1,000.00 | 700.00 | 93.75 | 43.125 | 3.1875 | 2,000.00 | 4,590.0625 | 17,540.3750 |
| **Total** | **4,500** | **6,000** | **4,200** | **562.50** | **258.75** | **19.125** | **2,000.00** | **17,540.375** | **17,540.375** |

**Reconciliación con sprints del Gantt:** S1 = diseño y gestión; S2–S3 = Sprint 1; S4–S5 = Sprint 2; S6 = gate, transición y cierre **planificados en línea base**. El equipo mantiene **S7 como nivelación/cierre documental** dentro de Fase 1, registrada en [CR-FASE1-CRONO-01](CR-FASE1-CRONO-01.md). El presupuesto de 480 horas corresponde **solo a seis semanas**; **no se han confirmado horas adicionales ni costo incremental en S7**. No presentar S7 como Sprint 3 ni incluirla en Fase 2.

**Nota técnica para curva S:** el [CSV actualizado](curva-s-ac-aprovisionado.csv) presenta **PV académico** y **EV explícitamente simulado** sobre el supuesto BAC de ejercicio S/ 17,540.375, separadamente del BAC histórico del charter S/ 110,000. **CPI/SPI S6 = 0.97 y S7 = 1.00 según Tabla 40 del Word final v2**, sin constituir indicadores reales certificados. Se conserva el AC como provisión, no como desembolsos reales.

## 7. Desarrollo futuro (Fase 2) — estimación preliminar de industrialización, cuatro semanas; NO AC de la PoC

| Partida | Proyección |
|---|---:|
| AI Engineer: 160 h × S/ 18.75 | S/ 3,000.00 |
| Arquitecto: 160 h × S/ 25 | S/ 4,000.00 |
| Carga laboral provisional (40%) | S/ 2,800.00 |
| Infraestructura GCP productiva: USD 300 × S/ 3.75 | S/ 1,125.00 |
| Herramientas IA desarrollo: 2 FTE × USD 23 × S/ 3.75 | S/ 172.50 |
| Gemini productivo: USD 61.20 × S/ 3.75 | S/ 229.50 |
| **Total industrialización proyectada** | **S/ 11,327.00** |

**Gemini productivo, supuesto de volumen:** 5,000 solicitudes de negocio/mes × 3 llamadas/solicitud = 15,000 llamadas/mes; 3,000 tokens de entrada y 1,000 de salida por llamada; costo base USD 51.00/mes + 20% de contingencia (USD 10.20) = USD 61.20/mes. No incluye operación continua después de estas cuatro semanas ni soporte de producción posterior.

**Escenario económico ampliado, Fase 1 + componente estimado de Fase 2, 10 semanas: S/ 28,867.38** (S/ 17,540.375 + S/ 11,327.00, con redondeo al mostrar). No describir este importe como AC o costo ya ejecutado.

## 8. Tratamiento de AC, CPI, CV, curva S y entregables académicos

Las cifras anteriores **AC S/ 94,300 y CPI 0.975** estaban marcadas como **ilustrativas**. Para la **PoC académica de seis semanas**, el equipo **adopta AC aprovisionado S/ 17,540.38** como dato base de costo a incorporar en el informe, curva S, informe de estado, Acta 6, objetivos y acta de entrega, siempre con la calificación de **aprovisionado**. El **CPI anterior no es válido** para este nuevo AC. Se documenta un **ejercicio de PV/EV simulado** sobre BAC académico S/ 17,540.375, con CPI/SPI S6 = 0.97 y S7 = 1.00, conforme al Word v2 (escenario simulado); solo presentar CPI real después de verificar EV comparable en el mismo alcance y corte. Mantener el presupuesto simulado de S/ 110,000 como línea base histórica: **no reinterpretar la mejora aparente en costos como ahorro real**, ni comparar sin conciliar alcance/EV/BAC.

Fórmulas:
- `AC_academico_aprovisionado(S6) = costo laboral valorizado + carga laboral provisionada + GCP presupuestado + licencias IA presupuestadas + tokens Gemini estimados + capacitación RPH provisionada = S/ 17,540.38`.
- `AC_contable_verificado = costos realmente devengados y documentados` (sin valor acreditado aún; no confundir con provisión).
- `CPI_academico_simulado_S6 = EV_escenario_Word_v2(16977) / AC_aprovisionado(17540.375) ≈ 0.97` (**solo ejercicio**; CPI real pendiente de EV verificado).
- `CV_academico_simulado_S6 = EV_escenario_Word_v2(16977) - AC_aprovisionado(17540.375) = -563.375` (**solo ejercicio**).
- `EAC` y `ETC` solo cuando se definan el BAC/EV/AC comparables.
- En la curva S académica se usan **PV y EV de Tabla 40 del Word final v2**, junto con AC aprovisionado semanal de la sección 6; mantener separado cualquier gráfico de AC contable real.

Documentos en los que se debe reemplazar el AC ilustrativo por el **AC académico aprovisionado** y recalcular indicadores solo con EV comparable:
1. Análisis de valor ganado (AC/CPI/CV).
2. Curva S de costos y avance.
3. Informe de estado.
4. Acta 6.
5. Cumplimiento de objetivos.
6. Acta de entrega y cierre.

**No declarar** pagos reales, ahorro efectivo, resultados financieros auditados o cumplimiento de CPI a partir de una provisión académica.

## 9. Distinción entre datos acordados y evidencias adicionales

| Dato | Valor inicial | Evidencia requerida | Estado |
|---|---|---|---|
| Reparto semanal técnico de los 2 FTE | Julio 40 h/sem estimadas; Jorge 20 h/sem; Oliver 20 h/sem; Nicol en negocio/cambio sin horas técnicas valorizadas | Partes de horas y responsabilidades efectivas | PENDIENTE |
| Dos AI Engineers nominales | Jorge Luis Caballero Andrada y Oliver Jhonatan Cueva López | Roles confirmados; faltan partes de horas y evidencias individuales | NOMBRES CONFIRMADOS; HORAS PENDIENTES |
| Tarifas mensuales por rol | S/ 3,000 y S/ 4,000 | Definición de sueldo bruto/honorarios y fuente | PENDIENTE |
| Carga laboral | 40% provisional | Régimen y desagregación sustentada | PENDIENTE |
| GCP | USD 100/mes PoC | Google Cloud Billing correspondiente al período | PENDIENTE |
| Licencias IA | USD 23 por mes por FTE | Recibo / cargo y cantidad de licencias pagadas | PENDIENTE |
| Gemini | 500 solicitudes de PoC estimadas | Logs de tokens o factura/Vertex AI Usage | PENDIENTE |
| Capacitación por recibo por honorarios | S/ 2,000 imputados provisionalmente a S6 | Recibo por honorarios, conformidad del servicio, fecha real y constancia de pago si se afirma pagado | PENDIENTE |
| Tipo de cambio | S/ 3.75 presupuestario | Tipo de cambio aplicable al gasto real según fecha | PENDIENTE |
| EV/PV/BAC para CPI real | PV modelo y EV simulado del ejercicio publicados; EV de entregables aceptados y BAC rebaselined formalmente no validados | Plan/EDT ponderada, evidencias y aprobación académica | PENDIENTE PARA MEDICIÓN REAL |

**Anexos recomendados:** planilla de horas semanal firmada/validada, extracto GCP Billing, constancia de licencias, extracto de uso de modelo anonimizado, hoja de cálculo con fórmulas, y registro CR de actualización de informes. No almacenar nóminas o datos de pago personales en repositorio público.

### Regla de uso de los términos

- **Costo real aprovisionado (contexto académico):** importe calculado y asumido por el equipo para reflejar el esfuerzo y servicios del piloto; S/ 17,540.38 en seis semanas. Es el **AC académico del ejercicio**, no una declaración de pago.
- **Costo efectivo documentado:** salida o devengo sustentado por nómina, facturas, recibos y métricas; aún no proporcionado.
- **Fase 2 — desarrollo futuro:** incluye como **componente preliminar** cuatro semanas de industrialización por S/ 11,327.00, **no ejecutadas ni incluidas en el AC**. Esta previsión **no delimita todo el alcance, duración ni presupuesto de Fase 2**, que se definirán por un SDD/roadmap y presupuesto propios.
- **Capacitación:** S/ 2,000 provisionados bajo modalidad RPH como costo directo; **no se ha declarado recibo emitido o pagado** y no se carga 40% adicional.
- **Resultados de capacitación:** 14/16 asistentes y 4.4/5 satisfacción siguen siendo cifras **ilustrativas**, no resultados constatados.

## 10. Conclusión utilizable en el informe final

> Para valorizar económicamente la PoC de seis semanas se adoptó la capacidad equivalente de **un AI Engineer y un Arquitecto de Soluciones a tiempo completo**, asignada nominalmente a Julio (arquitectura) y Jorge/Oliver (AI Engineering), dentro de una nómina académica de cuatro integrantes con Nicol a cargo de negocio/cambio sin FTE técnico adicional. Sobre tarifas mensuales declaradas de S/ 3,000 y S/ 4,000, una jornada convencional de 40 horas por semana y una provisión presupuestaria provisional del 40% por carga laboral, el esfuerzo de 480 horas representa un costo de personal de **S/ 14,700.00**. Se presupuestan adicionalmente S/ 562.50 para Google Cloud, S/ 258.75 para herramientas IA, S/ 19.13 para inferencia de Gemini durante pruebas y **S/ 2,000.00 de capacitación por recibo por honorarios**, alcanzando **S/ 17,540.38 como costo total valorizado de la PoC**. Este importe **sustituye el AC ilustrativo solo como AC académico aprovisionado**, no como desembolso contable acreditado; los indicadores de valor ganado reales requieren EV comparable; existe un escenario educativo con CPI/SPI S6 ≈ 0.97, no medidos. Se contempla como referencia preliminar un bloque de industrialización de cuatro semanas y **S/ 11,327.00 proyectados** dentro del **desarrollo futuro (Fase 2)**; este monto no representa el presupuesto completo de Fase 2 ni entra al AC de la PoC.

**Responsable de consolidación:** GP / Grupo 5. **Control de calidad documental:** la aprobación de la provisión académica por el equipo no equivale a facturas, pagos, firmas de sponsor, asistencia ni métricas de aprendizaje verificadas.  
