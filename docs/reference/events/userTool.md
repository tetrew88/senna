# Référence : events et erreurs, `userTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### userToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserToolEvent`](../../../classes/events/toolEvents/userToolEvents/userToolEvent.py) | `ToolEvent` | user tool event |  | 0 |

Attributs ajoutés par `UserToolEvent` :

- `userAction` : operation performed, never a password or a token (str: read, check, create, fingerprint)

## Erreurs

### userToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserToolError`](../../../classes/events/errors/toolErrors/userToolErrors/userToolError.py) | `UserToolEvent`, `ToolError` | user tool error |  | 0 |
