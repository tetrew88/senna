# Référence : events et erreurs, `scenarioCondition`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### scenarioConditionEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionEvent.py) | `ClassEvent` | scenario condition event |  | 0 |

Attributs ajoutés par `ScenarioConditionEvent` :

- `targetScenarioConditionName` : scenarioConditionName of the target scenario condition (str)

### scenarioConditionAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionAccessEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionAccessEvents/scenarioConditionAccessEvent.py) | `ClassAccessEvent`, `ScenarioConditionEvent` | scenario condition access event |  | 0 |
| [`ScenarioConditionChecksumVerified`](../../../classes/events/scenarioConditionEvents/scenarioConditionAccessEvents/scenarioConditionChecksumVerified.py) | `ScenarioConditionAccessEvent` | scenario condition checksum verified |  | 0 |
| [`ScenarioConditionInspected`](../../../classes/events/scenarioConditionEvents/scenarioConditionAccessEvents/scenarioConditionInspected.py) | `ScenarioConditionAccessEvent` | scenario condition inspected |  | 0 |

Attributs ajoutés par `ScenarioConditionChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### scenarioConditionComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionComparisonEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionComparisonEvents/scenarioConditionComparisonEvent.py) | `ClassComparisonEvent`, `ScenarioConditionEvent` | scenario condition comparison event |  | 0 |
| [`ScenarioConditionDiffChecked`](../../../classes/events/scenarioConditionEvents/scenarioConditionComparisonEvents/scenarioConditionDiffChecked.py) | `ScenarioConditionComparisonEvent` | scenario condition diff checked |  | 0 |
| [`ScenarioConditionEqualityChecked`](../../../classes/events/scenarioConditionEvents/scenarioConditionComparisonEvents/scenarioConditionEqualityChecked.py) | `ScenarioConditionComparisonEvent` | scenario condition equality checked |  | 0 |

Attributs ajoutés par `ScenarioConditionDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ScenarioConditionEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### scenarioConditionLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionLifeCycleEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ScenarioConditionEvent` | scenario condition life cycle event |  | 0 |
| [`ScenarioConditionCloned`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionCloned.py) | `ScenarioConditionLifeCycleEvent` | scenario condition cloned |  | 0 |
| [`ScenarioConditionCreated`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionCreated.py) | `ScenarioConditionLifeCycleEvent` | scenario condition created |  | 0 |
| [`ScenarioConditionExpired`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionExpired.py) | `ScenarioConditionLifeCycleEvent` | scenario condition expired |  | 0 |
| [`ScenarioConditionInitialized`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionInitialized.py) | `ScenarioConditionLifeCycleEvent` | scenario condition initialized |  | 0 |
| [`ScenarioConditionTimeToLiveUpdated`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionTimeToLiveUpdated.py) | `ScenarioConditionLifeCycleEvent` | scenario condition time to live updated |  | 0 |
| [`ScenarioConditionUpdated`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionUpdated.py) | `ScenarioConditionLifeCycleEvent` | scenario condition updated |  | 0 |
| [`ScenarioConditionTimeToLiveResetted`](../../../classes/events/scenarioConditionEvents/scenarioConditionLifeCycleEvents/scenarioConditionTimeToLiveResetted.py) | `ScenarioConditionTimeToLiveUpdated` | scenario condition time to live resetted |  | 0 |

