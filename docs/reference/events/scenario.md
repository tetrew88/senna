# Référence : events et erreurs, `scenario`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### scenarioEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioEvent`](../../../classes/events/scenarioEvents/scenarioEvent.py) | `ClassEvent` | scenario event |  | 0 |

Attributs ajoutés par `ScenarioEvent` :

- `targetScenarioName` : scenarioName of the target scenario (str)
- `targetScenarioActionsCount` : scenarioActionsCount of the target scenario (int)
- `targetScenarioState` : scenarioState of the target scenario (str: waiting, running, succeeded, failed, stopped)
- `targetScenarioLastExecutionDatetimeIsoFormat` : scenarioLastExecutionDatetimeIsoFormat of the target scenario, in UTC (str, "": never launched)

### scenarioAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioAccessEvent`](../../../classes/events/scenarioEvents/scenarioAccessEvents/scenarioAccessEvent.py) | `ClassAccessEvent`, `ScenarioEvent` | scenario access event |  | 0 |
| [`ScenarioChecksumVerified`](../../../classes/events/scenarioEvents/scenarioAccessEvents/scenarioChecksumVerified.py) | `ScenarioAccessEvent` | scenario checksum verified |  | 0 |
| [`ScenarioInspected`](../../../classes/events/scenarioEvents/scenarioAccessEvents/scenarioInspected.py) | `ScenarioAccessEvent` | scenario inspected |  | 0 |

Attributs ajoutés par `ScenarioChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### scenarioComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioComparisonEvent`](../../../classes/events/scenarioEvents/scenarioComparisonEvents/scenarioComparisonEvent.py) | `ClassComparisonEvent`, `ScenarioEvent` | scenario comparison event |  | 0 |
| [`ScenarioDiffChecked`](../../../classes/events/scenarioEvents/scenarioComparisonEvents/scenarioDiffChecked.py) | `ScenarioComparisonEvent` | scenario diff checked |  | 0 |
| [`ScenarioEqualityChecked`](../../../classes/events/scenarioEvents/scenarioComparisonEvents/scenarioEqualityChecked.py) | `ScenarioComparisonEvent` | scenario equality checked |  | 0 |

Attributs ajoutés par `ScenarioDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ScenarioEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### scenarioLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioLifeCycleEvent`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ScenarioEvent` | scenario life cycle event |  | 0 |
| [`ScenarioCloned`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioCloned.py) | `ScenarioLifeCycleEvent` | scenario cloned |  | 0 |
| [`ScenarioCreated`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioCreated.py) | `ScenarioLifeCycleEvent` | scenario created |  | 0 |
| [`ScenarioExpired`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioExpired.py) | `ScenarioLifeCycleEvent` | scenario expired |  | 0 |
| [`ScenarioInitialized`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioInitialized.py) | `ScenarioLifeCycleEvent` | scenario initialized |  | 0 |
| [`ScenarioTimeToLiveUpdated`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioTimeToLiveUpdated.py) | `ScenarioLifeCycleEvent` | scenario time to live updated |  | 0 |
| [`ScenarioUpdated`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioUpdated.py) | `ScenarioLifeCycleEvent` | scenario updated |  | 0 |
| [`ScenarioTimeToLiveResetted`](../../../classes/events/scenarioEvents/scenarioLifeCycleEvents/scenarioTimeToLiveResetted.py) | `ScenarioTimeToLiveUpdated` | scenario time to live resetted |  | 0 |

Attributs ajoutés par `ScenarioCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ScenarioTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### scenarioMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMetadataEvent`](../../../classes/events/scenarioEvents/scenarioMetadataEvents/scenarioMetadataEvent.py) | `ClassMetadataEvent`, `ScenarioEvent` | scenario metadata event |  | 0 |
| [`ScenarioDescriptionUpdated`](../../../classes/events/scenarioEvents/scenarioMetadataEvents/scenarioDescriptionUpdated.py) | `ScenarioMetadataEvent` | scenario description updated |  | 0 |
| [`ScenarioExtraDataUpdated`](../../../classes/events/scenarioEvents/scenarioMetadataEvents/scenarioExtraDataUpdated.py) | `ScenarioMetadataEvent` | scenario extra data updated |  | 0 |
| [`ScenarioIdentityUpdated`](../../../classes/events/scenarioEvents/scenarioMetadataEvents/scenarioIdentityUpdated.py) | `ScenarioMetadataEvent` | scenario identity updated |  | 0 |
| [`ScenarioSourceNameUpdated`](../../../classes/events/scenarioEvents/scenarioMetadataEvents/scenarioSourceNameUpdated.py) | `ScenarioMetadataEvent` | scenario source name updated |  | 0 |

### scenarioOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioOperationEvent`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioOperationEvent.py) | `ScenarioEvent` | scenario operation event |  | 0 |
| [`ScenarioActionAdded`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioActionAdded.py) | `ScenarioOperationEvent` | scenario action added |  | 0 |
| [`ScenarioActionRemoved`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioActionRemoved.py) | `ScenarioOperationEvent` | scenario action removed |  | 0 |
| [`ScenarioBlocked`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioBlocked.py) | `ScenarioOperationEvent` | scenario blocked |  | 0 |
| [`ScenarioConditionAdded`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioConditionAdded.py) | `ScenarioOperationEvent` | scenario condition added |  | 0 |
| [`ScenarioConditionRemoved`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioConditionRemoved.py) | `ScenarioOperationEvent` | scenario condition removed |  | 0 |
| [`ScenarioExecuted`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioExecuted.py) | `ScenarioOperationEvent` | scenario executed |  | 0 |
| [`ScenarioFailedRepeatedly`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioFailedRepeatedly.py) | `ScenarioOperationEvent` | scenario failed repeatedly |  | 0 |
| [`ScenarioRecovered`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioRecovered.py) | `ScenarioOperationEvent` | scenario recovered |  | 0 |
| [`ScenarioStarted`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioStarted.py) | `ScenarioOperationEvent` | scenario started |  | 0 |
| [`ScenarioStopped`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioStopped.py) | `ScenarioOperationEvent` | scenario stopped |  | 0 |
| [`ScenarioTriggerAdded`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioTriggerAdded.py) | `ScenarioOperationEvent` | scenario trigger added |  | 0 |
| [`ScenarioTriggerRemoved`](../../../classes/events/scenarioEvents/scenarioOperationEvents/scenarioTriggerRemoved.py) | `ScenarioOperationEvent` | scenario trigger removed |  | 0 |

Attributs ajoutés par `ScenarioOperationEvent` :

- `scenarioOperation` : operation performed on the scenario (str: start, stop, end, addAction, removeAction)

Attributs ajoutés par `ScenarioActionAdded` :

- `scenarioActionName` : name of the action added, chosen by the user (str)

Attributs ajoutés par `ScenarioActionRemoved` :

- `scenarioActionName` : name of the action removed, chosen by the user (str)

Attributs ajoutés par `ScenarioBlocked` :

- `scenarioDuration` : duration since the start of the execution, which is still in progress, in seconds (float)

Attributs ajoutés par `ScenarioConditionAdded` :

- `scenarioConditionName` : name of the condition added, chosen by the user (str)

Attributs ajoutés par `ScenarioConditionRemoved` :

- `scenarioConditionName` : name of the condition removed, chosen by the user (str)

Attributs ajoutés par `ScenarioExecuted` :

- `scenarioDuration` : duration of the execution, in seconds (float)

Attributs ajoutés par `ScenarioFailedRepeatedly` :

- `scenarioFailuresCount` : number of executions which have failed, one after the other (int)

Attributs ajoutés par `ScenarioRecovered` :

- `scenarioProblem` : problem which is ended, see SCENARIO\_PROBLEMS (str: blocked, failed)

Attributs ajoutés par `ScenarioTriggerAdded` :

- `scenarioTriggerName` : name of the trigger added, chosen by the user (str)

