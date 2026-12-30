# Référence : events et erreurs, `homeAutomationDeviceTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### homeAutomationDeviceToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceToolEvent`](../../../classes/events/toolEvents/homeAutomationDeviceToolEvents/homeAutomationDeviceToolEvent.py) | `ToolEvent` | home automation device tool event |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceToolEvent` :

- `homeAutomationDeviceAction` : operation performed (str: build, save, search, sort)

## Erreurs

### homeAutomationDeviceToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceToolError`](../../../classes/events/errors/toolErrors/homeAutomationDeviceToolErrors/homeAutomationDeviceToolError.py) | `HomeAutomationDeviceToolEvent`, `ToolError` | home automation device tool error |  | 0 |
