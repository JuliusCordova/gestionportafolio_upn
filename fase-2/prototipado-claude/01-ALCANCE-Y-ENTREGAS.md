# Alcance del prototipado de AYNIQ para Claude

**Referencia principal:** [SDD-15](../sdd/SDD-15-UX-UI-NAVEGACION-Y-PROTOTIPOS.md). Estado: **encargo listo**, implementación sin iniciar.

## Iteración 1 — Entregable mínimo navegable

| Entrega | Vista / ID | Qué debe incluir | Qué no afirmar |
|---|---|---|---|
| Design system | AYN-UX-001 | Tokens, componentes y shell responsive originales Ayniq | No confundir demo con marca definitiva |
| Mi espacio | UX-02 | Proyectos permitidos, tarjetas con fuente, tareas próximas, estado vacío | No métricas reales |
| Proyectos | UX-06 | Lista/filtros, crear (mock), estados y rol, vínculo con iniciativa autorizada (simulado) | No creación Firestore |
| Detalle de proyecto | UX-07 | Plan, hitos, tareas, riesgos, sponsor, PM, avance reportado por PM, actividad contextual | No avances calculados artificialmente |
| Navegación | Común | Desktop/sidebar, menú móvil, breadcrumbs y rol simulado | No AuthN/AuthZ real |
| Calidad | CA-UX-01/02/05/06/15 | Estados bloqueados, móvil/teclado, campos vacíos, datos simulados | No PASS sin evidencia |

### Historias visuales demostrables

1. PM demo inicia en **Mi espacio**, abre el listado y selecciona un proyecto.
2. En detalle lee estado y “Avance reportado por PM”; si falta, ve “Sin reporte”.
3. Selecciona otra identidad **simulada** con distinto scope y observa que cambia el listado; se explica que es demo UI, no seguridad real.
4. Entra por deep link a proyecto no permitido: no renderizar detalles; ver estado no autorizado sin nombres privados.
5. Prueba responsive 1440/768/375/320 px sin cortar la acción principal ni perder navegación.

## Iteración 2 — Después de revisar y aprobar la primera

| Vista | ID | Objetivo |
|---|---|---|
| Iniciativas / intake | UX-03/04/05 | Business Case y autorización humana; diferenciar scoring de project authorization |
| Plan/hitos/tareas | UX-08/09 | Formularios y validaciones simuladas, rol PM versus asignado |
| Cierre | UX-11 | Solicitud PM y decisión separada de sponsor |
| Portfolio | UX-12 | KPIs con as_of y fuente, sin cifras reales |
| Asistente IA | UX-13 | Propuesta de Master Mesh/ADK con fuentes y acción humana posterior |
| FinOps | UX-16 | Separación de costos y presupuesto, sin importes inventados |
| AgentOps/PROXI | UX-14/15 | Traces autorizadas y modo shadow/enforcing, sin claims de enforcement real |

**No iniciar iteración 2 sin revisión** del entregable visual inicial. No expandir a un dashboard técnico que desplace las funciones de gestión de proyectos del MVP.

## Estructura de proyecto sugerida (adaptar tras inspección)

```text
<carpeta-web-existente-o-propuesta>/
  src/
    app/                         # routes
    components/
      layout/
      projects/
      dashboard/
      shared/
    lib/
      demo/                      # fixtures e identidad simulada
      adapters/                  # contrato de lectura sustituible por API
    styles/                      # tokens y estilos
```

No imponer esta carpeta si ya existe scaffold: usar layout actual y documentar decisión.

## Archivos de PR sugeridos

- `README.md` con comandos locales y limitaciones
- `docs/ux/DECISIONS.md`
- `docs/ux/TRACEABILITY.md`
- `docs/ux/evidence/` solo capturas reales
- tests de componentes/navegación si herramientas están instaladas

**Revisor:** arquitectura/producto. Revisión por PR hacia `fase-2`. Ninguna modificación de `main`.
