# Référence : events et erreurs, `classRegistry`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### classRegistryEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassRegistryEvent`](../../../classes/events/classRegistryEvents/classRegistryEvent.py) | `ClassEvent` | class registry event |  | 0 |

Attributs ajoutés par `ClassRegistryEvent` :

- `targetRegistryClassesCount` : classesCount of the target registry (int)
- `targetRegistryModClassesCount` : modClassesCount of the target registry (int)
- `targetRegistryIsLocked` : readOnly of the target registry, a locked registry refuses to add or remove a class (bool)

### classRegistryOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassRegistryOperationEvent`](../../../classes/events/classRegistryEvents/classRegistryOperationEvents/classRegistryOperationEvent.py) | `ClassRegistryEvent` | class registry operation event |  | 0 |
| [`ModClassRegistered`](../../../classes/events/classRegistryEvents/classRegistryOperationEvents/modClassRegistered.py) | `ClassRegistryOperationEvent` | mod class registered |  | 0 |
| [`ModClassUnregistered`](../../../classes/events/classRegistryEvents/classRegistryOperationEvents/modClassUnregistered.py) | `ClassRegistryOperationEvent` | mod class unregistered |  | 0 |
| [`RegistryClassReplaced`](../../../classes/events/classRegistryEvents/classRegistryOperationEvents/registryClassReplaced.py) | `ClassRegistryOperationEvent` | registry class replaced |  | 0 |

Attributs ajoutés par `ClassRegistryOperationEvent` :

- `registryAction` : registry operation performed (str: register, unregister)
- `registryClassName` : name of the class concerned by the operation (str)

## Erreurs

### classRegistryErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassRegistryError`](../../../classes/events/errors/classRegistryErrors/classRegistryError.py) | `ClassRegistryEvent`, `ClassError` | class registry error |  | 0 |
| [`ClassRegistryAttributeNotConform`](../../../classes/events/errors/classRegistryErrors/classRegistryAttributeNotConform.py) | `ClassAttributeNotConform`, `ClassRegistryError` | class registry attribute not conform | 422 | 2 |
| [`ClassRegistryNotConform`](../../../classes/events/errors/classRegistryErrors/classRegistryNotConform.py) | `ClassNotConform`, `ClassRegistryError` | class registry not conform | 422 | 3 |

### classRegistryOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassRegistryOperationError`](../../../classes/events/errors/classRegistryErrors/classRegistryOperationErrors/classRegistryOperationError.py) | `ClassRegistryOperationEvent`, `ClassRegistryError` | class registry operation error |  | 0 |
| [`FailedCreateRegistryInstance`](../../../classes/events/errors/classRegistryErrors/classRegistryOperationErrors/failedCreateRegistryInstance.py) | `ClassRegistryOperationError` | failed create registry instance | 500 | 2 |
| [`FailedLoadRegistryClass`](../../../classes/events/errors/classRegistryErrors/classRegistryOperationErrors/failedLoadRegistryClass.py) | `ClassRegistryOperationError` | failed load registry class | 500 | 2 |
| [`FailedRegisterModClass`](../../../classes/events/errors/classRegistryErrors/classRegistryOperationErrors/failedRegisterModClass.py) | `ClassRegistryOperationError` | failed register mod class | 500 | 2 |
| [`FailedUnregisterModClass`](../../../classes/events/errors/classRegistryErrors/classRegistryOperationErrors/failedUnregisterModClass.py) | `ClassRegistryOperationError` | failed unregister mod class | 500 | 2 |
| [`RegistryClassNotFound`](../../../classes/events/errors/classRegistryErrors/classRegistryOperationErrors/registryClassNotFound.py) | `ClassRegistryOperationError` | registry class not found | 404 | 2 |
