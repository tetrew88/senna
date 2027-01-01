# Référence : events et erreurs, `bus`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### busEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusEvent`](../../../classes/events/busEvents/busEvent.py) | `ClassEvent` | bus event |  | 0 |

Attributs ajoutés par `BusEvent` :

- `targetBusName` : busName of the target bus (str)
- `targetBusSubscribersCount` : busSubscribersCount of the target bus (int)
- `targetBusElementsCount` : busElementsCount of the target bus (int)
- `targetBusIsRunning` : busIsRunning of the target bus (bool)

### busAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusAccessEvent`](../../../classes/events/busEvents/busAccessEvents/busAccessEvent.py) | `ClassAccessEvent`, `BusEvent` | bus access event |  | 0 |
| [`BusChecksumVerified`](../../../classes/events/busEvents/busAccessEvents/busChecksumVerified.py) | `BusAccessEvent` | bus checksum verified |  | 0 |
| [`BusInspected`](../../../classes/events/busEvents/busAccessEvents/busInspected.py) | `BusAccessEvent` | bus inspected |  | 0 |

Attributs ajoutés par `BusChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### busComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusComparisonEvent`](../../../classes/events/busEvents/busComparisonEvents/busComparisonEvent.py) | `ClassComparisonEvent`, `BusEvent` | bus comparison event |  | 0 |
| [`BusDiffChecked`](../../../classes/events/busEvents/busComparisonEvents/busDiffChecked.py) | `BusComparisonEvent` | bus diff checked |  | 0 |
| [`BusEqualityChecked`](../../../classes/events/busEvents/busComparisonEvents/busEqualityChecked.py) | `BusComparisonEvent` | bus equality checked |  | 0 |

Attributs ajoutés par `BusDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `BusEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### busLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusLifeCycleEvent`](../../../classes/events/busEvents/busLifeCycleEvents/busLifeCycleEvent.py) | `ClassLifeCycleEvent`, `BusEvent` | bus life cycle event |  | 0 |
| [`BusCloned`](../../../classes/events/busEvents/busLifeCycleEvents/busCloned.py) | `BusLifeCycleEvent` | bus cloned |  | 0 |
| [`BusCreated`](../../../classes/events/busEvents/busLifeCycleEvents/busCreated.py) | `BusLifeCycleEvent` | bus created |  | 0 |
| [`BusExpired`](../../../classes/events/busEvents/busLifeCycleEvents/busExpired.py) | `BusLifeCycleEvent` | bus expired |  | 0 |
| [`BusInitialized`](../../../classes/events/busEvents/busLifeCycleEvents/busInitialized.py) | `BusLifeCycleEvent` | bus initialized |  | 0 |
| [`BusTimeToLiveUpdated`](../../../classes/events/busEvents/busLifeCycleEvents/busTimeToLiveUpdated.py) | `BusLifeCycleEvent` | bus time to live updated |  | 0 |
| [`BusUpdated`](../../../classes/events/busEvents/busLifeCycleEvents/busUpdated.py) | `BusLifeCycleEvent` | bus updated |  | 0 |
| [`BusTimeToLiveResetted`](../../../classes/events/busEvents/busLifeCycleEvents/busTimeToLiveResetted.py) | `BusTimeToLiveUpdated` | bus time to live resetted |  | 0 |

Attributs ajoutés par `BusCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `BusTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### busMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusMetadataEvent`](../../../classes/events/busEvents/busMetadataEvents/busMetadataEvent.py) | `ClassMetadataEvent`, `BusEvent` | bus metadata event |  | 0 |
| [`BusDescriptionUpdated`](../../../classes/events/busEvents/busMetadataEvents/busDescriptionUpdated.py) | `BusMetadataEvent` | bus description updated |  | 0 |
| [`BusExtraDataUpdated`](../../../classes/events/busEvents/busMetadataEvents/busExtraDataUpdated.py) | `BusMetadataEvent` | bus extra data updated |  | 0 |
| [`BusIdentityUpdated`](../../../classes/events/busEvents/busMetadataEvents/busIdentityUpdated.py) | `BusMetadataEvent` | bus identity updated |  | 0 |
| [`BusSourceNameUpdated`](../../../classes/events/busEvents/busMetadataEvents/busSourceNameUpdated.py) | `BusMetadataEvent` | bus source name updated |  | 0 |

### busOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusOperationEvent`](../../../classes/events/busEvents/busOperationEvents/busOperationEvent.py) | `BusEvent` | bus operation event |  | 0 |
| [`BusStarted`](../../../classes/events/busEvents/busOperationEvents/busStarted.py) | `BusOperationEvent` | bus started |  | 0 |
| [`BusStopped`](../../../classes/events/busEvents/busOperationEvents/busStopped.py) | `BusOperationEvent` | bus stopped |  | 0 |
| [`BusSubscriberAdded`](../../../classes/events/busEvents/busOperationEvents/busSubscriberAdded.py) | `BusOperationEvent` | bus subscriber added |  | 0 |
| [`BusSubscriberRemoved`](../../../classes/events/busEvents/busOperationEvents/busSubscriberRemoved.py) | `BusOperationEvent` | bus subscriber removed |  | 0 |

Attributs ajoutés par `BusOperationEvent` :

- `busAction` : bus operation performed (str: start, stop, subscribe, unsubscribe, handle, receive)
- `busSubscriberName` : name of the subscriber concerned by the operation (str ("" if no subscriber is concerned))

### busSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusSerializationEvent`](../../../classes/events/busEvents/busSerializationEvents/busSerializationEvent.py) | `ClassSerializationEvent`, `BusEvent` | bus serialization event |  | 0 |
| [`BusDeserialized`](../../../classes/events/busEvents/busSerializationEvents/busDeserialized.py) | `BusSerializationEvent` | bus deserialized |  | 0 |
| [`BusSerialized`](../../../classes/events/busEvents/busSerializationEvents/busSerialized.py) | `BusSerializationEvent` | bus serialized |  | 0 |

### busStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusStateEvent`](../../../classes/events/busEvents/busStateEvents/busStateEvent.py) | `ClassStateEvent`, `BusEvent` | bus state event |  | 0 |
| [`BusModificationDenied`](../../../classes/events/busEvents/busStateEvents/busModificationDenied.py) | `BusStateEvent` | bus modification denied |  | 2 |
| [`BusStateChanged`](../../../classes/events/busEvents/busStateEvents/busStateChanged.py) | `BusStateEvent` | bus state changed |  | 0 |
| [`BusActivated`](../../../classes/events/busEvents/busStateEvents/busActivated.py) | `BusStateChanged` | bus activated |  | 0 |
| [`BusConformityChecked`](../../../classes/events/busEvents/busStateEvents/busConformityChecked.py) | `BusStateChanged` | bus conformity checked |  | 0 |
| [`BusDisabled`](../../../classes/events/busEvents/busStateEvents/busDisabled.py) | `BusStateChanged` | bus disabled |  | 0 |
| [`BusLocked`](../../../classes/events/busEvents/busStateEvents/busLocked.py) | `BusStateChanged` | bus locked |  | 0 |
| [`BusPriorityChanged`](../../../classes/events/busEvents/busStateEvents/busPriorityChanged.py) | `BusStateChanged` | bus priority changed |  | 0 |
| [`BusUnlocked`](../../../classes/events/busEvents/busStateEvents/busUnlocked.py) | `BusStateChanged` | bus unlocked |  | 0 |

### busStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusStorageEvent`](../../../classes/events/busEvents/busStorageEvents/busStorageEvent.py) | `ClassStorageEvent`, `BusEvent` | bus storage event |  | 0 |
| [`BusLoaded`](../../../classes/events/busEvents/busStorageEvents/busLoaded.py) | `BusStorageEvent` | bus loaded |  | 0 |
| [`BusRegistered`](../../../classes/events/busEvents/busStorageEvents/busRegistered.py) | `BusStorageEvent` | bus registered |  | 0 |
| [`BusSaved`](../../../classes/events/busEvents/busStorageEvents/busSaved.py) | `BusStorageEvent` | bus saved |  | 0 |
| [`BusUnregistered`](../../../classes/events/busEvents/busStorageEvents/busUnregistered.py) | `BusStorageEvent` | bus unregistered |  | 0 |

### busTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusTagsEvent`](../../../classes/events/busEvents/busTagsEvents/busTagsEvent.py) | `ClassTagsEvent`, `BusEvent` | bus tags event |  | 0 |
| [`BusTagAdded`](../../../classes/events/busEvents/busTagsEvents/busTagAdded.py) | `BusTagsEvent` | bus tag added |  | 0 |
| [`BusTagRemoved`](../../../classes/events/busEvents/busTagsEvents/busTagRemoved.py) | `BusTagsEvent` | bus tag removed |  | 0 |
| [`BusTagsUpdated`](../../../classes/events/busEvents/busTagsEvents/busTagsUpdated.py) | `BusTagsEvent` | bus tags updated |  | 0 |

## Erreurs

### busErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusError`](../../../classes/events/errors/busErrors/busError.py) | `BusEvent`, `ClassError` | bus error |  | 0 |
| [`BusAttributeNotConform`](../../../classes/events/errors/busErrors/busAttributeNotConform.py) | `ClassAttributeNotConform`, `BusError` | bus attribute not conform | 422 | 2 |
| [`BusNotConform`](../../../classes/events/errors/busErrors/busNotConform.py) | `ClassNotConform`, `BusError` | bus not conform | 422 | 3 |

### busAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusAccessError`](../../../classes/events/errors/busErrors/busAccessErrors/busAccessError.py) | `ClassAccessError`, `BusError` | bus access error | 403 | 2 |
| [`BusAccessDenied`](../../../classes/events/errors/busErrors/busAccessErrors/busAccessDenied.py) | `BusAccessError` | bus access denied | 403 | 3 |
| [`FailedCheckBusChecksum`](../../../classes/events/errors/busErrors/busAccessErrors/failedCheckBusChecksum.py) | `BusAccessError` | failed check bus checksum | 500 | 2 |
| [`FailedInspectBus`](../../../classes/events/errors/busErrors/busAccessErrors/failedInspectBus.py) | `BusAccessError` | failed inspect bus | 500 | 2 |
| [`InvalidBusChecksum`](../../../classes/events/errors/busErrors/busAccessErrors/invalidBusChecksum.py) | `BusAccessError` | invalid bus checksum | 422 | 3 |

Attributs ajoutés par `InvalidBusChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### busComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusComparisonError`](../../../classes/events/errors/busErrors/busComparisonErrors/busComparisonError.py) | `ClassComparisonError`, `BusError` | bus comparison error | 500 | 2 |
| [`FailedCheckBusDiff`](../../../classes/events/errors/busErrors/busComparisonErrors/failedCheckBusDiff.py) | `BusComparisonError` | failed check bus diff | 500 | 2 |
| [`FailedCheckBusEquality`](../../../classes/events/errors/busErrors/busComparisonErrors/failedCheckBusEquality.py) | `BusComparisonError` | failed check bus equality | 500 | 2 |
| [`IncompatibleBusComparison`](../../../classes/events/errors/busErrors/busComparisonErrors/incompatibleBusComparison.py) | `BusComparisonError` | incompatible bus comparison | 422 | 2 |

### busLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusLifeCycleError`](../../../classes/events/errors/busErrors/busLifeCycleErrors/busLifeCycleError.py) | `ClassLifeCycleError`, `BusError` | bus life cycle error | 500 | 2 |
| [`BusExpiredError`](../../../classes/events/errors/busErrors/busLifeCycleErrors/busExpiredError.py) | `BusLifeCycleError` | bus expired error | 410 | 2 |
| [`FailedCloneBus`](../../../classes/events/errors/busErrors/busLifeCycleErrors/failedCloneBus.py) | `BusLifeCycleError` | failed clone bus | 500 | 2 |
| [`FailedCreateBus`](../../../classes/events/errors/busErrors/busLifeCycleErrors/failedCreateBus.py) | `BusLifeCycleError` | failed create bus | 500 | 2 |
| [`FailedInitializeBus`](../../../classes/events/errors/busErrors/busLifeCycleErrors/failedInitializeBus.py) | `BusLifeCycleError` | failed initialize bus | 500 | 2 |
| [`FailedResetBusTimeToLive`](../../../classes/events/errors/busErrors/busLifeCycleErrors/failedResetBusTimeToLive.py) | `BusLifeCycleError` | failed reset bus time to live | 500 | 2 |
| [`FailedUpdateBus`](../../../classes/events/errors/busErrors/busLifeCycleErrors/failedUpdateBus.py) | `BusLifeCycleError` | failed update bus | 500 | 2 |
| [`FailedUpdateBusTimeToLive`](../../../classes/events/errors/busErrors/busLifeCycleErrors/failedUpdateBusTimeToLive.py) | `BusLifeCycleError` | failed update bus time to live | 500 | 2 |

### busMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusMetadataError`](../../../classes/events/errors/busErrors/busMetadataErrors/busMetadataError.py) | `ClassMetadataError`, `BusError` | bus metadata error | 500 | 2 |
| [`FailedUpdateBusDescription`](../../../classes/events/errors/busErrors/busMetadataErrors/failedUpdateBusDescription.py) | `BusMetadataError` | failed update bus description | 500 | 2 |
| [`FailedUpdateBusExtraData`](../../../classes/events/errors/busErrors/busMetadataErrors/failedUpdateBusExtraData.py) | `BusMetadataError` | failed update bus extra data | 500 | 2 |
| [`FailedUpdateBusIdentity`](../../../classes/events/errors/busErrors/busMetadataErrors/failedUpdateBusIdentity.py) | `BusMetadataError` | failed update bus identity | 500 | 2 |
| [`FailedUpdateBusSourceName`](../../../classes/events/errors/busErrors/busMetadataErrors/failedUpdateBusSourceName.py) | `BusMetadataError` | failed update bus source name | 500 | 2 |

### busOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusOperationError`](../../../classes/events/errors/busErrors/busOperationErrors/busOperationError.py) | `BusOperationEvent`, `BusError` | bus operation error |  | 0 |
| [`BusSubscriberFailed`](../../../classes/events/errors/busErrors/busOperationErrors/busSubscriberFailed.py) | `BusOperationError` | bus subscriber failed | 500 | 2 |
| [`BusSubscriberOverloaded`](../../../classes/events/errors/busErrors/busOperationErrors/busSubscriberOverloaded.py) | `BusOperationError` | bus subscriber overloaded | 500 | 2 |
| [`FailedAddBusSubscriber`](../../../classes/events/errors/busErrors/busOperationErrors/failedAddBusSubscriber.py) | `BusOperationError` | failed add bus subscriber | 500 | 2 |
| [`FailedRemoveBusSubscriber`](../../../classes/events/errors/busErrors/busOperationErrors/failedRemoveBusSubscriber.py) | `BusOperationError` | failed remove bus subscriber | 500 | 2 |
| [`FailedStartBus`](../../../classes/events/errors/busErrors/busOperationErrors/failedStartBus.py) | `BusOperationError` | failed start bus | 500 | 2 |
| [`FailedStopBus`](../../../classes/events/errors/busErrors/busOperationErrors/failedStopBus.py) | `BusOperationError` | failed stop bus | 500 | 2 |

### busSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusSerializationError`](../../../classes/events/errors/busErrors/busSerializationErrors/busSerializationError.py) | `ClassSerializationError`, `BusError` | bus serialization error | 500 | 2 |
| [`FailedDeserializeBus`](../../../classes/events/errors/busErrors/busSerializationErrors/failedDeserializeBus.py) | `BusSerializationError` | failed deserialize bus | 422 | 2 |
| [`FailedSerializeBus`](../../../classes/events/errors/busErrors/busSerializationErrors/failedSerializeBus.py) | `BusSerializationError` | failed serialize bus | 500 | 2 |

### busStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusStateError`](../../../classes/events/errors/busErrors/busStateErrors/busStateError.py) | `ClassStateError`, `BusError` | bus state error |  | 0 |
| [`BusActiveError`](../../../classes/events/errors/busErrors/busStateErrors/busActiveError.py) | `BusStateError` | bus active error | 409 | 2 |
| [`BusInactiveError`](../../../classes/events/errors/busErrors/busStateErrors/busInactiveError.py) | `BusStateError` | bus inactive error | 409 | 2 |
| [`BusLockedError`](../../../classes/events/errors/busErrors/busStateErrors/busLockedError.py) | `BusStateError` | bus locked error | 423 | 2 |
| [`BusPriorityError`](../../../classes/events/errors/busErrors/busStateErrors/busPriorityError.py) | `BusStateError` | bus priority error | 403 | 2 |
| [`BusReadOnlyError`](../../../classes/events/errors/busErrors/busStateErrors/busReadOnlyError.py) | `BusStateError` | bus read only error | 403 | 2 |
| [`BusUnlockedError`](../../../classes/events/errors/busErrors/busStateErrors/busUnlockedError.py) | `BusStateError` | bus unlocked error | 409 | 2 |
| [`FailedActivateBus`](../../../classes/events/errors/busErrors/busStateErrors/failedActivateBus.py) | `BusStateError` | failed activate bus | 500 | 2 |
| [`FailedChangeBusPriority`](../../../classes/events/errors/busErrors/busStateErrors/failedChangeBusPriority.py) | `BusStateError` | failed change bus priority | 500 | 2 |
| [`FailedChangeBusState`](../../../classes/events/errors/busErrors/busStateErrors/failedChangeBusState.py) | `BusStateError` | failed change bus state | 500 | 2 |
| [`FailedCheckBusConformity`](../../../classes/events/errors/busErrors/busStateErrors/failedCheckBusConformity.py) | `BusStateError` | failed check bus conformity | 500 | 2 |
| [`FailedDisableBus`](../../../classes/events/errors/busErrors/busStateErrors/failedDisableBus.py) | `BusStateError` | failed disable bus | 500 | 2 |
| [`FailedLockBus`](../../../classes/events/errors/busErrors/busStateErrors/failedLockBus.py) | `BusStateError` | failed lock bus | 500 | 2 |
| [`FailedUnlockBus`](../../../classes/events/errors/busErrors/busStateErrors/failedUnlockBus.py) | `BusStateError` | failed unlock bus | 500 | 2 |

### busStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusStorageError`](../../../classes/events/errors/busErrors/busStorageErrors/busStorageError.py) | `ClassStorageError`, `BusError` | bus storage error | 500 | 2 |
| [`FailedLoadBus`](../../../classes/events/errors/busErrors/busStorageErrors/failedLoadBus.py) | `BusStorageError` | failed load bus | 500 | 2 |
| [`FailedRegisterBus`](../../../classes/events/errors/busErrors/busStorageErrors/failedRegisterBus.py) | `BusStorageError` | failed register bus | 500 | 2 |
| [`FailedSaveBus`](../../../classes/events/errors/busErrors/busStorageErrors/failedSaveBus.py) | `BusStorageError` | failed save bus | 500 | 2 |
| [`FailedUnregisterBus`](../../../classes/events/errors/busErrors/busStorageErrors/failedUnregisterBus.py) | `BusStorageError` | failed unregister bus | 500 | 2 |

### busTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BusTagsError`](../../../classes/events/errors/busErrors/busTagsErrors/busTagsError.py) | `ClassTagsError`, `BusError` | bus tags error | 500 | 2 |
| [`FailedAddBusTag`](../../../classes/events/errors/busErrors/busTagsErrors/failedAddBusTag.py) | `BusTagsError` | failed add bus tag | 500 | 2 |
| [`FailedRemoveBusTag`](../../../classes/events/errors/busErrors/busTagsErrors/failedRemoveBusTag.py) | `BusTagsError` | failed remove bus tag | 500 | 2 |
| [`FailedUpdateBusTags`](../../../classes/events/errors/busErrors/busTagsErrors/failedUpdateBusTags.py) | `BusTagsError` | failed update bus tags | 500 | 2 |
