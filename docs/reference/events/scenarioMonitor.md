# Référence : events et erreurs, `scenarioMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### scenarioMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorEvent.py) | `MonitorEvent` | scenario monitor event |  | 0 |

Attributs ajoutés par `ScenarioMonitorEvent` :

- `targetMonitorScenarioCount` : monitorScenarioCount of the target scenario monitor: number of watched scenarios, seen at the last check (int)
- `targetMonitorProblemCount` : monitorProblemCount of the target scenario monitor: number of scenarios which have a problem, seen at the last check (int)

### scenarioMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorAccessEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorAccessEvents/scenarioMonitorAccessEvent.py) | `MonitorAccessEvent`, `ScenarioMonitorEvent` | scenario monitor access event |  | 0 |
| [`ScenarioMonitorChecksumVerified`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorAccessEvents/scenarioMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `ScenarioMonitorAccessEvent` | scenario monitor checksum verified |  | 0 |
| [`ScenarioMonitorInspected`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorAccessEvents/scenarioMonitorInspected.py) | `MonitorInspected`, `ScenarioMonitorAccessEvent` | scenario monitor inspected |  | 0 |

### scenarioMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorComparisonEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorComparisonEvents/scenarioMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `ScenarioMonitorEvent` | scenario monitor comparison event |  | 0 |
| [`ScenarioMonitorDiffChecked`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorComparisonEvents/scenarioMonitorDiffChecked.py) | `MonitorDiffChecked`, `ScenarioMonitorComparisonEvent` | scenario monitor diff checked |  | 0 |
| [`ScenarioMonitorEqualityChecked`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorComparisonEvents/scenarioMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `ScenarioMonitorComparisonEvent` | scenario monitor equality checked |  | 0 |

### scenarioMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `ScenarioMonitorEvent` | scenario monitor life cycle event |  | 0 |
| [`ScenarioMonitorCloned`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorCloned.py) | `MonitorCloned`, `ScenarioMonitorLifeCycleEvent` | scenario monitor cloned |  | 0 |
| [`ScenarioMonitorCreated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorCreated.py) | `MonitorCreated`, `ScenarioMonitorLifeCycleEvent` | scenario monitor created |  | 0 |
| [`ScenarioMonitorExpired`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorExpired.py) | `MonitorExpired`, `ScenarioMonitorLifeCycleEvent` | scenario monitor expired |  | 0 |
| [`ScenarioMonitorInitialized`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorInitialized.py) | `MonitorInitialized`, `ScenarioMonitorLifeCycleEvent` | scenario monitor initialized |  | 0 |
| [`ScenarioMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `ScenarioMonitorLifeCycleEvent` | scenario monitor time to live updated |  | 0 |
| [`ScenarioMonitorUpdated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorUpdated.py) | `MonitorUpdated`, `ScenarioMonitorLifeCycleEvent` | scenario monitor updated |  | 0 |
| [`ScenarioMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorLifeCycleEvents/scenarioMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `ScenarioMonitorTimeToLiveUpdated` | scenario monitor time to live resetted |  | 0 |

### scenarioMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorMetadataEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorMetadataEvents/scenarioMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `ScenarioMonitorEvent` | scenario monitor metadata event |  | 0 |
| [`ScenarioMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorMetadataEvents/scenarioMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `ScenarioMonitorMetadataEvent` | scenario monitor description updated |  | 0 |
| [`ScenarioMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorMetadataEvents/scenarioMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `ScenarioMonitorMetadataEvent` | scenario monitor extra data updated |  | 0 |
| [`ScenarioMonitorIdentityUpdated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorMetadataEvents/scenarioMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `ScenarioMonitorMetadataEvent` | scenario monitor identity updated |  | 0 |
| [`ScenarioMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorMetadataEvents/scenarioMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `ScenarioMonitorMetadataEvent` | scenario monitor source name updated |  | 0 |

### scenarioMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorOperationEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorOperationEvents/scenarioMonitorOperationEvent.py) | `MonitorOperationEvent`, `ScenarioMonitorEvent` | scenario monitor operation event |  | 0 |
| [`ScenarioMonitorStarted`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorOperationEvents/scenarioMonitorStarted.py) | `MonitorStarted`, `ScenarioMonitorOperationEvent` | scenario monitor started |  | 0 |
| [`ScenarioMonitorStopped`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorOperationEvents/scenarioMonitorStopped.py) | `MonitorStopped`, `ScenarioMonitorOperationEvent` | scenario monitor stopped |  | 0 |

### scenarioMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorSerializationEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorSerializationEvents/scenarioMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `ScenarioMonitorEvent` | scenario monitor serialization event |  | 0 |
| [`ScenarioMonitorDeserialized`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorSerializationEvents/scenarioMonitorDeserialized.py) | `MonitorDeserialized`, `ScenarioMonitorSerializationEvent` | scenario monitor deserialized |  | 0 |
| [`ScenarioMonitorSerialized`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorSerializationEvents/scenarioMonitorSerialized.py) | `MonitorSerialized`, `ScenarioMonitorSerializationEvent` | scenario monitor serialized |  | 0 |

### scenarioMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorStateEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorStateEvent.py) | `MonitorStateEvent`, `ScenarioMonitorEvent` | scenario monitor state event |  | 0 |
| [`ScenarioMonitorModificationDenied`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorModificationDenied.py) | `MonitorModificationDenied`, `ScenarioMonitorStateEvent` | scenario monitor modification denied |  | 2 |
| [`ScenarioMonitorStateChanged`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorStateChanged.py) | `MonitorStateChanged`, `ScenarioMonitorStateEvent` | scenario monitor state changed |  | 0 |
| [`ScenarioMonitorActivated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorActivated.py) | `MonitorActivated`, `ScenarioMonitorStateChanged` | scenario monitor activated |  | 0 |
| [`ScenarioMonitorConformityChecked`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorConformityChecked.py) | `MonitorConformityChecked`, `ScenarioMonitorStateChanged` | scenario monitor conformity checked |  | 0 |
| [`ScenarioMonitorDisabled`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorDisabled.py) | `MonitorDisabled`, `ScenarioMonitorStateChanged` | scenario monitor disabled |  | 0 |
| [`ScenarioMonitorLocked`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorLocked.py) | `MonitorLocked`, `ScenarioMonitorStateChanged` | scenario monitor locked |  | 0 |
| [`ScenarioMonitorPriorityChanged`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `ScenarioMonitorStateChanged` | scenario monitor priority changed |  | 0 |
| [`ScenarioMonitorUnlocked`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStateEvents/scenarioMonitorUnlocked.py) | `MonitorUnlocked`, `ScenarioMonitorStateChanged` | scenario monitor unlocked |  | 0 |

### scenarioMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorStorageEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStorageEvents/scenarioMonitorStorageEvent.py) | `MonitorStorageEvent`, `ScenarioMonitorEvent` | scenario monitor storage event |  | 0 |
| [`ScenarioMonitorLoaded`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStorageEvents/scenarioMonitorLoaded.py) | `MonitorLoaded`, `ScenarioMonitorStorageEvent` | scenario monitor loaded |  | 0 |
| [`ScenarioMonitorRegistered`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStorageEvents/scenarioMonitorRegistered.py) | `MonitorRegistered`, `ScenarioMonitorStorageEvent` | scenario monitor registered |  | 0 |
| [`ScenarioMonitorSaved`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStorageEvents/scenarioMonitorSaved.py) | `MonitorSaved`, `ScenarioMonitorStorageEvent` | scenario monitor saved |  | 0 |
| [`ScenarioMonitorUnregistered`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorStorageEvents/scenarioMonitorUnregistered.py) | `MonitorUnregistered`, `ScenarioMonitorStorageEvent` | scenario monitor unregistered |  | 0 |

### scenarioMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorTagsEvent`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorTagsEvents/scenarioMonitorTagsEvent.py) | `MonitorTagsEvent`, `ScenarioMonitorEvent` | scenario monitor tags event |  | 0 |
| [`ScenarioMonitorTagAdded`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorTagsEvents/scenarioMonitorTagAdded.py) | `MonitorTagAdded`, `ScenarioMonitorTagsEvent` | scenario monitor tag added |  | 0 |
| [`ScenarioMonitorTagRemoved`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorTagsEvents/scenarioMonitorTagRemoved.py) | `MonitorTagRemoved`, `ScenarioMonitorTagsEvent` | scenario monitor tag removed |  | 0 |
| [`ScenarioMonitorTagsUpdated`](../../../classes/events/monitorEvents/scenarioMonitorEvents/scenarioMonitorTagsEvents/scenarioMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `ScenarioMonitorTagsEvent` | scenario monitor tags updated |  | 0 |

## Erreurs

### scenarioMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorError.py) | `ScenarioMonitorEvent`, `MonitorError` | scenario monitor error |  | 0 |
| [`ScenarioMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `ScenarioMonitorError` | scenario monitor attribute not conform | 422 | 2 |
| [`ScenarioMonitorNotConform`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorNotConform.py) | `MonitorNotConform`, `ScenarioMonitorError` | scenario monitor not conform | 422 | 3 |

### scenarioMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorAccessError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorAccessErrors/scenarioMonitorAccessError.py) | `MonitorAccessError`, `ScenarioMonitorError` | scenario monitor access error | 403 | 2 |
| [`FailedCheckScenarioMonitorChecksum`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorAccessErrors/failedCheckScenarioMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `ScenarioMonitorAccessError` | failed check scenario monitor checksum | 500 | 2 |
| [`FailedInspectScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorAccessErrors/failedInspectScenarioMonitor.py) | `FailedInspectMonitor`, `ScenarioMonitorAccessError` | failed inspect scenario monitor | 500 | 2 |
| [`InvalidScenarioMonitorChecksum`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorAccessErrors/invalidScenarioMonitorChecksum.py) | `InvalidMonitorChecksum`, `ScenarioMonitorAccessError` | invalid scenario monitor checksum | 422 | 3 |
| [`ScenarioMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorAccessErrors/scenarioMonitorAccessDenied.py) | `MonitorAccessDenied`, `ScenarioMonitorAccessError` | scenario monitor access denied | 403 | 3 |

### scenarioMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorComparisonError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorComparisonErrors/scenarioMonitorComparisonError.py) | `MonitorComparisonError`, `ScenarioMonitorError` | scenario monitor comparison error | 500 | 2 |
| [`FailedCheckScenarioMonitorDiff`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorComparisonErrors/failedCheckScenarioMonitorDiff.py) | `FailedCheckMonitorDiff`, `ScenarioMonitorComparisonError` | failed check scenario monitor diff | 500 | 2 |
| [`FailedCheckScenarioMonitorEquality`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorComparisonErrors/failedCheckScenarioMonitorEquality.py) | `FailedCheckMonitorEquality`, `ScenarioMonitorComparisonError` | failed check scenario monitor equality | 500 | 2 |
| [`IncompatibleScenarioMonitorComparison`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorComparisonErrors/incompatibleScenarioMonitorComparison.py) | `IncompatibleMonitorComparison`, `ScenarioMonitorComparisonError` | incompatible scenario monitor comparison | 422 | 2 |

### scenarioMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/scenarioMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `ScenarioMonitorError` | scenario monitor life cycle error | 500 | 2 |
| [`FailedCloneScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/failedCloneScenarioMonitor.py) | `FailedCloneMonitor`, `ScenarioMonitorLifeCycleError` | failed clone scenario monitor | 500 | 2 |
| [`FailedCreateScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/failedCreateScenarioMonitor.py) | `FailedCreateMonitor`, `ScenarioMonitorLifeCycleError` | failed create scenario monitor | 500 | 2 |
| [`FailedInitializeScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/failedInitializeScenarioMonitor.py) | `FailedInitializeMonitor`, `ScenarioMonitorLifeCycleError` | failed initialize scenario monitor | 500 | 2 |
| [`FailedResetScenarioMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/failedResetScenarioMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `ScenarioMonitorLifeCycleError` | failed reset scenario monitor time to live | 500 | 2 |
| [`FailedUpdateScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/failedUpdateScenarioMonitor.py) | `FailedUpdateMonitor`, `ScenarioMonitorLifeCycleError` | failed update scenario monitor | 500 | 2 |
| [`FailedUpdateScenarioMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/failedUpdateScenarioMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `ScenarioMonitorLifeCycleError` | failed update scenario monitor time to live | 500 | 2 |
| [`ScenarioMonitorExpiredError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorLifeCycleErrors/scenarioMonitorExpiredError.py) | `MonitorExpiredError`, `ScenarioMonitorLifeCycleError` | scenario monitor expired error | 410 | 2 |

### scenarioMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorMetadataError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorMetadataErrors/scenarioMonitorMetadataError.py) | `MonitorMetadataError`, `ScenarioMonitorError` | scenario monitor metadata error | 500 | 2 |
| [`FailedUpdateScenarioMonitorDescription`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorMetadataErrors/failedUpdateScenarioMonitorDescription.py) | `FailedUpdateMonitorDescription`, `ScenarioMonitorMetadataError` | failed update scenario monitor description | 500 | 2 |
| [`FailedUpdateScenarioMonitorExtraData`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorMetadataErrors/failedUpdateScenarioMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `ScenarioMonitorMetadataError` | failed update scenario monitor extra data | 500 | 2 |
| [`FailedUpdateScenarioMonitorIdentity`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorMetadataErrors/failedUpdateScenarioMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `ScenarioMonitorMetadataError` | failed update scenario monitor identity | 500 | 2 |
| [`FailedUpdateScenarioMonitorSourceName`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorMetadataErrors/failedUpdateScenarioMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `ScenarioMonitorMetadataError` | failed update scenario monitor source name | 500 | 2 |

### scenarioMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorOperationError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorOperationErrors/scenarioMonitorOperationError.py) | `MonitorOperationError`, `ScenarioMonitorError` | scenario monitor operation error |  | 0 |
| [`FailedCheckScenarios`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorOperationErrors/failedCheckScenarios.py) | `FailedExecuteMonitorCheck`, `ScenarioMonitorOperationError` | failed check scenarios | 500 | 2 |
| [`FailedStartScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorOperationErrors/failedStartScenarioMonitor.py) | `FailedStartMonitor`, `ScenarioMonitorOperationError` | failed start scenario monitor | 500 | 2 |
| [`FailedStopScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorOperationErrors/failedStopScenarioMonitor.py) | `FailedStopMonitor`, `ScenarioMonitorOperationError` | failed stop scenario monitor | 500 | 2 |

### scenarioMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorSerializationError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorSerializationErrors/scenarioMonitorSerializationError.py) | `MonitorSerializationError`, `ScenarioMonitorError` | scenario monitor serialization error | 500 | 2 |
| [`FailedDeserializeScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorSerializationErrors/failedDeserializeScenarioMonitor.py) | `FailedDeserializeMonitor`, `ScenarioMonitorSerializationError` | failed deserialize scenario monitor | 422 | 2 |
| [`FailedSerializeScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorSerializationErrors/failedSerializeScenarioMonitor.py) | `FailedSerializeMonitor`, `ScenarioMonitorSerializationError` | failed serialize scenario monitor | 500 | 2 |

### scenarioMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorStateError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/scenarioMonitorStateError.py) | `MonitorStateError`, `ScenarioMonitorError` | scenario monitor state error |  | 0 |
| [`FailedActivateScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/failedActivateScenarioMonitor.py) | `FailedActivateMonitor`, `ScenarioMonitorStateError` | failed activate scenario monitor | 500 | 2 |
| [`FailedChangeScenarioMonitorPriority`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/failedChangeScenarioMonitorPriority.py) | `FailedChangeMonitorPriority`, `ScenarioMonitorStateError` | failed change scenario monitor priority | 500 | 2 |
| [`FailedChangeScenarioMonitorState`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/failedChangeScenarioMonitorState.py) | `FailedChangeMonitorState`, `ScenarioMonitorStateError` | failed change scenario monitor state | 500 | 2 |
| [`FailedCheckScenarioMonitorConformity`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/failedCheckScenarioMonitorConformity.py) | `FailedCheckMonitorConformity`, `ScenarioMonitorStateError` | failed check scenario monitor conformity | 500 | 2 |
| [`FailedDisableScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/failedDisableScenarioMonitor.py) | `FailedDisableMonitor`, `ScenarioMonitorStateError` | failed disable scenario monitor | 500 | 2 |
| [`FailedLockScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/failedLockScenarioMonitor.py) | `FailedLockMonitor`, `ScenarioMonitorStateError` | failed lock scenario monitor | 500 | 2 |
| [`FailedUnlockScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/failedUnlockScenarioMonitor.py) | `FailedUnlockMonitor`, `ScenarioMonitorStateError` | failed unlock scenario monitor | 500 | 2 |
| [`ScenarioMonitorActiveError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/scenarioMonitorActiveError.py) | `MonitorActiveError`, `ScenarioMonitorStateError` | scenario monitor active error | 409 | 2 |
| [`ScenarioMonitorInactiveError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/scenarioMonitorInactiveError.py) | `MonitorInactiveError`, `ScenarioMonitorStateError` | scenario monitor inactive error | 409 | 2 |
| [`ScenarioMonitorLockedError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/scenarioMonitorLockedError.py) | `MonitorLockedError`, `ScenarioMonitorStateError` | scenario monitor locked error | 423 | 2 |
| [`ScenarioMonitorPriorityError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/scenarioMonitorPriorityError.py) | `MonitorPriorityError`, `ScenarioMonitorStateError` | scenario monitor priority error | 403 | 2 |
| [`ScenarioMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/scenarioMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `ScenarioMonitorStateError` | scenario monitor read only error | 403 | 2 |
| [`ScenarioMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStateErrors/scenarioMonitorUnlockedError.py) | `MonitorUnlockedError`, `ScenarioMonitorStateError` | scenario monitor unlocked error | 409 | 2 |

### scenarioMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorStorageError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStorageErrors/scenarioMonitorStorageError.py) | `MonitorStorageError`, `ScenarioMonitorError` | scenario monitor storage error | 500 | 2 |
| [`FailedLoadScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStorageErrors/failedLoadScenarioMonitor.py) | `FailedLoadMonitor`, `ScenarioMonitorStorageError` | failed load scenario monitor | 500 | 2 |
| [`FailedRegisterScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStorageErrors/failedRegisterScenarioMonitor.py) | `FailedRegisterMonitor`, `ScenarioMonitorStorageError` | failed register scenario monitor | 500 | 2 |
| [`FailedSaveScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStorageErrors/failedSaveScenarioMonitor.py) | `FailedSaveMonitor`, `ScenarioMonitorStorageError` | failed save scenario monitor | 500 | 2 |
| [`FailedUnregisterScenarioMonitor`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorStorageErrors/failedUnregisterScenarioMonitor.py) | `FailedUnregisterMonitor`, `ScenarioMonitorStorageError` | failed unregister scenario monitor | 500 | 2 |

### scenarioMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ScenarioMonitorTagsError`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorTagsErrors/scenarioMonitorTagsError.py) | `MonitorTagsError`, `ScenarioMonitorError` | scenario monitor tags error | 500 | 2 |
| [`FailedAddScenarioMonitorTag`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorTagsErrors/failedAddScenarioMonitorTag.py) | `FailedAddMonitorTag`, `ScenarioMonitorTagsError` | failed add scenario monitor tag | 500 | 2 |
| [`FailedRemoveScenarioMonitorTag`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorTagsErrors/failedRemoveScenarioMonitorTag.py) | `FailedRemoveMonitorTag`, `ScenarioMonitorTagsError` | failed remove scenario monitor tag | 500 | 2 |
| [`FailedUpdateScenarioMonitorTags`](../../../classes/events/errors/monitorErrors/scenarioMonitorErrors/scenarioMonitorTagsErrors/failedUpdateScenarioMonitorTags.py) | `FailedUpdateMonitorTags`, `ScenarioMonitorTagsError` | failed update scenario monitor tags | 500 | 2 |
