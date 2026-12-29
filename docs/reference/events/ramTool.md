# Référence : events et erreurs, `ramTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### ramToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamToolEvent`](../../../classes/events/toolEvents/systemToolEvents/ramToolEvents/ramToolEvent.py) | `ToolEvent` | ram tool event |  | 0 |

Attributs ajoutés par `RamToolEvent` :

- `ramValue` : value concerned by the operation, in text: total memory, used memory... (str)
- `ramAction` : operation performed (str: read)

## Erreurs

### ramToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamToolError`](../../../classes/events/errors/toolErrors/systemToolErrors/ramToolErrors/ramToolError.py) | `RamToolEvent`, `ToolError` | ram tool error |  | 0 |
