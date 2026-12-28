# Référence : events et erreurs, `folderTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### folderToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderToolEvent`](../../../classes/events/toolEvents/folderToolEvents/folderToolEvent.py) | `ToolEvent` | folder tool event |  | 0 |

Attributs ajoutés par `FolderToolEvent` :

- `folderPath` : path of the folder concerned by the operation, never the names of its files (str)
- `folderAction` : folder operation performed (str: list, inspect, analyze, create, rename, copy, move, delete)

## Erreurs

### folderToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderToolError`](../../../classes/events/errors/toolErrors/folderToolErrors/folderToolError.py) | `FolderToolEvent`, `ToolError` | folder tool error |  | 0 |
