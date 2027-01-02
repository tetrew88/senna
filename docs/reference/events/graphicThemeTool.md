# Référence : events et erreurs, `graphicThemeTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### graphicThemeToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeToolEvent`](../../../classes/events/toolEvents/graphicThemeToolEvents/graphicThemeToolEvent.py) | `ToolEvent` | graphic theme tool event |  | 0 |

Attributs ajoutés par `GraphicThemeToolEvent` :

- `graphicThemeValue` : name of a theme, or color (str, example: "#ff8a3d")
- `graphicThemeOperation` : graphic theme operation performed (str: mix, create, read, save)

## Erreurs

### graphicThemeToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeToolError`](../../../classes/events/errors/toolErrors/graphicThemeToolErrors/graphicThemeToolError.py) | `GraphicThemeToolEvent`, `ToolError` | graphic theme tool error |  | 0 |
