# Référence : events et erreurs, `elementStorage`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### elementStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageEvent`](../../../classes/events/elementStorageEvents/elementStorageEvent.py) | `ClassEvent` | element storage event |  | 0 |

Attributs ajoutés par `ElementStorageEvent` :

- `targetStorageName` : storageName of the target element storage (str)
- `targetStorageIsOpen` : storageIsOpen of the target element storage (bool)

### elementStorageAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageAccessEvent`](../../../classes/events/elementStorageEvents/elementStorageAccessEvents/elementStorageAccessEvent.py) | `ClassAccessEvent`, `ElementStorageEvent` | element storage access event |  | 0 |
| [`ElementStorageChecksumVerified`](../../../classes/events/elementStorageEvents/elementStorageAccessEvents/elementStorageChecksumVerified.py) | `ElementStorageAccessEvent` | element storage checksum verified |  | 0 |
| [`ElementStorageInspected`](../../../classes/events/elementStorageEvents/elementStorageAccessEvents/elementStorageInspected.py) | `ElementStorageAccessEvent` | element storage inspected |  | 0 |

Attributs ajoutés par `ElementStorageChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### elementStorageComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageComparisonEvent`](../../../classes/events/elementStorageEvents/elementStorageComparisonEvents/elementStorageComparisonEvent.py) | `ClassComparisonEvent`, `ElementStorageEvent` | element storage comparison event |  | 0 |
| [`ElementStorageDiffChecked`](../../../classes/events/elementStorageEvents/elementStorageComparisonEvents/elementStorageDiffChecked.py) | `ElementStorageComparisonEvent` | element storage diff checked |  | 0 |
| [`ElementStorageEqualityChecked`](../../../classes/events/elementStorageEvents/elementStorageComparisonEvents/elementStorageEqualityChecked.py) | `ElementStorageComparisonEvent` | element storage equality checked |  | 0 |

Attributs ajoutés par `ElementStorageDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ElementStorageEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### elementStorageLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageLifeCycleEvent`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ElementStorageEvent` | element storage life cycle event |  | 0 |
| [`ElementStorageCloned`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageCloned.py) | `ElementStorageLifeCycleEvent` | element storage cloned |  | 0 |
| [`ElementStorageCreated`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageCreated.py) | `ElementStorageLifeCycleEvent` | element storage created |  | 0 |
| [`ElementStorageExpired`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageExpired.py) | `ElementStorageLifeCycleEvent` | element storage expired |  | 0 |
| [`ElementStorageInitialized`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageInitialized.py) | `ElementStorageLifeCycleEvent` | element storage initialized |  | 0 |
| [`ElementStorageTimeToLiveUpdated`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageTimeToLiveUpdated.py) | `ElementStorageLifeCycleEvent` | element storage time to live updated |  | 0 |
| [`ElementStorageUpdated`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageUpdated.py) | `ElementStorageLifeCycleEvent` | element storage updated |  | 0 |
| [`ElementStorageTimeToLiveResetted`](../../../classes/events/elementStorageEvents/elementStorageLifeCycleEvents/elementStorageTimeToLiveResetted.py) | `ElementStorageTimeToLiveUpdated` | element storage time to live resetted |  | 0 |

Attributs ajoutés par `ElementStorageCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ElementStorageTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### elementStorageMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageMetadataEvent`](../../../classes/events/elementStorageEvents/elementStorageMetadataEvents/elementStorageMetadataEvent.py) | `ClassMetadataEvent`, `ElementStorageEvent` | element storage metadata event |  | 0 |
| [`ElementStorageDescriptionUpdated`](../../../classes/events/elementStorageEvents/elementStorageMetadataEvents/elementStorageDescriptionUpdated.py) | `ElementStorageMetadataEvent` | element storage description updated |  | 0 |
| [`ElementStorageExtraDataUpdated`](../../../classes/events/elementStorageEvents/elementStorageMetadataEvents/elementStorageExtraDataUpdated.py) | `ElementStorageMetadataEvent` | element storage extra data updated |  | 0 |
| [`ElementStorageIdentityUpdated`](../../../classes/events/elementStorageEvents/elementStorageMetadataEvents/elementStorageIdentityUpdated.py) | `ElementStorageMetadataEvent` | element storage identity updated |  | 0 |
| [`ElementStorageSourceNameUpdated`](../../../classes/events/elementStorageEvents/elementStorageMetadataEvents/elementStorageSourceNameUpdated.py) | `ElementStorageMetadataEvent` | element storage source name updated |  | 0 |

### elementStorageOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageOperationEvent`](../../../classes/events/elementStorageEvents/elementStorageOperationEvents/elementStorageOperationEvent.py) | `ElementStorageEvent` | element storage operation event |  | 0 |
| [`ElementStorageOpened`](../../../classes/events/elementStorageEvents/elementStorageOperationEvents/elementStorageOpened.py) | `ElementStorageOperationEvent` | element storage opened |  | 0 |

Attributs ajoutés par `ElementStorageOperationEvent` :

- `elementStorageAction` : element storage operation performed (str: open, read, write)

### elementStorageSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageSerializationEvent`](../../../classes/events/elementStorageEvents/elementStorageSerializationEvents/elementStorageSerializationEvent.py) | `ClassSerializationEvent`, `ElementStorageEvent` | element storage serialization event |  | 0 |
| [`ElementStorageDeserialized`](../../../classes/events/elementStorageEvents/elementStorageSerializationEvents/elementStorageDeserialized.py) | `ElementStorageSerializationEvent` | element storage deserialized |  | 0 |
| [`ElementStorageSerialized`](../../../classes/events/elementStorageEvents/elementStorageSerializationEvents/elementStorageSerialized.py) | `ElementStorageSerializationEvent` | element storage serialized |  | 0 |

### elementStorageStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageStateEvent`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageStateEvent.py) | `ClassStateEvent`, `ElementStorageEvent` | element storage state event |  | 0 |
| [`ElementStorageModificationDenied`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageModificationDenied.py) | `ElementStorageStateEvent` | element storage modification denied |  | 2 |
| [`ElementStorageStateChanged`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageStateChanged.py) | `ElementStorageStateEvent` | element storage state changed |  | 0 |
| [`ElementStorageActivated`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageActivated.py) | `ElementStorageStateChanged` | element storage activated |  | 0 |
| [`ElementStorageConformityChecked`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageConformityChecked.py) | `ElementStorageStateChanged` | element storage conformity checked |  | 0 |
| [`ElementStorageDisabled`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageDisabled.py) | `ElementStorageStateChanged` | element storage disabled |  | 0 |
| [`ElementStorageLocked`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageLocked.py) | `ElementStorageStateChanged` | element storage locked |  | 0 |
| [`ElementStoragePriorityChanged`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStoragePriorityChanged.py) | `ElementStorageStateChanged` | element storage priority changed |  | 0 |
| [`ElementStorageUnlocked`](../../../classes/events/elementStorageEvents/elementStorageStateEvents/elementStorageUnlocked.py) | `ElementStorageStateChanged` | element storage unlocked |  | 0 |

### elementStorageStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageStorageEvent`](../../../classes/events/elementStorageEvents/elementStorageStorageEvents/elementStorageStorageEvent.py) | `ClassStorageEvent`, `ElementStorageEvent` | element storage storage event |  | 0 |
| [`ElementStorageLoaded`](../../../classes/events/elementStorageEvents/elementStorageStorageEvents/elementStorageLoaded.py) | `ElementStorageStorageEvent` | element storage loaded |  | 0 |
| [`ElementStorageRegistered`](../../../classes/events/elementStorageEvents/elementStorageStorageEvents/elementStorageRegistered.py) | `ElementStorageStorageEvent` | element storage registered |  | 0 |
| [`ElementStorageSaved`](../../../classes/events/elementStorageEvents/elementStorageStorageEvents/elementStorageSaved.py) | `ElementStorageStorageEvent` | element storage saved |  | 0 |
| [`ElementStorageUnregistered`](../../../classes/events/elementStorageEvents/elementStorageStorageEvents/elementStorageUnregistered.py) | `ElementStorageStorageEvent` | element storage unregistered |  | 0 |

### elementStorageTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageTagsEvent`](../../../classes/events/elementStorageEvents/elementStorageTagsEvents/elementStorageTagsEvent.py) | `ClassTagsEvent`, `ElementStorageEvent` | element storage tags event |  | 0 |
| [`ElementStorageTagAdded`](../../../classes/events/elementStorageEvents/elementStorageTagsEvents/elementStorageTagAdded.py) | `ElementStorageTagsEvent` | element storage tag added |  | 0 |
| [`ElementStorageTagRemoved`](../../../classes/events/elementStorageEvents/elementStorageTagsEvents/elementStorageTagRemoved.py) | `ElementStorageTagsEvent` | element storage tag removed |  | 0 |
| [`ElementStorageTagsUpdated`](../../../classes/events/elementStorageEvents/elementStorageTagsEvents/elementStorageTagsUpdated.py) | `ElementStorageTagsEvent` | element storage tags updated |  | 0 |

## Erreurs

### elementStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageError`](../../../classes/events/errors/elementStorageErrors/elementStorageError.py) | `ElementStorageEvent`, `ClassError` | element storage error |  | 0 |
| [`ElementStorageAttributeNotConform`](../../../classes/events/errors/elementStorageErrors/elementStorageAttributeNotConform.py) | `ClassAttributeNotConform`, `ElementStorageError` | element storage attribute not conform | 422 | 2 |
| [`ElementStorageNotConform`](../../../classes/events/errors/elementStorageErrors/elementStorageNotConform.py) | `ClassNotConform`, `ElementStorageError` | element storage not conform | 422 | 3 |

### elementStorageAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageAccessError`](../../../classes/events/errors/elementStorageErrors/elementStorageAccessErrors/elementStorageAccessError.py) | `ClassAccessError`, `ElementStorageError` | element storage access error | 403 | 2 |
| [`ElementStorageAccessDenied`](../../../classes/events/errors/elementStorageErrors/elementStorageAccessErrors/elementStorageAccessDenied.py) | `ElementStorageAccessError` | element storage access denied | 403 | 3 |
| [`FailedCheckElementStorageChecksum`](../../../classes/events/errors/elementStorageErrors/elementStorageAccessErrors/failedCheckElementStorageChecksum.py) | `ElementStorageAccessError` | failed check element storage checksum | 500 | 2 |
| [`FailedInspectElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageAccessErrors/failedInspectElementStorage.py) | `ElementStorageAccessError` | failed inspect element storage | 500 | 2 |
| [`InvalidElementStorageChecksum`](../../../classes/events/errors/elementStorageErrors/elementStorageAccessErrors/invalidElementStorageChecksum.py) | `ElementStorageAccessError` | invalid element storage checksum | 422 | 3 |

Attributs ajoutés par `InvalidElementStorageChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### elementStorageComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageComparisonError`](../../../classes/events/errors/elementStorageErrors/elementStorageComparisonErrors/elementStorageComparisonError.py) | `ClassComparisonError`, `ElementStorageError` | element storage comparison error | 500 | 2 |
| [`FailedCheckElementStorageDiff`](../../../classes/events/errors/elementStorageErrors/elementStorageComparisonErrors/failedCheckElementStorageDiff.py) | `ElementStorageComparisonError` | failed check element storage diff | 500 | 2 |
| [`FailedCheckElementStorageEquality`](../../../classes/events/errors/elementStorageErrors/elementStorageComparisonErrors/failedCheckElementStorageEquality.py) | `ElementStorageComparisonError` | failed check element storage equality | 500 | 2 |
| [`IncompatibleElementStorageComparison`](../../../classes/events/errors/elementStorageErrors/elementStorageComparisonErrors/incompatibleElementStorageComparison.py) | `ElementStorageComparisonError` | incompatible element storage comparison | 422 | 2 |

### elementStorageLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageLifeCycleError`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/elementStorageLifeCycleError.py) | `ClassLifeCycleError`, `ElementStorageError` | element storage life cycle error | 500 | 2 |
| [`ElementStorageExpiredError`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/elementStorageExpiredError.py) | `ElementStorageLifeCycleError` | element storage expired error | 410 | 2 |
| [`FailedCloneElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/failedCloneElementStorage.py) | `ElementStorageLifeCycleError` | failed clone element storage | 500 | 2 |
| [`FailedCreateElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/failedCreateElementStorage.py) | `ElementStorageLifeCycleError` | failed create element storage | 500 | 2 |
| [`FailedInitializeElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/failedInitializeElementStorage.py) | `ElementStorageLifeCycleError` | failed initialize element storage | 500 | 2 |
| [`FailedResetElementStorageTimeToLive`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/failedResetElementStorageTimeToLive.py) | `ElementStorageLifeCycleError` | failed reset element storage time to live | 500 | 2 |
| [`FailedUpdateElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/failedUpdateElementStorage.py) | `ElementStorageLifeCycleError` | failed update element storage | 500 | 2 |
| [`FailedUpdateElementStorageTimeToLive`](../../../classes/events/errors/elementStorageErrors/elementStorageLifeCycleErrors/failedUpdateElementStorageTimeToLive.py) | `ElementStorageLifeCycleError` | failed update element storage time to live | 500 | 2 |

### elementStorageMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageMetadataError`](../../../classes/events/errors/elementStorageErrors/elementStorageMetadataErrors/elementStorageMetadataError.py) | `ClassMetadataError`, `ElementStorageError` | element storage metadata error | 500 | 2 |
| [`FailedUpdateElementStorageDescription`](../../../classes/events/errors/elementStorageErrors/elementStorageMetadataErrors/failedUpdateElementStorageDescription.py) | `ElementStorageMetadataError` | failed update element storage description | 500 | 2 |
| [`FailedUpdateElementStorageExtraData`](../../../classes/events/errors/elementStorageErrors/elementStorageMetadataErrors/failedUpdateElementStorageExtraData.py) | `ElementStorageMetadataError` | failed update element storage extra data | 500 | 2 |
| [`FailedUpdateElementStorageIdentity`](../../../classes/events/errors/elementStorageErrors/elementStorageMetadataErrors/failedUpdateElementStorageIdentity.py) | `ElementStorageMetadataError` | failed update element storage identity | 500 | 2 |
| [`FailedUpdateElementStorageSourceName`](../../../classes/events/errors/elementStorageErrors/elementStorageMetadataErrors/failedUpdateElementStorageSourceName.py) | `ElementStorageMetadataError` | failed update element storage source name | 500 | 2 |

### elementStorageOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageOperationError`](../../../classes/events/errors/elementStorageErrors/elementStorageOperationErrors/elementStorageOperationError.py) | `ElementStorageOperationEvent`, `ElementStorageError` | element storage operation error |  | 0 |
| [`FailedOpenElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageOperationErrors/failedOpenElementStorage.py) | `ElementStorageOperationError` | failed open element storage | 500 | 2 |
| [`FailedReadElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageOperationErrors/failedReadElementStorage.py) | `ElementStorageOperationError` | failed read element storage | 500 | 2 |
| [`FailedWriteElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageOperationErrors/failedWriteElementStorage.py) | `ElementStorageOperationError` | failed write element storage | 500 | 2 |

### elementStorageSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageSerializationError`](../../../classes/events/errors/elementStorageErrors/elementStorageSerializationErrors/elementStorageSerializationError.py) | `ClassSerializationError`, `ElementStorageError` | element storage serialization error | 500 | 2 |
| [`FailedDeserializeElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageSerializationErrors/failedDeserializeElementStorage.py) | `ElementStorageSerializationError` | failed deserialize element storage | 422 | 2 |
| [`FailedSerializeElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageSerializationErrors/failedSerializeElementStorage.py) | `ElementStorageSerializationError` | failed serialize element storage | 500 | 2 |

### elementStorageStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageStateError`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/elementStorageStateError.py) | `ClassStateError`, `ElementStorageError` | element storage state error |  | 0 |
| [`ElementStorageActiveError`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/elementStorageActiveError.py) | `ElementStorageStateError` | element storage active error | 409 | 2 |
| [`ElementStorageInactiveError`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/elementStorageInactiveError.py) | `ElementStorageStateError` | element storage inactive error | 409 | 2 |
| [`ElementStorageLockedError`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/elementStorageLockedError.py) | `ElementStorageStateError` | element storage locked error | 423 | 2 |
| [`ElementStoragePriorityError`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/elementStoragePriorityError.py) | `ElementStorageStateError` | element storage priority error | 403 | 2 |
| [`ElementStorageReadOnlyError`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/elementStorageReadOnlyError.py) | `ElementStorageStateError` | element storage read only error | 403 | 2 |
| [`ElementStorageUnlockedError`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/elementStorageUnlockedError.py) | `ElementStorageStateError` | element storage unlocked error | 409 | 2 |
| [`FailedActivateElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/failedActivateElementStorage.py) | `ElementStorageStateError` | failed activate element storage | 500 | 2 |
| [`FailedChangeElementStoragePriority`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/failedChangeElementStoragePriority.py) | `ElementStorageStateError` | failed change element storage priority | 500 | 2 |
| [`FailedChangeElementStorageState`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/failedChangeElementStorageState.py) | `ElementStorageStateError` | failed change element storage state | 500 | 2 |
| [`FailedCheckElementStorageConformity`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/failedCheckElementStorageConformity.py) | `ElementStorageStateError` | failed check element storage conformity | 500 | 2 |
| [`FailedDisableElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/failedDisableElementStorage.py) | `ElementStorageStateError` | failed disable element storage | 500 | 2 |
| [`FailedLockElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/failedLockElementStorage.py) | `ElementStorageStateError` | failed lock element storage | 500 | 2 |
| [`FailedUnlockElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStateErrors/failedUnlockElementStorage.py) | `ElementStorageStateError` | failed unlock element storage | 500 | 2 |

### elementStorageStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageStorageError`](../../../classes/events/errors/elementStorageErrors/elementStorageStorageErrors/elementStorageStorageError.py) | `ClassStorageError`, `ElementStorageError` | element storage storage error | 500 | 2 |
| [`FailedLoadElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStorageErrors/failedLoadElementStorage.py) | `ElementStorageStorageError` | failed load element storage | 500 | 2 |
| [`FailedRegisterElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStorageErrors/failedRegisterElementStorage.py) | `ElementStorageStorageError` | failed register element storage | 500 | 2 |
| [`FailedSaveElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStorageErrors/failedSaveElementStorage.py) | `ElementStorageStorageError` | failed save element storage | 500 | 2 |
| [`FailedUnregisterElementStorage`](../../../classes/events/errors/elementStorageErrors/elementStorageStorageErrors/failedUnregisterElementStorage.py) | `ElementStorageStorageError` | failed unregister element storage | 500 | 2 |

### elementStorageTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementStorageTagsError`](../../../classes/events/errors/elementStorageErrors/elementStorageTagsErrors/elementStorageTagsError.py) | `ClassTagsError`, `ElementStorageError` | element storage tags error | 500 | 2 |
| [`FailedAddElementStorageTag`](../../../classes/events/errors/elementStorageErrors/elementStorageTagsErrors/failedAddElementStorageTag.py) | `ElementStorageTagsError` | failed add element storage tag | 500 | 2 |
| [`FailedRemoveElementStorageTag`](../../../classes/events/errors/elementStorageErrors/elementStorageTagsErrors/failedRemoveElementStorageTag.py) | `ElementStorageTagsError` | failed remove element storage tag | 500 | 2 |
| [`FailedUpdateElementStorageTags`](../../../classes/events/errors/elementStorageErrors/elementStorageTagsErrors/failedUpdateElementStorageTags.py) | `ElementStorageTagsError` | failed update element storage tags | 500 | 2 |
