# Référence : events et erreurs, `pictureTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### pictureToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PictureToolEvent`](../../../classes/events/toolEvents/pictureToolEvents/pictureToolEvent.py) | `ToolEvent` | picture tool event |  | 0 |

Attributs ajoutés par `PictureToolEvent` :

- `pictureValue` : name of the picture (str, example: "sunset.jpg")
- `pictureOperation` : picture operation performed (str: search, read, convert)

## Erreurs

### pictureToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PictureToolError`](../../../classes/events/errors/toolErrors/pictureToolErrors/pictureToolError.py) | `PictureToolEvent`, `ToolError` | picture tool error |  | 0 |