Attributs ajoutés par `ScenarioConditionCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ScenarioConditionTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### scenarioConditionMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionMetadataEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionMetadataEvents/scenarioConditionMetadataEvent.py) | `ClassMetadataEvent`, `ScenarioConditionEvent` | scenario condition metadata event |  | 0 |
| [`ScenarioConditionDescriptionUpdated`](../../../classes/events/scenarioConditionEvents/scenarioConditionMetadataEvents/scenarioConditionDescriptionUpdated.py) | `ScenarioConditionMetadataEvent` | scenario condition description updated |  | 0 |
| [`ScenarioConditionExtraDataUpdated`](../../../classes/events/scenarioConditionEvents/scenarioConditionMetadataEvents/scenarioConditionExtraDataUpdated.py) | `ScenarioConditionMetadataEvent` | scenario condition extra data updated |  | 0 |
| [`ScenarioConditionIdentityUpdated`](../../../classes/events/scenarioConditionEvents/scenarioConditionMetadataEvents/scenarioConditionIdentityUpdated.py) | `ScenarioConditionMetadataEvent` | scenario condition identity updated |  | 0 |
| [`ScenarioConditionSourceNameUpdated`](../../../classes/events/scenarioConditionEvents/scenarioConditionMetadataEvents/scenarioConditionSourceNameUpdated.py) | `ScenarioConditionMetadataEvent` | scenario condition source name updated |  | 0 |

### scenarioConditionOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionOperationEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionOperationEvents/scenarioConditionOperationEvent.py) | `ScenarioConditionEvent` | scenario condition operation event |  | 0 |
| [`ScenarioConditionNotFulfilled`](../../../classes/events/scenarioConditionEvents/scenarioConditionOperationEvents/scenarioConditionNotFulfilled.py) | `ScenarioConditionOperationEvent` | scenario condition not fulfilled |  | 0 |

Attributs ajoutés par `ScenarioConditionOperationEvent` :

- `scenarioConditionOperation` : operation performed on the scenario condition (str: start, end)

### scenarioConditionSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionSerializationEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionSerializationEvents/scenarioConditionSerializationEvent.py) | `ClassSerializationEvent`, `ScenarioConditionEvent` | scenario condition serialization event |  | 0 |
| [`ScenarioConditionDeserialized`](../../../classes/events/scenarioConditionEvents/scenarioConditionSerializationEvents/scenarioConditionDeserialized.py) | `ScenarioConditionSerializationEvent` | scenario condition deserialized |  | 0 |
| [`ScenarioConditionSerialized`](../../../classes/events/scenarioConditionEvents/scenarioConditionSerializationEvents/scenarioConditionSerialized.py) | `ScenarioConditionSerializationEvent` | scenario condition serialized |  | 0 |

### scenarioConditionStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionStateEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionStateEvent.py) | `ClassStateEvent`, `ScenarioConditionEvent` | scenario condition state event |  | 0 |
| [`ScenarioConditionModificationDenied`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionModificationDenied.py) | `ScenarioConditionStateEvent` | scenario condition modification denied |  | 2 |
| [`ScenarioConditionStateChanged`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionStateChanged.py) | `ScenarioConditionStateEvent` | scenario condition state changed |  | 0 |
| [`ScenarioConditionActivated`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionActivated.py) | `ScenarioConditionStateChanged` | scenario condition activated |  | 0 |
| [`ScenarioConditionConformityChecked`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionConformityChecked.py) | `ScenarioConditionStateChanged` | scenario condition conformity checked |  | 0 |
| [`ScenarioConditionDisabled`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionDisabled.py) | `ScenarioConditionStateChanged` | scenario condition disabled |  | 0 |
| [`ScenarioConditionLocked`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionLocked.py) | `ScenarioConditionStateChanged` | scenario condition locked |  | 0 |
| [`ScenarioConditionPriorityChanged`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionPriorityChanged.py) | `ScenarioConditionStateChanged` | scenario condition priority changed |  | 0 |
| [`ScenarioConditionUnlocked`](../../../classes/events/scenarioConditionEvents/scenarioConditionStateEvents/scenarioConditionUnlocked.py) | `ScenarioConditionStateChanged` | scenario condition unlocked |  | 0 |

### scenarioConditionTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionTagsEvent`](../../../classes/events/scenarioConditionEvents/scenarioConditionTagsEvents/scenarioConditionTagsEvent.py) | `ClassTagsEvent`, `ScenarioConditionEvent` | scenario condition tags event |  | 0 |
| [`ScenarioConditionTagAdded`](../../../classes/events/scenarioConditionEvents/scenarioConditionTagsEvents/scenarioConditionTagAdded.py) | `ScenarioConditionTagsEvent` | scenario condition tag added |  | 0 |
| [`ScenarioConditionTagRemoved`](../../../classes/events/scenarioConditionEvents/scenarioConditionTagsEvents/scenarioConditionTagRemoved.py) | `ScenarioConditionTagsEvent` | scenario condition tag removed |  | 0 |
| [`ScenarioConditionTagsUpdated`](../../../classes/events/scenarioConditionEvents/scenarioConditionTagsEvents/scenarioConditionTagsUpdated.py) | `ScenarioConditionTagsEvent` | scenario condition tags updated |  | 0 |

## Erreurs

### scenarioConditionErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionError.py) | `ScenarioConditionEvent`, `ClassError` | scenario condition error |  | 0 |
| [`ScenarioConditionAttributeNotConform`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionAttributeNotConform.py) | `ClassAttributeNotConform`, `ScenarioConditionError` | scenario condition attribute not conform | 422 | 2 |
| [`ScenarioConditionNotConform`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionNotConform.py) | `ClassNotConform`, `ScenarioConditionError` | scenario condition not conform | 422 | 3 |

### scenarioConditionAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionAccessError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionAccessErrors/scenarioConditionAccessError.py) | `ClassAccessError`, `ScenarioConditionError` | scenario condition access error | 403 | 2 |
| [`FailedCheckScenarioConditionChecksum`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionAccessErrors/failedCheckScenarioConditionChecksum.py) | `ScenarioConditionAccessError` | failed check scenario condition checksum | 500 | 2 |
| [`FailedInspectScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionAccessErrors/failedInspectScenarioCondition.py) | `ScenarioConditionAccessError` | failed inspect scenario condition | 500 | 2 |
| [`InvalidScenarioConditionChecksum`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionAccessErrors/invalidScenarioConditionChecksum.py) | `ScenarioConditionAccessError` | invalid scenario condition checksum | 422 | 3 |
| [`ScenarioConditionAccessDenied`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionAccessErrors/scenarioConditionAccessDenied.py) | `ScenarioConditionAccessError` | scenario condition access denied | 403 | 3 |

Attributs ajoutés par `InvalidScenarioConditionChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### scenarioConditionComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionComparisonError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionComparisonErrors/scenarioConditionComparisonError.py) | `ClassComparisonError`, `ScenarioConditionError` | scenario condition comparison error | 500 | 2 |
| [`FailedCheckScenarioConditionDiff`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionComparisonErrors/failedCheckScenarioConditionDiff.py) | `ScenarioConditionComparisonError` | failed check scenario condition diff | 500 | 2 |
| [`FailedCheckScenarioConditionEquality`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionComparisonErrors/failedCheckScenarioConditionEquality.py) | `ScenarioConditionComparisonError` | failed check scenario condition equality | 500 | 2 |
| [`IncompatibleScenarioConditionComparison`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionComparisonErrors/incompatibleScenarioConditionComparison.py) | `ScenarioConditionComparisonError` | incompatible scenario condition comparison | 422 | 2 |

### scenarioConditionLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionLifeCycleError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/scenarioConditionLifeCycleError.py) | `ClassLifeCycleError`, `ScenarioConditionError` | scenario condition life cycle error | 500 | 2 |
| [`FailedCloneScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/failedCloneScenarioCondition.py) | `ScenarioConditionLifeCycleError` | failed clone scenario condition | 500 | 2 |
| [`FailedCreateScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/failedCreateScenarioCondition.py) | `ScenarioConditionLifeCycleError` | failed create scenario condition | 500 | 2 |
| [`FailedInitializeScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/failedInitializeScenarioCondition.py) | `ScenarioConditionLifeCycleError` | failed initialize scenario condition | 500 | 2 |
| [`FailedResetScenarioConditionTimeToLive`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/failedResetScenarioConditionTimeToLive.py) | `ScenarioConditionLifeCycleError` | failed reset scenario condition time to live | 500 | 2 |
| [`FailedUpdateScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/failedUpdateScenarioCondition.py) | `ScenarioConditionLifeCycleError` | failed update scenario condition | 500 | 2 |
| [`FailedUpdateScenarioConditionTimeToLive`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/failedUpdateScenarioConditionTimeToLive.py) | `ScenarioConditionLifeCycleError` | failed update scenario condition time to live | 500 | 2 |
| [`ScenarioConditionExpiredError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionLifeCycleErrors/scenarioConditionExpiredError.py) | `ScenarioConditionLifeCycleError` | scenario condition expired error | 410 | 2 |

### scenarioConditionMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionMetadataError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionMetadataErrors/scenarioConditionMetadataError.py) | `ClassMetadataError`, `ScenarioConditionError` | scenario condition metadata error | 500 | 2 |
| [`FailedUpdateScenarioConditionDescription`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionMetadataErrors/failedUpdateScenarioConditionDescription.py) | `ScenarioConditionMetadataError` | failed update scenario condition description | 500 | 2 |
| [`FailedUpdateScenarioConditionExtraData`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionMetadataErrors/failedUpdateScenarioConditionExtraData.py) | `ScenarioConditionMetadataError` | failed update scenario condition extra data | 500 | 2 |
| [`FailedUpdateScenarioConditionIdentity`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionMetadataErrors/failedUpdateScenarioConditionIdentity.py) | `ScenarioConditionMetadataError` | failed update scenario condition identity | 500 | 2 |
| [`FailedUpdateScenarioConditionSourceName`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionMetadataErrors/failedUpdateScenarioConditionSourceName.py) | `ScenarioConditionMetadataError` | failed update scenario condition source name | 500 | 2 |

### scenarioConditionOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionOperationError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionOperationErrors/scenarioConditionOperationError.py) | `ScenarioConditionOperationEvent`, `ScenarioConditionError` | scenario condition operation error |  | 0 |
| [`FailedCheckScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionOperationErrors/failedCheckScenarioCondition.py) | `ScenarioConditionOperationError` | failed check scenario condition | 500 | 2 |
| [`ScenarioConditionNotFound`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionOperationErrors/scenarioConditionNotFound.py) | `ScenarioConditionOperationError` | scenario condition not found | 404 | 2 |

### scenarioConditionSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionSerializationError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionSerializationErrors/scenarioConditionSerializationError.py) | `ClassSerializationError`, `ScenarioConditionError` | scenario condition serialization error | 500 | 2 |
| [`FailedDeserializeScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionSerializationErrors/failedDeserializeScenarioCondition.py) | `ScenarioConditionSerializationError` | failed deserialize scenario condition | 422 | 2 |
| [`FailedSerializeScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionSerializationErrors/failedSerializeScenarioCondition.py) | `ScenarioConditionSerializationError` | failed serialize scenario condition | 500 | 2 |

### scenarioConditionStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionStateError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/scenarioConditionStateError.py) | `ClassStateError`, `ScenarioConditionError` | scenario condition state error |  | 0 |
| [`FailedActivateScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/failedActivateScenarioCondition.py) | `ScenarioConditionStateError` | failed activate scenario condition | 500 | 2 |
| [`FailedChangeScenarioConditionPriority`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/failedChangeScenarioConditionPriority.py) | `ScenarioConditionStateError` | failed change scenario condition priority | 500 | 2 |
| [`FailedChangeScenarioConditionState`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/failedChangeScenarioConditionState.py) | `ScenarioConditionStateError` | failed change scenario condition state | 500 | 2 |
| [`FailedCheckScenarioConditionConformity`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/failedCheckScenarioConditionConformity.py) | `ScenarioConditionStateError` | failed check scenario condition conformity | 500 | 2 |
| [`FailedDisableScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/failedDisableScenarioCondition.py) | `ScenarioConditionStateError` | failed disable scenario condition | 500 | 2 |
| [`FailedLockScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/failedLockScenarioCondition.py) | `ScenarioConditionStateError` | failed lock scenario condition | 500 | 2 |
| [`FailedUnlockScenarioCondition`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/failedUnlockScenarioCondition.py) | `ScenarioConditionStateError` | failed unlock scenario condition | 500 | 2 |
| [`ScenarioConditionActiveError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/scenarioConditionActiveError.py) | `ScenarioConditionStateError` | scenario condition active error | 409 | 2 |
| [`ScenarioConditionInactiveError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/scenarioConditionInactiveError.py) | `ScenarioConditionStateError` | scenario condition inactive error | 409 | 2 |
| [`ScenarioConditionLockedError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/scenarioConditionLockedError.py) | `ScenarioConditionStateError` | scenario condition locked error | 423 | 2 |
| [`ScenarioConditionPriorityError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/scenarioConditionPriorityError.py) | `ScenarioConditionStateError` | scenario condition priority error | 403 | 2 |
| [`ScenarioConditionReadOnlyError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/scenarioConditionReadOnlyError.py) | `ScenarioConditionStateError` | scenario condition read only error | 403 | 2 |
| [`ScenarioConditionUnlockedError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionStateErrors/scenarioConditionUnlockedError.py) | `ScenarioConditionStateError` | scenario condition unlocked error | 409 | 2 |

### scenarioConditionTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioConditionTagsError`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionTagsErrors/scenarioConditionTagsError.py) | `ClassTagsError`, `ScenarioConditionError` | scenario condition tags error | 500 | 2 |
| [`FailedAddScenarioConditionTag`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionTagsErrors/failedAddScenarioConditionTag.py) | `ScenarioConditionTagsError` | failed add scenario condition tag | 500 | 2 |
| [`FailedRemoveScenarioConditionTag`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionTagsErrors/failedRemoveScenarioConditionTag.py) | `ScenarioConditionTagsError` | failed remove scenario condition tag | 500 | 2 |
| [`FailedUpdateScenarioConditionTags`](../../../classes/events/errors/scenarioConditionErrors/scenarioConditionTagsErrors/failedUpdateScenarioConditionTags.py) | `ScenarioConditionTagsError` | failed update scenario condition tags | 500 | 2 |
