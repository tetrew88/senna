# Référence : events et erreurs, `touchTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### touchToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TouchToolEvent`](../../../classes/events/toolEvents/touchToolEvents/touchToolEvent.py) | `ToolEvent` | touch tool event |  | 0 |

Attributs ajoutés par `TouchToolEvent` :

- `graphicElementName` : name of the graphic element touched by the user (str)
- `touchGesture` : gesture of the finger performed (str: press, drag, release, tap, longPress, swipeLeft, swipeRight, swipeUp, swipeDown)

## Erreurs

### touchToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TouchToolError`](../../../classes/events/errors/toolErrors/touchToolErrors/touchToolError.py) | `TouchToolEvent`, `ToolError` | touch tool error |  | 0 |
