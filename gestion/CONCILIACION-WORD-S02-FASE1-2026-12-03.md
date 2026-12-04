**AVISO DE VERSIÓN SUPERADA (03/12/2026):** Este análisis contrasta con el Word S02 histórico. La nueva **fuente prevalente para el estado final** es el [Informe Final APS Grupo 5 v2](FUENTE-PREVALENTE-INFORME-FINAL-V2-2026-12-03.md), con cuatro autores, seis actas de octubre-noviembre, CPI/SPI 0.97 en S6 y 1.00 en S7. Este archivo se preserva únicamente para explicar la evolución de los documentos.

# Conciliación de contradicciones — prevalece el Word S02 original

**Documento fuente prioritario:** `S02_Grupo5_Taller2 (2).docx` (versión 1.1, fecha documental 24/10/2026, archivo conservado por el equipo; consultado el 03/12/2026). **Autoridad:** contiene el relato y datos académicos originales del Taller 2. **Este informe es una actualización documental posterior**, no corrige retroactivamente el documento entregado ni certifica su aprobación externa.

## Reglas de prevalencia
1. **Situación, alcance, roles y presupuesto al 24/10:** prevalece el Word S02 v1.1 frente a resúmenes Markdown posteriores. Si un documento de Fase 1 contiene una rectificación, debe marcarse **cambio posterior** y no confundirse con la ficha original.
2. **Situación del equipo vigente tras 03/12:** por instrucción expresa de la dirección, los documentos de trabajo de `fase-1` usan cuatro integrantes (Julio, Oliver, Jorge y Nicol). **El Word original conserva cinco personas e identifica a Quinto integrante retirado como líder técnico.** La diferencia es **histórica vs. actualización posterior**, no evidencia de que el Word original contuviera cuatro; la fecha/motivo académico de la desvinculación formal permanecen sin constancia externa.
3. **Capacidad de costeo posterior:** 2 FTE técnicos equivalentes asignados a Julio (arquitectura 1), Jorge y Oliver (AI Engineering 0.5 cada uno) y Nicol en negocio/cambio, provienen de decisiones posteriores del equipo; **no son el RACI ni las horas originales del Word**.
4. **Programa original:** 6 semanas y S/110,000 son datos del Word; S7 es **semana adicional de nivelación de seguimiento**, sin reescribir la línea base ni declarar una aprobación de sponsor.
5. **Aprobaciones/evidencias:** el Word contiene texto de acuerdos y nombre del GP, **no sustituye firma auténtica**. Campos `[pegar enlace]`, capturas y revisión externa vacía **permanecen pendientes**.

## Matriz de contradicciones y resolución

