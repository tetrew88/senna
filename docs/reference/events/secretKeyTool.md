# Référence : events et erreurs, `secretKeyTool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### secretKeyToolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyToolEvent`](../../../classes/events/toolEvents/secretKeyToolEvents/secretKeyToolEvent.py) | `ToolEvent` | secret key tool event |  | 0 |

Attributs ajoutés par `SecretKeyToolEvent` :

- `secretKeyAction` : operation performed, never the secret key (str: create, check, fingerprint, read, save, protect)

## Erreurs

### secretKeyToolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyToolError`](../../../classes/events/errors/toolErrors/secretKeyToolErrors/secretKeyToolError.py) | `SecretKeyToolEvent`, `ToolError` | secret key tool error |  | 0 |
