# Référence : events et erreurs, `scenarioTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### scenarioToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioToolEvent`](../../../classes/events/toolEvents/scenarioToolEvents/scenarioToolEvent.py) | `ToolEvent` | scenario tool event |  | 0 |

Attributs ajoutés par `ScenarioToolEvent` :

- `scenarioValue` : text concerned by the operation: hour, interval or cron text (str, example: "0 22 \* \* \*")
- `scenarioOperation` : scenario operation performed (str: create, save, build, search)

## Erreurs

### scenarioToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioToolError`](../../../classes/events/errors/toolErrors/scenarioToolErrors/scenarioToolError.py) | `ScenarioToolEvent`, `ToolError` | scenario tool error |  | 0 |
