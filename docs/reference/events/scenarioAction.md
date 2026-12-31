# Référence : events et erreurs, `scenarioAction`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### scenarioActionEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionEvent`](../../../classes/events/scenarioActionEvents/scenarioActionEvent.py) | `ClassEvent` | scenario action event |  | 0 |

Attributs ajoutés par `ScenarioActionEvent` :

- `targetScenarioActionName` : scenarioActionName of the target scenario action (str)

### scenarioActionAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionAccessEvent`](../../../classes/events/scenarioActionEvents/scenarioActionAccessEvents/scenarioActionAccessEvent.py) | `ClassAccessEvent`, `ScenarioActionEvent` | scenario action access event |  | 0 |
| [`ScenarioActionChecksumVerified`](../../../classes/events/scenarioActionEvents/scenarioActionAccessEvents/scenarioActionChecksumVerified.py) | `ScenarioActionAccessEvent` | scenario action checksum verified |  | 0 |
| [`ScenarioActionInspected`](../../../classes/events/scenarioActionEvents/scenarioActionAccessEvents/scenarioActionInspected.py) | `ScenarioActionAccessEvent` | scenario action inspected |  | 0 |

Attributs ajoutés par `ScenarioActionChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### scenarioActionComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionComparisonEvent`](../../../classes/events/scenarioActionEvents/scenarioActionComparisonEvents/scenarioActionComparisonEvent.py) | `ClassComparisonEvent`, `ScenarioActionEvent` | scenario action comparison event |  | 0 |
| [`ScenarioActionDiffChecked`](../../../classes/events/scenarioActionEvents/scenarioActionComparisonEvents/scenarioActionDiffChecked.py) | `ScenarioActionComparisonEvent` | scenario action diff checked |  | 0 |
| [`ScenarioActionEqualityChecked`](../../../classes/events/scenarioActionEvents/scenarioActionComparisonEvents/scenarioActionEqualityChecked.py) | `ScenarioActionComparisonEvent` | scenario action equality checked |  | 0 |

Attributs ajoutés par `ScenarioActionDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ScenarioActionEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### scenarioActionLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionLifeCycleEvent`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ScenarioActionEvent` | scenario action life cycle event |  | 0 |
| [`ScenarioActionCloned`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionCloned.py) | `ScenarioActionLifeCycleEvent` | scenario action cloned |  | 0 |
| [`ScenarioActionCreated`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionCreated.py) | `ScenarioActionLifeCycleEvent` | scenario action created |  | 0 |
| [`ScenarioActionExpired`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionExpired.py) | `ScenarioActionLifeCycleEvent` | scenario action expired |  | 0 |
| [`ScenarioActionInitialized`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionInitialized.py) | `ScenarioActionLifeCycleEvent` | scenario action initialized |  | 0 |
| [`ScenarioActionTimeToLiveUpdated`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionTimeToLiveUpdated.py) | `ScenarioActionLifeCycleEvent` | scenario action time to live updated |  | 0 |
| [`ScenarioActionUpdated`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionUpdated.py) | `ScenarioActionLifeCycleEvent` | scenario action updated |  | 0 |
| [`ScenarioActionTimeToLiveResetted`](../../../classes/events/scenarioActionEvents/scenarioActionLifeCycleEvents/scenarioActionTimeToLiveResetted.py) | `ScenarioActionTimeToLiveUpdated` | scenario action time to live resetted |  | 0 |

Attributs ajoutés par `ScenarioActionCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ScenarioActionTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### scenarioActionMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionMetadataEvent`](../../../classes/events/scenarioActionEvents/scenarioActionMetadataEvents/scenarioActionMetadataEvent.py) | `ClassMetadataEvent`, `ScenarioActionEvent` | scenario action metadata event |  | 0 |
| [`ScenarioActionDescriptionUpdated`](../../../classes/events/scenarioActionEvents/scenarioActionMetadataEvents/scenarioActionDescriptionUpdated.py) | `ScenarioActionMetadataEvent` | scenario action description updated |  | 0 |
| [`ScenarioActionExtraDataUpdated`](../../../classes/events/scenarioActionEvents/scenarioActionMetadataEvents/scenarioActionExtraDataUpdated.py) | `ScenarioActionMetadataEvent` | scenario action extra data updated |  | 0 |
| [`ScenarioActionIdentityUpdated`](../../../classes/events/scenarioActionEvents/scenarioActionMetadataEvents/scenarioActionIdentityUpdated.py) | `ScenarioActionMetadataEvent` | scenario action identity updated |  | 0 |
| [`ScenarioActionSourceNameUpdated`](../../../classes/events/scenarioActionEvents/scenarioActionMetadataEvents/scenarioActionSourceNameUpdated.py) | `ScenarioActionMetadataEvent` | scenario action source name updated |  | 0 |

### scenarioActionOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionOperationEvent`](../../../classes/events/scenarioActionEvents/scenarioActionOperationEvents/scenarioActionOperationEvent.py) | `ScenarioActionEvent` | scenario action operation event |  | 0 |
| [`ScenarioActionExecuted`](../../../classes/events/scenarioActionEvents/scenarioActionOperationEvents/scenarioActionExecuted.py) | `ScenarioActionOperationEvent` | scenario action executed |  | 0 |
| [`ScenarioActionStarted`](../../../classes/events/scenarioActionEvents/scenarioActionOperationEvents/scenarioActionStarted.py) | `ScenarioActionOperationEvent` | scenario action started |  | 0 |

Attributs ajoutés par `ScenarioActionOperationEvent` :

- `scenarioActionOperation` : operation performed on the scenario action (str: start, end)

Attributs ajoutés par `ScenarioActionExecuted` :

- `scenarioActionDuration` : duration of the action, in seconds (float)

### scenarioActionSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionSerializationEvent`](../../../classes/events/scenarioActionEvents/scenarioActionSerializationEvents/scenarioActionSerializationEvent.py) | `ClassSerializationEvent`, `ScenarioActionEvent` | scenario action serialization event |  | 0 |
| [`ScenarioActionDeserialized`](../../../classes/events/scenarioActionEvents/scenarioActionSerializationEvents/scenarioActionDeserialized.py) | `ScenarioActionSerializationEvent` | scenario action deserialized |  | 0 |
| [`ScenarioActionSerialized`](../../../classes/events/scenarioActionEvents/scenarioActionSerializationEvents/scenarioActionSerialized.py) | `ScenarioActionSerializationEvent` | scenario action serialized |  | 0 |

### scenarioActionStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionStateEvent`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionStateEvent.py) | `ClassStateEvent`, `ScenarioActionEvent` | scenario action state event |  | 0 |
| [`ScenarioActionModificationDenied`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionModificationDenied.py) | `ScenarioActionStateEvent` | scenario action modification denied |  | 2 |
| [`ScenarioActionStateChanged`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionStateChanged.py) | `ScenarioActionStateEvent` | scenario action state changed |  | 0 |
| [`ScenarioActionActivated`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionActivated.py) | `ScenarioActionStateChanged` | scenario action activated |  | 0 |
| [`ScenarioActionConformityChecked`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionConformityChecked.py) | `ScenarioActionStateChanged` | scenario action conformity checked |  | 0 |
| [`ScenarioActionDisabled`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionDisabled.py) | `ScenarioActionStateChanged` | scenario action disabled |  | 0 |
| [`ScenarioActionLocked`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionLocked.py) | `ScenarioActionStateChanged` | scenario action locked |  | 0 |
| [`ScenarioActionPriorityChanged`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionPriorityChanged.py) | `ScenarioActionStateChanged` | scenario action priority changed |  | 0 |
| [`ScenarioActionUnlocked`](../../../classes/events/scenarioActionEvents/scenarioActionStateEvents/scenarioActionUnlocked.py) | `ScenarioActionStateChanged` | scenario action unlocked |  | 0 |

### scenarioActionTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionTagsEvent`](../../../classes/events/scenarioActionEvents/scenarioActionTagsEvents/scenarioActionTagsEvent.py) | `ClassTagsEvent`, `ScenarioActionEvent` | scenario action tags event |  | 0 |
| [`ScenarioActionTagAdded`](../../../classes/events/scenarioActionEvents/scenarioActionTagsEvents/scenarioActionTagAdded.py) | `ScenarioActionTagsEvent` | scenario action tag added |  | 0 |
| [`ScenarioActionTagRemoved`](../../../classes/events/scenarioActionEvents/scenarioActionTagsEvents/scenarioActionTagRemoved.py) | `ScenarioActionTagsEvent` | scenario action tag removed |  | 0 |
| [`ScenarioActionTagsUpdated`](../../../classes/events/scenarioActionEvents/scenarioActionTagsEvents/scenarioActionTagsUpdated.py) | `ScenarioActionTagsEvent` | scenario action tags updated |  | 0 |

## Erreurs

### scenarioActionErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionError.py) | `ScenarioActionEvent`, `ClassError` | scenario action error |  | 0 |
| [`ScenarioActionAttributeNotConform`](../../../classes/events/errors/scenarioActionErrors/scenarioActionAttributeNotConform.py) | `ClassAttributeNotConform`, `ScenarioActionError` | scenario action attribute not conform | 422 | 2 |
| [`ScenarioActionNotConform`](../../../classes/events/errors/scenarioActionErrors/scenarioActionNotConform.py) | `ClassNotConform`, `ScenarioActionError` | scenario action not conform | 422 | 3 |

### scenarioActionAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionAccessError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionAccessErrors/scenarioActionAccessError.py) | `ClassAccessError`, `ScenarioActionError` | scenario action access error | 403 | 2 |
| [`FailedCheckScenarioActionChecksum`](../../../classes/events/errors/scenarioActionErrors/scenarioActionAccessErrors/failedCheckScenarioActionChecksum.py) | `ScenarioActionAccessError` | failed check scenario action checksum | 500 | 2 |
| [`FailedInspectScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionAccessErrors/failedInspectScenarioAction.py) | `ScenarioActionAccessError` | failed inspect scenario action | 500 | 2 |
| [`InvalidScenarioActionChecksum`](../../../classes/events/errors/scenarioActionErrors/scenarioActionAccessErrors/invalidScenarioActionChecksum.py) | `ScenarioActionAccessError` | invalid scenario action checksum | 422 | 3 |
| [`ScenarioActionAccessDenied`](../../../classes/events/errors/scenarioActionErrors/scenarioActionAccessErrors/scenarioActionAccessDenied.py) | `ScenarioActionAccessError` | scenario action access denied | 403 | 3 |

Attributs ajoutés par `InvalidScenarioActionChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### scenarioActionComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionComparisonError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionComparisonErrors/scenarioActionComparisonError.py) | `ClassComparisonError`, `ScenarioActionError` | scenario action comparison error | 500 | 2 |
| [`FailedCheckScenarioActionDiff`](../../../classes/events/errors/scenarioActionErrors/scenarioActionComparisonErrors/failedCheckScenarioActionDiff.py) | `ScenarioActionComparisonError` | failed check scenario action diff | 500 | 2 |
| [`FailedCheckScenarioActionEquality`](../../../classes/events/errors/scenarioActionErrors/scenarioActionComparisonErrors/failedCheckScenarioActionEquality.py) | `ScenarioActionComparisonError` | failed check scenario action equality | 500 | 2 |
| [`IncompatibleScenarioActionComparison`](../../../classes/events/errors/scenarioActionErrors/scenarioActionComparisonErrors/incompatibleScenarioActionComparison.py) | `ScenarioActionComparisonError` | incompatible scenario action comparison | 422 | 2 |

### scenarioActionLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionLifeCycleError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/scenarioActionLifeCycleError.py) | `ClassLifeCycleError`, `ScenarioActionError` | scenario action life cycle error | 500 | 2 |
| [`FailedCloneScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/failedCloneScenarioAction.py) | `ScenarioActionLifeCycleError` | failed clone scenario action | 500 | 2 |
| [`FailedCreateScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/failedCreateScenarioAction.py) | `ScenarioActionLifeCycleError` | failed create scenario action | 500 | 2 |
| [`FailedInitializeScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/failedInitializeScenarioAction.py) | `ScenarioActionLifeCycleError` | failed initialize scenario action | 500 | 2 |
| [`FailedResetScenarioActionTimeToLive`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/failedResetScenarioActionTimeToLive.py) | `ScenarioActionLifeCycleError` | failed reset scenario action time to live | 500 | 2 |
| [`FailedUpdateScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/failedUpdateScenarioAction.py) | `ScenarioActionLifeCycleError` | failed update scenario action | 500 | 2 |
| [`FailedUpdateScenarioActionTimeToLive`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/failedUpdateScenarioActionTimeToLive.py) | `ScenarioActionLifeCycleError` | failed update scenario action time to live | 500 | 2 |
| [`ScenarioActionExpiredError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionLifeCycleErrors/scenarioActionExpiredError.py) | `ScenarioActionLifeCycleError` | scenario action expired error | 410 | 2 |

### scenarioActionMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionMetadataError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionMetadataErrors/scenarioActionMetadataError.py) | `ClassMetadataError`, `ScenarioActionError` | scenario action metadata error | 500 | 2 |
| [`FailedUpdateScenarioActionDescription`](../../../classes/events/errors/scenarioActionErrors/scenarioActionMetadataErrors/failedUpdateScenarioActionDescription.py) | `ScenarioActionMetadataError` | failed update scenario action description | 500 | 2 |
| [`FailedUpdateScenarioActionExtraData`](../../../classes/events/errors/scenarioActionErrors/scenarioActionMetadataErrors/failedUpdateScenarioActionExtraData.py) | `ScenarioActionMetadataError` | failed update scenario action extra data | 500 | 2 |
| [`FailedUpdateScenarioActionIdentity`](../../../classes/events/errors/scenarioActionErrors/scenarioActionMetadataErrors/failedUpdateScenarioActionIdentity.py) | `ScenarioActionMetadataError` | failed update scenario action identity | 500 | 2 |
| [`FailedUpdateScenarioActionSourceName`](../../../classes/events/errors/scenarioActionErrors/scenarioActionMetadataErrors/failedUpdateScenarioActionSourceName.py) | `ScenarioActionMetadataError` | failed update scenario action source name | 500 | 2 |

### scenarioActionOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionOperationError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionOperationErrors/scenarioActionOperationError.py) | `ScenarioActionOperationEvent`, `ScenarioActionError` | scenario action operation error |  | 0 |
| [`FailedExecuteScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionOperationErrors/failedExecuteScenarioAction.py) | `ScenarioActionOperationError` | failed execute scenario action | 500 | 2 |
| [`FailedStartScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionOperationErrors/failedStartScenarioAction.py) | `ScenarioActionOperationError` | failed start scenario action | 500 | 2 |
| [`ScenarioActionNotFound`](../../../classes/events/errors/scenarioActionErrors/scenarioActionOperationErrors/scenarioActionNotFound.py) | `ScenarioActionOperationError` | scenario action not found | 404 | 2 |

### scenarioActionSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionSerializationError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionSerializationErrors/scenarioActionSerializationError.py) | `ClassSerializationError`, `ScenarioActionError` | scenario action serialization error | 500 | 2 |
| [`FailedDeserializeScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionSerializationErrors/failedDeserializeScenarioAction.py) | `ScenarioActionSerializationError` | failed deserialize scenario action | 422 | 2 |
| [`FailedSerializeScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionSerializationErrors/failedSerializeScenarioAction.py) | `ScenarioActionSerializationError` | failed serialize scenario action | 500 | 2 |

### scenarioActionStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionStateError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/scenarioActionStateError.py) | `ClassStateError`, `ScenarioActionError` | scenario action state error |  | 0 |
| [`FailedActivateScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/failedActivateScenarioAction.py) | `ScenarioActionStateError` | failed activate scenario action | 500 | 2 |
| [`FailedChangeScenarioActionPriority`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/failedChangeScenarioActionPriority.py) | `ScenarioActionStateError` | failed change scenario action priority | 500 | 2 |
| [`FailedChangeScenarioActionState`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/failedChangeScenarioActionState.py) | `ScenarioActionStateError` | failed change scenario action state | 500 | 2 |
| [`FailedCheckScenarioActionConformity`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/failedCheckScenarioActionConformity.py) | `ScenarioActionStateError` | failed check scenario action conformity | 500 | 2 |
| [`FailedDisableScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/failedDisableScenarioAction.py) | `ScenarioActionStateError` | failed disable scenario action | 500 | 2 |
| [`FailedLockScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/failedLockScenarioAction.py) | `ScenarioActionStateError` | failed lock scenario action | 500 | 2 |
| [`FailedUnlockScenarioAction`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/failedUnlockScenarioAction.py) | `ScenarioActionStateError` | failed unlock scenario action | 500 | 2 |
| [`ScenarioActionActiveError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/scenarioActionActiveError.py) | `ScenarioActionStateError` | scenario action active error | 409 | 2 |
| [`ScenarioActionInactiveError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/scenarioActionInactiveError.py) | `ScenarioActionStateError` | scenario action inactive error | 409 | 2 |
| [`ScenarioActionLockedError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/scenarioActionLockedError.py) | `ScenarioActionStateError` | scenario action locked error | 423 | 2 |
| [`ScenarioActionPriorityError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/scenarioActionPriorityError.py) | `ScenarioActionStateError` | scenario action priority error | 403 | 2 |
| [`ScenarioActionReadOnlyError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/scenarioActionReadOnlyError.py) | `ScenarioActionStateError` | scenario action read only error | 403 | 2 |
| [`ScenarioActionUnlockedError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionStateErrors/scenarioActionUnlockedError.py) | `ScenarioActionStateError` | scenario action unlocked error | 409 | 2 |

### scenarioActionTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioActionTagsError`](../../../classes/events/errors/scenarioActionErrors/scenarioActionTagsErrors/scenarioActionTagsError.py) | `ClassTagsError`, `ScenarioActionError` | scenario action tags error | 500 | 2 |
| [`FailedAddScenarioActionTag`](../../../classes/events/errors/scenarioActionErrors/scenarioActionTagsErrors/failedAddScenarioActionTag.py) | `ScenarioActionTagsError` | failed add scenario action tag | 500 | 2 |
| [`FailedRemoveScenarioActionTag`](../../../classes/events/errors/scenarioActionErrors/scenarioActionTagsErrors/failedRemoveScenarioActionTag.py) | `ScenarioActionTagsError` | failed remove scenario action tag | 500 | 2 |
| [`FailedUpdateScenarioActionTags`](../../../classes/events/errors/scenarioActionErrors/scenarioActionTagsErrors/failedUpdateScenarioActionTags.py) | `ScenarioActionTagsError` | failed update scenario action tags | 500 | 2 |