Attributs ajoutés par `ScenarioTriggerRemoved` :

- `scenarioTriggerName` : name of the trigger removed, chosen by the user (str)

### scenarioSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioSerializationEvent`](../../../classes/events/scenarioEvents/scenarioSerializationEvents/scenarioSerializationEvent.py) | `ClassSerializationEvent`, `ScenarioEvent` | scenario serialization event |  | 0 |
| [`ScenarioDeserialized`](../../../classes/events/scenarioEvents/scenarioSerializationEvents/scenarioDeserialized.py) | `ScenarioSerializationEvent` | scenario deserialized |  | 0 |
| [`ScenarioSerialized`](../../../classes/events/scenarioEvents/scenarioSerializationEvents/scenarioSerialized.py) | `ScenarioSerializationEvent` | scenario serialized |  | 0 |

### scenarioStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioStateEvent`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioStateEvent.py) | `ClassStateEvent`, `ScenarioEvent` | scenario state event |  | 0 |
| [`ScenarioModificationDenied`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioModificationDenied.py) | `ScenarioStateEvent` | scenario modification denied |  | 2 |
| [`ScenarioStateChanged`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioStateChanged.py) | `ScenarioStateEvent` | scenario state changed |  | 0 |
| [`ScenarioActivated`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioActivated.py) | `ScenarioStateChanged` | scenario activated |  | 0 |
| [`ScenarioConformityChecked`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioConformityChecked.py) | `ScenarioStateChanged` | scenario conformity checked |  | 0 |
| [`ScenarioDisabled`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioDisabled.py) | `ScenarioStateChanged` | scenario disabled |  | 0 |
| [`ScenarioLocked`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioLocked.py) | `ScenarioStateChanged` | scenario locked |  | 0 |
| [`ScenarioPriorityChanged`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioPriorityChanged.py) | `ScenarioStateChanged` | scenario priority changed |  | 0 |
| [`ScenarioUnlocked`](../../../classes/events/scenarioEvents/scenarioStateEvents/scenarioUnlocked.py) | `ScenarioStateChanged` | scenario unlocked |  | 0 |

### scenarioStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioStorageEvent`](../../../classes/events/scenarioEvents/scenarioStorageEvents/scenarioStorageEvent.py) | `ClassStorageEvent`, `ScenarioEvent` | scenario storage event |  | 0 |
| [`ScenarioLoaded`](../../../classes/events/scenarioEvents/scenarioStorageEvents/scenarioLoaded.py) | `ScenarioStorageEvent` | scenario loaded |  | 0 |
| [`ScenarioRegistered`](../../../classes/events/scenarioEvents/scenarioStorageEvents/scenarioRegistered.py) | `ScenarioStorageEvent` | scenario registered |  | 0 |
| [`ScenarioSaved`](../../../classes/events/scenarioEvents/scenarioStorageEvents/scenarioSaved.py) | `ScenarioStorageEvent` | scenario saved |  | 0 |
| [`ScenarioUnregistered`](../../../classes/events/scenarioEvents/scenarioStorageEvents/scenarioUnregistered.py) | `ScenarioStorageEvent` | scenario unregistered |  | 0 |

### scenarioTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTagsEvent`](../../../classes/events/scenarioEvents/scenarioTagsEvents/scenarioTagsEvent.py) | `ClassTagsEvent`, `ScenarioEvent` | scenario tags event |  | 0 |
| [`ScenarioTagAdded`](../../../classes/events/scenarioEvents/scenarioTagsEvents/scenarioTagAdded.py) | `ScenarioTagsEvent` | scenario tag added |  | 0 |
| [`ScenarioTagRemoved`](../../../classes/events/scenarioEvents/scenarioTagsEvents/scenarioTagRemoved.py) | `ScenarioTagsEvent` | scenario tag removed |  | 0 |
| [`ScenarioTagsUpdated`](../../../classes/events/scenarioEvents/scenarioTagsEvents/scenarioTagsUpdated.py) | `ScenarioTagsEvent` | scenario tags updated |  | 0 |

