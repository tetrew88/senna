# Référence : events et erreurs, `userStorage`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### userStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserStorageEvent`](../../../classes/events/userEvents/userStorageEvents/userStorageEvent.py) | `ClassStorageEvent`, `UserEvent` | user storage event |  | 0 |
| [`UserLoaded`](../../../classes/events/userEvents/userStorageEvents/userLoaded.py) | `UserStorageEvent` | user loaded |  | 0 |
| [`UserRegistered`](../../../classes/events/userEvents/userStorageEvents/userRegistered.py) | `UserStorageEvent` | user registered |  | 0 |
| [`UserSaved`](../../../classes/events/userEvents/userStorageEvents/userSaved.py) | `UserStorageEvent` | user saved |  | 0 |
| [`UserUnregistered`](../../../classes/events/userEvents/userStorageEvents/userUnregistered.py) | `UserStorageEvent` | user unregistered |  | 0 |

## Erreurs

### userStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserStorageError`](../../../classes/events/errors/userErrors/userStorageErrors/userStorageError.py) | `ClassStorageError`, `UserError` | user storage error | 500 | 2 |
| [`FailedLoadUser`](../../../classes/events/errors/userErrors/userStorageErrors/failedLoadUser.py) | `UserStorageError` | failed load user | 500 | 2 |
| [`FailedRegisterUser`](../../../classes/events/errors/userErrors/userStorageErrors/failedRegisterUser.py) | `UserStorageError` | failed register user | 500 | 2 |
| [`FailedSaveUser`](../../../classes/events/errors/userErrors/userStorageErrors/failedSaveUser.py) | `UserStorageError` | failed save user | 500 | 2 |
| [`FailedUnregisterUser`](../../../classes/events/errors/userErrors/userStorageErrors/failedUnregisterUser.py) | `UserStorageError` | failed unregister user | 500 | 2 |
