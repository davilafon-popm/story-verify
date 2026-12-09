# story-verify con story-audit y story-forge

[English](integration.md)

Tres plugins, tres repositorios, un perfil de equipo. Cada uno funciona solo.

| Plugin | Mira | Responde |
| --- | --- | --- |
| [story-forge](https://github.com/davilafon-popm/story-forge) | requerimientos y diseños | redacta la historia |
| [story-audit](https://github.com/davilafon-popm/story-audit) | el texto de la historia, sus hermanas y las revisiones de QA | ¿la historia es precisa y consistente? ¿qué hallazgos de QA vienen de ella? |
| story-verify | la app funcionando | ¿la versión hace lo que dice cada criterio de aceptación? |

## Cómo se conectan

- **Perfil.** Los tres leen el mismo `story-forge.profile.yaml` (o un `<empresa>.profile.yaml` privado). story-verify agrega `markets[].apps` y `verify`; los otros los ignoran.
- **ID de controles.** Si un criterio no se puede verificar tal como está escrito, story-verify nombra el control de story-audit relacionado (Q-17 resultado observable, Q-06 palabras vagas, Q-07 contradicción, Q-27 cobertura), así el hallazgo significa lo mismo en ambos.
- **Registros.** Un registro de verificación (`reference/verification-record.md`) le dice a story-audit qué hizo la app: si un criterio claro no se cumple, apunta a desarrollo; si nadie puede verificar el criterio, apunta a la historia.
- **Ecosistema.** El contrato compartido —escenarios, almacenes, códigos de defecto con su salvaguarda en la historia y el resumen de aprendizaje— está en `reference/ecosystem.md`, idéntico en los tres repositorios.
- **Patrones.** `sv-patterns` puede contar el registro de QA de story-audit junto con sus propios registros. Los patrones del Product Owner pasan como lecciones candidatas al registro de hallazgos de story-audit (con `sa-findings`); los de desarrollo, a una lista de chequeo antes de QA que comparte el Product Owner.
- **Redactor.** Las reescrituras propuestas van al redactor (story-forge o el tuyo) cuando nombras el ticket.

story-verify nunca edita tickets, no escribe en la wiki ni cambia el registro de hallazgos.
