# Référence : events et erreurs, `fileTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### fileToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileToolEvent`](../../../classes/events/toolEvents/fileToolEvents/fileToolEvent.py) | `ToolEvent` | file tool event |  | 0 |

Attributs ajoutés par `FileToolEvent` :

- `filePath` : path of the file concerned by the operation, never its content (str)
- `fileAction` : file operation performed (str: read, inspect, checksum, write, append, rename, copy, move, delete)

## Erreurs

### fileToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileToolError`](../../../classes/events/errors/toolErrors/fileToolErrors/fileToolError.py) | `FileToolEvent`, `ToolError` | file tool error |  | 0 |
