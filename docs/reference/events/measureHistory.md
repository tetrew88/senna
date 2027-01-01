# Référence : events et erreurs, `measureHistory`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### measureHistoryEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryEvent`](../../../classes/events/measureHistoryEvents/measureHistoryEvent.py) | `ClassEvent` | measure history event |  | 0 |

Attributs ajoutés par `MeasureHistoryEvent` :

- `targetMeasureHistoryType` : measureHistoryType of the target measure history: what is measured (str)
- `targetMeasureHistoryPointsCount` : measureHistoryPointsCount of the target measure history: number of points (int)
- `targetMeasureHistoryUnit` : measureHistoryUnit of the target measure history (str)
- `targetMeasureHistorySourceId` : measureHistorySourceId of the target measure history: what measures, example: the uuid of a device (str)
- `targetMeasureHistorySourceName` : measureHistorySourceName of the target measure history (str)
- `targetMeasureHistoryPlaceId` : measureHistoryPlaceId of the target measure history: place where the source was (str)

### measureHistoryAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryAccessEvent`](../../../classes/events/measureHistoryEvents/measureHistoryAccessEvents/measureHistoryAccessEvent.py) | `ClassAccessEvent`, `MeasureHistoryEvent` | measure history access event |  | 0 |
| [`MeasureHistoryChecksumVerified`](../../../classes/events/measureHistoryEvents/measureHistoryAccessEvents/measureHistoryChecksumVerified.py) | `MeasureHistoryAccessEvent` | measure history checksum verified |  | 0 |
| [`MeasureHistoryInspected`](../../../classes/events/measureHistoryEvents/measureHistoryAccessEvents/measureHistoryInspected.py) | `MeasureHistoryAccessEvent` | measure history inspected |  | 0 |

Attributs ajoutés par `MeasureHistoryChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### measureHistoryComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryComparisonEvent`](../../../classes/events/measureHistoryEvents/measureHistoryComparisonEvents/measureHistoryComparisonEvent.py) | `ClassComparisonEvent`, `MeasureHistoryEvent` | measure history comparison event |  | 0 |
| [`MeasureHistoryDiffChecked`](../../../classes/events/measureHistoryEvents/measureHistoryComparisonEvents/measureHistoryDiffChecked.py) | `MeasureHistoryComparisonEvent` | measure history diff checked |  | 0 |
| [`MeasureHistoryEqualityChecked`](../../../classes/events/measureHistoryEvents/measureHistoryComparisonEvents/measureHistoryEqualityChecked.py) | `MeasureHistoryComparisonEvent` | measure history equality checked |  | 0 |

Attributs ajoutés par `MeasureHistoryDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `MeasureHistoryEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### measureHistoryLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryLifeCycleEvent`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryLifeCycleEvent.py) | `ClassLifeCycleEvent`, `MeasureHistoryEvent` | measure history life cycle event |  | 0 |
| [`MeasureHistoryCloned`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryCloned.py) | `MeasureHistoryLifeCycleEvent` | measure history cloned |  | 0 |
| [`MeasureHistoryCreated`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryCreated.py) | `MeasureHistoryLifeCycleEvent` | measure history created |  | 0 |
| [`MeasureHistoryExpired`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryExpired.py) | `MeasureHistoryLifeCycleEvent` | measure history expired |  | 0 |
| [`MeasureHistoryInitialized`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryInitialized.py) | `MeasureHistoryLifeCycleEvent` | measure history initialized |  | 0 |
| [`MeasureHistoryTimeToLiveUpdated`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryTimeToLiveUpdated.py) | `MeasureHistoryLifeCycleEvent` | measure history time to live updated |  | 0 |
| [`MeasureHistoryUpdated`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryUpdated.py) | `MeasureHistoryLifeCycleEvent` | measure history updated |  | 0 |
| [`MeasureHistoryTimeToLiveResetted`](../../../classes/events/measureHistoryEvents/measureHistoryLifeCycleEvents/measureHistoryTimeToLiveResetted.py) | `MeasureHistoryTimeToLiveUpdated` | measure history time to live resetted |  | 0 |

