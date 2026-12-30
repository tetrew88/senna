# Référence : events et erreurs, `programmedTaskTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### programmedTaskToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskToolEvent`](../../../classes/events/toolEvents/programmedTaskToolEvents/programmedTaskToolEvent.py) | `ToolEvent` | programmed task tool event |  | 0 |

Attributs ajoutés par `ProgrammedTaskToolEvent` :

- `programmedTaskValue` : text concerned by the operation: hour, interval or cron text (str, example: "0 22 \* \* \*")
- `programmedTaskOperation` : programmed task operation performed (str: check, read, calculate)

## Erreurs

### programmedTaskToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskToolError`](../../../classes/events/errors/toolErrors/programmedTaskToolErrors/programmedTaskToolError.py) | `ProgrammedTaskToolEvent`, `ToolError` | programmed task tool error |  | 0 |
