# Référence : events et erreurs, `keyboardTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### keyboardToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`KeyboardToolEvent`](../../../classes/events/toolEvents/keyboardToolEvents/keyboardToolEvent.py) | `ToolEvent` | keyboard tool event |  | 0 |

Attributs ajoutés par `KeyboardToolEvent` :

- `keyboardValue` : name of the keyboard, never what the user writes (str, example: "azerty")
- `keyboardOperation` : keyboard operation performed (str: read, add, remove)

## Erreurs

### keyboardToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`KeyboardToolError`](../../../classes/events/errors/toolErrors/keyboardToolErrors/keyboardToolError.py) | `KeyboardToolEvent`, `ToolError` | keyboard tool error |  | 0 |
