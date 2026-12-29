# Référence : events et erreurs, `qtTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### qtToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`QtToolEvent`](../../../classes/events/toolEvents/qtToolEvents/qtToolEvent.py) | `ToolEvent` | qt tool event |  | 0 |

Attributs ajoutés par `QtToolEvent` :

- `graphicElementName` : name of the graphic element concerned by the operation (example: a window or a button) (str)
- `graphicAction` : graphic operation performed (str: createApplication, createWidget, showWidget, draw, loadPicture, listenTouch)

## Erreurs

### qtToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`QtToolError`](../../../classes/events/errors/toolErrors/qtToolErrors/qtToolError.py) | `QtToolEvent`, `ToolError` | qt tool error |  | 0 |
