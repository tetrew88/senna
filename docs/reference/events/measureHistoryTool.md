# Référence : events et erreurs, `measureHistoryTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### measureHistoryToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryToolEvent`](../../../classes/events/toolEvents/measureHistoryToolEvents/measureHistoryToolEvent.py) | `ToolEvent` | measure history tool event |  | 0 |

Attributs ajoutés par `MeasureHistoryToolEvent` :

- `measureHistoryValue` : text concerned by the operation: hour, interval or cron text (str, example: "0 22 \* \* \*")
- `measureHistoryOperation` : measure history operation performed (str: create, save, build, search)

## Erreurs

### measureHistoryToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryToolError`](../../../classes/events/errors/toolErrors/measureHistoryToolErrors/measureHistoryToolError.py) | `MeasureHistoryToolEvent`, `ToolError` | measure history tool error |  | 0 |
