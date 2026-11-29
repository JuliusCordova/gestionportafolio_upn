# Criterios de revisión del prototipo AYNIQ

Estado inicial de todos los casos: **PENDING**. Claude actualizará resultados con evidencia verificable. **PENDING** no significa PASS.

| ID | Criterio | Estado inicial | Evidencia a adjuntar |
|---|---|---|---|
| PX-01 | Rama creada desde `fase-2`, sin cambios en `main` | PENDING | SHA base / comparativa Git |
| PX-02 | Inventario real del frontend y stack | PENDING | Árbol de carpetas, dependencias |
| PX-03 | AppShell y navigation desktop/mobile | PENDING | Capturas 1440/768/375/320 px |
| PX-04 | UX-02 Mi espacio navegable | PENDING | Captura + recorrido |
| PX-05 | UX-06 Listado y filtrado de proyectos | PENDING | Prueba de filtros + screenshot |
| PX-06 | UX-07 Detalle con avances **reportados**, no derivados | PENDING | Fixture y captura |
| PX-07 | Distinción entre estado legacy y autorización de proyecto | PENDING | Fixture `approved_for_scoring` sin CTA autorizada |
| PX-08 | Roles/scope demo claramente simulados, sin fuga cross-project | PENDING | Prueba de URL ajena |
| PX-09 | Estados empty/loading/error/forbidden | PENDING | Capturas y prueba |
| PX-10 | Teclado, foco, textos accesibles y viewport móvil | PENDING | Checklist accesibilidad |
| PX-11 | Datos sintéticos rotulados; no métricas/costos reales falsos | PENDING | Revisión de fixtures |
| PX-12 | No conexión a Firestore/GCP ni secretos | PENDING | Revisión de dependencias/código |
| PX-13 | Integración futura desacoplada por adapters | PENDING | Inspección de componentes |
| PX-14 | Build y tests locales ejecutados | PENDING | Comandos, salida y commit |
| PX-15 | README y matriz pantalla→API→SDD | PENDING | Archivos de documentación |
| PX-16 | PR con evidencia hacia `fase-2`, sin merge ni despliegue | PENDING | URL de PR y SHA |

## Condiciones de rechazo inmediato

- Afirmar autenticación real porque hay selector de roles demo.
- Mostrar `approved_for_scoring` como autorización para crear proyecto.
- Presentar datos ficticios como observados.
- Mostrar costo `0` cuando `NULL` significa no observado.
- Agente IA que aprueba/ejecuta cambios críticos sin aprobación humana.
- Exponer información de otro proyecto mediante una ruta o un fixture.
- Incluir credenciales/API keys, mutar DataGob original o desplegar Cloud Run sin autorización.
- Señalar checks en verde sin ejecutarlos.

## Formato del reporte de Claude

```text
Rama:
Base SHA:
Commit(s):
Pantallas entregadas:
Comandos ejecutados:
Build/tests: PASS/FAIL/PENDING + evidencia:
Capturas:
Casos PX-01..PX-16:
Desviaciones respecto al SDD-15:
Pendientes técnicos:
URL del PR:
```

**Definition of Done:** PX-01..PX-16 con evidencia o justificación documentada, más revisión del primer incremento. No marcar la entrega como aceptada automáticamente por existir PR.
