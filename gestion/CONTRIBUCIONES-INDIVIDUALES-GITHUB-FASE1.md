# Fase 1 — Plan de contribuciones individuales verificables en GitHub

**Fecha de preparación:** 03/12/2026. **Rama de integración:** `fase-1`, no `main`. **Requisito reportado por el equipo:** el docente solicita contribuciones atribuibles a cada integrante desde su usuario GitHub.

## Diagnóstico
Se examinaron los **100 commits más recientes** devueltos por GitHub para `fase-1`: **100 de 100** aparecen bajo `JuliusCordova`. Esta observación está limitada a esa ventana; no se afirma que abarque toda la historia del repositorio. **No se atribuyen commits inexistentes a integrantes**. Julio declara que publicó documentos base en GitHub y que Oliver/Jorge realizaron desarrollo local que él revisó; esto es contexto de colaboración, no sustituye trazabilidad personal en GitHub.

## Entregables y tickets

| Estudiante | Rol actual | Issue de contribución | Carpeta propuesta |
|---|---|---|---|
| Oliver Jhonatan Cueva López | Análisis funcional + AI Engineering | [#8](https://github.com/JuliusCordova/gestionportafolio_upn/issues/8) | `evidencias/contribuciones-individuales/oliver/` |
| Jorge Luis Caballero Andrada | Calidad + AI Engineering | [#9](https://github.com/JuliusCordova/gestionportafolio_upn/issues/9) | `evidencias/contribuciones-individuales/jorge/` |
| Nicol Grijaldo Chicana Chicana | Negocio, interesados y gestión del cambio | [#10](https://github.com/JuliusCordova/gestionportafolio_upn/issues/10) | `evidencias/contribuciones-individuales/nicol/` |
| Julio César Córdova Díaz | GP, arquitecto y revisor | Revisar los PR y registrar su conformidad o cambios necesarios | `gestion/` y comentarios de PR |

## Procedimiento individual — ejecutar solo desde la cuenta de cada alumno

1. Julio verifica que cada estudiante tenga acceso de escritura al repositorio o pueda proponer cambios mediante fork; la invitación requiere aceptar acceso desde la cuenta del alumno. No compartir contraseñas ni tokens.
2. Desde su propio equipo, el alumno clona el repositorio y parte de `fase-1`:
   ```bash
   git clone https://github.com/JuliusCordova/gestionportafolio_upn.git
   cd gestionportafolio_upn
   git fetch origin
   git checkout fase-1
   git pull origin fase-1
   git switch -c evidencia/<usuario>-fase1
   ```
   Reemplazar `<usuario>` por `oliver`, `jorge` o `nicol`. Si trabajan mediante fork, configurar `upstream` y enviar la rama al fork propio.
3. Verificar identidad local (usar correo asociado a su cuenta o dirección **noreply** de GitHub):
   ```bash
   git config --local user.name "NOMBRE REAL DEL INTEGRANTE"
   git config --local user.email "CORREO PROPIO ASOCIADO A GITHUB O NOREPLY"
   git config --local --get user.name
   git config --local --get user.email
   ```
   Configurar el nombre/correo **no sustituye autenticación con la cuenta propia**. Confirmar también la sesión de GitHub en el cliente/CLI o navegador.
4. Incorporar **trabajo efectivamente realizado**: documentos redactados por el integrante, código local, capturas y resultados reales con versiones/fechas originales. No publicar archivos con credenciales, tokens, datos de clientes o contactos privados.
5. Registrar un commit auténtico desde esa identidad:
   ```bash
   git add evidencias/contribuciones-individuales/<usuario>/
   git commit -m "docs(fase-1): evidencia individual <usuario>"
   git push -u origin evidencia/<usuario>-fase1
   ```
   En caso de fork, el push va al fork, no a `origin` del repositorio del director.
6. Abrir un **Pull Request hacia `fase-1`** e indicar issue, actividad, evidencia adjunta y qué fue revisado por Julio. Puede utilizar `Closes #8`, `Closes #9` o `Closes #10` según corresponda; el cierre automático depende del destino/configuración de GitHub, así que verificarlo.
7. Julio hace revisión real en el PR; registrar comentarios/aprobación y luego merge si corresponde. Si Julio es quien ejecuta el merge, la evidencia de autoría individual sigue siendo el **commit original del alumno y su PR**, no el commit de merge del revisor.

## Matriz de aceptación

| Control | Oliver | Jorge | Nicol |
|---|---|---|---|
| Cuenta de GitHub propia verificada | PENDIENTE | PENDIENTE | PENDIENTE |
| Commit propio con autor/identidad correctos | PENDIENTE | PENDIENTE | PENDIENTE |
| Entregable local o documental original | PENDIENTE | PENDIENTE | PENDIENTE |
| PR hacia fase-1 | PENDIENTE | PENDIENTE | PENDIENTE |
| Revisión registrada por Julio | PENDIENTE | PENDIENTE | PENDIENTE |
| Merge e indexación de evidencias | PENDIENTE | PENDIENTE | PENDIENTE |

**Restricciones de integridad:** no crear commits atribuibles falsamente a otros, no falsificar fecha histórica, no simular comentarios de revisión ya ocurridos, y no considerar que un commit nuevo de documentación demuestra ejecución o despliegue de noviembre. Es válido documentar retrospectivamente trabajo local si se identifica fecha de documentación y evidencia original.

**Relacionados:** [trazabilidad técnica](TRAZABILIDAD-TECNICA-POC.md), [matriz de brechas](BRECHAS-CIERRE-FASE1.md), [nómina](CONTROL-CAMBIO-NOMINA-FASE1-2026-12-03.md).
