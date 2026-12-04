# Kanban de cierre Fase 1 — preparación para GitHub Projects

**Actualización B06 (03/12/2026):** [registro de evidencia del Project #1](B06-EVIDENCIA-GITHUB-PROJECTS.md). Board nativo y URL constatados; nueve issues Done; #2 cerrado por API. Capturas revisadas, archivos aún pendientes de publicación; acceso al Project privado y Word §14.1 pendientes.

**Proyecto:** UPN Grupo 5 · ATLAS DataGob · **Fuente funcional:** Informe Final APS Grupo 5 v2.  
**Documento creado:** 03/12/2026 · **Rama:** `fase-1`.  
**Estado:** tablero de control **documental en el repositorio**. **No equivale a un Project (Board) creado en GitHub Projects**, porque la integración de GitHub usada para esta actualización no permite crear ni editar proyectos nativos. **IMP-03 (#2) queda abierto** hasta contar con URL y captura del Project real.

## Nombre y configuración del Project nativo

- **Nombre:** `UPN Grupo 5 | ATLAS DataGob — Fase 1 · Kanban y cierre`
- **Descripción:** `Tablero de evidencias, calidad y cierre académico de Fase 1 del Grupo 5. Fuente final: Informe APS Grupo 5 v2; cuatro integrantes. Línea base S1–S6 más nivelación S7. Patrocinador ficticio y gate Go simulado.`
- **Propietario sugerido:** `JuliusCordova` (cuenta administradora del repositorio).
- **Vista:** `Board`, agrupada por `Status`.
- **Estados exactos:** `Por hacer`, `En curso`, `Hecho`.
- **Campos recomendados:** `Status`, `Assignees`, `Labels`, `Repository`, `Iteration` o `Fecha de cierre` solo si se conocen y aportan trazabilidad.
- **Alcance de tarjetas iniciales:** issues [#2–#10](https://github.com/JuliusCordova/gestionportafolio_upn/issues?q=is%3Aissue+%232) del repositorio, sin inventar nuevos issues.
- **URL real GitHub Project:** **PENDIENTE**.
- **Captura real de Board:** **PENDIENTE**.

## Equipo y responsabilidades (Informe Final v2, §3.4 y Tabla 47)

| Miembro | Función académica vigente | Asignación funcional dentro del Kanban |
|---|---|---|
| **Julio César Córdova Díaz** | Gerente de proyecto, Scrum facilitador, líder técnico/arquitectura GCP | #2 tablero; #5 actas/cierre; #7 control económico; consolida #6 |
| **Oliver Jhonatan Cueva López** | Analista funcional | #8 especificaciones/entregables y evidencia personal en #6 |
| **Jorge Luis Caballero Andrada** | Analista de calidad y UAT | #9 QA y evidencia personal en #6 |
| **Nicol Grijaldo Chicana Chicana** | Analista de negocio y gestión del cambio | #3 y #4 responsabilidad social; #10 cambio/negocio y evidencia personal en #6 |

**Cuentas de GitHub:** está verificada la cuenta `@JuliusCordova`. Las cuentas personales de Oliver, Jorge y Nicol **no se han verificado**; en los issues se documenta el **responsable funcional por nombre** y la cuenta de Julio puede figurar solo como coordinador, sin atribuirle indebidamente el trabajo ajeno. Una vez que los miembros acepten la invitación de colaboración, reemplazar/asignar `Assignees` con sus cuentas reales.

## Kanban propuesto — estado documental del 03/12/2026

| Por hacer | En curso | Hecho |
|---|---|---|
| [#2 IMP-03 — crear Board, URL y captura](https://github.com/JuliusCordova/gestionportafolio_upn/issues/2) · Julio | [#5 Actas y evidencia de reuniones](https://github.com/JuliusCordova/gestionportafolio_upn/issues/5) · Julio: seis actas del Word incorporadas; validaciones residuales pendientes | *Sin issues cerrados y verificados al momento del inventario* |
| [#3 Organización responsabilidad social](https://github.com/JuliusCordova/gestionportafolio_upn/issues/3) · Nicol | [#7 Valor ganado, PV/EV y costeo](https://github.com/JuliusCordova/gestionportafolio_upn/issues/7) · Julio: conciliación del informe v2 hecha; respaldo financiero restante pendiente | |
| [#4 Fecha del taller responsabilidad social](https://github.com/JuliusCordova/gestionportafolio_upn/issues/4) · Nicol | | |
| [#6 Capturas individuales del curso](https://github.com/JuliusCordova/gestionportafolio_upn/issues/6) · todos; consolidación Julio | | |
| [#8 Contribución individual Oliver](https://github.com/JuliusCordova/gestionportafolio_upn/issues/8) · Oliver | | |
| [#9 Contribución individual Jorge](https://github.com/JuliusCordova/gestionportafolio_upn/issues/9) · Jorge | | |
| [#10 Contribución individual Nicol](https://github.com/JuliusCordova/gestionportafolio_upn/issues/10) · Nicol | | |

**Interpretación:** los estados indican avance de **evidencia de cierre**, no una evaluación del porcentaje total de producto en el Word. No pasar una tarjeta a `Hecho` sin su criterio de aceptación, enlace o evidencia. El tablero debe reflejar el estado real en GitHub al configurarlo.

## Seguimiento de invitaciones al equipo — actualización del 03/12/2026

**Declaración del director del proyecto:** Julio confirmó que **envió invitaciones de colaboración** a Oliver, Jorge y Nicol al repositorio público. **Envío declarado, aceptación y privilegios por verificar**: no dar por hecho que aceptaron o que los issues ya están asignados a sus cuentas.

| Integrante | Invitación según Julio | Usuario GitHub verificado | Tarjetas por asignar una vez aceptada |
|---|---|---|---|
| Julio César Córdova Díaz | Administrador del repositorio | `JuliusCordova` | #2, #5, #7; consolidación #6 |
| Oliver Jhonatan Cueva López | Enviada (según declaración del GP) | Pendiente de verificar | #8; participación #6 |
| Jorge Luis Caballero Andrada | Enviada (según declaración del GP) | Pendiente de verificar | #9; participación #6 |
| Nicol Grijaldo Chicana Chicana | Enviada (según declaración del GP) | Pendiente de verificar | #3, #4, #10; participación #6 |

**Protección de datos:** no publicar direcciones de correo personales en este repositorio público. Las invitaciones se administran desde `Settings → Collaborators`. El estado de invitaciones no equivale a entrega aceptada ni a permiso de escritura confirmado.

**Control de commits:** la matriz, los enlaces a issues y este registro quedan **publicados en `fase-1` mediante commit**. No queda una modificación documental local de esta actualización sin commit. La creación del **Project Board nativo** y la captura son **acciones pendientes en GitHub Projects**, no cambios de archivos a los que les falte commit.

## Automatización lista para ejecutar (03/12/2026)

El script [`scripts/crear-b06-github-projects.ps1`](../scripts/crear-b06-github-projects.ps1) está **versionado y comprometido** en `fase-1` y permite crear un Project v2 público bajo `JuliusCordova`, vincular el repositorio, añadir issues #2–#10 y un campo **Estado: Por hacer / En curso / Hecho**. Asigna Oliver/Jorge/Nicol **únicamente con sus logins reales provistos por parámetros**, nunca con correos.

**Ejecución desde Windows PowerShell, con `gh` instalado y autenticado:**

```powershell
gh auth login
gh auth refresh -s project
git clone https://github.com/JuliusCordova/gestionportafolio_upn.git
cd gestionportafolio_upn
git switch fase-1
.\scripts\crear-b06-github-projects.ps1 -OliverLogin "USUARIO_REAL" -JorgeLogin "USUARIO_REAL" -NicolLogin "USUARIO_REAL"
```

Si los logins aún no están verificados, ejecutar **sin parámetros**: el script publica el Project y tarjetas pero deja asignaciones personales pendientes, con avisos explícitos. **Los colegas aceptaron invitaciones según Julio**, pero aún no conocemos sus nombres de usuario.

**Identificación opcional por correo:** el script también admite `-OliverEmail`, `-JorgeEmail` y `-NicolEmail` como parámetros **al ejecutar localmente**. Busca la cuenta solamente si el correo está **publicado en el perfil de GitHub**; GitHub no permite asignar issues por correo y no revela emails privados. Si la búsqueda no devuelve exactamente una coincidencia, **no asigna a nadie** y pide el `-OliverLogin` / `-JorgeLogin` / `-NicolLogin`. **Nunca registrar los correos de los participantes en este repositorio público.**

**Después de ejecutar:** en la web del Project, escoger vista **Board** agrupada por **Estado**, obtener captura y copiar URL al informe final v2 §14.1. **La existencia de este script en GitHub no demuestra que se haya ejecutado** ni autoriza cerrar IMP-03 sin URL/captura reales.

## Guía operativa para completar el Board nativo

1. Abrir la cuenta `JuliusCordova` en GitHub y entrar a **Projects → New project → Board**. Crear el Project con el nombre y la descripción anteriores.
2. En la vista Board, renombrar las opciones del campo `Status` a **Por hacer / En curso / Hecho**.
3. Agregar los nueve issues por su URL:
   - [#2](https://github.com/JuliusCordova/gestionportafolio_upn/issues/2) · [#3](https://github.com/JuliusCordova/gestionportafolio_upn/issues/3) · [#4](https://github.com/JuliusCordova/gestionportafolio_upn/issues/4) · [#5](https://github.com/JuliusCordova/gestionportafolio_upn/issues/5) · [#6](https://github.com/JuliusCordova/gestionportafolio_upn/issues/6) · [#7](https://github.com/JuliusCordova/gestionportafolio_upn/issues/7) · [#8](https://github.com/JuliusCordova/gestionportafolio_upn/issues/8) · [#9](https://github.com/JuliusCordova/gestionportafolio_upn/issues/9) · [#10](https://github.com/JuliusCordova/gestionportafolio_upn/issues/10).
4. Ajustar `Status` según la matriz; el campo `Assignees` de la tarjeta hereda las asignaciones del issue. **No escoger cuentas no confirmadas**: invitar a Oliver/Jorge/Nicol al repositorio y Project y asignarles sus tickets cuando sus usernames estén verificados.
5. Capturar una imagen real en la que se vea **título del Board, tres columnas y tarjetas #2–#10**; guardar la imagen sin datos privados en `evidencias/tablero-github-projects/` o adjuntarla al issue #2.
6. Publicar el **enlace real** del Board en el campo siguiente, en [seguimiento](SEGUIMIENTO-CIERRE.md), [sección 14.1 del informe Word final v2] (editar el documento fuente) y en el [issue #2](https://github.com/JuliusCordova/gestionportafolio_upn/issues/2).
7. Solo con enlace, nueve tarjetas y captura verificable, marcar **IMP-03 como cerrado** y mover el issue #2 a `Hecho`. Registrar la **fecha real de creación**, sin declarar que el Board ya existía en noviembre.

## Criterio de cierre B06 / IMP-03

- [ ] GitHub Project nativo creado bajo una cuenta/organización identificable.
- [ ] Vista Board pública o accesible al docente, con tres estados.
- [ ] Los issues #2–#10 cargados y su estado actualizado.
- [ ] Responsables auténticos asignados a sus cuentas, o pendientes explícitos donde falte acceso.
- [ ] URL pegada en informe v2, sección 14.1.
- [ ] Captura de la vista completa enlazada desde repo/informe.
- [ ] Issue #2 cerrado **solo después** de cumplir lo anterior.

**Estado actual de B06:** **PARCIAL — preparado en documentación; pendiente creación del Project nativo y evidencia gráfica**.  
