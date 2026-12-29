# Référence : events et erreurs, `passwordTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### passwordToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PasswordToolEvent`](../../../classes/events/toolEvents/passwordToolEvents/passwordToolEvent.py) | `ToolEvent` | password tool event |  | 0 |

Attributs ajoutés par `PasswordToolEvent` :

- `passwordAction` : operation performed, never the password (str: create, check, fingerprint, read, save, protect)

## Erreurs

### passwordToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PasswordToolError`](../../../classes/events/errors/toolErrors/passwordToolErrors/passwordToolError.py) | `PasswordToolEvent`, `ToolError` | password tool error |  | 0 |
