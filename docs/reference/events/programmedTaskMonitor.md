# Référence : events et erreurs, `programmedTaskMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### programmedTaskMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorEvent.py) | `MonitorEvent` | programmed task monitor event |  | 0 |

Attributs ajoutés par `ProgrammedTaskMonitorEvent` :

- `targetMonitorProgrammedTaskCount` : monitorProgrammedTaskCount of the target programmed task monitor: number of watched tasks, seen at the last check (int)
- `targetMonitorProblemCount` : monitorProblemCount of the target programmed task monitor: number of tasks which have a problem, seen at the last check (int)

### programmedTaskMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorAccessEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorAccessEvents/programmedTaskMonitorAccessEvent.py) | `MonitorAccessEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor access event |  | 0 |
| [`ProgrammedTaskMonitorChecksumVerified`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorAccessEvents/programmedTaskMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `ProgrammedTaskMonitorAccessEvent` | programmed task monitor checksum verified |  | 0 |
| [`ProgrammedTaskMonitorInspected`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorAccessEvents/programmedTaskMonitorInspected.py) | `MonitorInspected`, `ProgrammedTaskMonitorAccessEvent` | programmed task monitor inspected |  | 0 |

### programmedTaskMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorComparisonEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorComparisonEvents/programmedTaskMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor comparison event |  | 0 |
| [`ProgrammedTaskMonitorDiffChecked`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorComparisonEvents/programmedTaskMonitorDiffChecked.py) | `MonitorDiffChecked`, `ProgrammedTaskMonitorComparisonEvent` | programmed task monitor diff checked |  | 0 |
| [`ProgrammedTaskMonitorEqualityChecked`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorComparisonEvents/programmedTaskMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `ProgrammedTaskMonitorComparisonEvent` | programmed task monitor equality checked |  | 0 |

### programmedTaskMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor life cycle event |  | 0 |
| [`ProgrammedTaskMonitorCloned`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorCloned.py) | `MonitorCloned`, `ProgrammedTaskMonitorLifeCycleEvent` | programmed task monitor cloned |  | 0 |
| [`ProgrammedTaskMonitorCreated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorCreated.py) | `MonitorCreated`, `ProgrammedTaskMonitorLifeCycleEvent` | programmed task monitor created |  | 0 |
| [`ProgrammedTaskMonitorExpired`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorExpired.py) | `MonitorExpired`, `ProgrammedTaskMonitorLifeCycleEvent` | programmed task monitor expired |  | 0 |
| [`ProgrammedTaskMonitorInitialized`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorInitialized.py) | `MonitorInitialized`, `ProgrammedTaskMonitorLifeCycleEvent` | programmed task monitor initialized |  | 0 |
| [`ProgrammedTaskMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `ProgrammedTaskMonitorLifeCycleEvent` | programmed task monitor time to live updated |  | 0 |
| [`ProgrammedTaskMonitorUpdated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorUpdated.py) | `MonitorUpdated`, `ProgrammedTaskMonitorLifeCycleEvent` | programmed task monitor updated |  | 0 |
| [`ProgrammedTaskMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorLifeCycleEvents/programmedTaskMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `ProgrammedTaskMonitorTimeToLiveUpdated` | programmed task monitor time to live resetted |  | 0 |

### programmedTaskMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorMetadataEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorMetadataEvents/programmedTaskMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor metadata event |  | 0 |
| [`ProgrammedTaskMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorMetadataEvents/programmedTaskMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `ProgrammedTaskMonitorMetadataEvent` | programmed task monitor description updated |  | 0 |
| [`ProgrammedTaskMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorMetadataEvents/programmedTaskMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `ProgrammedTaskMonitorMetadataEvent` | programmed task monitor extra data updated |  | 0 |
| [`ProgrammedTaskMonitorIdentityUpdated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorMetadataEvents/programmedTaskMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `ProgrammedTaskMonitorMetadataEvent` | programmed task monitor identity updated |  | 0 |
| [`ProgrammedTaskMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorMetadataEvents/programmedTaskMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `ProgrammedTaskMonitorMetadataEvent` | programmed task monitor source name updated |  | 0 |

### programmedTaskMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorOperationEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorOperationEvents/programmedTaskMonitorOperationEvent.py) | `MonitorOperationEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor operation event |  | 0 |
| [`ProgrammedTaskMonitorStarted`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorOperationEvents/programmedTaskMonitorStarted.py) | `MonitorStarted`, `ProgrammedTaskMonitorOperationEvent` | programmed task monitor started |  | 0 |
| [`ProgrammedTaskMonitorStopped`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorOperationEvents/programmedTaskMonitorStopped.py) | `MonitorStopped`, `ProgrammedTaskMonitorOperationEvent` | programmed task monitor stopped |  | 0 |

### programmedTaskMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorSerializationEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorSerializationEvents/programmedTaskMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor serialization event |  | 0 |
| [`ProgrammedTaskMonitorDeserialized`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorSerializationEvents/programmedTaskMonitorDeserialized.py) | `MonitorDeserialized`, `ProgrammedTaskMonitorSerializationEvent` | programmed task monitor deserialized |  | 0 |
| [`ProgrammedTaskMonitorSerialized`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorSerializationEvents/programmedTaskMonitorSerialized.py) | `MonitorSerialized`, `ProgrammedTaskMonitorSerializationEvent` | programmed task monitor serialized |  | 0 |

### programmedTaskMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorStateEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorStateEvent.py) | `MonitorStateEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor state event |  | 0 |
| [`ProgrammedTaskMonitorModificationDenied`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorModificationDenied.py) | `MonitorModificationDenied`, `ProgrammedTaskMonitorStateEvent` | programmed task monitor modification denied |  | 2 |
| [`ProgrammedTaskMonitorStateChanged`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorStateChanged.py) | `MonitorStateChanged`, `ProgrammedTaskMonitorStateEvent` | programmed task monitor state changed |  | 0 |
| [`ProgrammedTaskMonitorActivated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorActivated.py) | `MonitorActivated`, `ProgrammedTaskMonitorStateChanged` | programmed task monitor activated |  | 0 |
| [`ProgrammedTaskMonitorConformityChecked`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorConformityChecked.py) | `MonitorConformityChecked`, `ProgrammedTaskMonitorStateChanged` | programmed task monitor conformity checked |  | 0 |
| [`ProgrammedTaskMonitorDisabled`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorDisabled.py) | `MonitorDisabled`, `ProgrammedTaskMonitorStateChanged` | programmed task monitor disabled |  | 0 |
| [`ProgrammedTaskMonitorLocked`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorLocked.py) | `MonitorLocked`, `ProgrammedTaskMonitorStateChanged` | programmed task monitor locked |  | 0 |
| [`ProgrammedTaskMonitorPriorityChanged`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `ProgrammedTaskMonitorStateChanged` | programmed task monitor priority changed |  | 0 |
| [`ProgrammedTaskMonitorUnlocked`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStateEvents/programmedTaskMonitorUnlocked.py) | `MonitorUnlocked`, `ProgrammedTaskMonitorStateChanged` | programmed task monitor unlocked |  | 0 |

### programmedTaskMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorStorageEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStorageEvents/programmedTaskMonitorStorageEvent.py) | `MonitorStorageEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor storage event |  | 0 |
| [`ProgrammedTaskMonitorLoaded`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStorageEvents/programmedTaskMonitorLoaded.py) | `MonitorLoaded`, `ProgrammedTaskMonitorStorageEvent` | programmed task monitor loaded |  | 0 |
| [`ProgrammedTaskMonitorRegistered`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStorageEvents/programmedTaskMonitorRegistered.py) | `MonitorRegistered`, `ProgrammedTaskMonitorStorageEvent` | programmed task monitor registered |  | 0 |
| [`ProgrammedTaskMonitorSaved`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStorageEvents/programmedTaskMonitorSaved.py) | `MonitorSaved`, `ProgrammedTaskMonitorStorageEvent` | programmed task monitor saved |  | 0 |
| [`ProgrammedTaskMonitorUnregistered`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorStorageEvents/programmedTaskMonitorUnregistered.py) | `MonitorUnregistered`, `ProgrammedTaskMonitorStorageEvent` | programmed task monitor unregistered |  | 0 |

### programmedTaskMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorTagsEvent`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorTagsEvents/programmedTaskMonitorTagsEvent.py) | `MonitorTagsEvent`, `ProgrammedTaskMonitorEvent` | programmed task monitor tags event |  | 0 |
| [`ProgrammedTaskMonitorTagAdded`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorTagsEvents/programmedTaskMonitorTagAdded.py) | `MonitorTagAdded`, `ProgrammedTaskMonitorTagsEvent` | programmed task monitor tag added |  | 0 |
| [`ProgrammedTaskMonitorTagRemoved`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorTagsEvents/programmedTaskMonitorTagRemoved.py) | `MonitorTagRemoved`, `ProgrammedTaskMonitorTagsEvent` | programmed task monitor tag removed |  | 0 |
| [`ProgrammedTaskMonitorTagsUpdated`](../../../classes/events/monitorEvents/programmedTaskMonitorEvents/programmedTaskMonitorTagsEvents/programmedTaskMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `ProgrammedTaskMonitorTagsEvent` | programmed task monitor tags updated |  | 0 |

## Erreurs

### programmedTaskMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorError.py) | `ProgrammedTaskMonitorEvent`, `MonitorError` | programmed task monitor error |  | 0 |
| [`ProgrammedTaskMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `ProgrammedTaskMonitorError` | programmed task monitor attribute not conform | 422 | 2 |
| [`ProgrammedTaskMonitorNotConform`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorNotConform.py) | `MonitorNotConform`, `ProgrammedTaskMonitorError` | programmed task monitor not conform | 422 | 3 |

### programmedTaskMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorAccessError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorAccessErrors/programmedTaskMonitorAccessError.py) | `MonitorAccessError`, `ProgrammedTaskMonitorError` | programmed task monitor access error | 403 | 2 |
| [`FailedCheckProgrammedTaskMonitorChecksum`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorAccessErrors/failedCheckProgrammedTaskMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `ProgrammedTaskMonitorAccessError` | failed check programmed task monitor checksum | 500 | 2 |
| [`FailedInspectProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorAccessErrors/failedInspectProgrammedTaskMonitor.py) | `FailedInspectMonitor`, `ProgrammedTaskMonitorAccessError` | failed inspect programmed task monitor | 500 | 2 |
| [`InvalidProgrammedTaskMonitorChecksum`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorAccessErrors/invalidProgrammedTaskMonitorChecksum.py) | `InvalidMonitorChecksum`, `ProgrammedTaskMonitorAccessError` | invalid programmed task monitor checksum | 422 | 3 |
| [`ProgrammedTaskMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorAccessErrors/programmedTaskMonitorAccessDenied.py) | `MonitorAccessDenied`, `ProgrammedTaskMonitorAccessError` | programmed task monitor access denied | 403 | 3 |

### programmedTaskMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorComparisonError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorComparisonErrors/programmedTaskMonitorComparisonError.py) | `MonitorComparisonError`, `ProgrammedTaskMonitorError` | programmed task monitor comparison error | 500 | 2 |
| [`FailedCheckProgrammedTaskMonitorDiff`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorComparisonErrors/failedCheckProgrammedTaskMonitorDiff.py) | `FailedCheckMonitorDiff`, `ProgrammedTaskMonitorComparisonError` | failed check programmed task monitor diff | 500 | 2 |
| [`FailedCheckProgrammedTaskMonitorEquality`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorComparisonErrors/failedCheckProgrammedTaskMonitorEquality.py) | `FailedCheckMonitorEquality`, `ProgrammedTaskMonitorComparisonError` | failed check programmed task monitor equality | 500 | 2 |
| [`IncompatibleProgrammedTaskMonitorComparison`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorComparisonErrors/incompatibleProgrammedTaskMonitorComparison.py) | `IncompatibleMonitorComparison`, `ProgrammedTaskMonitorComparisonError` | incompatible programmed task monitor comparison | 422 | 2 |

### programmedTaskMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/programmedTaskMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `ProgrammedTaskMonitorError` | programmed task monitor life cycle error | 500 | 2 |
| [`FailedCloneProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/failedCloneProgrammedTaskMonitor.py) | `FailedCloneMonitor`, `ProgrammedTaskMonitorLifeCycleError` | failed clone programmed task monitor | 500 | 2 |
| [`FailedCreateProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/failedCreateProgrammedTaskMonitor.py) | `FailedCreateMonitor`, `ProgrammedTaskMonitorLifeCycleError` | failed create programmed task monitor | 500 | 2 |
| [`FailedInitializeProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/failedInitializeProgrammedTaskMonitor.py) | `FailedInitializeMonitor`, `ProgrammedTaskMonitorLifeCycleError` | failed initialize programmed task monitor | 500 | 2 |
| [`FailedResetProgrammedTaskMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/failedResetProgrammedTaskMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `ProgrammedTaskMonitorLifeCycleError` | failed reset programmed task monitor time to live | 500 | 2 |
| [`FailedUpdateProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/failedUpdateProgrammedTaskMonitor.py) | `FailedUpdateMonitor`, `ProgrammedTaskMonitorLifeCycleError` | failed update programmed task monitor | 500 | 2 |
| [`FailedUpdateProgrammedTaskMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/failedUpdateProgrammedTaskMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `ProgrammedTaskMonitorLifeCycleError` | failed update programmed task monitor time to live | 500 | 2 |
| [`ProgrammedTaskMonitorExpiredError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorLifeCycleErrors/programmedTaskMonitorExpiredError.py) | `MonitorExpiredError`, `ProgrammedTaskMonitorLifeCycleError` | programmed task monitor expired error | 410 | 2 |

### programmedTaskMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorMetadataError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorMetadataErrors/programmedTaskMonitorMetadataError.py) | `MonitorMetadataError`, `ProgrammedTaskMonitorError` | programmed task monitor metadata error | 500 | 2 |
| [`FailedUpdateProgrammedTaskMonitorDescription`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorMetadataErrors/failedUpdateProgrammedTaskMonitorDescription.py) | `FailedUpdateMonitorDescription`, `ProgrammedTaskMonitorMetadataError` | failed update programmed task monitor description | 500 | 2 |
| [`FailedUpdateProgrammedTaskMonitorExtraData`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorMetadataErrors/failedUpdateProgrammedTaskMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `ProgrammedTaskMonitorMetadataError` | failed update programmed task monitor extra data | 500 | 2 |
| [`FailedUpdateProgrammedTaskMonitorIdentity`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorMetadataErrors/failedUpdateProgrammedTaskMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `ProgrammedTaskMonitorMetadataError` | failed update programmed task monitor identity | 500 | 2 |
| [`FailedUpdateProgrammedTaskMonitorSourceName`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorMetadataErrors/failedUpdateProgrammedTaskMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `ProgrammedTaskMonitorMetadataError` | failed update programmed task monitor source name | 500 | 2 |

### programmedTaskMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorOperationError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorOperationErrors/programmedTaskMonitorOperationError.py) | `MonitorOperationError`, `ProgrammedTaskMonitorError` | programmed task monitor operation error |  | 0 |
| [`FailedCheckProgrammedTasks`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorOperationErrors/failedCheckProgrammedTasks.py) | `FailedExecuteMonitorCheck`, `ProgrammedTaskMonitorOperationError` | failed check programmed tasks | 500 | 2 |
| [`FailedStartProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorOperationErrors/failedStartProgrammedTaskMonitor.py) | `FailedStartMonitor`, `ProgrammedTaskMonitorOperationError` | failed start programmed task monitor | 500 | 2 |
| [`FailedStopProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorOperationErrors/failedStopProgrammedTaskMonitor.py) | `FailedStopMonitor`, `ProgrammedTaskMonitorOperationError` | failed stop programmed task monitor | 500 | 2 |

### programmedTaskMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorSerializationError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorSerializationErrors/programmedTaskMonitorSerializationError.py) | `MonitorSerializationError`, `ProgrammedTaskMonitorError` | programmed task monitor serialization error | 500 | 2 |
| [`FailedDeserializeProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorSerializationErrors/failedDeserializeProgrammedTaskMonitor.py) | `FailedDeserializeMonitor`, `ProgrammedTaskMonitorSerializationError` | failed deserialize programmed task monitor | 422 | 2 |
| [`FailedSerializeProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorSerializationErrors/failedSerializeProgrammedTaskMonitor.py) | `FailedSerializeMonitor`, `ProgrammedTaskMonitorSerializationError` | failed serialize programmed task monitor | 500 | 2 |

### programmedTaskMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorStateError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/programmedTaskMonitorStateError.py) | `MonitorStateError`, `ProgrammedTaskMonitorError` | programmed task monitor state error |  | 0 |
| [`FailedActivateProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/failedActivateProgrammedTaskMonitor.py) | `FailedActivateMonitor`, `ProgrammedTaskMonitorStateError` | failed activate programmed task monitor | 500 | 2 |
| [`FailedChangeProgrammedTaskMonitorPriority`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/failedChangeProgrammedTaskMonitorPriority.py) | `FailedChangeMonitorPriority`, `ProgrammedTaskMonitorStateError` | failed change programmed task monitor priority | 500 | 2 |
| [`FailedChangeProgrammedTaskMonitorState`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/failedChangeProgrammedTaskMonitorState.py) | `FailedChangeMonitorState`, `ProgrammedTaskMonitorStateError` | failed change programmed task monitor state | 500 | 2 |
| [`FailedCheckProgrammedTaskMonitorConformity`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/failedCheckProgrammedTaskMonitorConformity.py) | `FailedCheckMonitorConformity`, `ProgrammedTaskMonitorStateError` | failed check programmed task monitor conformity | 500 | 2 |
| [`FailedDisableProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/failedDisableProgrammedTaskMonitor.py) | `FailedDisableMonitor`, `ProgrammedTaskMonitorStateError` | failed disable programmed task monitor | 500 | 2 |
| [`FailedLockProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/failedLockProgrammedTaskMonitor.py) | `FailedLockMonitor`, `ProgrammedTaskMonitorStateError` | failed lock programmed task monitor | 500 | 2 |
| [`FailedUnlockProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/failedUnlockProgrammedTaskMonitor.py) | `FailedUnlockMonitor`, `ProgrammedTaskMonitorStateError` | failed unlock programmed task monitor | 500 | 2 |
| [`ProgrammedTaskMonitorActiveError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/programmedTaskMonitorActiveError.py) | `MonitorActiveError`, `ProgrammedTaskMonitorStateError` | programmed task monitor active error | 409 | 2 |
| [`ProgrammedTaskMonitorInactiveError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/programmedTaskMonitorInactiveError.py) | `MonitorInactiveError`, `ProgrammedTaskMonitorStateError` | programmed task monitor inactive error | 409 | 2 |
| [`ProgrammedTaskMonitorLockedError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/programmedTaskMonitorLockedError.py) | `MonitorLockedError`, `ProgrammedTaskMonitorStateError` | programmed task monitor locked error | 423 | 2 |
| [`ProgrammedTaskMonitorPriorityError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/programmedTaskMonitorPriorityError.py) | `MonitorPriorityError`, `ProgrammedTaskMonitorStateError` | programmed task monitor priority error | 403 | 2 |
| [`ProgrammedTaskMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/programmedTaskMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `ProgrammedTaskMonitorStateError` | programmed task monitor read only error | 403 | 2 |
| [`ProgrammedTaskMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStateErrors/programmedTaskMonitorUnlockedError.py) | `MonitorUnlockedError`, `ProgrammedTaskMonitorStateError` | programmed task monitor unlocked error | 409 | 2 |

### programmedTaskMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorStorageError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStorageErrors/programmedTaskMonitorStorageError.py) | `MonitorStorageError`, `ProgrammedTaskMonitorError` | programmed task monitor storage error | 500 | 2 |
| [`FailedLoadProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStorageErrors/failedLoadProgrammedTaskMonitor.py) | `FailedLoadMonitor`, `ProgrammedTaskMonitorStorageError` | failed load programmed task monitor | 500 | 2 |
| [`FailedRegisterProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStorageErrors/failedRegisterProgrammedTaskMonitor.py) | `FailedRegisterMonitor`, `ProgrammedTaskMonitorStorageError` | failed register programmed task monitor | 500 | 2 |
| [`FailedSaveProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStorageErrors/failedSaveProgrammedTaskMonitor.py) | `FailedSaveMonitor`, `ProgrammedTaskMonitorStorageError` | failed save programmed task monitor | 500 | 2 |
| [`FailedUnregisterProgrammedTaskMonitor`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorStorageErrors/failedUnregisterProgrammedTaskMonitor.py) | `FailedUnregisterMonitor`, `ProgrammedTaskMonitorStorageError` | failed unregister programmed task monitor | 500 | 2 |

### programmedTaskMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMonitorTagsError`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorTagsErrors/programmedTaskMonitorTagsError.py) | `MonitorTagsError`, `ProgrammedTaskMonitorError` | programmed task monitor tags error | 500 | 2 |
| [`FailedAddProgrammedTaskMonitorTag`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorTagsErrors/failedAddProgrammedTaskMonitorTag.py) | `FailedAddMonitorTag`, `ProgrammedTaskMonitorTagsError` | failed add programmed task monitor tag | 500 | 2 |
| [`FailedRemoveProgrammedTaskMonitorTag`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorTagsErrors/failedRemoveProgrammedTaskMonitorTag.py) | `FailedRemoveMonitorTag`, `ProgrammedTaskMonitorTagsError` | failed remove programmed task monitor tag | 500 | 2 |
| [`FailedUpdateProgrammedTaskMonitorTags`](../../../classes/events/errors/monitorErrors/programmedTaskMonitorErrors/programmedTaskMonitorTagsErrors/failedUpdateProgrammedTaskMonitorTags.py) | `FailedUpdateMonitorTags`, `ProgrammedTaskMonitorTagsError` | failed update programmed task monitor tags | 500 | 2 |
