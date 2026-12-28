# Référence : events et erreurs, `processTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### processToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessToolEvent`](../../../classes/events/toolEvents/processToolEvents/processToolEvent.py) | `ToolEvent` | process tool event |  | 0 |

Attributs ajoutés par `ProcessToolEvent` :

- `processPid` : number of the process concerned by the operation, never its command (int(-1: program not started))
- `processAction` : process operation performed (str: find, inspect, start, stop, kill, restart, suspend, resume, wait)

## Erreurs

### processToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessToolError`](../../../classes/events/errors/toolErrors/processToolErrors/processToolError.py) | `ProcessToolEvent`, `ToolError` | process tool error |  | 0 |
