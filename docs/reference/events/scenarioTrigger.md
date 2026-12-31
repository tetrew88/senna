# Référence : events et erreurs, `scenarioTrigger`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### scenarioTriggerEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerEvent.py) | `ClassEvent` | scenario trigger event |  | 0 |

Attributs ajoutés par `ScenarioTriggerEvent` :

- `targetScenarioTriggerName` : scenarioTriggerName of the target scenario trigger (str)

### scenarioTriggerAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerAccessEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerAccessEvents/scenarioTriggerAccessEvent.py) | `ClassAccessEvent`, `ScenarioTriggerEvent` | scenario trigger access event |  | 0 |
| [`ScenarioTriggerChecksumVerified`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerAccessEvents/scenarioTriggerChecksumVerified.py) | `ScenarioTriggerAccessEvent` | scenario trigger checksum verified |  | 0 |
| [`ScenarioTriggerInspected`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerAccessEvents/scenarioTriggerInspected.py) | `ScenarioTriggerAccessEvent` | scenario trigger inspected |  | 0 |

Attributs ajoutés par `ScenarioTriggerChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### scenarioTriggerComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerComparisonEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerComparisonEvents/scenarioTriggerComparisonEvent.py) | `ClassComparisonEvent`, `ScenarioTriggerEvent` | scenario trigger comparison event |  | 0 |
| [`ScenarioTriggerDiffChecked`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerComparisonEvents/scenarioTriggerDiffChecked.py) | `ScenarioTriggerComparisonEvent` | scenario trigger diff checked |  | 0 |
| [`ScenarioTriggerEqualityChecked`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerComparisonEvents/scenarioTriggerEqualityChecked.py) | `ScenarioTriggerComparisonEvent` | scenario trigger equality checked |  | 0 |

Attributs ajoutés par `ScenarioTriggerDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ScenarioTriggerEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### scenarioTriggerLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerLifeCycleEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ScenarioTriggerEvent` | scenario trigger life cycle event |  | 0 |
| [`ScenarioTriggerCloned`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerCloned.py) | `ScenarioTriggerLifeCycleEvent` | scenario trigger cloned |  | 0 |
| [`ScenarioTriggerCreated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerCreated.py) | `ScenarioTriggerLifeCycleEvent` | scenario trigger created |  | 0 |
| [`ScenarioTriggerExpired`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerExpired.py) | `ScenarioTriggerLifeCycleEvent` | scenario trigger expired |  | 0 |
| [`ScenarioTriggerInitialized`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerInitialized.py) | `ScenarioTriggerLifeCycleEvent` | scenario trigger initialized |  | 0 |
| [`ScenarioTriggerTimeToLiveUpdated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerTimeToLiveUpdated.py) | `ScenarioTriggerLifeCycleEvent` | scenario trigger time to live updated |  | 0 |
| [`ScenarioTriggerUpdated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerUpdated.py) | `ScenarioTriggerLifeCycleEvent` | scenario trigger updated |  | 0 |
| [`ScenarioTriggerTimeToLiveResetted`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerLifeCycleEvents/scenarioTriggerTimeToLiveResetted.py) | `ScenarioTriggerTimeToLiveUpdated` | scenario trigger time to live resetted |  | 0 |

Attributs ajoutés par `ScenarioTriggerCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ScenarioTriggerTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### scenarioTriggerMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerMetadataEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerMetadataEvents/scenarioTriggerMetadataEvent.py) | `ClassMetadataEvent`, `ScenarioTriggerEvent` | scenario trigger metadata event |  | 0 |
| [`ScenarioTriggerDescriptionUpdated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerMetadataEvents/scenarioTriggerDescriptionUpdated.py) | `ScenarioTriggerMetadataEvent` | scenario trigger description updated |  | 0 |
| [`ScenarioTriggerExtraDataUpdated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerMetadataEvents/scenarioTriggerExtraDataUpdated.py) | `ScenarioTriggerMetadataEvent` | scenario trigger extra data updated |  | 0 |
| [`ScenarioTriggerIdentityUpdated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerMetadataEvents/scenarioTriggerIdentityUpdated.py) | `ScenarioTriggerMetadataEvent` | scenario trigger identity updated |  | 0 |
| [`ScenarioTriggerSourceNameUpdated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerMetadataEvents/scenarioTriggerSourceNameUpdated.py) | `ScenarioTriggerMetadataEvent` | scenario trigger source name updated |  | 0 |

### scenarioTriggerOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerOperationEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerOperationEvents/scenarioTriggerOperationEvent.py) | `ScenarioTriggerEvent` | scenario trigger operation event |  | 0 |
| [`ScenarioTriggerFired`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerOperationEvents/scenarioTriggerFired.py) | `ScenarioTriggerOperationEvent` | scenario trigger fired |  | 0 |

Attributs ajoutés par `ScenarioTriggerOperationEvent` :

- `scenarioTriggerOperation` : operation performed on the scenario trigger (str: start, end)

### scenarioTriggerSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerSerializationEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerSerializationEvents/scenarioTriggerSerializationEvent.py) | `ClassSerializationEvent`, `ScenarioTriggerEvent` | scenario trigger serialization event |  | 0 |
| [`ScenarioTriggerDeserialized`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerSerializationEvents/scenarioTriggerDeserialized.py) | `ScenarioTriggerSerializationEvent` | scenario trigger deserialized |  | 0 |
| [`ScenarioTriggerSerialized`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerSerializationEvents/scenarioTriggerSerialized.py) | `ScenarioTriggerSerializationEvent` | scenario trigger serialized |  | 0 |

### scenarioTriggerStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerStateEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerStateEvent.py) | `ClassStateEvent`, `ScenarioTriggerEvent` | scenario trigger state event |  | 0 |
| [`ScenarioTriggerModificationDenied`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerModificationDenied.py) | `ScenarioTriggerStateEvent` | scenario trigger modification denied |  | 2 |
| [`ScenarioTriggerStateChanged`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerStateChanged.py) | `ScenarioTriggerStateEvent` | scenario trigger state changed |  | 0 |
| [`ScenarioTriggerActivated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerActivated.py) | `ScenarioTriggerStateChanged` | scenario trigger activated |  | 0 |
| [`ScenarioTriggerConformityChecked`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerConformityChecked.py) | `ScenarioTriggerStateChanged` | scenario trigger conformity checked |  | 0 |
| [`ScenarioTriggerDisabled`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerDisabled.py) | `ScenarioTriggerStateChanged` | scenario trigger disabled |  | 0 |
| [`ScenarioTriggerLocked`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerLocked.py) | `ScenarioTriggerStateChanged` | scenario trigger locked |  | 0 |
| [`ScenarioTriggerPriorityChanged`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerPriorityChanged.py) | `ScenarioTriggerStateChanged` | scenario trigger priority changed |  | 0 |
| [`ScenarioTriggerUnlocked`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerStateEvents/scenarioTriggerUnlocked.py) | `ScenarioTriggerStateChanged` | scenario trigger unlocked |  | 0 |

### scenarioTriggerTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerTagsEvent`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerTagsEvents/scenarioTriggerTagsEvent.py) | `ClassTagsEvent`, `ScenarioTriggerEvent` | scenario trigger tags event |  | 0 |
| [`ScenarioTriggerTagAdded`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerTagsEvents/scenarioTriggerTagAdded.py) | `ScenarioTriggerTagsEvent` | scenario trigger tag added |  | 0 |
| [`ScenarioTriggerTagRemoved`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerTagsEvents/scenarioTriggerTagRemoved.py) | `ScenarioTriggerTagsEvent` | scenario trigger tag removed |  | 0 |
| [`ScenarioTriggerTagsUpdated`](../../../classes/events/scenarioTriggerEvents/scenarioTriggerTagsEvents/scenarioTriggerTagsUpdated.py) | `ScenarioTriggerTagsEvent` | scenario trigger tags updated |  | 0 |

## Erreurs

### scenarioTriggerErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerError.py) | `ScenarioTriggerEvent`, `ClassError` | scenario trigger error |  | 0 |
| [`ScenarioTriggerAttributeNotConform`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerAttributeNotConform.py) | `ClassAttributeNotConform`, `ScenarioTriggerError` | scenario trigger attribute not conform | 422 | 2 |
| [`ScenarioTriggerNotConform`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerNotConform.py) | `ClassNotConform`, `ScenarioTriggerError` | scenario trigger not conform | 422 | 3 |

### scenarioTriggerAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerAccessError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerAccessErrors/scenarioTriggerAccessError.py) | `ClassAccessError`, `ScenarioTriggerError` | scenario trigger access error | 403 | 2 |
| [`FailedCheckScenarioTriggerChecksum`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerAccessErrors/failedCheckScenarioTriggerChecksum.py) | `ScenarioTriggerAccessError` | failed check scenario trigger checksum | 500 | 2 |
| [`FailedInspectScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerAccessErrors/failedInspectScenarioTrigger.py) | `ScenarioTriggerAccessError` | failed inspect scenario trigger | 500 | 2 |
| [`InvalidScenarioTriggerChecksum`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerAccessErrors/invalidScenarioTriggerChecksum.py) | `ScenarioTriggerAccessError` | invalid scenario trigger checksum | 422 | 3 |
| [`ScenarioTriggerAccessDenied`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerAccessErrors/scenarioTriggerAccessDenied.py) | `ScenarioTriggerAccessError` | scenario trigger access denied | 403 | 3 |

Attributs ajoutés par `InvalidScenarioTriggerChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### scenarioTriggerComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerComparisonError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerComparisonErrors/scenarioTriggerComparisonError.py) | `ClassComparisonError`, `ScenarioTriggerError` | scenario trigger comparison error | 500 | 2 |
| [`FailedCheckScenarioTriggerDiff`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerComparisonErrors/failedCheckScenarioTriggerDiff.py) | `ScenarioTriggerComparisonError` | failed check scenario trigger diff | 500 | 2 |
| [`FailedCheckScenarioTriggerEquality`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerComparisonErrors/failedCheckScenarioTriggerEquality.py) | `ScenarioTriggerComparisonError` | failed check scenario trigger equality | 500 | 2 |
| [`IncompatibleScenarioTriggerComparison`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerComparisonErrors/incompatibleScenarioTriggerComparison.py) | `ScenarioTriggerComparisonError` | incompatible scenario trigger comparison | 422 | 2 |

### scenarioTriggerLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerLifeCycleError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/scenarioTriggerLifeCycleError.py) | `ClassLifeCycleError`, `ScenarioTriggerError` | scenario trigger life cycle error | 500 | 2 |
| [`FailedCloneScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/failedCloneScenarioTrigger.py) | `ScenarioTriggerLifeCycleError` | failed clone scenario trigger | 500 | 2 |
| [`FailedCreateScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/failedCreateScenarioTrigger.py) | `ScenarioTriggerLifeCycleError` | failed create scenario trigger | 500 | 2 |
| [`FailedInitializeScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/failedInitializeScenarioTrigger.py) | `ScenarioTriggerLifeCycleError` | failed initialize scenario trigger | 500 | 2 |
| [`FailedResetScenarioTriggerTimeToLive`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/failedResetScenarioTriggerTimeToLive.py) | `ScenarioTriggerLifeCycleError` | failed reset scenario trigger time to live | 500 | 2 |
| [`FailedUpdateScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/failedUpdateScenarioTrigger.py) | `ScenarioTriggerLifeCycleError` | failed update scenario trigger | 500 | 2 |
| [`FailedUpdateScenarioTriggerTimeToLive`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/failedUpdateScenarioTriggerTimeToLive.py) | `ScenarioTriggerLifeCycleError` | failed update scenario trigger time to live | 500 | 2 |
| [`ScenarioTriggerExpiredError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerLifeCycleErrors/scenarioTriggerExpiredError.py) | `ScenarioTriggerLifeCycleError` | scenario trigger expired error | 410 | 2 |

### scenarioTriggerMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerMetadataError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerMetadataErrors/scenarioTriggerMetadataError.py) | `ClassMetadataError`, `ScenarioTriggerError` | scenario trigger metadata error | 500 | 2 |
| [`FailedUpdateScenarioTriggerDescription`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerMetadataErrors/failedUpdateScenarioTriggerDescription.py) | `ScenarioTriggerMetadataError` | failed update scenario trigger description | 500 | 2 |
| [`FailedUpdateScenarioTriggerExtraData`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerMetadataErrors/failedUpdateScenarioTriggerExtraData.py) | `ScenarioTriggerMetadataError` | failed update scenario trigger extra data | 500 | 2 |
| [`FailedUpdateScenarioTriggerIdentity`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerMetadataErrors/failedUpdateScenarioTriggerIdentity.py) | `ScenarioTriggerMetadataError` | failed update scenario trigger identity | 500 | 2 |
| [`FailedUpdateScenarioTriggerSourceName`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerMetadataErrors/failedUpdateScenarioTriggerSourceName.py) | `ScenarioTriggerMetadataError` | failed update scenario trigger source name | 500 | 2 |

### scenarioTriggerOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerOperationError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerOperationErrors/scenarioTriggerOperationError.py) | `ScenarioTriggerOperationEvent`, `ScenarioTriggerError` | scenario trigger operation error |  | 0 |
| [`FailedCheckScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerOperationErrors/failedCheckScenarioTrigger.py) | `ScenarioTriggerOperationError` | failed check scenario trigger | 500 | 2 |
| [`ScenarioTriggerNotFound`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerOperationErrors/scenarioTriggerNotFound.py) | `ScenarioTriggerOperationError` | scenario trigger not found | 404 | 2 |

### scenarioTriggerSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerSerializationError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerSerializationErrors/scenarioTriggerSerializationError.py) | `ClassSerializationError`, `ScenarioTriggerError` | scenario trigger serialization error | 500 | 2 |
| [`FailedDeserializeScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerSerializationErrors/failedDeserializeScenarioTrigger.py) | `ScenarioTriggerSerializationError` | failed deserialize scenario trigger | 422 | 2 |
| [`FailedSerializeScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerSerializationErrors/failedSerializeScenarioTrigger.py) | `ScenarioTriggerSerializationError` | failed serialize scenario trigger | 500 | 2 |

### scenarioTriggerStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerStateError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/scenarioTriggerStateError.py) | `ClassStateError`, `ScenarioTriggerError` | scenario trigger state error |  | 0 |
| [`FailedActivateScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/failedActivateScenarioTrigger.py) | `ScenarioTriggerStateError` | failed activate scenario trigger | 500 | 2 |
| [`FailedChangeScenarioTriggerPriority`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/failedChangeScenarioTriggerPriority.py) | `ScenarioTriggerStateError` | failed change scenario trigger priority | 500 | 2 |
| [`FailedChangeScenarioTriggerState`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/failedChangeScenarioTriggerState.py) | `ScenarioTriggerStateError` | failed change scenario trigger state | 500 | 2 |
| [`FailedCheckScenarioTriggerConformity`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/failedCheckScenarioTriggerConformity.py) | `ScenarioTriggerStateError` | failed check scenario trigger conformity | 500 | 2 |
| [`FailedDisableScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/failedDisableScenarioTrigger.py) | `ScenarioTriggerStateError` | failed disable scenario trigger | 500 | 2 |
| [`FailedLockScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/failedLockScenarioTrigger.py) | `ScenarioTriggerStateError` | failed lock scenario trigger | 500 | 2 |
| [`FailedUnlockScenarioTrigger`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/failedUnlockScenarioTrigger.py) | `ScenarioTriggerStateError` | failed unlock scenario trigger | 500 | 2 |
| [`ScenarioTriggerActiveError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/scenarioTriggerActiveError.py) | `ScenarioTriggerStateError` | scenario trigger active error | 409 | 2 |
| [`ScenarioTriggerInactiveError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/scenarioTriggerInactiveError.py) | `ScenarioTriggerStateError` | scenario trigger inactive error | 409 | 2 |
| [`ScenarioTriggerLockedError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/scenarioTriggerLockedError.py) | `ScenarioTriggerStateError` | scenario trigger locked error | 423 | 2 |
| [`ScenarioTriggerPriorityError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/scenarioTriggerPriorityError.py) | `ScenarioTriggerStateError` | scenario trigger priority error | 403 | 2 |
| [`ScenarioTriggerReadOnlyError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/scenarioTriggerReadOnlyError.py) | `ScenarioTriggerStateError` | scenario trigger read only error | 403 | 2 |
| [`ScenarioTriggerUnlockedError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerStateErrors/scenarioTriggerUnlockedError.py) | `ScenarioTriggerStateError` | scenario trigger unlocked error | 409 | 2 |

### scenarioTriggerTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioTriggerTagsError`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerTagsErrors/scenarioTriggerTagsError.py) | `ClassTagsError`, `ScenarioTriggerError` | scenario trigger tags error | 500 | 2 |
| [`FailedAddScenarioTriggerTag`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerTagsErrors/failedAddScenarioTriggerTag.py) | `ScenarioTriggerTagsError` | failed add scenario trigger tag | 500 | 2 |
| [`FailedRemoveScenarioTriggerTag`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerTagsErrors/failedRemoveScenarioTriggerTag.py) | `ScenarioTriggerTagsError` | failed remove scenario trigger tag | 500 | 2 |
| [`FailedUpdateScenarioTriggerTags`](../../../classes/events/errors/scenarioTriggerErrors/scenarioTriggerTagsErrors/failedUpdateScenarioTriggerTags.py) | `ScenarioTriggerTagsError` | failed update scenario trigger tags | 500 | 2 |
