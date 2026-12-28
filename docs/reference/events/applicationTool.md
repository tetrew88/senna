# Référence : events et erreurs, `applicationTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### applicationToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationToolEvent`](../../../classes/events/toolEvents/applicationToolEvents/applicationToolEvent.py) | `ToolEvent` | application tool event |  | 0 |

Attributs ajoutés par `ApplicationToolEvent` :

- `applicationName` : name of the application concerned by the operation, or name of its folder if its sheet can not be read (str)
- `applicationAction` : application operation performed (str: find, check, readSheet, writeSheet, authorize, revokeAuthorization)

## Erreurs

### applicationToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationToolError`](../../../classes/events/errors/toolErrors/applicationToolErrors/applicationToolError.py) | `ApplicationToolEvent`, `ToolError` | application tool error |  | 0 |
