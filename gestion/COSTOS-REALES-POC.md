# Acápite financiero — costos valorizados de ejecución de PoC y proyección de industrialización

**Proyecto académico:** ATLAS DataGob / UPN Grupo 5 (alcance de PoC y futura evolución AYNIQ).  
**Fecha de elaboración:** 03/12/2026. **Versión:** 1.1 — modelo de costeo con capacitación por recibo por honorarios, pendiente de soportes.  
**Fuente de horizonte académico:** [PLAN-6-SEMANAS](PLAN-6-SEMANAS.md) y [S02 Taller 2](../entregas/S02_Taller2.md).  
**Control de evidencia:** [GitHub Issue FIN-AC #7](https://github.com/JuliusCordova/gestionportafolio_upn/issues/7).

> **Advertencia metodológica obligatoria.** Los montos a continuación son **costos de ejecución valorizados con parámetros proporcionados por el equipo y supuestos presupuestarios**. No equivalen todavía a desembolsos contables comprobados, ni sustituyen sin más el **Actual Cost (AC)** reportado como ilustrativo en el informe original. Para usar la etiqueta “costo real verificado” se requieren horas, nóminas/tarifas, facturación de GCP, licencias y consumo de Gemini respaldados. No afirmar que el AC es S/ 15,540.38 hasta completar la conciliación.

## 1. Objeto y límites del alcance

Establecer el costo económico atribuible a la **PoC ejecutada de seis semanas** y una estimación **separada** para cuatro semanas futuras de industrialización, manteniendo la línea base académica de seis semanas del cronograma S1–S6.

Se diferencia el costo de recursos y servicios imputado al proyecto del presupuesto original **S/ 110,000 (simulación académica)**. No reemplazar automáticamente el BAC o la línea base originalmente aprobada: el análisis de valor ganado compara PV/EV/AC con igual alcance y fecha de corte.

## 2. Setup de recursos y tarifas — confirmado como supuesto de costeo

| Parámetro | Valor | Calidad del dato |
|---|---:|---|
| Participantes que distribuyen esfuerzo | 4 personas | Declaración del equipo; conciliar con nómina académica original de 5 |
| Capacidad total | 2 FTE equivalentes | Declaración del equipo |
| AI Engineer | 1 FTE, distribuido | Confirmado como capacidad equivalente |
| Arquitecto de Soluciones | 1 FTE, distribuido | Confirmado como capacidad equivalente |
| Participantes en arquitectura | Julio César Córdova Díaz y Nicol Grijaldo Chicana Chicana | Declaración del equipo |
| Participantes en AI Engineering | Otros 2 integrantes | Identificación nominal pendiente |
| Jornada de costeo | 40 h/semana por FTE | Supuesto explícito, por contrastar con horas registradas |
| Mes de valorización | 4 semanas = 160 h/FTE | Convención de presupuesto |
| Tarifa AI Engineer | S/ 3,000/mes = S/ 18.75/h | Tarifa mensual declarada |
| Tarifa Arquitecto | S/ 4,000/mes = S/ 25.00/h | Tarifa mensual declarada |
| Carga laboral adicional | 40% sobre remuneración base | **Supuesto provisionado**, NO tasa legal verificada ni carga comprobada |
| Tipo de cambio | 1 USD = S/ 3.75 | Supuesto presupuestario; NO TC bancario/tributario observado |

**Regla de no duplicidad:** aunque cuatro personas hayan trabajado, la valorización suma solo **1 FTE de AI Engineering + 1 FTE de Arquitectura**. Las participaciones individuales deben repartirse dentro de ese máximo, no multiplicarlo.

### Distribución individual provisional (no parte de horas)

| Participación | Rol | Porcentaje de su FTE de rol | Horas/semana *estimadas* | Seis semanas *estimadas* |
|---|---|---:|---:|---:|
| Julio | Arquitectura | 50% | 20 | 120 |
| Nicol | Arquitectura | 50% | 20 | 120 |
| AI Engineer A (identidad pendiente) | AI Engineering | 50% | 20 | 120 |
| AI Engineer B (identidad pendiente) | AI Engineering | 50% | 20 | 120 |
| **Total** | **2 FTE** | 100% de cada rol | **80** | **480** |

Esta distribución 50/50 es exclusivamente **referencial** hasta que los cuatro participantes validen sus horas por semana. El equipo académico de la S02 tenía cinco personas; la selección de cuatro para el costeo necesita dejar constancia del cuarto participante y de la exclusión administrativa del quinto, sin atribuir trabajo falsamente.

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

**Estado:** valorizado a partir del *setup* y no comprobado aún por evidencia de terceros. El **AC validado** queda **PENDIENTE**.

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

**Reconciliación con sprints reales del Gantt:** S1 = diseño y gestión; S2–S3 = Sprint 1; S4–S5 = Sprint 2; S6 = gate, transición y cierre. No presentar S1–S2, S3–S4 y S5–S6 como tres sprints oficiales.

**Nota técnica para curva S:** este costo acumulado es la curva de **costo valorizado uniformemente**, no necesariamente la curva de **AC real por fecha de devengo**. Una curva S de valor ganado completa requiere PV y EV por semana sobre la misma línea base.

## 7. Industrialización — cuatro semanas futuras, NO AC de la PoC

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

**Costo económico modelado total de 10 semanas: S/ 28,867.38** (S/ 17,540.375 + S/ 11,327.00, con redondeo al mostrar). No describir este importe como AC o costo ya ejecutado.

## 8. Tratamiento de AC, CPI, CV, curva S y entregables académicos

Las cifras **S/ 94,300 de AC** y **CPI = 0.975** fueron señaladas como **ilustrativas**. No sustituirlas por este modelo sin un registro del cambio y sin verificar EV y PV. Mantener la línea base del proyecto de seis semanas y presupuesto académico simulado de S/ 110,000 como referencia histórica documental; no sobreescribirla sin CR formal.

Fórmulas:
- `AC_real = costo laboral efectivamente imputado y sustentado + servicios de capacitación realmente devengados/sustentados por recibo + gasto GCP realmente facturado + herramientas IA realmente adquiridas + consumo Gemini realmente facturado`, evitando duplicados.
- `CPI = EV / AC_real` (**pendiente**; el EV académico aún debe validarse al mismo corte y alcance).
- `CV = EV - AC_real` (**pendiente**).
- `EAC` y `ETC` solo cuando se definan el BAC/EV/AC comparables.
- La curva S se actualizará con **PV, EV y AC reales por semana**. La curva de sección 6 puede mostrarse como escenario de costo imputado, explícitamente etiquetado.

Documentos que deberán sincronizarse una vez validado AC y EV:
1. Análisis de valor ganado (AC/CPI/CV).
2. Curva S de costos y avance.
3. Informe de estado.
4. Acta 6.
5. Cumplimiento de objetivos.
6. Acta de entrega y cierre.

**No declarar** reducciones de costos o cumplimiento presupuestario como reales solo a partir de una simulación de tarifas.

## 9. Matriz de evidencia requerida antes de homologar como costos reales

| Dato | Valor inicial | Evidencia requerida | Estado |
|---|---|---|---|
| 4 participantes y reparto semanal | 20 h/sem cada uno, aproximación 50/50 | Parte de horas semanal y responsable con visto bueno | PENDIENTE |
| Dos AI Engineers nominales | No identificados | Confirmación del equipo y reconciliación con roster académico S02 de cinco | PENDIENTE |
| Tarifas mensuales por rol | S/ 3,000 y S/ 4,000 | Definición de sueldo bruto/honorarios y fuente | PENDIENTE |
| Carga laboral | 40% provisional | Régimen y desagregación sustentada | PENDIENTE |
| GCP | USD 100/mes PoC | Google Cloud Billing correspondiente al período | PENDIENTE |
| Licencias IA | USD 23 por mes por FTE | Recibo / cargo y cantidad de licencias pagadas | PENDIENTE |
| Gemini | 500 solicitudes de PoC estimadas | Logs de tokens o factura/Vertex AI Usage | PENDIENTE |
| Capacitación por recibo por honorarios | S/ 2,000 imputados provisionalmente a S6 | Recibo por honorarios, conformidad del servicio, fecha real y constancia de pago si se afirma pagado | PENDIENTE |
| Tipo de cambio | S/ 3.75 presupuestario | Tipo de cambio aplicable al gasto real según fecha | PENDIENTE |
| EV/PV/BAC para CPI | No validado para este corte | Plan y mediciones de avance, aprobación académica | PENDIENTE |

**Anexos recomendados:** planilla de horas semanal firmada/validada, extracto GCP Billing, constancia de licencias, extracto de uso de modelo anonimizado, hoja de cálculo con fórmulas, y registro CR de actualización de informes. No almacenar nóminas o datos de pago personales en repositorio público.

## 10. Conclusión utilizable en el informe final

> Para valorizar económicamente la PoC de seis semanas se adoptó la capacidad equivalente de **un AI Engineer y un Arquitecto de Soluciones a tiempo completo**, distribuida entre cuatro miembros del equipo. Sobre tarifas mensuales declaradas de S/ 3,000 y S/ 4,000, una jornada convencional de 40 horas por semana y una provisión presupuestaria provisional del 40% por carga laboral, el esfuerzo de 480 horas representa un costo de personal de **S/ 14,700.00**. Se presupuestan adicionalmente S/ 562.50 para Google Cloud, S/ 258.75 para herramientas IA, S/ 19.13 para inferencia de Gemini durante pruebas y **S/ 2,000.00 de capacitación por recibo por honorarios**, alcanzando **S/ 17,540.38 como costo total valorizado de la PoC**. Este importe aún requiere contrastarse con horas y comprobantes antes de reemplazar el AC ilustrativo del análisis de valor ganado. La evolución a producción requiere cuatro semanas adicionales, con **S/ 11,327.00 proyectados**, excluidos del AC de la PoC.

**Responsable de consolidación:** GP / Grupo 5. **Control de calidad documental:** no atribuir pagos reales, firmas, asistencia, validaciones ni métricas de aprendizaje no evidenciadas.  
