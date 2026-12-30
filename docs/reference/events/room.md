# Référence : events et erreurs, `room`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### roomEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomEvent`](../../../classes/events/placeEvents/roomEvents/roomEvent.py) | `PlaceEvent` | room event |  | 0 |

### roomAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomAccessEvent`](../../../classes/events/placeEvents/roomEvents/roomAccessEvents/roomAccessEvent.py) | `PlaceAccessEvent`, `RoomEvent` | room access event |  | 0 |
| [`RoomChecksumVerified`](../../../classes/events/placeEvents/roomEvents/roomAccessEvents/roomChecksumVerified.py) | `PlaceChecksumVerified`, `RoomAccessEvent` | room checksum verified |  | 0 |
| [`RoomInspected`](../../../classes/events/placeEvents/roomEvents/roomAccessEvents/roomInspected.py) | `PlaceInspected`, `RoomAccessEvent` | room inspected |  | 0 |

### roomComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomComparisonEvent`](../../../classes/events/placeEvents/roomEvents/roomComparisonEvents/roomComparisonEvent.py) | `PlaceComparisonEvent`, `RoomEvent` | room comparison event |  | 0 |
| [`RoomDiffChecked`](../../../classes/events/placeEvents/roomEvents/roomComparisonEvents/roomDiffChecked.py) | `PlaceDiffChecked`, `RoomComparisonEvent` | room diff checked |  | 0 |
| [`RoomEqualityChecked`](../../../classes/events/placeEvents/roomEvents/roomComparisonEvents/roomEqualityChecked.py) | `PlaceEqualityChecked`, `RoomComparisonEvent` | room equality checked |  | 0 |

### roomLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomLifeCycleEvent`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomLifeCycleEvent.py) | `PlaceLifeCycleEvent`, `RoomEvent` | room life cycle event |  | 0 |
| [`RoomCloned`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomCloned.py) | `PlaceCloned`, `RoomLifeCycleEvent` | room cloned |  | 0 |
| [`RoomCreated`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomCreated.py) | `PlaceCreated`, `RoomLifeCycleEvent` | room created |  | 0 |
| [`RoomExpired`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomExpired.py) | `PlaceExpired`, `RoomLifeCycleEvent` | room expired |  | 0 |
| [`RoomInitialized`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomInitialized.py) | `PlaceInitialized`, `RoomLifeCycleEvent` | room initialized |  | 0 |
| [`RoomTimeToLiveUpdated`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomTimeToLiveUpdated.py) | `PlaceTimeToLiveUpdated`, `RoomLifeCycleEvent` | room time to live updated |  | 0 |
| [`RoomUpdated`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomUpdated.py) | `PlaceUpdated`, `RoomLifeCycleEvent` | room updated |  | 0 |
| [`RoomTimeToLiveResetted`](../../../classes/events/placeEvents/roomEvents/roomLifeCycleEvents/roomTimeToLiveResetted.py) | `PlaceTimeToLiveResetted`, `RoomTimeToLiveUpdated` | room time to live resetted |  | 0 |

### roomMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomMetadataEvent`](../../../classes/events/placeEvents/roomEvents/roomMetadataEvents/roomMetadataEvent.py) | `PlaceMetadataEvent`, `RoomEvent` | room metadata event |  | 0 |
| [`RoomDescriptionUpdated`](../../../classes/events/placeEvents/roomEvents/roomMetadataEvents/roomDescriptionUpdated.py) | `PlaceDescriptionUpdated`, `RoomMetadataEvent` | room description updated |  | 0 |
| [`RoomExtraDataUpdated`](../../../classes/events/placeEvents/roomEvents/roomMetadataEvents/roomExtraDataUpdated.py) | `PlaceExtraDataUpdated`, `RoomMetadataEvent` | room extra data updated |  | 0 |
| [`RoomIdentityUpdated`](../../../classes/events/placeEvents/roomEvents/roomMetadataEvents/roomIdentityUpdated.py) | `PlaceIdentityUpdated`, `RoomMetadataEvent` | room identity updated |  | 0 |
| [`RoomSourceNameUpdated`](../../../classes/events/placeEvents/roomEvents/roomMetadataEvents/roomSourceNameUpdated.py) | `PlaceSourceNameUpdated`, `RoomMetadataEvent` | room source name updated |  | 0 |

### roomOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomOperationEvent`](../../../classes/events/placeEvents/roomEvents/roomOperationEvents/roomOperationEvent.py) | `PlaceOperationEvent`, `RoomEvent` | room operation event |  | 0 |
| [`RoomFloorChanged`](../../../classes/events/placeEvents/roomEvents/roomOperationEvents/roomFloorChanged.py) | `RoomOperationEvent` | room floor changed |  | 0 |
| [`RoomDimensionsChanged`](../../../classes/events/placeEvents/roomEvents/roomOperationEvents/roomDimensionsChanged.py) | `PlaceDimensionsChanged`, `RoomOperationEvent` | room dimensions changed |  | 0 |
| [`RoomFilesChanged`](../../../classes/events/placeEvents/roomEvents/roomOperationEvents/roomFilesChanged.py) | `PlaceFilesChanged`, `RoomOperationEvent` | room files changed |  | 0 |
| [`RoomRenamed`](../../../classes/events/placeEvents/roomEvents/roomOperationEvents/roomRenamed.py) | `PlaceRenamed`, `RoomOperationEvent` | room renamed |  | 0 |
| [`RoomTypeChanged`](../../../classes/events/placeEvents/roomEvents/roomOperationEvents/roomTypeChanged.py) | `PlaceTypeChanged`, `RoomOperationEvent` | room type changed |  | 0 |

### roomSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomSerializationEvent`](../../../classes/events/placeEvents/roomEvents/roomSerializationEvents/roomSerializationEvent.py) | `PlaceSerializationEvent`, `RoomEvent` | room serialization event |  | 0 |
| [`RoomDeserialized`](../../../classes/events/placeEvents/roomEvents/roomSerializationEvents/roomDeserialized.py) | `PlaceDeserialized`, `RoomSerializationEvent` | room deserialized |  | 0 |
| [`RoomSerialized`](../../../classes/events/placeEvents/roomEvents/roomSerializationEvents/roomSerialized.py) | `PlaceSerialized`, `RoomSerializationEvent` | room serialized |  | 0 |

### roomStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomStateEvent`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomStateEvent.py) | `PlaceStateEvent`, `RoomEvent` | room state event |  | 0 |
| [`RoomModificationDenied`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomModificationDenied.py) | `PlaceModificationDenied`, `RoomStateEvent` | room modification denied |  | 2 |
| [`RoomStateChanged`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomStateChanged.py) | `PlaceStateChanged`, `RoomStateEvent` | room state changed |  | 0 |
| [`RoomActivated`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomActivated.py) | `PlaceActivated`, `RoomStateChanged` | room activated |  | 0 |
| [`RoomConformityChecked`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomConformityChecked.py) | `PlaceConformityChecked`, `RoomStateChanged` | room conformity checked |  | 0 |
| [`RoomDisabled`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomDisabled.py) | `PlaceDisabled`, `RoomStateChanged` | room disabled |  | 0 |
| [`RoomLocked`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomLocked.py) | `PlaceLocked`, `RoomStateChanged` | room locked |  | 0 |
| [`RoomPriorityChanged`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomPriorityChanged.py) | `PlacePriorityChanged`, `RoomStateChanged` | room priority changed |  | 0 |
| [`RoomUnlocked`](../../../classes/events/placeEvents/roomEvents/roomStateEvents/roomUnlocked.py) | `PlaceUnlocked`, `RoomStateChanged` | room unlocked |  | 0 |

### roomStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomStorageEvent`](../../../classes/events/placeEvents/roomEvents/roomStorageEvents/roomStorageEvent.py) | `PlaceStorageEvent`, `RoomEvent` | room storage event |  | 0 |
| [`RoomLoaded`](../../../classes/events/placeEvents/roomEvents/roomStorageEvents/roomLoaded.py) | `PlaceLoaded`, `RoomStorageEvent` | room loaded |  | 0 |
| [`RoomRegistered`](../../../classes/events/placeEvents/roomEvents/roomStorageEvents/roomRegistered.py) | `PlaceRegistered`, `RoomStorageEvent` | room registered |  | 0 |
| [`RoomSaved`](../../../classes/events/placeEvents/roomEvents/roomStorageEvents/roomSaved.py) | `PlaceSaved`, `RoomStorageEvent` | room saved |  | 0 |
| [`RoomUnregistered`](../../../classes/events/placeEvents/roomEvents/roomStorageEvents/roomUnregistered.py) | `PlaceUnregistered`, `RoomStorageEvent` | room unregistered |  | 0 |

### roomTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomTagsEvent`](../../../classes/events/placeEvents/roomEvents/roomTagsEvents/roomTagsEvent.py) | `PlaceTagsEvent`, `RoomEvent` | room tags event |  | 0 |
| [`RoomTagAdded`](../../../classes/events/placeEvents/roomEvents/roomTagsEvents/roomTagAdded.py) | `PlaceTagAdded`, `RoomTagsEvent` | room tag added |  | 0 |
| [`RoomTagRemoved`](../../../classes/events/placeEvents/roomEvents/roomTagsEvents/roomTagRemoved.py) | `PlaceTagRemoved`, `RoomTagsEvent` | room tag removed |  | 0 |
| [`RoomTagsUpdated`](../../../classes/events/placeEvents/roomEvents/roomTagsEvents/roomTagsUpdated.py) | `PlaceTagsUpdated`, `RoomTagsEvent` | room tags updated |  | 0 |

## Erreurs

### roomErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomError`](../../../classes/events/errors/placeErrors/roomErrors/roomError.py) | `RoomEvent`, `PlaceError` | room error |  | 0 |
| [`RoomAttributeNotConform`](../../../classes/events/errors/placeErrors/roomErrors/roomAttributeNotConform.py) | `PlaceAttributeNotConform`, `RoomError` | room attribute not conform | 422 | 2 |
| [`RoomNotConform`](../../../classes/events/errors/placeErrors/roomErrors/roomNotConform.py) | `PlaceNotConform`, `RoomError` | room not conform | 422 | 3 |

### roomAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomAccessError`](../../../classes/events/errors/placeErrors/roomErrors/roomAccessErrors/roomAccessError.py) | `PlaceAccessError`, `RoomError` | room access error | 403 | 2 |
| [`FailedCheckRoomChecksum`](../../../classes/events/errors/placeErrors/roomErrors/roomAccessErrors/failedCheckRoomChecksum.py) | `FailedCheckPlaceChecksum`, `RoomAccessError` | failed check room checksum | 500 | 2 |
| [`FailedInspectRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomAccessErrors/failedInspectRoom.py) | `FailedInspectPlace`, `RoomAccessError` | failed inspect room | 500 | 2 |
| [`InvalidRoomChecksum`](../../../classes/events/errors/placeErrors/roomErrors/roomAccessErrors/invalidRoomChecksum.py) | `InvalidPlaceChecksum`, `RoomAccessError` | invalid room checksum | 422 | 3 |
| [`RoomAccessDenied`](../../../classes/events/errors/placeErrors/roomErrors/roomAccessErrors/roomAccessDenied.py) | `PlaceAccessDenied`, `RoomAccessError` | room access denied | 403 | 3 |

### roomComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomComparisonError`](../../../classes/events/errors/placeErrors/roomErrors/roomComparisonErrors/roomComparisonError.py) | `PlaceComparisonError`, `RoomError` | room comparison error | 500 | 2 |
| [`FailedCheckRoomDiff`](../../../classes/events/errors/placeErrors/roomErrors/roomComparisonErrors/failedCheckRoomDiff.py) | `FailedCheckPlaceDiff`, `RoomComparisonError` | failed check room diff | 500 | 2 |
| [`FailedCheckRoomEquality`](../../../classes/events/errors/placeErrors/roomErrors/roomComparisonErrors/failedCheckRoomEquality.py) | `FailedCheckPlaceEquality`, `RoomComparisonError` | failed check room equality | 500 | 2 |
| [`IncompatibleRoomComparison`](../../../classes/events/errors/placeErrors/roomErrors/roomComparisonErrors/incompatibleRoomComparison.py) | `IncompatiblePlaceComparison`, `RoomComparisonError` | incompatible room comparison | 422 | 2 |

### roomLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomLifeCycleError`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/roomLifeCycleError.py) | `PlaceLifeCycleError`, `RoomError` | room life cycle error | 500 | 2 |
| [`FailedCloneRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/failedCloneRoom.py) | `FailedClonePlace`, `RoomLifeCycleError` | failed clone room | 500 | 2 |
| [`FailedCreateRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/failedCreateRoom.py) | `FailedCreatePlace`, `RoomLifeCycleError` | failed create room | 500 | 2 |
| [`FailedInitializeRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/failedInitializeRoom.py) | `FailedInitializePlace`, `RoomLifeCycleError` | failed initialize room | 500 | 2 |
| [`FailedResetRoomTimeToLive`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/failedResetRoomTimeToLive.py) | `FailedResetPlaceTimeToLive`, `RoomLifeCycleError` | failed reset room time to live | 500 | 2 |
| [`FailedUpdateRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/failedUpdateRoom.py) | `FailedUpdatePlace`, `RoomLifeCycleError` | failed update room | 500 | 2 |
| [`FailedUpdateRoomTimeToLive`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/failedUpdateRoomTimeToLive.py) | `FailedUpdatePlaceTimeToLive`, `RoomLifeCycleError` | failed update room time to live | 500 | 2 |
| [`RoomExpiredError`](../../../classes/events/errors/placeErrors/roomErrors/roomLifeCycleErrors/roomExpiredError.py) | `PlaceExpiredError`, `RoomLifeCycleError` | room expired error | 410 | 2 |

### roomMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomMetadataError`](../../../classes/events/errors/placeErrors/roomErrors/roomMetadataErrors/roomMetadataError.py) | `PlaceMetadataError`, `RoomError` | room metadata error | 500 | 2 |
| [`FailedUpdateRoomDescription`](../../../classes/events/errors/placeErrors/roomErrors/roomMetadataErrors/failedUpdateRoomDescription.py) | `FailedUpdatePlaceDescription`, `RoomMetadataError` | failed update room description | 500 | 2 |
| [`FailedUpdateRoomExtraData`](../../../classes/events/errors/placeErrors/roomErrors/roomMetadataErrors/failedUpdateRoomExtraData.py) | `FailedUpdatePlaceExtraData`, `RoomMetadataError` | failed update room extra data | 500 | 2 |
| [`FailedUpdateRoomIdentity`](../../../classes/events/errors/placeErrors/roomErrors/roomMetadataErrors/failedUpdateRoomIdentity.py) | `FailedUpdatePlaceIdentity`, `RoomMetadataError` | failed update room identity | 500 | 2 |
| [`FailedUpdateRoomSourceName`](../../../classes/events/errors/placeErrors/roomErrors/roomMetadataErrors/failedUpdateRoomSourceName.py) | `FailedUpdatePlaceSourceName`, `RoomMetadataError` | failed update room source name | 500 | 2 |

### roomOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomOperationError`](../../../classes/events/errors/placeErrors/roomErrors/roomOperationErrors/roomOperationError.py) | `PlaceOperationError`, `RoomOperationEvent`, `RoomError` | room operation error |  | 0 |
| [`FailedChangeRoomFloor`](../../../classes/events/errors/placeErrors/roomErrors/roomOperationErrors/failedChangeRoomFloor.py) | `RoomOperationError` | failed change room floor | 500 | 2 |
| [`FailedChangeRoomDimensions`](../../../classes/events/errors/placeErrors/roomErrors/roomOperationErrors/failedChangeRoomDimensions.py) | `FailedChangePlaceDimensions`, `RoomOperationError` | failed change room dimensions | 500 | 2 |
| [`FailedChangeRoomFiles`](../../../classes/events/errors/placeErrors/roomErrors/roomOperationErrors/failedChangeRoomFiles.py) | `FailedChangePlaceFiles`, `RoomOperationError` | failed change room files | 500 | 2 |
| [`FailedChangeRoomType`](../../../classes/events/errors/placeErrors/roomErrors/roomOperationErrors/failedChangeRoomType.py) | `FailedChangePlaceType`, `RoomOperationError` | failed change room type | 500 | 2 |
| [`FailedRenameRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomOperationErrors/failedRenameRoom.py) | `FailedRenamePlace`, `RoomOperationError` | failed rename room | 500 | 2 |
| [`RoomNotFound`](../../../classes/events/errors/placeErrors/roomErrors/roomOperationErrors/roomNotFound.py) | `PlaceNotFound`, `RoomOperationError` | room not found | 404 | 2 |

### roomSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomSerializationError`](../../../classes/events/errors/placeErrors/roomErrors/roomSerializationErrors/roomSerializationError.py) | `PlaceSerializationError`, `RoomError` | room serialization error | 500 | 2 |
| [`FailedDeserializeRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomSerializationErrors/failedDeserializeRoom.py) | `FailedDeserializePlace`, `RoomSerializationError` | failed deserialize room | 422 | 2 |
| [`FailedSerializeRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomSerializationErrors/failedSerializeRoom.py) | `FailedSerializePlace`, `RoomSerializationError` | failed serialize room | 500 | 2 |

### roomStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomStateError`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/roomStateError.py) | `PlaceStateError`, `RoomError` | room state error |  | 0 |
| [`FailedActivateRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/failedActivateRoom.py) | `FailedActivatePlace`, `RoomStateError` | failed activate room | 500 | 2 |
| [`FailedChangeRoomPriority`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/failedChangeRoomPriority.py) | `FailedChangePlacePriority`, `RoomStateError` | failed change room priority | 500 | 2 |
| [`FailedChangeRoomState`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/failedChangeRoomState.py) | `FailedChangePlaceState`, `RoomStateError` | failed change room state | 500 | 2 |
| [`FailedCheckRoomConformity`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/failedCheckRoomConformity.py) | `FailedCheckPlaceConformity`, `RoomStateError` | failed check room conformity | 500 | 2 |
| [`FailedDisableRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/failedDisableRoom.py) | `FailedDisablePlace`, `RoomStateError` | failed disable room | 500 | 2 |
| [`FailedLockRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/failedLockRoom.py) | `FailedLockPlace`, `RoomStateError` | failed lock room | 500 | 2 |
| [`FailedUnlockRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/failedUnlockRoom.py) | `FailedUnlockPlace`, `RoomStateError` | failed unlock room | 500 | 2 |
| [`RoomActiveError`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/roomActiveError.py) | `PlaceActiveError`, `RoomStateError` | room active error | 409 | 2 |
| [`RoomInactiveError`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/roomInactiveError.py) | `PlaceInactiveError`, `RoomStateError` | room inactive error | 409 | 2 |
| [`RoomLockedError`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/roomLockedError.py) | `PlaceLockedError`, `RoomStateError` | room locked error | 423 | 2 |
| [`RoomPriorityError`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/roomPriorityError.py) | `PlacePriorityError`, `RoomStateError` | room priority error | 403 | 2 |
| [`RoomReadOnlyError`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/roomReadOnlyError.py) | `PlaceReadOnlyError`, `RoomStateError` | room read only error | 403 | 2 |
| [`RoomUnlockedError`](../../../classes/events/errors/placeErrors/roomErrors/roomStateErrors/roomUnlockedError.py) | `PlaceUnlockedError`, `RoomStateError` | room unlocked error | 409 | 2 |

### roomStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomStorageError`](../../../classes/events/errors/placeErrors/roomErrors/roomStorageErrors/roomStorageError.py) | `PlaceStorageError`, `RoomError` | room storage error | 500 | 2 |
| [`FailedLoadRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStorageErrors/failedLoadRoom.py) | `FailedLoadPlace`, `RoomStorageError` | failed load room | 500 | 2 |
| [`FailedRegisterRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStorageErrors/failedRegisterRoom.py) | `FailedRegisterPlace`, `RoomStorageError` | failed register room | 500 | 2 |
| [`FailedSaveRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStorageErrors/failedSaveRoom.py) | `FailedSavePlace`, `RoomStorageError` | failed save room | 500 | 2 |
| [`FailedUnregisterRoom`](../../../classes/events/errors/placeErrors/roomErrors/roomStorageErrors/failedUnregisterRoom.py) | `FailedUnregisterPlace`, `RoomStorageError` | failed unregister room | 500 | 2 |

### roomTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RoomTagsError`](../../../classes/events/errors/placeErrors/roomErrors/roomTagsErrors/roomTagsError.py) | `PlaceTagsError`, `RoomError` | room tags error | 500 | 2 |
| [`FailedAddRoomTag`](../../../classes/events/errors/placeErrors/roomErrors/roomTagsErrors/failedAddRoomTag.py) | `FailedAddPlaceTag`, `RoomTagsError` | failed add room tag | 500 | 2 |
| [`FailedRemoveRoomTag`](../../../classes/events/errors/placeErrors/roomErrors/roomTagsErrors/failedRemoveRoomTag.py) | `FailedRemovePlaceTag`, `RoomTagsError` | failed remove room tag | 500 | 2 |
| [`FailedUpdateRoomTags`](../../../classes/events/errors/placeErrors/roomErrors/roomTagsErrors/failedUpdateRoomTags.py) | `FailedUpdatePlaceTags`, `RoomTagsError` | failed update room tags | 500 | 2 |
