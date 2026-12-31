# Référence : events et erreurs, `placeTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### placeToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceToolEvent`](../../../classes/events/toolEvents/placeToolEvents/placeToolEvent.py) | `ToolEvent` | place tool event |  | 0 |

Attributs ajoutés par `PlaceToolEvent` :

- `placeAction` : operation performed (str: compare, build)

## Erreurs

### placeToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceToolError`](../../../classes/events/errors/toolErrors/placeToolErrors/placeToolError.py) | `PlaceToolEvent`, `ToolError` | place tool error |  | 0 |
