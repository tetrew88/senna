# Référence : events et erreurs, `childMode`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### childModeEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeEvent`](../../../classes/events/childModeEvents/childModeEvent.py) | `ClassEvent` | child mode event |  | 0 |

Attributs ajoutés par `ChildModeEvent` :

- `targetChildModeUserName` : childModeUserName of the target child mode (str)
- `targetChildModeState` : childModeState of the target child mode (str: enabled, disabled)

### childModeAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeAccessEvent`](../../../classes/events/childModeEvents/childModeAccessEvents/childModeAccessEvent.py) | `ClassAccessEvent`, `ChildModeEvent` | child mode access event |  | 0 |
| [`ChildModeChecksumVerified`](../../../classes/events/childModeEvents/childModeAccessEvents/childModeChecksumVerified.py) | `ChildModeAccessEvent` | child mode checksum verified |  | 0 |
| [`ChildModeInspected`](../../../classes/events/childModeEvents/childModeAccessEvents/childModeInspected.py) | `ChildModeAccessEvent` | child mode inspected |  | 0 |

Attributs ajoutés par `ChildModeChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### childModeComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeComparisonEvent`](../../../classes/events/childModeEvents/childModeComparisonEvents/childModeComparisonEvent.py) | `ClassComparisonEvent`, `ChildModeEvent` | child mode comparison event |  | 0 |
| [`ChildModeDiffChecked`](../../../classes/events/childModeEvents/childModeComparisonEvents/childModeDiffChecked.py) | `ChildModeComparisonEvent` | child mode diff checked |  | 0 |
| [`ChildModeEqualityChecked`](../../../classes/events/childModeEvents/childModeComparisonEvents/childModeEqualityChecked.py) | `ChildModeComparisonEvent` | child mode equality checked |  | 0 |

Attributs ajoutés par `ChildModeDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ChildModeEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### childModeLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeLifeCycleEvent`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ChildModeEvent` | child mode life cycle event |  | 0 |
| [`ChildModeCloned`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeCloned.py) | `ChildModeLifeCycleEvent` | child mode cloned |  | 0 |
| [`ChildModeCreated`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeCreated.py) | `ChildModeLifeCycleEvent` | child mode created |  | 0 |
| [`ChildModeExpired`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeExpired.py) | `ChildModeLifeCycleEvent` | child mode expired |  | 0 |
| [`ChildModeInitialized`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeInitialized.py) | `ChildModeLifeCycleEvent` | child mode initialized |  | 0 |
| [`ChildModeTimeToLiveUpdated`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeTimeToLiveUpdated.py) | `ChildModeLifeCycleEvent` | child mode time to live updated |  | 0 |
| [`ChildModeUpdated`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeUpdated.py) | `ChildModeLifeCycleEvent` | child mode updated |  | 0 |
| [`ChildModeTimeToLiveResetted`](../../../classes/events/childModeEvents/childModeLifeCycleEvents/childModeTimeToLiveResetted.py) | `ChildModeTimeToLiveUpdated` | child mode time to live resetted |  | 0 |

Attributs ajoutés par `ChildModeCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ChildModeTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### childModeMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeMetadataEvent`](../../../classes/events/childModeEvents/childModeMetadataEvents/childModeMetadataEvent.py) | `ClassMetadataEvent`, `ChildModeEvent` | child mode metadata event |  | 0 |
| [`ChildModeDescriptionUpdated`](../../../classes/events/childModeEvents/childModeMetadataEvents/childModeDescriptionUpdated.py) | `ChildModeMetadataEvent` | child mode description updated |  | 0 |
| [`ChildModeExtraDataUpdated`](../../../classes/events/childModeEvents/childModeMetadataEvents/childModeExtraDataUpdated.py) | `ChildModeMetadataEvent` | child mode extra data updated |  | 0 |
| [`ChildModeIdentityUpdated`](../../../classes/events/childModeEvents/childModeMetadataEvents/childModeIdentityUpdated.py) | `ChildModeMetadataEvent` | child mode identity updated |  | 0 |
| [`ChildModeSourceNameUpdated`](../../../classes/events/childModeEvents/childModeMetadataEvents/childModeSourceNameUpdated.py) | `ChildModeMetadataEvent` | child mode source name updated |  | 0 |

### childModeOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeOperationEvent`](../../../classes/events/childModeEvents/childModeOperationEvents/childModeOperationEvent.py) | `ChildModeEvent` | child mode operation event |  | 0 |
| [`ChildModeTimeFinished`](../../../classes/events/childModeEvents/childModeOperationEvents/childModeTimeFinished.py) | `ChildModeOperationEvent` | child mode time finished |  | 0 |
| [`ChildModeTimeGiven`](../../../classes/events/childModeEvents/childModeOperationEvents/childModeTimeGiven.py) | `ChildModeOperationEvent` | child mode time given |  | 0 |

Attributs ajoutés par `ChildModeOperationEvent` :

- `childModeAction` : child mode operation performed (str: finishTime, giveTime, search)

### childModeSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeSerializationEvent`](../../../classes/events/childModeEvents/childModeSerializationEvents/childModeSerializationEvent.py) | `ClassSerializationEvent`, `ChildModeEvent` | child mode serialization event |  | 0 |
| [`ChildModeDeserialized`](../../../classes/events/childModeEvents/childModeSerializationEvents/childModeDeserialized.py) | `ChildModeSerializationEvent` | child mode deserialized |  | 0 |
| [`ChildModeSerialized`](../../../classes/events/childModeEvents/childModeSerializationEvents/childModeSerialized.py) | `ChildModeSerializationEvent` | child mode serialized |  | 0 |

### childModeStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeStateEvent`](../../../classes/events/childModeEvents/childModeStateEvents/childModeStateEvent.py) | `ClassStateEvent`, `ChildModeEvent` | child mode state event |  | 0 |
| [`ChildModeModificationDenied`](../../../classes/events/childModeEvents/childModeStateEvents/childModeModificationDenied.py) | `ChildModeStateEvent` | child mode modification denied |  | 2 |
| [`ChildModeStateChanged`](../../../classes/events/childModeEvents/childModeStateEvents/childModeStateChanged.py) | `ChildModeStateEvent` | child mode state changed |  | 0 |
| [`ChildModeActivated`](../../../classes/events/childModeEvents/childModeStateEvents/childModeActivated.py) | `ChildModeStateChanged` | child mode activated |  | 0 |
| [`ChildModeConformityChecked`](../../../classes/events/childModeEvents/childModeStateEvents/childModeConformityChecked.py) | `ChildModeStateChanged` | child mode conformity checked |  | 0 |
| [`ChildModeDisabled`](../../../classes/events/childModeEvents/childModeStateEvents/childModeDisabled.py) | `ChildModeStateChanged` | child mode disabled |  | 0 |
| [`ChildModeLocked`](../../../classes/events/childModeEvents/childModeStateEvents/childModeLocked.py) | `ChildModeStateChanged` | child mode locked |  | 0 |
| [`ChildModePriorityChanged`](../../../classes/events/childModeEvents/childModeStateEvents/childModePriorityChanged.py) | `ChildModeStateChanged` | child mode priority changed |  | 0 |
| [`ChildModeUnlocked`](../../../classes/events/childModeEvents/childModeStateEvents/childModeUnlocked.py) | `ChildModeStateChanged` | child mode unlocked |  | 0 |

### childModeStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeStorageEvent`](../../../classes/events/childModeEvents/childModeStorageEvents/childModeStorageEvent.py) | `ClassStorageEvent`, `ChildModeEvent` | child mode storage event |  | 0 |
| [`ChildModeLoaded`](../../../classes/events/childModeEvents/childModeStorageEvents/childModeLoaded.py) | `ChildModeStorageEvent` | child mode loaded |  | 0 |
| [`ChildModeRegistered`](../../../classes/events/childModeEvents/childModeStorageEvents/childModeRegistered.py) | `ChildModeStorageEvent` | child mode registered |  | 0 |
| [`ChildModeSaved`](../../../classes/events/childModeEvents/childModeStorageEvents/childModeSaved.py) | `ChildModeStorageEvent` | child mode saved |  | 0 |
| [`ChildModeUnregistered`](../../../classes/events/childModeEvents/childModeStorageEvents/childModeUnregistered.py) | `ChildModeStorageEvent` | child mode unregistered |  | 0 |

### childModeTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeTagsEvent`](../../../classes/events/childModeEvents/childModeTagsEvents/childModeTagsEvent.py) | `ClassTagsEvent`, `ChildModeEvent` | child mode tags event |  | 0 |
| [`ChildModeTagAdded`](../../../classes/events/childModeEvents/childModeTagsEvents/childModeTagAdded.py) | `ChildModeTagsEvent` | child mode tag added |  | 0 |
| [`ChildModeTagRemoved`](../../../classes/events/childModeEvents/childModeTagsEvents/childModeTagRemoved.py) | `ChildModeTagsEvent` | child mode tag removed |  | 0 |
| [`ChildModeTagsUpdated`](../../../classes/events/childModeEvents/childModeTagsEvents/childModeTagsUpdated.py) | `ChildModeTagsEvent` | child mode tags updated |  | 0 |

## Erreurs

### childModeErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeError`](../../../classes/events/errors/childModeErrors/childModeError.py) | `ChildModeEvent`, `ClassError` | child mode error |  | 0 |
| [`ChildModeAttributeNotConform`](../../../classes/events/errors/childModeErrors/childModeAttributeNotConform.py) | `ClassAttributeNotConform`, `ChildModeError` | child mode attribute not conform | 422 | 2 |
| [`ChildModeNotConform`](../../../classes/events/errors/childModeErrors/childModeNotConform.py) | `ClassNotConform`, `ChildModeError` | child mode not conform | 422 | 3 |

### childModeAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeAccessError`](../../../classes/events/errors/childModeErrors/childModeAccessErrors/childModeAccessError.py) | `ClassAccessError`, `ChildModeError` | child mode access error | 403 | 2 |
| [`ChildModeAccessDenied`](../../../classes/events/errors/childModeErrors/childModeAccessErrors/childModeAccessDenied.py) | `ChildModeAccessError` | child mode access denied | 403 | 3 |
| [`FailedCheckChildModeChecksum`](../../../classes/events/errors/childModeErrors/childModeAccessErrors/failedCheckChildModeChecksum.py) | `ChildModeAccessError` | failed check child mode checksum | 500 | 2 |
| [`FailedInspectChildMode`](../../../classes/events/errors/childModeErrors/childModeAccessErrors/failedInspectChildMode.py) | `ChildModeAccessError` | failed inspect child mode | 500 | 2 |
| [`InvalidChildModeChecksum`](../../../classes/events/errors/childModeErrors/childModeAccessErrors/invalidChildModeChecksum.py) | `ChildModeAccessError` | invalid child mode checksum | 422 | 3 |

Attributs ajoutés par `InvalidChildModeChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### childModeComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeComparisonError`](../../../classes/events/errors/childModeErrors/childModeComparisonErrors/childModeComparisonError.py) | `ClassComparisonError`, `ChildModeError` | child mode comparison error | 500 | 2 |
| [`FailedCheckChildModeDiff`](../../../classes/events/errors/childModeErrors/childModeComparisonErrors/failedCheckChildModeDiff.py) | `ChildModeComparisonError` | failed check child mode diff | 500 | 2 |
| [`FailedCheckChildModeEquality`](../../../classes/events/errors/childModeErrors/childModeComparisonErrors/failedCheckChildModeEquality.py) | `ChildModeComparisonError` | failed check child mode equality | 500 | 2 |
| [`IncompatibleChildModeComparison`](../../../classes/events/errors/childModeErrors/childModeComparisonErrors/incompatibleChildModeComparison.py) | `ChildModeComparisonError` | incompatible child mode comparison | 422 | 2 |

### childModeLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeLifeCycleError`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/childModeLifeCycleError.py) | `ClassLifeCycleError`, `ChildModeError` | child mode life cycle error | 500 | 2 |
| [`ChildModeExpiredError`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/childModeExpiredError.py) | `ChildModeLifeCycleError` | child mode expired error | 410 | 2 |
| [`FailedCloneChildMode`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/failedCloneChildMode.py) | `ChildModeLifeCycleError` | failed clone child mode | 500 | 2 |
| [`FailedCreateChildMode`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/failedCreateChildMode.py) | `ChildModeLifeCycleError` | failed create child mode | 500 | 2 |
| [`FailedInitializeChildMode`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/failedInitializeChildMode.py) | `ChildModeLifeCycleError` | failed initialize child mode | 500 | 2 |
| [`FailedResetChildModeTimeToLive`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/failedResetChildModeTimeToLive.py) | `ChildModeLifeCycleError` | failed reset child mode time to live | 500 | 2 |
| [`FailedUpdateChildMode`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/failedUpdateChildMode.py) | `ChildModeLifeCycleError` | failed update child mode | 500 | 2 |
| [`FailedUpdateChildModeTimeToLive`](../../../classes/events/errors/childModeErrors/childModeLifeCycleErrors/failedUpdateChildModeTimeToLive.py) | `ChildModeLifeCycleError` | failed update child mode time to live | 500 | 2 |

### childModeMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeMetadataError`](../../../classes/events/errors/childModeErrors/childModeMetadataErrors/childModeMetadataError.py) | `ClassMetadataError`, `ChildModeError` | child mode metadata error | 500 | 2 |
| [`FailedUpdateChildModeDescription`](../../../classes/events/errors/childModeErrors/childModeMetadataErrors/failedUpdateChildModeDescription.py) | `ChildModeMetadataError` | failed update child mode description | 500 | 2 |
| [`FailedUpdateChildModeExtraData`](../../../classes/events/errors/childModeErrors/childModeMetadataErrors/failedUpdateChildModeExtraData.py) | `ChildModeMetadataError` | failed update child mode extra data | 500 | 2 |
| [`FailedUpdateChildModeIdentity`](../../../classes/events/errors/childModeErrors/childModeMetadataErrors/failedUpdateChildModeIdentity.py) | `ChildModeMetadataError` | failed update child mode identity | 500 | 2 |
| [`FailedUpdateChildModeSourceName`](../../../classes/events/errors/childModeErrors/childModeMetadataErrors/failedUpdateChildModeSourceName.py) | `ChildModeMetadataError` | failed update child mode source name | 500 | 2 |

### childModeOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeOperationError`](../../../classes/events/errors/childModeErrors/childModeOperationErrors/childModeOperationError.py) | `ChildModeOperationEvent`, `ChildModeError` | child mode operation error |  | 0 |
| [`ChildModeNotFound`](../../../classes/events/errors/childModeErrors/childModeOperationErrors/childModeNotFound.py) | `ChildModeOperationError` | child mode not found | 404 | 2 |
| [`FailedGiveChildModeTime`](../../../classes/events/errors/childModeErrors/childModeOperationErrors/failedGiveChildModeTime.py) | `ChildModeOperationError` | failed give child mode time | 500 | 2 |

### childModeSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeSerializationError`](../../../classes/events/errors/childModeErrors/childModeSerializationErrors/childModeSerializationError.py) | `ClassSerializationError`, `ChildModeError` | child mode serialization error | 500 | 2 |
| [`FailedDeserializeChildMode`](../../../classes/events/errors/childModeErrors/childModeSerializationErrors/failedDeserializeChildMode.py) | `ChildModeSerializationError` | failed deserialize child mode | 422 | 2 |
| [`FailedSerializeChildMode`](../../../classes/events/errors/childModeErrors/childModeSerializationErrors/failedSerializeChildMode.py) | `ChildModeSerializationError` | failed serialize child mode | 500 | 2 |

### childModeStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeStateError`](../../../classes/events/errors/childModeErrors/childModeStateErrors/childModeStateError.py) | `ClassStateError`, `ChildModeError` | child mode state error |  | 0 |
| [`ChildModeActiveError`](../../../classes/events/errors/childModeErrors/childModeStateErrors/childModeActiveError.py) | `ChildModeStateError` | child mode active error | 409 | 2 |
| [`ChildModeInactiveError`](../../../classes/events/errors/childModeErrors/childModeStateErrors/childModeInactiveError.py) | `ChildModeStateError` | child mode inactive error | 409 | 2 |
| [`ChildModeLockedError`](../../../classes/events/errors/childModeErrors/childModeStateErrors/childModeLockedError.py) | `ChildModeStateError` | child mode locked error | 423 | 2 |
| [`ChildModePriorityError`](../../../classes/events/errors/childModeErrors/childModeStateErrors/childModePriorityError.py) | `ChildModeStateError` | child mode priority error | 403 | 2 |
| [`ChildModeReadOnlyError`](../../../classes/events/errors/childModeErrors/childModeStateErrors/childModeReadOnlyError.py) | `ChildModeStateError` | child mode read only error | 403 | 2 |
| [`ChildModeUnlockedError`](../../../classes/events/errors/childModeErrors/childModeStateErrors/childModeUnlockedError.py) | `ChildModeStateError` | child mode unlocked error | 409 | 2 |
| [`FailedActivateChildMode`](../../../classes/events/errors/childModeErrors/childModeStateErrors/failedActivateChildMode.py) | `ChildModeStateError` | failed activate child mode | 500 | 2 |
| [`FailedChangeChildModePriority`](../../../classes/events/errors/childModeErrors/childModeStateErrors/failedChangeChildModePriority.py) | `ChildModeStateError` | failed change child mode priority | 500 | 2 |
| [`FailedChangeChildModeState`](../../../classes/events/errors/childModeErrors/childModeStateErrors/failedChangeChildModeState.py) | `ChildModeStateError` | failed change child mode state | 500 | 2 |
| [`FailedCheckChildModeConformity`](../../../classes/events/errors/childModeErrors/childModeStateErrors/failedCheckChildModeConformity.py) | `ChildModeStateError` | failed check child mode conformity | 500 | 2 |
| [`FailedDisableChildMode`](../../../classes/events/errors/childModeErrors/childModeStateErrors/failedDisableChildMode.py) | `ChildModeStateError` | failed disable child mode | 500 | 2 |
| [`FailedLockChildMode`](../../../classes/events/errors/childModeErrors/childModeStateErrors/failedLockChildMode.py) | `ChildModeStateError` | failed lock child mode | 500 | 2 |
| [`FailedUnlockChildMode`](../../../classes/events/errors/childModeErrors/childModeStateErrors/failedUnlockChildMode.py) | `ChildModeStateError` | failed unlock child mode | 500 | 2 |

### childModeStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeStorageError`](../../../classes/events/errors/childModeErrors/childModeStorageErrors/childModeStorageError.py) | `ClassStorageError`, `ChildModeError` | child mode storage error | 500 | 2 |
| [`FailedLoadChildMode`](../../../classes/events/errors/childModeErrors/childModeStorageErrors/failedLoadChildMode.py) | `ChildModeStorageError` | failed load child mode | 500 | 2 |
| [`FailedRegisterChildMode`](../../../classes/events/errors/childModeErrors/childModeStorageErrors/failedRegisterChildMode.py) | `ChildModeStorageError` | failed register child mode | 500 | 2 |
| [`FailedSaveChildMode`](../../../classes/events/errors/childModeErrors/childModeStorageErrors/failedSaveChildMode.py) | `ChildModeStorageError` | failed save child mode | 500 | 2 |
| [`FailedUnregisterChildMode`](../../../classes/events/errors/childModeErrors/childModeStorageErrors/failedUnregisterChildMode.py) | `ChildModeStorageError` | failed unregister child mode | 500 | 2 |

### childModeTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ChildModeTagsError`](../../../classes/events/errors/childModeErrors/childModeTagsErrors/childModeTagsError.py) | `ClassTagsError`, `ChildModeError` | child mode tags error | 500 | 2 |
| [`FailedAddChildModeTag`](../../../classes/events/errors/childModeErrors/childModeTagsErrors/failedAddChildModeTag.py) | `ChildModeTagsError` | failed add child mode tag | 500 | 2 |
| [`FailedRemoveChildModeTag`](../../../classes/events/errors/childModeErrors/childModeTagsErrors/failedRemoveChildModeTag.py) | `ChildModeTagsError` | failed remove child mode tag | 500 | 2 |
| [`FailedUpdateChildModeTags`](../../../classes/events/errors/childModeErrors/childModeTagsErrors/failedUpdateChildModeTags.py) | `ChildModeTagsError` | failed update child mode tags | 500 | 2 |
