# Référence : events et erreurs, `notificationTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### notificationToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationToolEvent`](../../../classes/events/toolEvents/notificationToolEvents/notificationToolEvent.py) | `ToolEvent` | notification tool event |  | 0 |

Attributs ajoutés par `NotificationToolEvent` :

- `notificationValue` : text concerned by the operation: hour, interval or cron text (str, example: "0 22 \* \* \*")
- `notificationOperation` : notification operation performed (str: create, save, build, search)

## Erreurs

### notificationToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationToolError`](../../../classes/events/errors/toolErrors/notificationToolErrors/notificationToolError.py) | `NotificationToolEvent`, `ToolError` | notification tool error |  | 0 |