Attributs ajoutés par `MeasureHistoryCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `MeasureHistoryTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### measureHistoryMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryMetadataEvent`](../../../classes/events/measureHistoryEvents/measureHistoryMetadataEvents/measureHistoryMetadataEvent.py) | `ClassMetadataEvent`, `MeasureHistoryEvent` | measure history metadata event |  | 0 |
| [`MeasureHistoryDescriptionUpdated`](../../../classes/events/measureHistoryEvents/measureHistoryMetadataEvents/measureHistoryDescriptionUpdated.py) | `MeasureHistoryMetadataEvent` | measure history description updated |  | 0 |
| [`MeasureHistoryExtraDataUpdated`](../../../classes/events/measureHistoryEvents/measureHistoryMetadataEvents/measureHistoryExtraDataUpdated.py) | `MeasureHistoryMetadataEvent` | measure history extra data updated |  | 0 |
| [`MeasureHistoryIdentityUpdated`](../../../classes/events/measureHistoryEvents/measureHistoryMetadataEvents/measureHistoryIdentityUpdated.py) | `MeasureHistoryMetadataEvent` | measure history identity updated |  | 0 |
| [`MeasureHistorySourceNameUpdated`](../../../classes/events/measureHistoryEvents/measureHistoryMetadataEvents/measureHistorySourceNameUpdated.py) | `MeasureHistoryMetadataEvent` | measure history source name updated |  | 0 |

### measureHistoryOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryOperationEvent`](../../../classes/events/measureHistoryEvents/measureHistoryOperationEvents/measureHistoryOperationEvent.py) | `MeasureHistoryEvent` | measure history operation event |  | 0 |
| [`MeasureHistoryCleaned`](../../../classes/events/measureHistoryEvents/measureHistoryOperationEvents/measureHistoryCleaned.py) | `MeasureHistoryOperationEvent` | measure history cleaned |  | 0 |

Attributs ajoutés par `MeasureHistoryOperationEvent` :

- `measureHistoryOperation` : operation performed on the measure history (str: record, clean)

### measureHistorySerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistorySerializationEvent`](../../../classes/events/measureHistoryEvents/measureHistorySerializationEvents/measureHistorySerializationEvent.py) | `ClassSerializationEvent`, `MeasureHistoryEvent` | measure history serialization event |  | 0 |
| [`MeasureHistoryDeserialized`](../../../classes/events/measureHistoryEvents/measureHistorySerializationEvents/measureHistoryDeserialized.py) | `MeasureHistorySerializationEvent` | measure history deserialized |  | 0 |
| [`MeasureHistorySerialized`](../../../classes/events/measureHistoryEvents/measureHistorySerializationEvents/measureHistorySerialized.py) | `MeasureHistorySerializationEvent` | measure history serialized |  | 0 |

### measureHistoryStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryStateEvent`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryStateEvent.py) | `ClassStateEvent`, `MeasureHistoryEvent` | measure history state event |  | 0 |
| [`MeasureHistoryModificationDenied`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryModificationDenied.py) | `MeasureHistoryStateEvent` | measure history modification denied |  | 2 |
| [`MeasureHistoryStateChanged`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryStateChanged.py) | `MeasureHistoryStateEvent` | measure history state changed |  | 0 |
| [`MeasureHistoryActivated`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryActivated.py) | `MeasureHistoryStateChanged` | measure history activated |  | 0 |
| [`MeasureHistoryConformityChecked`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryConformityChecked.py) | `MeasureHistoryStateChanged` | measure history conformity checked |  | 0 |
| [`MeasureHistoryDisabled`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryDisabled.py) | `MeasureHistoryStateChanged` | measure history disabled |  | 0 |
| [`MeasureHistoryLocked`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryLocked.py) | `MeasureHistoryStateChanged` | measure history locked |  | 0 |
| [`MeasureHistoryPriorityChanged`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryPriorityChanged.py) | `MeasureHistoryStateChanged` | measure history priority changed |  | 0 |
| [`MeasureHistoryUnlocked`](../../../classes/events/measureHistoryEvents/measureHistoryStateEvents/measureHistoryUnlocked.py) | `MeasureHistoryStateChanged` | measure history unlocked |  | 0 |

### measureHistoryTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryTagsEvent`](../../../classes/events/measureHistoryEvents/measureHistoryTagsEvents/measureHistoryTagsEvent.py) | `ClassTagsEvent`, `MeasureHistoryEvent` | measure history tags event |  | 0 |
| [`MeasureHistoryTagAdded`](../../../classes/events/measureHistoryEvents/measureHistoryTagsEvents/measureHistoryTagAdded.py) | `MeasureHistoryTagsEvent` | measure history tag added |  | 0 |
| [`MeasureHistoryTagRemoved`](../../../classes/events/measureHistoryEvents/measureHistoryTagsEvents/measureHistoryTagRemoved.py) | `MeasureHistoryTagsEvent` | measure history tag removed |  | 0 |
| [`MeasureHistoryTagsUpdated`](../../../classes/events/measureHistoryEvents/measureHistoryTagsEvents/measureHistoryTagsUpdated.py) | `MeasureHistoryTagsEvent` | measure history tags updated |  | 0 |

## Erreurs

### measureHistoryErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryError.py) | `MeasureHistoryEvent`, `ClassError` | measure history error |  | 0 |
| [`MeasureHistoryAttributeNotConform`](../../../classes/events/errors/measureHistoryErrors/measureHistoryAttributeNotConform.py) | `ClassAttributeNotConform`, `MeasureHistoryError` | measure history attribute not conform | 422 | 2 |
| [`MeasureHistoryNotConform`](../../../classes/events/errors/measureHistoryErrors/measureHistoryNotConform.py) | `ClassNotConform`, `MeasureHistoryError` | measure history not conform | 422 | 3 |

### measureHistoryAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryAccessError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryAccessErrors/measureHistoryAccessError.py) | `ClassAccessError`, `MeasureHistoryError` | measure history access error | 403 | 2 |
| [`FailedCheckMeasureHistoryChecksum`](../../../classes/events/errors/measureHistoryErrors/measureHistoryAccessErrors/failedCheckMeasureHistoryChecksum.py) | `MeasureHistoryAccessError` | failed check measure history checksum | 500 | 2 |
| [`FailedInspectMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryAccessErrors/failedInspectMeasureHistory.py) | `MeasureHistoryAccessError` | failed inspect measure history | 500 | 2 |
| [`InvalidMeasureHistoryChecksum`](../../../classes/events/errors/measureHistoryErrors/measureHistoryAccessErrors/invalidMeasureHistoryChecksum.py) | `MeasureHistoryAccessError` | invalid measure history checksum | 422 | 3 |
| [`MeasureHistoryAccessDenied`](../../../classes/events/errors/measureHistoryErrors/measureHistoryAccessErrors/measureHistoryAccessDenied.py) | `MeasureHistoryAccessError` | measure history access denied | 403 | 3 |

Attributs ajoutés par `InvalidMeasureHistoryChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### measureHistoryComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryComparisonError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryComparisonErrors/measureHistoryComparisonError.py) | `ClassComparisonError`, `MeasureHistoryError` | measure history comparison error | 500 | 2 |
| [`FailedCheckMeasureHistoryDiff`](../../../classes/events/errors/measureHistoryErrors/measureHistoryComparisonErrors/failedCheckMeasureHistoryDiff.py) | `MeasureHistoryComparisonError` | failed check measure history diff | 500 | 2 |
| [`FailedCheckMeasureHistoryEquality`](../../../classes/events/errors/measureHistoryErrors/measureHistoryComparisonErrors/failedCheckMeasureHistoryEquality.py) | `MeasureHistoryComparisonError` | failed check measure history equality | 500 | 2 |
| [`IncompatibleMeasureHistoryComparison`](../../../classes/events/errors/measureHistoryErrors/measureHistoryComparisonErrors/incompatibleMeasureHistoryComparison.py) | `MeasureHistoryComparisonError` | incompatible measure history comparison | 422 | 2 |

### measureHistoryLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryLifeCycleError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/measureHistoryLifeCycleError.py) | `ClassLifeCycleError`, `MeasureHistoryError` | measure history life cycle error | 500 | 2 |
| [`FailedCloneMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/failedCloneMeasureHistory.py) | `MeasureHistoryLifeCycleError` | failed clone measure history | 500 | 2 |
| [`FailedCreateMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/failedCreateMeasureHistory.py) | `MeasureHistoryLifeCycleError` | failed create measure history | 500 | 2 |
| [`FailedInitializeMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/failedInitializeMeasureHistory.py) | `MeasureHistoryLifeCycleError` | failed initialize measure history | 500 | 2 |
| [`FailedResetMeasureHistoryTimeToLive`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/failedResetMeasureHistoryTimeToLive.py) | `MeasureHistoryLifeCycleError` | failed reset measure history time to live | 500 | 2 |
| [`FailedUpdateMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/failedUpdateMeasureHistory.py) | `MeasureHistoryLifeCycleError` | failed update measure history | 500 | 2 |
| [`FailedUpdateMeasureHistoryTimeToLive`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/failedUpdateMeasureHistoryTimeToLive.py) | `MeasureHistoryLifeCycleError` | failed update measure history time to live | 500 | 2 |
| [`MeasureHistoryExpiredError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryLifeCycleErrors/measureHistoryExpiredError.py) | `MeasureHistoryLifeCycleError` | measure history expired error | 410 | 2 |

### measureHistoryMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryMetadataError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryMetadataErrors/measureHistoryMetadataError.py) | `ClassMetadataError`, `MeasureHistoryError` | measure history metadata error | 500 | 2 |
| [`FailedUpdateMeasureHistoryDescription`](../../../classes/events/errors/measureHistoryErrors/measureHistoryMetadataErrors/failedUpdateMeasureHistoryDescription.py) | `MeasureHistoryMetadataError` | failed update measure history description | 500 | 2 |
| [`FailedUpdateMeasureHistoryExtraData`](../../../classes/events/errors/measureHistoryErrors/measureHistoryMetadataErrors/failedUpdateMeasureHistoryExtraData.py) | `MeasureHistoryMetadataError` | failed update measure history extra data | 500 | 2 |
| [`FailedUpdateMeasureHistoryIdentity`](../../../classes/events/errors/measureHistoryErrors/measureHistoryMetadataErrors/failedUpdateMeasureHistoryIdentity.py) | `MeasureHistoryMetadataError` | failed update measure history identity | 500 | 2 |
| [`FailedUpdateMeasureHistorySourceName`](../../../classes/events/errors/measureHistoryErrors/measureHistoryMetadataErrors/failedUpdateMeasureHistorySourceName.py) | `MeasureHistoryMetadataError` | failed update measure history source name | 500 | 2 |

### measureHistoryOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryOperationError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryOperationErrors/measureHistoryOperationError.py) | `MeasureHistoryOperationEvent`, `MeasureHistoryError` | measure history operation error |  | 0 |
| [`FailedCleanMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryOperationErrors/failedCleanMeasureHistory.py) | `MeasureHistoryOperationError` | failed clean measure history | 500 | 2 |
| [`FailedRecordMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryOperationErrors/failedRecordMeasureHistory.py) | `MeasureHistoryOperationError` | failed record measure history | 500 | 2 |
| [`MeasureHistoryNotFound`](../../../classes/events/errors/measureHistoryErrors/measureHistoryOperationErrors/measureHistoryNotFound.py) | `MeasureHistoryOperationError` | measure history not found | 404 | 2 |

### measureHistorySerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistorySerializationError`](../../../classes/events/errors/measureHistoryErrors/measureHistorySerializationErrors/measureHistorySerializationError.py) | `ClassSerializationError`, `MeasureHistoryError` | measure history serialization error | 500 | 2 |
| [`FailedDeserializeMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistorySerializationErrors/failedDeserializeMeasureHistory.py) | `MeasureHistorySerializationError` | failed deserialize measure history | 422 | 2 |
| [`FailedSerializeMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistorySerializationErrors/failedSerializeMeasureHistory.py) | `MeasureHistorySerializationError` | failed serialize measure history | 500 | 2 |

### measureHistoryStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryStateError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/measureHistoryStateError.py) | `ClassStateError`, `MeasureHistoryError` | measure history state error |  | 0 |
| [`FailedActivateMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/failedActivateMeasureHistory.py) | `MeasureHistoryStateError` | failed activate measure history | 500 | 2 |
| [`FailedChangeMeasureHistoryPriority`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/failedChangeMeasureHistoryPriority.py) | `MeasureHistoryStateError` | failed change measure history priority | 500 | 2 |
| [`FailedChangeMeasureHistoryState`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/failedChangeMeasureHistoryState.py) | `MeasureHistoryStateError` | failed change measure history state | 500 | 2 |
| [`FailedCheckMeasureHistoryConformity`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/failedCheckMeasureHistoryConformity.py) | `MeasureHistoryStateError` | failed check measure history conformity | 500 | 2 |
| [`FailedDisableMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/failedDisableMeasureHistory.py) | `MeasureHistoryStateError` | failed disable measure history | 500 | 2 |
| [`FailedLockMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/failedLockMeasureHistory.py) | `MeasureHistoryStateError` | failed lock measure history | 500 | 2 |
| [`FailedUnlockMeasureHistory`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/failedUnlockMeasureHistory.py) | `MeasureHistoryStateError` | failed unlock measure history | 500 | 2 |
| [`MeasureHistoryActiveError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/measureHistoryActiveError.py) | `MeasureHistoryStateError` | measure history active error | 409 | 2 |
| [`MeasureHistoryInactiveError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/measureHistoryInactiveError.py) | `MeasureHistoryStateError` | measure history inactive error | 409 | 2 |
| [`MeasureHistoryLockedError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/measureHistoryLockedError.py) | `MeasureHistoryStateError` | measure history locked error | 423 | 2 |
| [`MeasureHistoryPriorityError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/measureHistoryPriorityError.py) | `MeasureHistoryStateError` | measure history priority error | 403 | 2 |
| [`MeasureHistoryReadOnlyError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/measureHistoryReadOnlyError.py) | `MeasureHistoryStateError` | measure history read only error | 403 | 2 |
| [`MeasureHistoryUnlockedError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryStateErrors/measureHistoryUnlockedError.py) | `MeasureHistoryStateError` | measure history unlocked error | 409 | 2 |

### measureHistoryTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureHistoryTagsError`](../../../classes/events/errors/measureHistoryErrors/measureHistoryTagsErrors/measureHistoryTagsError.py) | `ClassTagsError`, `MeasureHistoryError` | measure history tags error | 500 | 2 |
| [`FailedAddMeasureHistoryTag`](../../../classes/events/errors/measureHistoryErrors/measureHistoryTagsErrors/failedAddMeasureHistoryTag.py) | `MeasureHistoryTagsError` | failed add measure history tag | 500 | 2 |
| [`FailedRemoveMeasureHistoryTag`](../../../classes/events/errors/measureHistoryErrors/measureHistoryTagsErrors/failedRemoveMeasureHistoryTag.py) | `MeasureHistoryTagsError` | failed remove measure history tag | 500 | 2 |
| [`FailedUpdateMeasureHistoryTags`](../../../classes/events/errors/measureHistoryErrors/measureHistoryTagsErrors/failedUpdateMeasureHistoryTags.py) | `MeasureHistoryTagsError` | failed update measure history tags | 500 | 2 |
