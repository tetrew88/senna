# Référence : events et erreurs, `networkTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### networkToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkToolEvent`](../../../classes/events/toolEvents/networkToolEvents/networkToolEvent.py) | `ToolEvent` | network tool event |  | 0 |

Attributs ajoutés par `NetworkToolEvent` :

- `networkPort` : port used by the operation, never the address of the computers (int(-1: unknown port))
- `networkAction` : network operation performed (str: find, check, connect, listen, accept, send, receive, close)

## Erreurs

### networkToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkToolError`](../../../classes/events/errors/toolErrors/networkToolErrors/networkToolError.py) | `NetworkToolEvent`, `ToolError` | network tool error |  | 0 |
