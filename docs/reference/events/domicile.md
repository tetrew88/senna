# Référence : events et erreurs, `domicile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### domicileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileEvent`](../../../classes/events/domicileEvents/domicileEvent.py) | `ClassEvent` | domicile event |  | 0 |

Attributs ajoutés par `DomicileEvent` :

- `targetDomicileName` : domicileName of the target domicile (str)
- `targetDomicileStatus` : domicileStatus of the target domicile (str)

### domicileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileAccessEvent`](../../../classes/events/domicileEvents/domicileAccessEvents/domicileAccessEvent.py) | `ClassAccessEvent`, `DomicileEvent` | domicile access event |  | 0 |
| [`DomicileChecksumVerified`](../../../classes/events/domicileEvents/domicileAccessEvents/domicileChecksumVerified.py) | `DomicileAccessEvent` | domicile checksum verified |  | 0 |
| [`DomicileInspected`](../../../classes/events/domicileEvents/domicileAccessEvents/domicileInspected.py) | `DomicileAccessEvent` | domicile inspected |  | 0 |

Attributs ajoutés par `DomicileChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### domicileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileComparisonEvent`](../../../classes/events/domicileEvents/domicileComparisonEvents/domicileComparisonEvent.py) | `ClassComparisonEvent`, `DomicileEvent` | domicile comparison event |  | 0 |
| [`DomicileDiffChecked`](../../../classes/events/domicileEvents/domicileComparisonEvents/domicileDiffChecked.py) | `DomicileComparisonEvent` | domicile diff checked |  | 0 |
| [`DomicileEqualityChecked`](../../../classes/events/domicileEvents/domicileComparisonEvents/domicileEqualityChecked.py) | `DomicileComparisonEvent` | domicile equality checked |  | 0 |

Attributs ajoutés par `DomicileDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `DomicileEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### domicileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileLifeCycleEvent`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileLifeCycleEvent.py) | `ClassLifeCycleEvent`, `DomicileEvent` | domicile life cycle event |  | 0 |
| [`DomicileCloned`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileCloned.py) | `DomicileLifeCycleEvent` | domicile cloned |  | 0 |
| [`DomicileCreated`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileCreated.py) | `DomicileLifeCycleEvent` | domicile created |  | 0 |
| [`DomicileExpired`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileExpired.py) | `DomicileLifeCycleEvent` | domicile expired |  | 0 |
| [`DomicileInitialized`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileInitialized.py) | `DomicileLifeCycleEvent` | domicile initialized |  | 0 |
| [`DomicileTimeToLiveUpdated`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileTimeToLiveUpdated.py) | `DomicileLifeCycleEvent` | domicile time to live updated |  | 0 |
| [`DomicileUpdated`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileUpdated.py) | `DomicileLifeCycleEvent` | domicile updated |  | 0 |
| [`DomicileTimeToLiveResetted`](../../../classes/events/domicileEvents/domicileLifeCycleEvents/domicileTimeToLiveResetted.py) | `DomicileTimeToLiveUpdated` | domicile time to live resetted |  | 0 |

Attributs ajoutés par `DomicileCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `DomicileTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### domicileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMetadataEvent`](../../../classes/events/domicileEvents/domicileMetadataEvents/domicileMetadataEvent.py) | `ClassMetadataEvent`, `DomicileEvent` | domicile metadata event |  | 0 |
| [`DomicileDescriptionUpdated`](../../../classes/events/domicileEvents/domicileMetadataEvents/domicileDescriptionUpdated.py) | `DomicileMetadataEvent` | domicile description updated |  | 0 |
| [`DomicileExtraDataUpdated`](../../../classes/events/domicileEvents/domicileMetadataEvents/domicileExtraDataUpdated.py) | `DomicileMetadataEvent` | domicile extra data updated |  | 0 |
| [`DomicileIdentityUpdated`](../../../classes/events/domicileEvents/domicileMetadataEvents/domicileIdentityUpdated.py) | `DomicileMetadataEvent` | domicile identity updated |  | 0 |
| [`DomicileSourceNameUpdated`](../../../classes/events/domicileEvents/domicileMetadataEvents/domicileSourceNameUpdated.py) | `DomicileMetadataEvent` | domicile source name updated |  | 0 |

### domicileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileOperationEvent`](../../../classes/events/domicileEvents/domicileOperationEvents/domicileOperationEvent.py) | `DomicileEvent` | domicile operation event |  | 0 |
| [`DomicileDimensionsChanged`](../../../classes/events/domicileEvents/domicileOperationEvents/domicileDimensionsChanged.py) | `DomicileOperationEvent` | domicile dimensions changed |  | 0 |
| [`DomicileFilesChanged`](../../../classes/events/domicileEvents/domicileOperationEvents/domicileFilesChanged.py) | `DomicileOperationEvent` | domicile files changed |  | 0 |
| [`DomicileFloorsCountChanged`](../../../classes/events/domicileEvents/domicileOperationEvents/domicileFloorsCountChanged.py) | `DomicileOperationEvent` | domicile floors count changed |  | 0 |
| [`DomicilePlaceAdded`](../../../classes/events/domicileEvents/domicileOperationEvents/domicilePlaceAdded.py) | `DomicileOperationEvent` | domicile place added |  | 0 |
| [`DomicilePlaceRemoved`](../../../classes/events/domicileEvents/domicileOperationEvents/domicilePlaceRemoved.py) | `DomicileOperationEvent` | domicile place removed |  | 0 |
| [`DomicileRenamed`](../../../classes/events/domicileEvents/domicileOperationEvents/domicileRenamed.py) | `DomicileOperationEvent` | domicile renamed |  | 0 |
| [`DomicileStatusChanged`](../../../classes/events/domicileEvents/domicileOperationEvents/domicileStatusChanged.py) | `DomicileOperationEvent` | domicile status changed |  | 0 |

Attributs ajoutés par `DomicileOperationEvent` :

- `domicileAction` : domicile operation performed (str: changeStatus, rename, addPlace)
- `domicileAttributeName` : name of the attribute of the domicile concerned by the operation (str("": no attribute))
- `domicileOldValue` : text of the value of the attribute before the operation (str)
- `domicileNewValue` : text of the value of the attribute after the operation (str)
- `domicilePlaceId` : placeId of the place concerned by the operation (str("": no place))
- `domicilePlaceName` : placeName of the place concerned by the operation (str)
- `domicilePlaceType` : placeType of the place concerned by the operation (str)

### domicileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileSerializationEvent`](../../../classes/events/domicileEvents/domicileSerializationEvents/domicileSerializationEvent.py) | `ClassSerializationEvent`, `DomicileEvent` | domicile serialization event |  | 0 |
| [`DomicileDeserialized`](../../../classes/events/domicileEvents/domicileSerializationEvents/domicileDeserialized.py) | `DomicileSerializationEvent` | domicile deserialized |  | 0 |
| [`DomicileSerialized`](../../../classes/events/domicileEvents/domicileSerializationEvents/domicileSerialized.py) | `DomicileSerializationEvent` | domicile serialized |  | 0 |

### domicileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileStateEvent`](../../../classes/events/domicileEvents/domicileStateEvents/domicileStateEvent.py) | `ClassStateEvent`, `DomicileEvent` | domicile state event |  | 0 |
| [`DomicileDiscovered`](../../../classes/events/domicileEvents/domicileStateEvents/domicileDiscovered.py) | `DomicileStateEvent` | domicile discovered |  | 0 |
| [`DomicileLost`](../../../classes/events/domicileEvents/domicileStateEvents/domicileLost.py) | `DomicileStateEvent` | domicile lost |  | 0 |
| [`DomicileModificationDenied`](../../../classes/events/domicileEvents/domicileStateEvents/domicileModificationDenied.py) | `DomicileStateEvent` | domicile modification denied |  | 2 |
| [`DomicileReachable`](../../../classes/events/domicileEvents/domicileStateEvents/domicileReachable.py) | `DomicileStateEvent` | domicile reachable |  | 0 |
| [`DomicileResponseNormalized`](../../../classes/events/domicileEvents/domicileStateEvents/domicileResponseNormalized.py) | `DomicileStateEvent` | domicile response normalized |  | 0 |
| [`DomicileSlow`](../../../classes/events/domicileEvents/domicileStateEvents/domicileSlow.py) | `DomicileStateEvent` | domicile slow |  | 2 |
| [`DomicileStateChanged`](../../../classes/events/domicileEvents/domicileStateEvents/domicileStateChanged.py) | `DomicileStateEvent` | domicile state changed |  | 0 |
| [`DomicileUnreachable`](../../../classes/events/domicileEvents/domicileStateEvents/domicileUnreachable.py) | `DomicileStateEvent` | domicile unreachable |  | 2 |
| [`DomicileActivated`](../../../classes/events/domicileEvents/domicileStateEvents/domicileActivated.py) | `DomicileStateChanged` | domicile activated |  | 0 |
| [`DomicileConformityChecked`](../../../classes/events/domicileEvents/domicileStateEvents/domicileConformityChecked.py) | `DomicileStateChanged` | domicile conformity checked |  | 0 |
| [`DomicileDisabled`](../../../classes/events/domicileEvents/domicileStateEvents/domicileDisabled.py) | `DomicileStateChanged` | domicile disabled |  | 0 |
| [`DomicileLocked`](../../../classes/events/domicileEvents/domicileStateEvents/domicileLocked.py) | `DomicileStateChanged` | domicile locked |  | 0 |
| [`DomicilePriorityChanged`](../../../classes/events/domicileEvents/domicileStateEvents/domicilePriorityChanged.py) | `DomicileStateChanged` | domicile priority changed |  | 0 |
| [`DomicileUnlocked`](../../../classes/events/domicileEvents/domicileStateEvents/domicileUnlocked.py) | `DomicileStateChanged` | domicile unlocked |  | 0 |

### domicileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileStorageEvent`](../../../classes/events/domicileEvents/domicileStorageEvents/domicileStorageEvent.py) | `ClassStorageEvent`, `DomicileEvent` | domicile storage event |  | 0 |
| [`DomicileLoaded`](../../../classes/events/domicileEvents/domicileStorageEvents/domicileLoaded.py) | `DomicileStorageEvent` | domicile loaded |  | 0 |
| [`DomicileRegistered`](../../../classes/events/domicileEvents/domicileStorageEvents/domicileRegistered.py) | `DomicileStorageEvent` | domicile registered |  | 0 |
| [`DomicileSaved`](../../../classes/events/domicileEvents/domicileStorageEvents/domicileSaved.py) | `DomicileStorageEvent` | domicile saved |  | 0 |
| [`DomicileUnregistered`](../../../classes/events/domicileEvents/domicileStorageEvents/domicileUnregistered.py) | `DomicileStorageEvent` | domicile unregistered |  | 0 |

### domicileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileTagsEvent`](../../../classes/events/domicileEvents/domicileTagsEvents/domicileTagsEvent.py) | `ClassTagsEvent`, `DomicileEvent` | domicile tags event |  | 0 |
| [`DomicileTagAdded`](../../../classes/events/domicileEvents/domicileTagsEvents/domicileTagAdded.py) | `DomicileTagsEvent` | domicile tag added |  | 0 |
| [`DomicileTagRemoved`](../../../classes/events/domicileEvents/domicileTagsEvents/domicileTagRemoved.py) | `DomicileTagsEvent` | domicile tag removed |  | 0 |
| [`DomicileTagsUpdated`](../../../classes/events/domicileEvents/domicileTagsEvents/domicileTagsUpdated.py) | `DomicileTagsEvent` | domicile tags updated |  | 0 |

## Erreurs

### domicileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileError`](../../../classes/events/errors/domicileErrors/domicileError.py) | `DomicileEvent`, `ClassError` | domicile error |  | 0 |
| [`DomicileAttributeNotConform`](../../../classes/events/errors/domicileErrors/domicileAttributeNotConform.py) | `ClassAttributeNotConform`, `DomicileError` | domicile attribute not conform | 422 | 2 |
| [`DomicileNotConform`](../../../classes/events/errors/domicileErrors/domicileNotConform.py) | `ClassNotConform`, `DomicileError` | domicile not conform | 422 | 3 |

### domicileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileAccessError`](../../../classes/events/errors/domicileErrors/domicileAccessErrors/domicileAccessError.py) | `ClassAccessError`, `DomicileError` | domicile access error | 403 | 2 |
| [`DomicileAccessDenied`](../../../classes/events/errors/domicileErrors/domicileAccessErrors/domicileAccessDenied.py) | `DomicileAccessError` | domicile access denied | 403 | 3 |
| [`FailedCheckDomicileChecksum`](../../../classes/events/errors/domicileErrors/domicileAccessErrors/failedCheckDomicileChecksum.py) | `DomicileAccessError` | failed check domicile checksum | 500 | 2 |
| [`FailedInspectDomicile`](../../../classes/events/errors/domicileErrors/domicileAccessErrors/failedInspectDomicile.py) | `DomicileAccessError` | failed inspect domicile | 500 | 2 |
| [`InvalidDomicileChecksum`](../../../classes/events/errors/domicileErrors/domicileAccessErrors/invalidDomicileChecksum.py) | `DomicileAccessError` | invalid domicile checksum | 422 | 3 |

Attributs ajoutés par `InvalidDomicileChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### domicileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileComparisonError`](../../../classes/events/errors/domicileErrors/domicileComparisonErrors/domicileComparisonError.py) | `ClassComparisonError`, `DomicileError` | domicile comparison error | 500 | 2 |
| [`FailedCheckDomicileDiff`](../../../classes/events/errors/domicileErrors/domicileComparisonErrors/failedCheckDomicileDiff.py) | `DomicileComparisonError` | failed check domicile diff | 500 | 2 |
| [`FailedCheckDomicileEquality`](../../../classes/events/errors/domicileErrors/domicileComparisonErrors/failedCheckDomicileEquality.py) | `DomicileComparisonError` | failed check domicile equality | 500 | 2 |
| [`IncompatibleDomicileComparison`](../../../classes/events/errors/domicileErrors/domicileComparisonErrors/incompatibleDomicileComparison.py) | `DomicileComparisonError` | incompatible domicile comparison | 422 | 2 |

### domicileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileLifeCycleError`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/domicileLifeCycleError.py) | `ClassLifeCycleError`, `DomicileError` | domicile life cycle error | 500 | 2 |
| [`DomicileExpiredError`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/domicileExpiredError.py) | `DomicileLifeCycleError` | domicile expired error | 410 | 2 |
| [`FailedCloneDomicile`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/failedCloneDomicile.py) | `DomicileLifeCycleError` | failed clone domicile | 500 | 2 |
| [`FailedCreateDomicile`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/failedCreateDomicile.py) | `DomicileLifeCycleError` | failed create domicile | 500 | 2 |
| [`FailedInitializeDomicile`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/failedInitializeDomicile.py) | `DomicileLifeCycleError` | failed initialize domicile | 500 | 2 |
| [`FailedResetDomicileTimeToLive`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/failedResetDomicileTimeToLive.py) | `DomicileLifeCycleError` | failed reset domicile time to live | 500 | 2 |
| [`FailedUpdateDomicile`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/failedUpdateDomicile.py) | `DomicileLifeCycleError` | failed update domicile | 500 | 2 |
| [`FailedUpdateDomicileTimeToLive`](../../../classes/events/errors/domicileErrors/domicileLifeCycleErrors/failedUpdateDomicileTimeToLive.py) | `DomicileLifeCycleError` | failed update domicile time to live | 500 | 2 |

### domicileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMetadataError`](../../../classes/events/errors/domicileErrors/domicileMetadataErrors/domicileMetadataError.py) | `ClassMetadataError`, `DomicileError` | domicile metadata error | 500 | 2 |
| [`FailedUpdateDomicileDescription`](../../../classes/events/errors/domicileErrors/domicileMetadataErrors/failedUpdateDomicileDescription.py) | `DomicileMetadataError` | failed update domicile description | 500 | 2 |
| [`FailedUpdateDomicileExtraData`](../../../classes/events/errors/domicileErrors/domicileMetadataErrors/failedUpdateDomicileExtraData.py) | `DomicileMetadataError` | failed update domicile extra data | 500 | 2 |
| [`FailedUpdateDomicileIdentity`](../../../classes/events/errors/domicileErrors/domicileMetadataErrors/failedUpdateDomicileIdentity.py) | `DomicileMetadataError` | failed update domicile identity | 500 | 2 |
| [`FailedUpdateDomicileSourceName`](../../../classes/events/errors/domicileErrors/domicileMetadataErrors/failedUpdateDomicileSourceName.py) | `DomicileMetadataError` | failed update domicile source name | 500 | 2 |

### domicileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileOperationError`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/domicileOperationError.py) | `DomicileOperationEvent`, `DomicileError` | domicile operation error |  | 0 |
| [`DomicileNotFound`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/domicileNotFound.py) | `DomicileOperationError` | domicile not found | 404 | 2 |
| [`DomicilePlaceAlreadyExists`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/domicilePlaceAlreadyExists.py) | `DomicileOperationError` | domicile place already exists | 409 | 2 |
| [`DomicilePlaceNotFound`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/domicilePlaceNotFound.py) | `DomicileOperationError` | domicile place not found | 404 | 2 |
| [`FailedAddDomicilePlace`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/failedAddDomicilePlace.py) | `DomicileOperationError` | failed add domicile place | 500 | 2 |
| [`FailedChangeDomicileDimensions`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/failedChangeDomicileDimensions.py) | `DomicileOperationError` | failed change domicile dimensions | 500 | 2 |
| [`FailedChangeDomicileFiles`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/failedChangeDomicileFiles.py) | `DomicileOperationError` | failed change domicile files | 500 | 2 |
| [`FailedChangeDomicileFloorsCount`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/failedChangeDomicileFloorsCount.py) | `DomicileOperationError` | failed change domicile floors count | 500 | 2 |
| [`FailedChangeDomicileStatus`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/failedChangeDomicileStatus.py) | `DomicileOperationError` | failed change domicile status | 500 | 2 |
| [`FailedRemoveDomicilePlace`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/failedRemoveDomicilePlace.py) | `DomicileOperationError` | failed remove domicile place | 500 | 2 |
| [`FailedRenameDomicile`](../../../classes/events/errors/domicileErrors/domicileOperationErrors/failedRenameDomicile.py) | `DomicileOperationError` | failed rename domicile | 500 | 2 |

### domicileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileSerializationError`](../../../classes/events/errors/domicileErrors/domicileSerializationErrors/domicileSerializationError.py) | `ClassSerializationError`, `DomicileError` | domicile serialization error | 500 | 2 |
| [`FailedDeserializeDomicile`](../../../classes/events/errors/domicileErrors/domicileSerializationErrors/failedDeserializeDomicile.py) | `DomicileSerializationError` | failed deserialize domicile | 422 | 2 |
| [`FailedSerializeDomicile`](../../../classes/events/errors/domicileErrors/domicileSerializationErrors/failedSerializeDomicile.py) | `DomicileSerializationError` | failed serialize domicile | 500 | 2 |

### domicileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileStateError`](../../../classes/events/errors/domicileErrors/domicileStateErrors/domicileStateError.py) | `ClassStateError`, `DomicileError` | domicile state error |  | 0 |
| [`DomicileActiveError`](../../../classes/events/errors/domicileErrors/domicileStateErrors/domicileActiveError.py) | `DomicileStateError` | domicile active error | 409 | 2 |
| [`DomicileInactiveError`](../../../classes/events/errors/domicileErrors/domicileStateErrors/domicileInactiveError.py) | `DomicileStateError` | domicile inactive error | 409 | 2 |
| [`DomicileLockedError`](../../../classes/events/errors/domicileErrors/domicileStateErrors/domicileLockedError.py) | `DomicileStateError` | domicile locked error | 423 | 2 |
| [`DomicilePriorityError`](../../../classes/events/errors/domicileErrors/domicileStateErrors/domicilePriorityError.py) | `DomicileStateError` | domicile priority error | 403 | 2 |
| [`DomicileReadOnlyError`](../../../classes/events/errors/domicileErrors/domicileStateErrors/domicileReadOnlyError.py) | `DomicileStateError` | domicile read only error | 403 | 2 |
| [`DomicileUnlockedError`](../../../classes/events/errors/domicileErrors/domicileStateErrors/domicileUnlockedError.py) | `DomicileStateError` | domicile unlocked error | 409 | 2 |
| [`FailedActivateDomicile`](../../../classes/events/errors/domicileErrors/domicileStateErrors/failedActivateDomicile.py) | `DomicileStateError` | failed activate domicile | 500 | 2 |
| [`FailedChangeDomicilePriority`](../../../classes/events/errors/domicileErrors/domicileStateErrors/failedChangeDomicilePriority.py) | `DomicileStateError` | failed change domicile priority | 500 | 2 |
| [`FailedChangeDomicileState`](../../../classes/events/errors/domicileErrors/domicileStateErrors/failedChangeDomicileState.py) | `DomicileStateError` | failed change domicile state | 500 | 2 |
| [`FailedCheckDomicileConformity`](../../../classes/events/errors/domicileErrors/domicileStateErrors/failedCheckDomicileConformity.py) | `DomicileStateError` | failed check domicile conformity | 500 | 2 |
| [`FailedDisableDomicile`](../../../classes/events/errors/domicileErrors/domicileStateErrors/failedDisableDomicile.py) | `DomicileStateError` | failed disable domicile | 500 | 2 |
| [`FailedLockDomicile`](../../../classes/events/errors/domicileErrors/domicileStateErrors/failedLockDomicile.py) | `DomicileStateError` | failed lock domicile | 500 | 2 |
| [`FailedUnlockDomicile`](../../../classes/events/errors/domicileErrors/domicileStateErrors/failedUnlockDomicile.py) | `DomicileStateError` | failed unlock domicile | 500 | 2 |

### domicileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileStorageError`](../../../classes/events/errors/domicileErrors/domicileStorageErrors/domicileStorageError.py) | `ClassStorageError`, `DomicileError` | domicile storage error | 500 | 2 |
| [`FailedLoadDomicile`](../../../classes/events/errors/domicileErrors/domicileStorageErrors/failedLoadDomicile.py) | `DomicileStorageError` | failed load domicile | 500 | 2 |
| [`FailedRegisterDomicile`](../../../classes/events/errors/domicileErrors/domicileStorageErrors/failedRegisterDomicile.py) | `DomicileStorageError` | failed register domicile | 500 | 2 |
| [`FailedSaveDomicile`](../../../classes/events/errors/domicileErrors/domicileStorageErrors/failedSaveDomicile.py) | `DomicileStorageError` | failed save domicile | 500 | 2 |
| [`FailedUnregisterDomicile`](../../../classes/events/errors/domicileErrors/domicileStorageErrors/failedUnregisterDomicile.py) | `DomicileStorageError` | failed unregister domicile | 500 | 2 |

### domicileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileTagsError`](../../../classes/events/errors/domicileErrors/domicileTagsErrors/domicileTagsError.py) | `ClassTagsError`, `DomicileError` | domicile tags error | 500 | 2 |
| [`FailedAddDomicileTag`](../../../classes/events/errors/domicileErrors/domicileTagsErrors/failedAddDomicileTag.py) | `DomicileTagsError` | failed add domicile tag | 500 | 2 |
| [`FailedRemoveDomicileTag`](../../../classes/events/errors/domicileErrors/domicileTagsErrors/failedRemoveDomicileTag.py) | `DomicileTagsError` | failed remove domicile tag | 500 | 2 |
| [`FailedUpdateDomicileTags`](../../../classes/events/errors/domicileErrors/domicileTagsErrors/failedUpdateDomicileTags.py) | `DomicileTagsError` | failed update domicile tags | 500 | 2 |
