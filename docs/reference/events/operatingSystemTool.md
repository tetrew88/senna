# Référence : events et erreurs, `operatingSystemTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### operatingSystemToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemToolEvent`](../../../classes/events/toolEvents/systemToolEvents/operatingSystemToolEvents/operatingSystemToolEvent.py) | `ToolEvent` | operating system tool event |  | 0 |

Attributs ajoutés par `OperatingSystemToolEvent` :

- `operatingSystemValue` : value concerned by the operation, in text: name, release, version... (str)
- `operatingSystemAction` : operation performed (str: read, compare)

## Erreurs

### operatingSystemToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemToolError`](../../../classes/events/errors/toolErrors/systemToolErrors/operatingSystemToolErrors/operatingSystemToolError.py) | `OperatingSystemToolEvent`, `ToolError` | operating system tool error |  | 0 |
