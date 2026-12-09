# story-verify

[English](README.md) · Licencia: [Apache 2.0](LICENSE) · Estado: versión inicial (0.3.0) · Complementos: [story-audit](https://github.com/davilafon-popm/story-audit), [story-forge](https://github.com/davilafon-popm/story-forge)

Verifica los criterios de aceptación de una historia de usuario en la app funcionando —emulador Android, simulador iOS o un teléfono real— y registra, para cada criterio, si cumple, no cumple, quedó bloqueado o no se puede verificar tal como está escrito, con capturas como evidencia.

| Skill | Qué hace |
| --- | --- |
| `sv-setup` | Revisa la conexión con el dispositivo, instala o ubica la versión de prueba y agrega las secciones de app y verificación al perfil |
| `sv-plan` | Convierte los criterios en un plan para revisar antes: pantalla de inicio, datos, pasos, resultado observable, acciones de alto y criterios no verificables |
| `sv-verify` | Ejecuta el plan en el dispositivo, juzga cada criterio con evidencia y guarda un registro y un informe |
| `sv-patterns` | Aprende qué errores se repiten —de desarrollo o en las historias— entre historias, sprints y versiones, y si vuelven después de reportados |

Subagentes: `criteria-planner` (planifica, nunca toca el dispositivo), `device-runner` (opera el dispositivo, nunca juzga) y `evidence-judge` (juzga con lo observado, nunca opera el dispositivo) y `pattern-analyst` (agrupa defectos repetidos, no cuenta a mano).

## Seguro por diseño

- **Tú inicias sesión.** Nunca escribe contraseñas, PIN, códigos de un solo uso, tokens ni números de cuenta; espera a que tú completes esos pasos en el dispositivo.
- **Acciones de alto.** Se detiene antes de cualquier cosa que mueva dinero, no se pueda deshacer o llegue a una persona real (ejecutar una transferencia, pagar, eliminar, bloquear una tarjeta, enviar), incluso en ambiente de pruebas. Las etiquetas de tu app para esos botones van en el perfil.
- **Solo versiones y datos de prueba**; la evidencia queda en tu carpeta privada. Detalle: [reference/safety.md](reference/safety.md).

## Instalar

1. Prepara un dispositivo y el conector [mobile-mcp](https://github.com/mobile-next/mobile-mcp): [docs/device-setup.es.md](docs/device-setup.es.md).
2. Claude Code:

   ```
   /plugin marketplace add davilafon-popm/story-verify
   /plugin install story-verify@story-verify
   ```

   Claude de escritorio o Cowork: descarga el repositorio como zip, renómbralo `story-verify.plugin` y agrégalo como plugin.
3. Di "prepara la verificación de historias", luego "planifica la verificación de ABC-123" y "verifica la historia ABC-123 en la app".

El perfil del equipo (tracker, apps, etiquetas de acciones de alto, carpeta de evidencia) se queda privado en tu carpeta: copia `templates/profile.verify.template.yaml` o agrega las secciones `apps` y `verify` al perfil que usas con story-forge o story-audit.

## Aprende

Cada criterio que no cumple recibe un tipo de defecto y un responsable: desarrollo (`D-I18N` texto sin traducir, `D-ERROR` error genérico, `D-MARKET` datos de otro país…), Product Owner (`S-VAGUE`, `S-GAP`, `S-SCOPE`…) o ambiente ([reference/defect-types.md](reference/defect-types.md)). `sv-patterns` los agrupa en el tiempo (y, si quieres, con los hallazgos de QA de story-audit), mantiene un registro privado de patrones ([reference/patterns-format.md](reference/patterns-format.md)) y marca los que **siguen ocurriendo después de reportados**. Cada patrón confirmado recibe una acción preventiva: un punto de la lista de chequeo antes de QA para desarrollo, o una lección que el redactor lee antes de la siguiente historia. Los patrones son sobre errores repetidos, nunca sobre personas.

## Parte del ecosistema de historias

story-verify es uno de tres plugins que funcionan solos y aprenden juntos: [story-forge](https://github.com/davilafon-popm/story-forge) redacta, [story-audit](https://github.com/davilafon-popm/story-audit) revisa y story-verify comprueba la app. Instala solo lo que tu escenario necesita. Comparten un perfil, una taxonomía de defectos y un pequeño **resumen de aprendizaje** por mercado que el redactor lee primero, para que un error encontrado en la app se prevenga desde el primer borrador de la siguiente historia. Detalle: [reference/ecosystem.md](reference/ecosystem.md) y [docs/integration.es.md](docs/integration.es.md). story-verify nunca edita tickets.

Licencia: Apache 2.0. Autor: David Dávila.
