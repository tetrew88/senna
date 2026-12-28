# Référence : events et erreurs, `systemStockageTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### systemStockageToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageToolEvent`](../../../classes/events/toolEvents/systemToolEvents/systemStockageToolEvents/systemStockageToolEvent.py) | `ToolEvent` | system stockage tool event |  | 0 |

Attributs ajoutés par `SystemStockageToolEvent` :

- `stockagePath` : path of the stockage concerned by the operation (str)
- `stockageAction` : operation performed (str: search, read, compare, format)

## Erreurs

### systemStockageToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageToolError`](../../../classes/events/errors/toolErrors/systemToolErrors/systemStockageToolErrors/systemStockageToolError.py) | `SystemStockageToolEvent`, `ToolError` | system stockage tool error |  | 0 |