## Erreurs

### scenarioErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioError`](../../../classes/events/errors/scenarioErrors/scenarioError.py) | `ScenarioEvent`, `ClassError` | scenario error |  | 0 |
| [`ScenarioAttributeNotConform`](../../../classes/events/errors/scenarioErrors/scenarioAttributeNotConform.py) | `ClassAttributeNotConform`, `ScenarioError` | scenario attribute not conform | 422 | 2 |
| [`ScenarioNotConform`](../../../classes/events/errors/scenarioErrors/scenarioNotConform.py) | `ClassNotConform`, `ScenarioError` | scenario not conform | 422 | 3 |

### scenarioAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioAccessError`](../../../classes/events/errors/scenarioErrors/scenarioAccessErrors/scenarioAccessError.py) | `ClassAccessError`, `ScenarioError` | scenario access error | 403 | 2 |
| [`FailedCheckScenarioChecksum`](../../../classes/events/errors/scenarioErrors/scenarioAccessErrors/failedCheckScenarioChecksum.py) | `ScenarioAccessError` | failed check scenario checksum | 500 | 2 |
| [`FailedInspectScenario`](../../../classes/events/errors/scenarioErrors/scenarioAccessErrors/failedInspectScenario.py) | `ScenarioAccessError` | failed inspect scenario | 500 | 2 |
| [`InvalidScenarioChecksum`](../../../classes/events/errors/scenarioErrors/scenarioAccessErrors/invalidScenarioChecksum.py) | `ScenarioAccessError` | invalid scenario checksum | 422 | 3 |
| [`ScenarioAccessDenied`](../../../classes/events/errors/scenarioErrors/scenarioAccessErrors/scenarioAccessDenied.py) | `ScenarioAccessError` | scenario access denied | 403 | 3 |

Attributs ajoutés par `InvalidScenarioChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### scenarioComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioComparisonError`](../../../classes/events/errors/scenarioErrors/scenarioComparisonErrors/scenarioComparisonError.py) | `ClassComparisonError`, `ScenarioError` | scenario comparison error | 500 | 2 |
| [`FailedCheckScenarioDiff`](../../../classes/events/errors/scenarioErrors/scenarioComparisonErrors/failedCheckScenarioDiff.py) | `ScenarioComparisonError` | failed check scenario diff | 500 | 2 |
| [`FailedCheckScenarioEquality`](../../../classes/events/errors/scenarioErrors/scenarioComparisonErrors/failedCheckScenarioEquality.py) | `ScenarioComparisonError` | failed check scenario equality | 500 | 2 |
| [`IncompatibleScenarioComparison`](../../../classes/events/errors/scenarioErrors/scenarioComparisonErrors/incompatibleScenarioComparison.py) | `ScenarioComparisonError` | incompatible scenario comparison | 422 | 2 |

### scenarioLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioLifeCycleError`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/scenarioLifeCycleError.py) | `ClassLifeCycleError`, `ScenarioError` | scenario life cycle error | 500 | 2 |
| [`FailedCloneScenario`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/failedCloneScenario.py) | `ScenarioLifeCycleError` | failed clone scenario | 500 | 2 |
| [`FailedCreateScenario`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/failedCreateScenario.py) | `ScenarioLifeCycleError` | failed create scenario | 500 | 2 |
| [`FailedInitializeScenario`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/failedInitializeScenario.py) | `ScenarioLifeCycleError` | failed initialize scenario | 500 | 2 |
| [`FailedResetScenarioTimeToLive`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/failedResetScenarioTimeToLive.py) | `ScenarioLifeCycleError` | failed reset scenario time to live | 500 | 2 |
| [`FailedUpdateScenario`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/failedUpdateScenario.py) | `ScenarioLifeCycleError` | failed update scenario | 500 | 2 |
| [`FailedUpdateScenarioTimeToLive`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/failedUpdateScenarioTimeToLive.py) | `ScenarioLifeCycleError` | failed update scenario time to live | 500 | 2 |
| [`ScenarioExpiredError`](../../../classes/events/errors/scenarioErrors/scenarioLifeCycleErrors/scenarioExpiredError.py) | `ScenarioLifeCycleError` | scenario expired error | 410 | 2 |

### scenarioMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMetadataError`](../../../classes/events/errors/scenarioErrors/scenarioMetadataErrors/scenarioMetadataError.py) | `ClassMetadataError`, `ScenarioError` | scenario metadata error | 500 | 2 |
| [`FailedUpdateScenarioDescription`](../../../classes/events/errors/scenarioErrors/scenarioMetadataErrors/failedUpdateScenarioDescription.py) | `ScenarioMetadataError` | failed update scenario description | 500 | 2 |
| [`FailedUpdateScenarioExtraData`](../../../classes/events/errors/scenarioErrors/scenarioMetadataErrors/failedUpdateScenarioExtraData.py) | `ScenarioMetadataError` | failed update scenario extra data | 500 | 2 |
| [`FailedUpdateScenarioIdentity`](../../../classes/events/errors/scenarioErrors/scenarioMetadataErrors/failedUpdateScenarioIdentity.py) | `ScenarioMetadataError` | failed update scenario identity | 500 | 2 |
| [`FailedUpdateScenarioSourceName`](../../../classes/events/errors/scenarioErrors/scenarioMetadataErrors/failedUpdateScenarioSourceName.py) | `ScenarioMetadataError` | failed update scenario source name | 500 | 2 |

### scenarioOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioOperationError`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/scenarioOperationError.py) | `ScenarioOperationEvent`, `ScenarioError` | scenario operation error |  | 0 |
| [`FailedAddScenarioAction`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedAddScenarioAction.py) | `ScenarioOperationError` | failed add scenario action | 500 | 2 |
| [`FailedAddScenarioCondition`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedAddScenarioCondition.py) | `ScenarioOperationError` | failed add scenario condition | 500 | 2 |
| [`FailedAddScenarioTrigger`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedAddScenarioTrigger.py) | `ScenarioOperationError` | failed add scenario trigger | 500 | 2 |
| [`FailedExecuteScenario`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedExecuteScenario.py) | `ScenarioOperationError` | failed execute scenario | 500 | 2 |
| [`FailedRemoveScenarioAction`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedRemoveScenarioAction.py) | `ScenarioOperationError` | failed remove scenario action | 500 | 2 |
| [`FailedRemoveScenarioCondition`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedRemoveScenarioCondition.py) | `ScenarioOperationError` | failed remove scenario condition | 500 | 2 |
| [`FailedRemoveScenarioTrigger`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedRemoveScenarioTrigger.py) | `ScenarioOperationError` | failed remove scenario trigger | 500 | 2 |
| [`FailedStartScenario`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/failedStartScenario.py) | `ScenarioOperationError` | failed start scenario | 500 | 2 |
| [`ScenarioAlreadyExists`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/scenarioAlreadyExists.py) | `ScenarioOperationError` | scenario already exists | 409 | 2 |
| [`ScenarioNotFound`](../../../classes/events/errors/scenarioErrors/scenarioOperationErrors/scenarioNotFound.py) | `ScenarioOperationError` | scenario not found | 404 | 2 |

### scenarioSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioSerializationError`](../../../classes/events/errors/scenarioErrors/scenarioSerializationErrors/scenarioSerializationError.py) | `ClassSerializationError`, `ScenarioError` | scenario serialization error | 500 | 2 |
| [`FailedDeserializeScenario`](../../../classes/events/errors/scenarioErrors/scenarioSerializationErrors/failedDeserializeScenario.py) | `ScenarioSerializationError` | failed deserialize scenario | 422 | 2 |
| [`FailedSerializeScenario`](../../../classes/events/errors/scenarioErrors/scenarioSerializationErrors/failedSerializeScenario.py) | `ScenarioSerializationError` | failed serialize scenario | 500 | 2 |

### scenarioStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioStateError`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/scenarioStateError.py) | `ClassStateError`, `ScenarioError` | scenario state error |  | 0 |
| [`FailedActivateScenario`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/failedActivateScenario.py) | `ScenarioStateError` | failed activate scenario | 500 | 2 |
| [`FailedChangeScenarioPriority`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/failedChangeScenarioPriority.py) | `ScenarioStateError` | failed change scenario priority | 500 | 2 |
| [`FailedChangeScenarioState`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/failedChangeScenarioState.py) | `ScenarioStateError` | failed change scenario state | 500 | 2 |
| [`FailedCheckScenarioConformity`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/failedCheckScenarioConformity.py) | `ScenarioStateError` | failed check scenario conformity | 500 | 2 |
| [`FailedDisableScenario`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/failedDisableScenario.py) | `ScenarioStateError` | failed disable scenario | 500 | 2 |
| [`FailedLockScenario`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/failedLockScenario.py) | `ScenarioStateError` | failed lock scenario | 500 | 2 |
| [`FailedUnlockScenario`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/failedUnlockScenario.py) | `ScenarioStateError` | failed unlock scenario | 500 | 2 |
| [`ScenarioActiveError`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/scenarioActiveError.py) | `ScenarioStateError` | scenario active error | 409 | 2 |
| [`ScenarioInactiveError`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/scenarioInactiveError.py) | `ScenarioStateError` | scenario inactive error | 409 | 2 |
| [`ScenarioLockedError`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/scenarioLockedError.py) | `ScenarioStateError` | scenario locked error | 423 | 2 |
| [`ScenarioPriorityError`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/scenarioPriorityError.py) | `ScenarioStateError` | scenario priority error | 403 | 2 |
| [`ScenarioReadOnlyError`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/scenarioReadOnlyError.py) | `ScenarioStateError` | scenario read only error | 403 | 2 |
| [`ScenarioUnlockedError`](../../../classes/events/errors/scenarioErrors/scenarioStateErrors/scenarioUnlockedError.py) | `ScenarioStateError` | scenario unlocked error | 409 | 2 |

### scenarioStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioStorageError`](../../../classes/events/errors/scenarioErrors/scenarioStorageErrors/scenarioStorageError.py) | `ClassStorageError`, `ScenarioError` | scenario storage error | 500 | 2 |
| [`FailedLoadScenario`](../../../classes/events/errors/scenarioErrors/scenarioStorageErrors/failedLoadScenario.py) | `ScenarioStorageError` | failed load scenario | 500 | 2 |
| [`FailedRegisterScenario`](../../../classes/events/errors/scenarioErrors/scenarioStorageErrors/failedRegisterScenario.py) | `ScenarioStorageError` | failed register scenario | 500 | 2 |
| [`FailedSaveScenario`](../../../classes/events/errors/scenarioErrors/scenarioStorageErrors/failedSaveScenario.py) | `ScenarioStorageError` | failed save scenario | 500 | 2 |
| [`FailedUnregisterScenario`](../../../classes/events/errors/scenarioErrors/scenarioStorageErrors/failedUnregisterScenario.py) | `ScenarioStorageError` | failed unregister scenario | 500 | 2 |

### scenarioTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTagsError`](../../../classes/events/errors/scenarioErrors/scenarioTagsErrors/scenarioTagsError.py) | `ClassTagsError`, `ScenarioError` | scenario tags error | 500 | 2 |
| [`FailedAddScenarioTag`](../../../classes/events/errors/scenarioErrors/scenarioTagsErrors/failedAddScenarioTag.py) | `ScenarioTagsError` | failed add scenario tag | 500 | 2 |
| [`FailedRemoveScenarioTag`](../../../classes/events/errors/scenarioErrors/scenarioTagsErrors/failedRemoveScenarioTag.py) | `ScenarioTagsError` | failed remove scenario tag | 500 | 2 |
| [`FailedUpdateScenarioTags`](../../../classes/events/errors/scenarioErrors/scenarioTagsErrors/failedUpdateScenarioTags.py) | `ScenarioTagsError` | failed update scenario tags | 500 | 2 |
