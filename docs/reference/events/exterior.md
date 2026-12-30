# Référence : events et erreurs, `exterior`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### exteriorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorEvent.py) | `PlaceEvent` | exterior event |  | 0 |

### exteriorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorAccessEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorAccessEvents/exteriorAccessEvent.py) | `PlaceAccessEvent`, `ExteriorEvent` | exterior access event |  | 0 |
| [`ExteriorChecksumVerified`](../../../classes/events/placeEvents/exteriorEvents/exteriorAccessEvents/exteriorChecksumVerified.py) | `PlaceChecksumVerified`, `ExteriorAccessEvent` | exterior checksum verified |  | 0 |
| [`ExteriorInspected`](../../../classes/events/placeEvents/exteriorEvents/exteriorAccessEvents/exteriorInspected.py) | `PlaceInspected`, `ExteriorAccessEvent` | exterior inspected |  | 0 |

### exteriorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorComparisonEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorComparisonEvents/exteriorComparisonEvent.py) | `PlaceComparisonEvent`, `ExteriorEvent` | exterior comparison event |  | 0 |
| [`ExteriorDiffChecked`](../../../classes/events/placeEvents/exteriorEvents/exteriorComparisonEvents/exteriorDiffChecked.py) | `PlaceDiffChecked`, `ExteriorComparisonEvent` | exterior diff checked |  | 0 |
| [`ExteriorEqualityChecked`](../../../classes/events/placeEvents/exteriorEvents/exteriorComparisonEvents/exteriorEqualityChecked.py) | `PlaceEqualityChecked`, `ExteriorComparisonEvent` | exterior equality checked |  | 0 |

### exteriorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorLifeCycleEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorLifeCycleEvent.py) | `PlaceLifeCycleEvent`, `ExteriorEvent` | exterior life cycle event |  | 0 |
| [`ExteriorCloned`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorCloned.py) | `PlaceCloned`, `ExteriorLifeCycleEvent` | exterior cloned |  | 0 |
| [`ExteriorCreated`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorCreated.py) | `PlaceCreated`, `ExteriorLifeCycleEvent` | exterior created |  | 0 |
| [`ExteriorExpired`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorExpired.py) | `PlaceExpired`, `ExteriorLifeCycleEvent` | exterior expired |  | 0 |
| [`ExteriorInitialized`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorInitialized.py) | `PlaceInitialized`, `ExteriorLifeCycleEvent` | exterior initialized |  | 0 |
| [`ExteriorTimeToLiveUpdated`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorTimeToLiveUpdated.py) | `PlaceTimeToLiveUpdated`, `ExteriorLifeCycleEvent` | exterior time to live updated |  | 0 |
| [`ExteriorUpdated`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorUpdated.py) | `PlaceUpdated`, `ExteriorLifeCycleEvent` | exterior updated |  | 0 |
| [`ExteriorTimeToLiveResetted`](../../../classes/events/placeEvents/exteriorEvents/exteriorLifeCycleEvents/exteriorTimeToLiveResetted.py) | `PlaceTimeToLiveResetted`, `ExteriorTimeToLiveUpdated` | exterior time to live resetted |  | 0 |

### exteriorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorMetadataEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorMetadataEvents/exteriorMetadataEvent.py) | `PlaceMetadataEvent`, `ExteriorEvent` | exterior metadata event |  | 0 |
| [`ExteriorDescriptionUpdated`](../../../classes/events/placeEvents/exteriorEvents/exteriorMetadataEvents/exteriorDescriptionUpdated.py) | `PlaceDescriptionUpdated`, `ExteriorMetadataEvent` | exterior description updated |  | 0 |
| [`ExteriorExtraDataUpdated`](../../../classes/events/placeEvents/exteriorEvents/exteriorMetadataEvents/exteriorExtraDataUpdated.py) | `PlaceExtraDataUpdated`, `ExteriorMetadataEvent` | exterior extra data updated |  | 0 |
| [`ExteriorIdentityUpdated`](../../../classes/events/placeEvents/exteriorEvents/exteriorMetadataEvents/exteriorIdentityUpdated.py) | `PlaceIdentityUpdated`, `ExteriorMetadataEvent` | exterior identity updated |  | 0 |
| [`ExteriorSourceNameUpdated`](../../../classes/events/placeEvents/exteriorEvents/exteriorMetadataEvents/exteriorSourceNameUpdated.py) | `PlaceSourceNameUpdated`, `ExteriorMetadataEvent` | exterior source name updated |  | 0 |

### exteriorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorOperationEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorOperationEvents/exteriorOperationEvent.py) | `PlaceOperationEvent`, `ExteriorEvent` | exterior operation event |  | 0 |
| [`ExteriorDimensionsChanged`](../../../classes/events/placeEvents/exteriorEvents/exteriorOperationEvents/exteriorDimensionsChanged.py) | `PlaceDimensionsChanged`, `ExteriorOperationEvent` | exterior dimensions changed |  | 0 |
| [`ExteriorFilesChanged`](../../../classes/events/placeEvents/exteriorEvents/exteriorOperationEvents/exteriorFilesChanged.py) | `PlaceFilesChanged`, `ExteriorOperationEvent` | exterior files changed |  | 0 |
| [`ExteriorRenamed`](../../../classes/events/placeEvents/exteriorEvents/exteriorOperationEvents/exteriorRenamed.py) | `PlaceRenamed`, `ExteriorOperationEvent` | exterior renamed |  | 0 |
| [`ExteriorTypeChanged`](../../../classes/events/placeEvents/exteriorEvents/exteriorOperationEvents/exteriorTypeChanged.py) | `PlaceTypeChanged`, `ExteriorOperationEvent` | exterior type changed |  | 0 |

### exteriorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorSerializationEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorSerializationEvents/exteriorSerializationEvent.py) | `PlaceSerializationEvent`, `ExteriorEvent` | exterior serialization event |  | 0 |
| [`ExteriorDeserialized`](../../../classes/events/placeEvents/exteriorEvents/exteriorSerializationEvents/exteriorDeserialized.py) | `PlaceDeserialized`, `ExteriorSerializationEvent` | exterior deserialized |  | 0 |
| [`ExteriorSerialized`](../../../classes/events/placeEvents/exteriorEvents/exteriorSerializationEvents/exteriorSerialized.py) | `PlaceSerialized`, `ExteriorSerializationEvent` | exterior serialized |  | 0 |

### exteriorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorStateEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorStateEvent.py) | `PlaceStateEvent`, `ExteriorEvent` | exterior state event |  | 0 |
| [`ExteriorModificationDenied`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorModificationDenied.py) | `PlaceModificationDenied`, `ExteriorStateEvent` | exterior modification denied |  | 2 |
| [`ExteriorStateChanged`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorStateChanged.py) | `PlaceStateChanged`, `ExteriorStateEvent` | exterior state changed |  | 0 |
| [`ExteriorActivated`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorActivated.py) | `PlaceActivated`, `ExteriorStateChanged` | exterior activated |  | 0 |
| [`ExteriorConformityChecked`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorConformityChecked.py) | `PlaceConformityChecked`, `ExteriorStateChanged` | exterior conformity checked |  | 0 |
| [`ExteriorDisabled`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorDisabled.py) | `PlaceDisabled`, `ExteriorStateChanged` | exterior disabled |  | 0 |
| [`ExteriorLocked`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorLocked.py) | `PlaceLocked`, `ExteriorStateChanged` | exterior locked |  | 0 |
| [`ExteriorPriorityChanged`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorPriorityChanged.py) | `PlacePriorityChanged`, `ExteriorStateChanged` | exterior priority changed |  | 0 |
| [`ExteriorUnlocked`](../../../classes/events/placeEvents/exteriorEvents/exteriorStateEvents/exteriorUnlocked.py) | `PlaceUnlocked`, `ExteriorStateChanged` | exterior unlocked |  | 0 |

### exteriorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorStorageEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorStorageEvents/exteriorStorageEvent.py) | `PlaceStorageEvent`, `ExteriorEvent` | exterior storage event |  | 0 |
| [`ExteriorLoaded`](../../../classes/events/placeEvents/exteriorEvents/exteriorStorageEvents/exteriorLoaded.py) | `PlaceLoaded`, `ExteriorStorageEvent` | exterior loaded |  | 0 |
| [`ExteriorRegistered`](../../../classes/events/placeEvents/exteriorEvents/exteriorStorageEvents/exteriorRegistered.py) | `PlaceRegistered`, `ExteriorStorageEvent` | exterior registered |  | 0 |
| [`ExteriorSaved`](../../../classes/events/placeEvents/exteriorEvents/exteriorStorageEvents/exteriorSaved.py) | `PlaceSaved`, `ExteriorStorageEvent` | exterior saved |  | 0 |
| [`ExteriorUnregistered`](../../../classes/events/placeEvents/exteriorEvents/exteriorStorageEvents/exteriorUnregistered.py) | `PlaceUnregistered`, `ExteriorStorageEvent` | exterior unregistered |  | 0 |

### exteriorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorTagsEvent`](../../../classes/events/placeEvents/exteriorEvents/exteriorTagsEvents/exteriorTagsEvent.py) | `PlaceTagsEvent`, `ExteriorEvent` | exterior tags event |  | 0 |
| [`ExteriorTagAdded`](../../../classes/events/placeEvents/exteriorEvents/exteriorTagsEvents/exteriorTagAdded.py) | `PlaceTagAdded`, `ExteriorTagsEvent` | exterior tag added |  | 0 |
| [`ExteriorTagRemoved`](../../../classes/events/placeEvents/exteriorEvents/exteriorTagsEvents/exteriorTagRemoved.py) | `PlaceTagRemoved`, `ExteriorTagsEvent` | exterior tag removed |  | 0 |
| [`ExteriorTagsUpdated`](../../../classes/events/placeEvents/exteriorEvents/exteriorTagsEvents/exteriorTagsUpdated.py) | `PlaceTagsUpdated`, `ExteriorTagsEvent` | exterior tags updated |  | 0 |

## Erreurs

### exteriorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorError.py) | `ExteriorEvent`, `PlaceError` | exterior error |  | 0 |
| [`ExteriorAttributeNotConform`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorAttributeNotConform.py) | `PlaceAttributeNotConform`, `ExteriorError` | exterior attribute not conform | 422 | 2 |
| [`ExteriorNotConform`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorNotConform.py) | `PlaceNotConform`, `ExteriorError` | exterior not conform | 422 | 3 |

### exteriorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorAccessError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorAccessErrors/exteriorAccessError.py) | `PlaceAccessError`, `ExteriorError` | exterior access error | 403 | 2 |
| [`ExteriorAccessDenied`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorAccessErrors/exteriorAccessDenied.py) | `PlaceAccessDenied`, `ExteriorAccessError` | exterior access denied | 403 | 3 |
| [`FailedCheckExteriorChecksum`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorAccessErrors/failedCheckExteriorChecksum.py) | `FailedCheckPlaceChecksum`, `ExteriorAccessError` | failed check exterior checksum | 500 | 2 |
| [`FailedInspectExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorAccessErrors/failedInspectExterior.py) | `FailedInspectPlace`, `ExteriorAccessError` | failed inspect exterior | 500 | 2 |
| [`InvalidExteriorChecksum`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorAccessErrors/invalidExteriorChecksum.py) | `InvalidPlaceChecksum`, `ExteriorAccessError` | invalid exterior checksum | 422 | 3 |

### exteriorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorComparisonError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorComparisonErrors/exteriorComparisonError.py) | `PlaceComparisonError`, `ExteriorError` | exterior comparison error | 500 | 2 |
| [`FailedCheckExteriorDiff`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorComparisonErrors/failedCheckExteriorDiff.py) | `FailedCheckPlaceDiff`, `ExteriorComparisonError` | failed check exterior diff | 500 | 2 |
| [`FailedCheckExteriorEquality`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorComparisonErrors/failedCheckExteriorEquality.py) | `FailedCheckPlaceEquality`, `ExteriorComparisonError` | failed check exterior equality | 500 | 2 |
| [`IncompatibleExteriorComparison`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorComparisonErrors/incompatibleExteriorComparison.py) | `IncompatiblePlaceComparison`, `ExteriorComparisonError` | incompatible exterior comparison | 422 | 2 |

### exteriorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorLifeCycleError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/exteriorLifeCycleError.py) | `PlaceLifeCycleError`, `ExteriorError` | exterior life cycle error | 500 | 2 |
| [`ExteriorExpiredError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/exteriorExpiredError.py) | `PlaceExpiredError`, `ExteriorLifeCycleError` | exterior expired error | 410 | 2 |
| [`FailedCloneExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/failedCloneExterior.py) | `FailedClonePlace`, `ExteriorLifeCycleError` | failed clone exterior | 500 | 2 |
| [`FailedCreateExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/failedCreateExterior.py) | `FailedCreatePlace`, `ExteriorLifeCycleError` | failed create exterior | 500 | 2 |
| [`FailedInitializeExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/failedInitializeExterior.py) | `FailedInitializePlace`, `ExteriorLifeCycleError` | failed initialize exterior | 500 | 2 |
| [`FailedResetExteriorTimeToLive`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/failedResetExteriorTimeToLive.py) | `FailedResetPlaceTimeToLive`, `ExteriorLifeCycleError` | failed reset exterior time to live | 500 | 2 |
| [`FailedUpdateExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/failedUpdateExterior.py) | `FailedUpdatePlace`, `ExteriorLifeCycleError` | failed update exterior | 500 | 2 |
| [`FailedUpdateExteriorTimeToLive`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorLifeCycleErrors/failedUpdateExteriorTimeToLive.py) | `FailedUpdatePlaceTimeToLive`, `ExteriorLifeCycleError` | failed update exterior time to live | 500 | 2 |

### exteriorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorMetadataError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorMetadataErrors/exteriorMetadataError.py) | `PlaceMetadataError`, `ExteriorError` | exterior metadata error | 500 | 2 |
| [`FailedUpdateExteriorDescription`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorMetadataErrors/failedUpdateExteriorDescription.py) | `FailedUpdatePlaceDescription`, `ExteriorMetadataError` | failed update exterior description | 500 | 2 |
| [`FailedUpdateExteriorExtraData`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorMetadataErrors/failedUpdateExteriorExtraData.py) | `FailedUpdatePlaceExtraData`, `ExteriorMetadataError` | failed update exterior extra data | 500 | 2 |
| [`FailedUpdateExteriorIdentity`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorMetadataErrors/failedUpdateExteriorIdentity.py) | `FailedUpdatePlaceIdentity`, `ExteriorMetadataError` | failed update exterior identity | 500 | 2 |
| [`FailedUpdateExteriorSourceName`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorMetadataErrors/failedUpdateExteriorSourceName.py) | `FailedUpdatePlaceSourceName`, `ExteriorMetadataError` | failed update exterior source name | 500 | 2 |

### exteriorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorOperationError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorOperationErrors/exteriorOperationError.py) | `PlaceOperationError`, `ExteriorOperationEvent`, `ExteriorError` | exterior operation error |  | 0 |
| [`ExteriorNotFound`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorOperationErrors/exteriorNotFound.py) | `PlaceNotFound`, `ExteriorOperationError` | exterior not found | 404 | 2 |
| [`FailedChangeExteriorDimensions`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorOperationErrors/failedChangeExteriorDimensions.py) | `FailedChangePlaceDimensions`, `ExteriorOperationError` | failed change exterior dimensions | 500 | 2 |
| [`FailedChangeExteriorFiles`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorOperationErrors/failedChangeExteriorFiles.py) | `FailedChangePlaceFiles`, `ExteriorOperationError` | failed change exterior files | 500 | 2 |
| [`FailedChangeExteriorType`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorOperationErrors/failedChangeExteriorType.py) | `FailedChangePlaceType`, `ExteriorOperationError` | failed change exterior type | 500 | 2 |
| [`FailedRenameExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorOperationErrors/failedRenameExterior.py) | `FailedRenamePlace`, `ExteriorOperationError` | failed rename exterior | 500 | 2 |

### exteriorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorSerializationError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorSerializationErrors/exteriorSerializationError.py) | `PlaceSerializationError`, `ExteriorError` | exterior serialization error | 500 | 2 |
| [`FailedDeserializeExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorSerializationErrors/failedDeserializeExterior.py) | `FailedDeserializePlace`, `ExteriorSerializationError` | failed deserialize exterior | 422 | 2 |
| [`FailedSerializeExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorSerializationErrors/failedSerializeExterior.py) | `FailedSerializePlace`, `ExteriorSerializationError` | failed serialize exterior | 500 | 2 |

### exteriorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorStateError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/exteriorStateError.py) | `PlaceStateError`, `ExteriorError` | exterior state error |  | 0 |
| [`ExteriorActiveError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/exteriorActiveError.py) | `PlaceActiveError`, `ExteriorStateError` | exterior active error | 409 | 2 |
| [`ExteriorInactiveError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/exteriorInactiveError.py) | `PlaceInactiveError`, `ExteriorStateError` | exterior inactive error | 409 | 2 |
| [`ExteriorLockedError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/exteriorLockedError.py) | `PlaceLockedError`, `ExteriorStateError` | exterior locked error | 423 | 2 |
| [`ExteriorPriorityError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/exteriorPriorityError.py) | `PlacePriorityError`, `ExteriorStateError` | exterior priority error | 403 | 2 |
| [`ExteriorReadOnlyError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/exteriorReadOnlyError.py) | `PlaceReadOnlyError`, `ExteriorStateError` | exterior read only error | 403 | 2 |
| [`ExteriorUnlockedError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/exteriorUnlockedError.py) | `PlaceUnlockedError`, `ExteriorStateError` | exterior unlocked error | 409 | 2 |
| [`FailedActivateExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/failedActivateExterior.py) | `FailedActivatePlace`, `ExteriorStateError` | failed activate exterior | 500 | 2 |
| [`FailedChangeExteriorPriority`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/failedChangeExteriorPriority.py) | `FailedChangePlacePriority`, `ExteriorStateError` | failed change exterior priority | 500 | 2 |
| [`FailedChangeExteriorState`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/failedChangeExteriorState.py) | `FailedChangePlaceState`, `ExteriorStateError` | failed change exterior state | 500 | 2 |
| [`FailedCheckExteriorConformity`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/failedCheckExteriorConformity.py) | `FailedCheckPlaceConformity`, `ExteriorStateError` | failed check exterior conformity | 500 | 2 |
| [`FailedDisableExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/failedDisableExterior.py) | `FailedDisablePlace`, `ExteriorStateError` | failed disable exterior | 500 | 2 |
| [`FailedLockExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/failedLockExterior.py) | `FailedLockPlace`, `ExteriorStateError` | failed lock exterior | 500 | 2 |
| [`FailedUnlockExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStateErrors/failedUnlockExterior.py) | `FailedUnlockPlace`, `ExteriorStateError` | failed unlock exterior | 500 | 2 |

### exteriorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorStorageError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStorageErrors/exteriorStorageError.py) | `PlaceStorageError`, `ExteriorError` | exterior storage error | 500 | 2 |
| [`FailedLoadExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStorageErrors/failedLoadExterior.py) | `FailedLoadPlace`, `ExteriorStorageError` | failed load exterior | 500 | 2 |
| [`FailedRegisterExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStorageErrors/failedRegisterExterior.py) | `FailedRegisterPlace`, `ExteriorStorageError` | failed register exterior | 500 | 2 |
| [`FailedSaveExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStorageErrors/failedSaveExterior.py) | `FailedSavePlace`, `ExteriorStorageError` | failed save exterior | 500 | 2 |
| [`FailedUnregisterExterior`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorStorageErrors/failedUnregisterExterior.py) | `FailedUnregisterPlace`, `ExteriorStorageError` | failed unregister exterior | 500 | 2 |

### exteriorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExteriorTagsError`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorTagsErrors/exteriorTagsError.py) | `PlaceTagsError`, `ExteriorError` | exterior tags error | 500 | 2 |
| [`FailedAddExteriorTag`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorTagsErrors/failedAddExteriorTag.py) | `FailedAddPlaceTag`, `ExteriorTagsError` | failed add exterior tag | 500 | 2 |
| [`FailedRemoveExteriorTag`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorTagsErrors/failedRemoveExteriorTag.py) | `FailedRemovePlaceTag`, `ExteriorTagsError` | failed remove exterior tag | 500 | 2 |
| [`FailedUpdateExteriorTags`](../../../classes/events/errors/placeErrors/exteriorErrors/exteriorTagsErrors/failedUpdateExteriorTags.py) | `FailedUpdatePlaceTags`, `ExteriorTagsError` | failed update exterior tags | 500 | 2 |
