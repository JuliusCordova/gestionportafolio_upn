# Fase 1 — Conciliación de pendientes de cierre frente a diagnóstico de Claude

**Corte:** 03/12/2026. **Estado:** evaluación basada en hallazgos entregados por el usuario y comprobación de README, Gantt y trazabilidad de las ramas `main` / `fase-1` con GitHub. En el diagnóstico original no se contó con informe final fuente ni el parche de nómina citado por el equipo; **las afirmaciones sobre esos archivos no se consideraron verificadas**. **Actualización posterior de 03/12/2026:** el equipo solicitó expresamente que la documentación vigente de fase-1 refleje cuatro integrantes. La Fase 2 es **desarrollo futuro**, fuera de esta entrega de PoC.

## Semáforo de pendientes y soporte

| Prioridad | Sección / tema | Lo que afirma Claude | Hallazgo verificable / estado | Acción responsable |
|---|---|---|---|---|
| P0 | XV, actas, cierre: costos | AC ilustrativo S/ 94,300; faltan horas/nube/tokens | En `fase-1` hay **AC académico aprovisionado S/ 17,540.38**, serie de AC S1–S6 y capacitación RPH. No equivale a desembolsos efectivamente verificados. CPI 0.975 anterior no es válido sin EV conciliado | Usar costeo aprovisionado en ejercicio; conciliar EV/PV/BAC con informe original; no declarar facturación |
| P0 | Historia técnica / SEC-DEF-01 | Productor técnico con commits hasta 08/10 y reportes de fixes y despliegues posteriores | En GitHub existe un commit técnico con referencia histórica al 08/10; **no se aportó vínculo al commit de fix del 17/11 ni a evidencia de despliegue 19–21/11** en esta revisión | Reconstruir secuencia de pruebas, artefactos, Cloud Run revision IDs, logs/CI, hashes y responsables sin falsificar ni retrofechar commits |
| P0 | CR cronograma | Base S6, reporte informa S7 y gate 23/11, cierre 24/11 | Gantt de `main` y `fase-1` conserva gate en S6. Fecha/eventos reportados por Claude requieren cotejo del informe fuente | Crear y validar CR de desvío (no alterar baseline sin aprobación); revisar 23/11 y 24/11 |
| P1 | 22.1 video producto | URL y tabla de intervalos faltantes | No se entregaron URL/intervalos en esta revisión | Capturar video real, URL, inicio/fin mm:ss por funcionalidad |
| P1 | 22.2 sustentación | URL y mm:ss por integrante faltantes | No se entregaron URL/intervalos | Capturar vínculo y aportes de integrantes con tiempos comprobados |
| P1 | 14.1 GitHub Projects | URL/captura IMP-03 | Sigue abierto en tablero documental, [issue #2](https://github.com/JuliusCordova/gestionportafolio_upn/issues/2) | Publicar tablero Projects real, guardar link y captura sin confundir con tabla Markdown |
| P1 | Anexo 4 autoinstructivo | Capturas por integrante | Pendientes en [issue #6](https://github.com/JuliusCordova/gestionportafolio_upn/issues/6) | Evidencia auténtica individual de los cuatro integrantes vigentes |
| P1 | 23.1 responsabilidad social | Organización/contacto/fecha | Pendientes en [issues #3 y #4](https://github.com/JuliusCordova/gestionportafolio_upn/issues/3) | Confirmar organización real, contacto autorizado, fecha y respaldo |
| P1 | Entregables S03–S06 | No están en `main` | README `main` solo indexa S01/S02, mientras `fase-1` contiene anexos de cierre, costos, EVM, informe de estado y borrador de acta. No se han validado talleres 3–6 originales | Localizar entregas efectivas, subirlas con procedencia real, indexar y preparar PR a `main` |
| P1 | Nómina académica | Diagnóstico original observó cinco integrantes en documentos antiguos | **Actualizado posteriormente en fase-1 a cuatro integrantes** por solicitud expresa del equipo; la base original en `main` no se modifica | Pendiente designación de responsables técnicos y confirmación de evidencias individuales |
| P1 | Trazabilidad del README | Ya existen UAT, pesos scoring y OIDC en informe | `main` sigue consignando verificaciones pendientes; no se consultó el informe fuente en esta revisión | Vincular capturas/actas/commits y marcar solo lo probado |
| P2 | Revisión cruzada | No hay registro verificable | `TRAZABILIDAD-UPN.md` la tiene pendiente; no se ha recibido acta | Registrar no realizada si procede o adjuntar revisión auténtica |

## Reconciliación esencial

1. **Fase 1 = PoC académica**. Fase 2 = **desarrollo futuro del producto**; las cuatro semanas de industrialización y S/ 11,327 son solo una **estimación parcial del futuro**, no su alcance integral.
2. Diferenciar **datos verificados** (archivos/commits accesibles), **declaraciones del equipo** (modelo de 2 FTE), **provisiones académicas** (AC S/ 17,540.38) y **evidencia por obtener** (video, recibos, aprobación, hitos).
3. **No hacer commits retroactivos** para fingir cambios de noviembre. Puede generarse una declaración ex post con fecha real de confección y vínculos verificables a revisiones Cloud Run, pruebas/CI y testimonios del equipo.
4. **No convertir borradores en actas firmadas**. El acta de entrega publicada en `fase-1` es borrador y las actas posteriores al 19/11 requieren verificación.
5. La línea base histórica de 6 semanas puede coexistir con un **desvío real a S7** si se evidencia y aprueba un CR. El informe debe mostrar ambos, no borrar la base anterior.

## Documentos de cierre ya accesibles en rama fase-1

- [Acápite de costos](COSTOS-REALES-POC.md)
- [Valor ganado con AC aprovisionado](VALOR-GANADO-POC.md)
- [Curva S y datos CSV](CURVA-S-POC.md)
- [Informe de estado](INFORME-ESTADO-CIERRE.md)
- [Acta de entrega en borrador](../entregas/ACTA-ENTREGA-POC.md)
- [Tablero de seguimiento](SEGUIMIENTO-CIERRE.md)

## Propuesta de CR para revisión — NO aprobado

**Código propuesto:** CR-FASE1-CRONO-01. **Asunto:** desviación del gate previsto S6 y cierre S7. **Fuente pendiente de contrastar:** informe académico citado por Claude (gate 23/11, cierre 24/11, nivelación S7). **Evidencia primaria requerida:** informe versión entregada, acta de gate, referencia de revision de Cloud Run, prueba smoke y registro de decisión. **Cambio sugerido:** preservar baseline 6 semanas, registrar fecha real y variación, consignar razón y efecto en costo/alcance/calidad. **Aprobación:** pendiente. **No afirmar que el CR fue autorizado.**

## Definición de cierre

La existencia de un archivo en GitHub demuestra **documentación publicada**, no ejecución, pruebas, asistencia, aceptación, pagos o responsabilidad individual. Un requisito solo debe marcarse **cerrado** si se aporta evidencia correspondiente y se actualiza la tabla de trazabilidad.
