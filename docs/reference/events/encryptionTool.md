# Référence : events et erreurs, `encryptionTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### encryptionToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptionToolEvent`](../../../classes/events/toolEvents/encryptionToolEvents/encryptionToolEvent.py) | `ToolEvent` | encryption tool event |  | 0 |

Attributs ajoutés par `EncryptionToolEvent` :

- `encryptionAction` : operation performed, never the data or the secret key (str: check, createKey, encrypt, decrypt)

## Erreurs

### encryptionToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptionToolError`](../../../classes/events/errors/toolErrors/encryptionToolErrors/encryptionToolError.py) | `EncryptionToolEvent`, `ToolError` | encryption tool error |  | 0 |
