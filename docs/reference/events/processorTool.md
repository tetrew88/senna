# Référence : events et erreurs, `processorTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### processorToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorToolEvent`](../../../classes/events/toolEvents/systemToolEvents/processorToolEvents/processorToolEvent.py) | `ToolEvent` | processor tool event |  | 0 |

Attributs ajoutés par `ProcessorToolEvent` :

- `processorValue` : value concerned by the operation, in text: name, frequency, usage... (str)
- `processorAction` : operation performed (str: read, measure)

## Erreurs

### processorToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorToolError`](../../../classes/events/errors/toolErrors/systemToolErrors/processorToolErrors/processorToolError.py) | `ProcessorToolEvent`, `ToolError` | processor tool error |  | 0 |