| ID | Fuente Word S02 v1.1 (prevalente) | Documentación posterior fase-1 | Resolución a aplicar |
|---|---|---|---|
| C01 · Nómina histórica | Ficha 1, p. 4–5: **5**: Julio, Oliver, quinto integrante retirado, Jorge, Nicol | README/S02 adaptado reportan 4 | **Histórico Word = 5; equipo documental vigente postajuste = 4.** No editar ni falsear la nómina de la fuente. Registrar separación temporal |
| C02 · Responsabilidades históricas | Ficha 5, p. 17–20: el quinto integrante retirado (líder técnico histórico) y RACI responsable de arquitectura, sprints y despliegue; Oliver analista; Jorge calidad; Nicol negocio/cambio; Julio GP | Se reasignaron roles nominales/capacidad a Julio, Oliver, Jorge | **RACI Word = línea base histórica**, roles posteriores = propuesta/actualización de costeo, no sustituyen hechos de octubre |
| C03 · Plazo | Ficha 2, p. 6–8: **6 semanas**, gate al cierre de S6 | S7 de nivelación | S1–S6 = línea base; S7 = nivelación documental posterior. No llamar Sprint 3 |
| C04 · Presupuesto | Ficha 2, p. 8–9: presupuesto total **S/110,000**, desglose base **S/94,000** + contingencia **S/8,000** + reserva de gestión **S/8,000** | AC académico aprovisionado **S/17,540.38**; BAC hipotético para EVM reducido **S/17,540.375** | **Conservar S/110,000 como referencia de charter, sin rebaselining**. S/17,540.38 es un **modelo separado de costo de PoC**, no BAC oficial ni comprobante. CPI/SPI 0.80 provienen de EV simulado, no medición real |
| C05 · GitHub Projects/carpeta | Ficha 1 p.4: Projects y APS_Grupo5 con 4 subcarpetas, ambos dicen **[pegar enlace]** | Issue #2 y carpeta documental Markdown | **Pendientes enlaces/captura reales**; tablero Markdown y nombres de carpetas son intención/estructura, no prueba de ubicación compartida |
| C06 · Revisión cruzada | Ficha 6 p.21: columna **Equipo** marcada ✔; columnas **Revisor** y **Observación** vacías | Algunas síntesis dan sensación de checklist realizado | **Autorrevisión consignada**, revisión por otro equipo **sin constancia** |
| C07 · Curso autoinstructivo | Ficha 7 p.22: nombre de Julio, `[Curso indicado por el docente]`, `[Módulo y % de avance]`, `[Pegar aquí la captura]` | Anexo 4 contempla cuatro capturas | **El Word no prueba avance del curso ni captura de Julio**; toda evidencia individual actual sigue pendiente |
| C08 · Sponsor y aprobaciones | Ficha 2: organización piloto ficticia, sponsor por cargo y aceptación **simulada** | Acta/gates posteriores en borrador | **No declarar firma real, gate aprobado ni aceptación comercial** |
| C09 · Identidad OIDC | Ficha 2 p.6/7: integración OIDC del alcance prevista, sin construir IdP | Smoke histórico agosto usa header/static | **OIDC es requisito/diseño del Word**, no evidencia de que fue implantado; no equiparar smoke de agosto |
| C10 · Entregables | Fichas 4/5: cinco fases, EDT 1.0–5.4 y criterios CA-01..CA-10 | Nuevos expedientes de cierre, evidencias simuladas | Conservar alcance del Word; artefactos posteriores deben trazarse a EDT y contar con prueba real para aceptación |
| C11 · Periodicidad | Ficha 1 p.4: martes/jueves 21:00–21:30, revisión quincenal sábado | Actas 19,23,24,26/11;01,03/12 preparadas | La cadencia del Word es **acuerdo de programación**, no prueba de realización de ninguna sesión; 23/11 es hito, no reunión verificada |

## Extracto fiel de RACI original (Ficha 5, p.17–18)

| Entregable | Sponsor | Julio | Quinto integrante retirado | Oliver | Jorge | Nicol |
|---|---|---|---|---|---|---|
| Acta 1.1.1 | A | R | I | I | I | I |
| Alcance/EDT 1.2.1 | A | R | C | C | I | C |
| Specs 2.1 | I | A | C | R | C | C |
| Arquitectura 2.2 | I | A | R | C | I | I |
| Sprint 1 3.1 | I | A | R | C | C | I |
| Sprint 2 3.2 | I | A | R | C | C | I |
| UAT 3.3 | I | A | C | C | R | C |
| Gate 4.1 | A | C | R | I | R | I |
| Capacitación 5.1–5.3 | I | A | C | C | I | R |
| Cierre 5.4 | A | R | C | C | C | C |

**Esta tabla reconstruye documentalmente el RACI de octubre** y no asigna tareas presentes a personas excluidas en un cambio posterior. El RACI de cuatro integrantes en [S02 Markdown actualizada](../entregas/S02_Taller2.md) describe el **estado posterior**, no reproduce la fuente histórica.

## Cambios pendientes y evidencia
- Obtener constancia académica/fecha de la actualización de nómina si se desea demostrar que el cambio fue formal.
- Obtener usuario/URL/captura real del GitHub Project, carpeta compartida, curso y revisión externa.
- Conservar una copia de Word original en el expediente de entrega oficial. **Este Markdown no reemplaza el DOCX entregado en Blackboard**.
- Para EVM real, conciliar el BAC formal S/110,000 con un presupuesto de control aprobado y ponderaciones de EDT; no confundir con AC de provisión y EV simulado.

**Conclusión:** el **Word original manda sobre la historia del Taller 2**; los acuerdos posteriores pueden coexistir **solo como actualizaciones expresas, fechadas, sin atribuirlos al documento de octubre**.
