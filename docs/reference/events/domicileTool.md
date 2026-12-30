# Référence : events et erreurs, `domicileTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### domicileToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileToolEvent`](../../../classes/events/toolEvents/domicileToolEvents/domicileToolEvent.py) | `ToolEvent` | domicile tool event |  | 0 |

Attributs ajoutés par `DomicileToolEvent` :

- `domicileAction` : operation performed (str: compare, build)

## Erreurs

### domicileToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileToolError`](../../../classes/events/errors/toolErrors/domicileToolErrors/domicileToolError.py) | `DomicileToolEvent`, `ToolError` | domicile tool error |  | 0 |
