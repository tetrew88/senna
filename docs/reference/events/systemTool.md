# Référence : events et erreurs, `systemTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### systemToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemToolEvent`](../../../classes/events/toolEvents/systemToolEvents/systemToolEvent.py) | `ToolEvent` | system tool event |  | 0 |

Attributs ajoutés par `SystemToolEvent` :

- `systemValue` : value concerned by the operation, in text: name of the information read... (never an address) (str)
- `systemAction` : operation performed (str: read, search, normalize, compute)

## Erreurs

### systemToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemToolError`](../../../classes/events/errors/toolErrors/systemToolErrors/systemToolError.py) | `SystemToolEvent`, `ToolError` | system tool error |  | 0 |
