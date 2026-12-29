# Référence : events et erreurs, `modTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### modToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModToolEvent`](../../../classes/events/toolEvents/modToolEvents/modToolEvent.py) | `ToolEvent` | mod tool event |  | 0 |

Attributs ajoutés par `ModToolEvent` :

- `modName` : name of the mod concerned by the operation, or name of its folder if its sheet can not be read (str)
- `modAction` : mod operation performed (str: find, check, readSheet, writeSheet, authorize, revokeAuthorization)

## Erreurs

### modToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModToolError`](../../../classes/events/errors/toolErrors/modToolErrors/modToolError.py) | `ModToolEvent`, `ToolError` | mod tool error |  | 0 |
