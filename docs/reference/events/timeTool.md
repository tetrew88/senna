# Référence : events et erreurs, `timeTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### timeToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimeToolEvent`](../../../classes/events/toolEvents/timeToolEvents/timeToolEvent.py) | `ToolEvent` | time tool event |  | 0 |

Attributs ajoutés par `TimeToolEvent` :

- `timeValue` : value concerned by the operation, in text: datetime, duration, timezone... (str)
- `timeAction` : time operation performed (str: read, convert, parse, format, compute, compare, measure, wait)

## Erreurs

### timeToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimeToolError`](../../../classes/events/errors/toolErrors/timeToolErrors/timeToolError.py) | `TimeToolEvent`, `ToolError` | time tool error |  | 0 |
