# Référence : events et erreurs, `place`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### placeEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceEvent`](../../../classes/events/placeEvents/placeEvent.py) | `ClassEvent` | place event |  | 0 |

Attributs ajoutés par `PlaceEvent` :

- `targetPlaceName` : placeName of the target place (str)
- `targetPlaceType` : placeType of the target place (str)

### placeAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceAccessEvent`](../../../classes/events/placeEvents/placeAccessEvents/placeAccessEvent.py) | `ClassAccessEvent`, `PlaceEvent` | place access event |  | 0 |
| [`PlaceChecksumVerified`](../../../classes/events/placeEvents/placeAccessEvents/placeChecksumVerified.py) | `PlaceAccessEvent` | place checksum verified |  | 0 |
| [`PlaceInspected`](../../../classes/events/placeEvents/placeAccessEvents/placeInspected.py) | `PlaceAccessEvent` | place inspected |  | 0 |

Attributs ajoutés par `PlaceChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### placeComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceComparisonEvent`](../../../classes/events/placeEvents/placeComparisonEvents/placeComparisonEvent.py) | `ClassComparisonEvent`, `PlaceEvent` | place comparison event |  | 0 |
| [`PlaceDiffChecked`](../../../classes/events/placeEvents/placeComparisonEvents/placeDiffChecked.py) | `PlaceComparisonEvent` | place diff checked |  | 0 |
| [`PlaceEqualityChecked`](../../../classes/events/placeEvents/placeComparisonEvents/placeEqualityChecked.py) | `PlaceComparisonEvent` | place equality checked |  | 0 |

Attributs ajoutés par `PlaceDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `PlaceEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### placeLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceLifeCycleEvent`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeLifeCycleEvent.py) | `ClassLifeCycleEvent`, `PlaceEvent` | place life cycle event |  | 0 |
| [`PlaceCloned`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeCloned.py) | `PlaceLifeCycleEvent` | place cloned |  | 0 |
| [`PlaceCreated`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeCreated.py) | `PlaceLifeCycleEvent` | place created |  | 0 |
| [`PlaceExpired`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeExpired.py) | `PlaceLifeCycleEvent` | place expired |  | 0 |
| [`PlaceInitialized`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeInitialized.py) | `PlaceLifeCycleEvent` | place initialized |  | 0 |
| [`PlaceTimeToLiveUpdated`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeTimeToLiveUpdated.py) | `PlaceLifeCycleEvent` | place time to live updated |  | 0 |
| [`PlaceUpdated`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeUpdated.py) | `PlaceLifeCycleEvent` | place updated |  | 0 |
| [`PlaceTimeToLiveResetted`](../../../classes/events/placeEvents/placeLifeCycleEvents/placeTimeToLiveResetted.py) | `PlaceTimeToLiveUpdated` | place time to live resetted |  | 0 |

Attributs ajoutés par `PlaceCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `PlaceTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### placeMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMetadataEvent`](../../../classes/events/placeEvents/placeMetadataEvents/placeMetadataEvent.py) | `ClassMetadataEvent`, `PlaceEvent` | place metadata event |  | 0 |
| [`PlaceDescriptionUpdated`](../../../classes/events/placeEvents/placeMetadataEvents/placeDescriptionUpdated.py) | `PlaceMetadataEvent` | place description updated |  | 0 |
| [`PlaceExtraDataUpdated`](../../../classes/events/placeEvents/placeMetadataEvents/placeExtraDataUpdated.py) | `PlaceMetadataEvent` | place extra data updated |  | 0 |
| [`PlaceIdentityUpdated`](../../../classes/events/placeEvents/placeMetadataEvents/placeIdentityUpdated.py) | `PlaceMetadataEvent` | place identity updated |  | 0 |
| [`PlaceSourceNameUpdated`](../../../classes/events/placeEvents/placeMetadataEvents/placeSourceNameUpdated.py) | `PlaceMetadataEvent` | place source name updated |  | 0 |

### placeOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceOperationEvent`](../../../classes/events/placeEvents/placeOperationEvents/placeOperationEvent.py) | `PlaceEvent` | place operation event |  | 0 |
| [`PlaceDetectionEnded`](../../../classes/events/placeEvents/placeOperationEvents/placeDetectionEnded.py) | `PlaceOperationEvent` | place detection ended |  | 0 |
| [`PlaceDetectionLost`](../../../classes/events/placeEvents/placeOperationEvents/placeDetectionLost.py) | `PlaceOperationEvent` | place detection lost |  | 0 |
| [`PlaceDetectionStarted`](../../../classes/events/placeEvents/placeOperationEvents/placeDetectionStarted.py) | `PlaceOperationEvent` | place detection started |  | 0 |
| [`PlaceDimensionsChanged`](../../../classes/events/placeEvents/placeOperationEvents/placeDimensionsChanged.py) | `PlaceOperationEvent` | place dimensions changed |  | 0 |
| [`PlaceFilesChanged`](../../../classes/events/placeEvents/placeOperationEvents/placeFilesChanged.py) | `PlaceOperationEvent` | place files changed |  | 0 |
| [`PlaceMeasureChanged`](../../../classes/events/placeEvents/placeOperationEvents/placeMeasureChanged.py) | `PlaceOperationEvent` | place measure changed |  | 0 |
| [`PlaceMeasureLost`](../../../classes/events/placeEvents/placeOperationEvents/placeMeasureLost.py) | `PlaceOperationEvent` | place measure lost |  | 0 |
| [`PlaceRenamed`](../../../classes/events/placeEvents/placeOperationEvents/placeRenamed.py) | `PlaceOperationEvent` | place renamed |  | 0 |
| [`PlaceTypeChanged`](../../../classes/events/placeEvents/placeOperationEvents/placeTypeChanged.py) | `PlaceOperationEvent` | place type changed |  | 0 |

Attributs ajoutés par `PlaceOperationEvent` :

- `placeAction` : place operation performed (str: rename, changeType, changeDimensions)
- `placeAttributeName` : name of the attribute of the place concerned by the operation (str("": no attribute))
- `placeOldValue` : text of the value of the attribute before the operation (str)
- `placeNewValue` : text of the value of the attribute after the operation (str)

### placeSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceSerializationEvent`](../../../classes/events/placeEvents/placeSerializationEvents/placeSerializationEvent.py) | `ClassSerializationEvent`, `PlaceEvent` | place serialization event |  | 0 |
| [`PlaceDeserialized`](../../../classes/events/placeEvents/placeSerializationEvents/placeDeserialized.py) | `PlaceSerializationEvent` | place deserialized |  | 0 |
| [`PlaceSerialized`](../../../classes/events/placeEvents/placeSerializationEvents/placeSerialized.py) | `PlaceSerializationEvent` | place serialized |  | 0 |

### placeStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceStateEvent`](../../../classes/events/placeEvents/placeStateEvents/placeStateEvent.py) | `ClassStateEvent`, `PlaceEvent` | place state event |  | 0 |
| [`PlaceDiscovered`](../../../classes/events/placeEvents/placeStateEvents/placeDiscovered.py) | `PlaceStateEvent` | place discovered |  | 0 |
| [`PlaceLost`](../../../classes/events/placeEvents/placeStateEvents/placeLost.py) | `PlaceStateEvent` | place lost |  | 0 |
| [`PlaceModificationDenied`](../../../classes/events/placeEvents/placeStateEvents/placeModificationDenied.py) | `PlaceStateEvent` | place modification denied |  | 2 |
| [`PlaceReachable`](../../../classes/events/placeEvents/placeStateEvents/placeReachable.py) | `PlaceStateEvent` | place reachable |  | 0 |
| [`PlaceResponseNormalized`](../../../classes/events/placeEvents/placeStateEvents/placeResponseNormalized.py) | `PlaceStateEvent` | place response normalized |  | 0 |
| [`PlaceSlow`](../../../classes/events/placeEvents/placeStateEvents/placeSlow.py) | `PlaceStateEvent` | place slow |  | 2 |
| [`PlaceStateChanged`](../../../classes/events/placeEvents/placeStateEvents/placeStateChanged.py) | `PlaceStateEvent` | place state changed |  | 0 |
| [`PlaceUnreachable`](../../../classes/events/placeEvents/placeStateEvents/placeUnreachable.py) | `PlaceStateEvent` | place unreachable |  | 2 |
| [`PlaceActivated`](../../../classes/events/placeEvents/placeStateEvents/placeActivated.py) | `PlaceStateChanged` | place activated |  | 0 |
| [`PlaceConformityChecked`](../../../classes/events/placeEvents/placeStateEvents/placeConformityChecked.py) | `PlaceStateChanged` | place conformity checked |  | 0 |
| [`PlaceDisabled`](../../../classes/events/placeEvents/placeStateEvents/placeDisabled.py) | `PlaceStateChanged` | place disabled |  | 0 |
| [`PlaceLocked`](../../../classes/events/placeEvents/placeStateEvents/placeLocked.py) | `PlaceStateChanged` | place locked |  | 0 |
| [`PlacePriorityChanged`](../../../classes/events/placeEvents/placeStateEvents/placePriorityChanged.py) | `PlaceStateChanged` | place priority changed |  | 0 |
| [`PlaceUnlocked`](../../../classes/events/placeEvents/placeStateEvents/placeUnlocked.py) | `PlaceStateChanged` | place unlocked |  | 0 |

### placeStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceStorageEvent`](../../../classes/events/placeEvents/placeStorageEvents/placeStorageEvent.py) | `ClassStorageEvent`, `PlaceEvent` | place storage event |  | 0 |
| [`PlaceLoaded`](../../../classes/events/placeEvents/placeStorageEvents/placeLoaded.py) | `PlaceStorageEvent` | place loaded |  | 0 |
| [`PlaceRegistered`](../../../classes/events/placeEvents/placeStorageEvents/placeRegistered.py) | `PlaceStorageEvent` | place registered |  | 0 |
| [`PlaceSaved`](../../../classes/events/placeEvents/placeStorageEvents/placeSaved.py) | `PlaceStorageEvent` | place saved |  | 0 |
| [`PlaceUnregistered`](../../../classes/events/placeEvents/placeStorageEvents/placeUnregistered.py) | `PlaceStorageEvent` | place unregistered |  | 0 |

### placeTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceTagsEvent`](../../../classes/events/placeEvents/placeTagsEvents/placeTagsEvent.py) | `ClassTagsEvent`, `PlaceEvent` | place tags event |  | 0 |
| [`PlaceTagAdded`](../../../classes/events/placeEvents/placeTagsEvents/placeTagAdded.py) | `PlaceTagsEvent` | place tag added |  | 0 |
| [`PlaceTagRemoved`](../../../classes/events/placeEvents/placeTagsEvents/placeTagRemoved.py) | `PlaceTagsEvent` | place tag removed |  | 0 |
| [`PlaceTagsUpdated`](../../../classes/events/placeEvents/placeTagsEvents/placeTagsUpdated.py) | `PlaceTagsEvent` | place tags updated |  | 0 |

## Erreurs

### placeErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceError`](../../../classes/events/errors/placeErrors/placeError.py) | `PlaceEvent`, `ClassError` | place error |  | 0 |
| [`PlaceAttributeNotConform`](../../../classes/events/errors/placeErrors/placeAttributeNotConform.py) | `ClassAttributeNotConform`, `PlaceError` | place attribute not conform | 422 | 2 |
| [`PlaceNotConform`](../../../classes/events/errors/placeErrors/placeNotConform.py) | `ClassNotConform`, `PlaceError` | place not conform | 422 | 3 |

### placeAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceAccessError`](../../../classes/events/errors/placeErrors/placeAccessErrors/placeAccessError.py) | `ClassAccessError`, `PlaceError` | place access error | 403 | 2 |
| [`FailedCheckPlaceChecksum`](../../../classes/events/errors/placeErrors/placeAccessErrors/failedCheckPlaceChecksum.py) | `PlaceAccessError` | failed check place checksum | 500 | 2 |
| [`FailedInspectPlace`](../../../classes/events/errors/placeErrors/placeAccessErrors/failedInspectPlace.py) | `PlaceAccessError` | failed inspect place | 500 | 2 |
| [`InvalidPlaceChecksum`](../../../classes/events/errors/placeErrors/placeAccessErrors/invalidPlaceChecksum.py) | `PlaceAccessError` | invalid place checksum | 422 | 3 |
| [`PlaceAccessDenied`](../../../classes/events/errors/placeErrors/placeAccessErrors/placeAccessDenied.py) | `PlaceAccessError` | place access denied | 403 | 3 |

Attributs ajoutés par `InvalidPlaceChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### placeComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceComparisonError`](../../../classes/events/errors/placeErrors/placeComparisonErrors/placeComparisonError.py) | `ClassComparisonError`, `PlaceError` | place comparison error | 500 | 2 |
| [`FailedCheckPlaceDiff`](../../../classes/events/errors/placeErrors/placeComparisonErrors/failedCheckPlaceDiff.py) | `PlaceComparisonError` | failed check place diff | 500 | 2 |
| [`FailedCheckPlaceEquality`](../../../classes/events/errors/placeErrors/placeComparisonErrors/failedCheckPlaceEquality.py) | `PlaceComparisonError` | failed check place equality | 500 | 2 |
| [`IncompatiblePlaceComparison`](../../../classes/events/errors/placeErrors/placeComparisonErrors/incompatiblePlaceComparison.py) | `PlaceComparisonError` | incompatible place comparison | 422 | 2 |

### placeLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceLifeCycleError`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/placeLifeCycleError.py) | `ClassLifeCycleError`, `PlaceError` | place life cycle error | 500 | 2 |
| [`FailedClonePlace`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/failedClonePlace.py) | `PlaceLifeCycleError` | failed clone place | 500 | 2 |
| [`FailedCreatePlace`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/failedCreatePlace.py) | `PlaceLifeCycleError` | failed create place | 500 | 2 |
| [`FailedInitializePlace`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/failedInitializePlace.py) | `PlaceLifeCycleError` | failed initialize place | 500 | 2 |
| [`FailedResetPlaceTimeToLive`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/failedResetPlaceTimeToLive.py) | `PlaceLifeCycleError` | failed reset place time to live | 500 | 2 |
| [`FailedUpdatePlace`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/failedUpdatePlace.py) | `PlaceLifeCycleError` | failed update place | 500 | 2 |
| [`FailedUpdatePlaceTimeToLive`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/failedUpdatePlaceTimeToLive.py) | `PlaceLifeCycleError` | failed update place time to live | 500 | 2 |
| [`PlaceExpiredError`](../../../classes/events/errors/placeErrors/placeLifeCycleErrors/placeExpiredError.py) | `PlaceLifeCycleError` | place expired error | 410 | 2 |

### placeMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMetadataError`](../../../classes/events/errors/placeErrors/placeMetadataErrors/placeMetadataError.py) | `ClassMetadataError`, `PlaceError` | place metadata error | 500 | 2 |
| [`FailedUpdatePlaceDescription`](../../../classes/events/errors/placeErrors/placeMetadataErrors/failedUpdatePlaceDescription.py) | `PlaceMetadataError` | failed update place description | 500 | 2 |
| [`FailedUpdatePlaceExtraData`](../../../classes/events/errors/placeErrors/placeMetadataErrors/failedUpdatePlaceExtraData.py) | `PlaceMetadataError` | failed update place extra data | 500 | 2 |
| [`FailedUpdatePlaceIdentity`](../../../classes/events/errors/placeErrors/placeMetadataErrors/failedUpdatePlaceIdentity.py) | `PlaceMetadataError` | failed update place identity | 500 | 2 |
| [`FailedUpdatePlaceSourceName`](../../../classes/events/errors/placeErrors/placeMetadataErrors/failedUpdatePlaceSourceName.py) | `PlaceMetadataError` | failed update place source name | 500 | 2 |

### placeOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceOperationError`](../../../classes/events/errors/placeErrors/placeOperationErrors/placeOperationError.py) | `PlaceOperationEvent`, `PlaceError` | place operation error |  | 0 |
| [`FailedChangePlaceDimensions`](../../../classes/events/errors/placeErrors/placeOperationErrors/failedChangePlaceDimensions.py) | `PlaceOperationError` | failed change place dimensions | 500 | 2 |
| [`FailedChangePlaceFiles`](../../../classes/events/errors/placeErrors/placeOperationErrors/failedChangePlaceFiles.py) | `PlaceOperationError` | failed change place files | 500 | 2 |
| [`FailedChangePlaceType`](../../../classes/events/errors/placeErrors/placeOperationErrors/failedChangePlaceType.py) | `PlaceOperationError` | failed change place type | 500 | 2 |
| [`FailedRenamePlace`](../../../classes/events/errors/placeErrors/placeOperationErrors/failedRenamePlace.py) | `PlaceOperationError` | failed rename place | 500 | 2 |
| [`PlaceNotFound`](../../../classes/events/errors/placeErrors/placeOperationErrors/placeNotFound.py) | `PlaceOperationError` | place not found | 404 | 2 |

### placeSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceSerializationError`](../../../classes/events/errors/placeErrors/placeSerializationErrors/placeSerializationError.py) | `ClassSerializationError`, `PlaceError` | place serialization error | 500 | 2 |
| [`FailedDeserializePlace`](../../../classes/events/errors/placeErrors/placeSerializationErrors/failedDeserializePlace.py) | `PlaceSerializationError` | failed deserialize place | 422 | 2 |
| [`FailedSerializePlace`](../../../classes/events/errors/placeErrors/placeSerializationErrors/failedSerializePlace.py) | `PlaceSerializationError` | failed serialize place | 500 | 2 |

### placeStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceStateError`](../../../classes/events/errors/placeErrors/placeStateErrors/placeStateError.py) | `ClassStateError`, `PlaceError` | place state error |  | 0 |
| [`FailedActivatePlace`](../../../classes/events/errors/placeErrors/placeStateErrors/failedActivatePlace.py) | `PlaceStateError` | failed activate place | 500 | 2 |
| [`FailedChangePlacePriority`](../../../classes/events/errors/placeErrors/placeStateErrors/failedChangePlacePriority.py) | `PlaceStateError` | failed change place priority | 500 | 2 |
| [`FailedChangePlaceState`](../../../classes/events/errors/placeErrors/placeStateErrors/failedChangePlaceState.py) | `PlaceStateError` | failed change place state | 500 | 2 |
| [`FailedCheckPlaceConformity`](../../../classes/events/errors/placeErrors/placeStateErrors/failedCheckPlaceConformity.py) | `PlaceStateError` | failed check place conformity | 500 | 2 |
| [`FailedDisablePlace`](../../../classes/events/errors/placeErrors/placeStateErrors/failedDisablePlace.py) | `PlaceStateError` | failed disable place | 500 | 2 |
| [`FailedLockPlace`](../../../classes/events/errors/placeErrors/placeStateErrors/failedLockPlace.py) | `PlaceStateError` | failed lock place | 500 | 2 |
| [`FailedUnlockPlace`](../../../classes/events/errors/placeErrors/placeStateErrors/failedUnlockPlace.py) | `PlaceStateError` | failed unlock place | 500 | 2 |
| [`PlaceActiveError`](../../../classes/events/errors/placeErrors/placeStateErrors/placeActiveError.py) | `PlaceStateError` | place active error | 409 | 2 |
| [`PlaceInactiveError`](../../../classes/events/errors/placeErrors/placeStateErrors/placeInactiveError.py) | `PlaceStateError` | place inactive error | 409 | 2 |
| [`PlaceLockedError`](../../../classes/events/errors/placeErrors/placeStateErrors/placeLockedError.py) | `PlaceStateError` | place locked error | 423 | 2 |
| [`PlacePriorityError`](../../../classes/events/errors/placeErrors/placeStateErrors/placePriorityError.py) | `PlaceStateError` | place priority error | 403 | 2 |
| [`PlaceReadOnlyError`](../../../classes/events/errors/placeErrors/placeStateErrors/placeReadOnlyError.py) | `PlaceStateError` | place read only error | 403 | 2 |
| [`PlaceUnlockedError`](../../../classes/events/errors/placeErrors/placeStateErrors/placeUnlockedError.py) | `PlaceStateError` | place unlocked error | 409 | 2 |

### placeStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceStorageError`](../../../classes/events/errors/placeErrors/placeStorageErrors/placeStorageError.py) | `ClassStorageError`, `PlaceError` | place storage error | 500 | 2 |
| [`FailedLoadPlace`](../../../classes/events/errors/placeErrors/placeStorageErrors/failedLoadPlace.py) | `PlaceStorageError` | failed load place | 500 | 2 |
| [`FailedRegisterPlace`](../../../classes/events/errors/placeErrors/placeStorageErrors/failedRegisterPlace.py) | `PlaceStorageError` | failed register place | 500 | 2 |
| [`FailedSavePlace`](../../../classes/events/errors/placeErrors/placeStorageErrors/failedSavePlace.py) | `PlaceStorageError` | failed save place | 500 | 2 |
| [`FailedUnregisterPlace`](../../../classes/events/errors/placeErrors/placeStorageErrors/failedUnregisterPlace.py) | `PlaceStorageError` | failed unregister place | 500 | 2 |

### placeTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceTagsError`](../../../classes/events/errors/placeErrors/placeTagsErrors/placeTagsError.py) | `ClassTagsError`, `PlaceError` | place tags error | 500 | 2 |
| [`FailedAddPlaceTag`](../../../classes/events/errors/placeErrors/placeTagsErrors/failedAddPlaceTag.py) | `PlaceTagsError` | failed add place tag | 500 | 2 |
| [`FailedRemovePlaceTag`](../../../classes/events/errors/placeErrors/placeTagsErrors/failedRemovePlaceTag.py) | `PlaceTagsError` | failed remove place tag | 500 | 2 |
| [`FailedUpdatePlaceTags`](../../../classes/events/errors/placeErrors/placeTagsErrors/failedUpdatePlaceTags.py) | `PlaceTagsError` | failed update place tags | 500 | 2 |
