# Référence : events et erreurs, `processMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### processMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorEvent.py) | `MonitorEvent` | process monitor event |  | 0 |

Attributs ajoutés par `ProcessMonitorEvent` :

- `targetMonitorProcessCount` : monitorProcessCount of the target process monitor: number of watched programs (int)
- `targetMonitorRunningProcessCount` : monitorRunningProcessCount of the target process monitor: number of watched programs in progress (int)

### processMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorAccessEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorAccessEvents/processMonitorAccessEvent.py) | `MonitorAccessEvent`, `ProcessMonitorEvent` | process monitor access event |  | 0 |
| [`ProcessMonitorChecksumVerified`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorAccessEvents/processMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `ProcessMonitorAccessEvent` | process monitor checksum verified |  | 0 |
| [`ProcessMonitorInspected`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorAccessEvents/processMonitorInspected.py) | `MonitorInspected`, `ProcessMonitorAccessEvent` | process monitor inspected |  | 0 |

### processMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorComparisonEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorComparisonEvents/processMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `ProcessMonitorEvent` | process monitor comparison event |  | 0 |
| [`ProcessMonitorDiffChecked`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorComparisonEvents/processMonitorDiffChecked.py) | `MonitorDiffChecked`, `ProcessMonitorComparisonEvent` | process monitor diff checked |  | 0 |
| [`ProcessMonitorEqualityChecked`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorComparisonEvents/processMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `ProcessMonitorComparisonEvent` | process monitor equality checked |  | 0 |

### processMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `ProcessMonitorEvent` | process monitor life cycle event |  | 0 |
| [`ProcessMonitorCloned`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorCloned.py) | `MonitorCloned`, `ProcessMonitorLifeCycleEvent` | process monitor cloned |  | 0 |
| [`ProcessMonitorCreated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorCreated.py) | `MonitorCreated`, `ProcessMonitorLifeCycleEvent` | process monitor created |  | 0 |
| [`ProcessMonitorExpired`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorExpired.py) | `MonitorExpired`, `ProcessMonitorLifeCycleEvent` | process monitor expired |  | 0 |
| [`ProcessMonitorInitialized`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorInitialized.py) | `MonitorInitialized`, `ProcessMonitorLifeCycleEvent` | process monitor initialized |  | 0 |
| [`ProcessMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `ProcessMonitorLifeCycleEvent` | process monitor time to live updated |  | 0 |
| [`ProcessMonitorUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorUpdated.py) | `MonitorUpdated`, `ProcessMonitorLifeCycleEvent` | process monitor updated |  | 0 |
| [`ProcessMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorLifeCycleEvents/processMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `ProcessMonitorTimeToLiveUpdated` | process monitor time to live resetted |  | 0 |

### processMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorMetadataEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorMetadataEvents/processMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `ProcessMonitorEvent` | process monitor metadata event |  | 0 |
| [`ProcessMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorMetadataEvents/processMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `ProcessMonitorMetadataEvent` | process monitor description updated |  | 0 |
| [`ProcessMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorMetadataEvents/processMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `ProcessMonitorMetadataEvent` | process monitor extra data updated |  | 0 |
| [`ProcessMonitorIdentityUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorMetadataEvents/processMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `ProcessMonitorMetadataEvent` | process monitor identity updated |  | 0 |
| [`ProcessMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorMetadataEvents/processMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `ProcessMonitorMetadataEvent` | process monitor source name updated |  | 0 |

### processMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorOperationEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorOperationEvents/processMonitorOperationEvent.py) | `MonitorOperationEvent`, `ProcessMonitorEvent` | process monitor operation event |  | 0 |
| [`ProcessMonitorStarted`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorOperationEvents/processMonitorStarted.py) | `MonitorStarted`, `ProcessMonitorOperationEvent` | process monitor started |  | 0 |
| [`ProcessMonitorStopped`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorOperationEvents/processMonitorStopped.py) | `MonitorStopped`, `ProcessMonitorOperationEvent` | process monitor stopped |  | 0 |

### processMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorSerializationEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorSerializationEvents/processMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `ProcessMonitorEvent` | process monitor serialization event |  | 0 |
| [`ProcessMonitorDeserialized`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorSerializationEvents/processMonitorDeserialized.py) | `MonitorDeserialized`, `ProcessMonitorSerializationEvent` | process monitor deserialized |  | 0 |
| [`ProcessMonitorSerialized`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorSerializationEvents/processMonitorSerialized.py) | `MonitorSerialized`, `ProcessMonitorSerializationEvent` | process monitor serialized |  | 0 |

### processMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorStateEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorStateEvent.py) | `MonitorStateEvent`, `ProcessMonitorEvent` | process monitor state event |  | 0 |
| [`ProcessMonitorModificationDenied`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorModificationDenied.py) | `MonitorModificationDenied`, `ProcessMonitorStateEvent` | process monitor modification denied |  | 2 |
| [`ProcessMonitorStateChanged`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorStateChanged.py) | `MonitorStateChanged`, `ProcessMonitorStateEvent` | process monitor state changed |  | 0 |
| [`ProcessMonitorActivated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorActivated.py) | `MonitorActivated`, `ProcessMonitorStateChanged` | process monitor activated |  | 0 |
| [`ProcessMonitorConformityChecked`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorConformityChecked.py) | `MonitorConformityChecked`, `ProcessMonitorStateChanged` | process monitor conformity checked |  | 0 |
| [`ProcessMonitorDisabled`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorDisabled.py) | `MonitorDisabled`, `ProcessMonitorStateChanged` | process monitor disabled |  | 0 |
| [`ProcessMonitorLocked`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorLocked.py) | `MonitorLocked`, `ProcessMonitorStateChanged` | process monitor locked |  | 0 |
| [`ProcessMonitorPriorityChanged`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `ProcessMonitorStateChanged` | process monitor priority changed |  | 0 |
| [`ProcessMonitorUnlocked`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStateEvents/processMonitorUnlocked.py) | `MonitorUnlocked`, `ProcessMonitorStateChanged` | process monitor unlocked |  | 0 |

### processMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorStorageEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStorageEvents/processMonitorStorageEvent.py) | `MonitorStorageEvent`, `ProcessMonitorEvent` | process monitor storage event |  | 0 |
| [`ProcessMonitorLoaded`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStorageEvents/processMonitorLoaded.py) | `MonitorLoaded`, `ProcessMonitorStorageEvent` | process monitor loaded |  | 0 |
| [`ProcessMonitorRegistered`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStorageEvents/processMonitorRegistered.py) | `MonitorRegistered`, `ProcessMonitorStorageEvent` | process monitor registered |  | 0 |
| [`ProcessMonitorSaved`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStorageEvents/processMonitorSaved.py) | `MonitorSaved`, `ProcessMonitorStorageEvent` | process monitor saved |  | 0 |
| [`ProcessMonitorUnregistered`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorStorageEvents/processMonitorUnregistered.py) | `MonitorUnregistered`, `ProcessMonitorStorageEvent` | process monitor unregistered |  | 0 |

### processMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorTagsEvent`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorTagsEvents/processMonitorTagsEvent.py) | `MonitorTagsEvent`, `ProcessMonitorEvent` | process monitor tags event |  | 0 |
| [`ProcessMonitorTagAdded`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorTagsEvents/processMonitorTagAdded.py) | `MonitorTagAdded`, `ProcessMonitorTagsEvent` | process monitor tag added |  | 0 |
| [`ProcessMonitorTagRemoved`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorTagsEvents/processMonitorTagRemoved.py) | `MonitorTagRemoved`, `ProcessMonitorTagsEvent` | process monitor tag removed |  | 0 |
| [`ProcessMonitorTagsUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/processMonitorTagsEvents/processMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `ProcessMonitorTagsEvent` | process monitor tags updated |  | 0 |

## Erreurs

### processMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorError.py) | `ProcessMonitorEvent`, `MonitorError` | process monitor error |  | 0 |
| [`ProcessMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `ProcessMonitorError` | process monitor attribute not conform | 422 | 2 |
| [`ProcessMonitorNotConform`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorNotConform.py) | `MonitorNotConform`, `ProcessMonitorError` | process monitor not conform | 422 | 3 |

### processMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorAccessError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorAccessErrors/processMonitorAccessError.py) | `MonitorAccessError`, `ProcessMonitorError` | process monitor access error | 403 | 2 |
| [`FailedCheckProcessMonitorChecksum`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorAccessErrors/failedCheckProcessMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `ProcessMonitorAccessError` | failed check process monitor checksum | 500 | 2 |
| [`FailedInspectProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorAccessErrors/failedInspectProcessMonitor.py) | `FailedInspectMonitor`, `ProcessMonitorAccessError` | failed inspect process monitor | 500 | 2 |
| [`InvalidProcessMonitorChecksum`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorAccessErrors/invalidProcessMonitorChecksum.py) | `InvalidMonitorChecksum`, `ProcessMonitorAccessError` | invalid process monitor checksum | 422 | 3 |
| [`ProcessMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorAccessErrors/processMonitorAccessDenied.py) | `MonitorAccessDenied`, `ProcessMonitorAccessError` | process monitor access denied | 403 | 3 |

### processMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorComparisonError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorComparisonErrors/processMonitorComparisonError.py) | `MonitorComparisonError`, `ProcessMonitorError` | process monitor comparison error | 500 | 2 |
| [`FailedCheckProcessMonitorDiff`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorComparisonErrors/failedCheckProcessMonitorDiff.py) | `FailedCheckMonitorDiff`, `ProcessMonitorComparisonError` | failed check process monitor diff | 500 | 2 |
| [`FailedCheckProcessMonitorEquality`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorComparisonErrors/failedCheckProcessMonitorEquality.py) | `FailedCheckMonitorEquality`, `ProcessMonitorComparisonError` | failed check process monitor equality | 500 | 2 |
| [`IncompatibleProcessMonitorComparison`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorComparisonErrors/incompatibleProcessMonitorComparison.py) | `IncompatibleMonitorComparison`, `ProcessMonitorComparisonError` | incompatible process monitor comparison | 422 | 2 |

### processMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/processMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `ProcessMonitorError` | process monitor life cycle error | 500 | 2 |
| [`FailedCloneProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/failedCloneProcessMonitor.py) | `FailedCloneMonitor`, `ProcessMonitorLifeCycleError` | failed clone process monitor | 500 | 2 |
| [`FailedCreateProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/failedCreateProcessMonitor.py) | `FailedCreateMonitor`, `ProcessMonitorLifeCycleError` | failed create process monitor | 500 | 2 |
| [`FailedInitializeProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/failedInitializeProcessMonitor.py) | `FailedInitializeMonitor`, `ProcessMonitorLifeCycleError` | failed initialize process monitor | 500 | 2 |
| [`FailedResetProcessMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/failedResetProcessMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `ProcessMonitorLifeCycleError` | failed reset process monitor time to live | 500 | 2 |
| [`FailedUpdateProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/failedUpdateProcessMonitor.py) | `FailedUpdateMonitor`, `ProcessMonitorLifeCycleError` | failed update process monitor | 500 | 2 |
| [`FailedUpdateProcessMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/failedUpdateProcessMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `ProcessMonitorLifeCycleError` | failed update process monitor time to live | 500 | 2 |
| [`ProcessMonitorExpiredError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorLifeCycleErrors/processMonitorExpiredError.py) | `MonitorExpiredError`, `ProcessMonitorLifeCycleError` | process monitor expired error | 410 | 2 |

### processMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorMetadataError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorMetadataErrors/processMonitorMetadataError.py) | `MonitorMetadataError`, `ProcessMonitorError` | process monitor metadata error | 500 | 2 |
| [`FailedUpdateProcessMonitorDescription`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorMetadataErrors/failedUpdateProcessMonitorDescription.py) | `FailedUpdateMonitorDescription`, `ProcessMonitorMetadataError` | failed update process monitor description | 500 | 2 |
| [`FailedUpdateProcessMonitorExtraData`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorMetadataErrors/failedUpdateProcessMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `ProcessMonitorMetadataError` | failed update process monitor extra data | 500 | 2 |
| [`FailedUpdateProcessMonitorIdentity`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorMetadataErrors/failedUpdateProcessMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `ProcessMonitorMetadataError` | failed update process monitor identity | 500 | 2 |
| [`FailedUpdateProcessMonitorSourceName`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorMetadataErrors/failedUpdateProcessMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `ProcessMonitorMetadataError` | failed update process monitor source name | 500 | 2 |

### processMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorOperationError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorOperationErrors/processMonitorOperationError.py) | `MonitorOperationError`, `ProcessMonitorError` | process monitor operation error |  | 0 |
| [`FailedCheckProcesses`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorOperationErrors/failedCheckProcesses.py) | `FailedExecuteMonitorCheck`, `ProcessMonitorOperationError` | failed check processes | 500 | 2 |
| [`FailedStartProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorOperationErrors/failedStartProcessMonitor.py) | `FailedStartMonitor`, `ProcessMonitorOperationError` | failed start process monitor | 500 | 2 |
| [`FailedStopProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorOperationErrors/failedStopProcessMonitor.py) | `FailedStopMonitor`, `ProcessMonitorOperationError` | failed stop process monitor | 500 | 2 |

### processMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorSerializationError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorSerializationErrors/processMonitorSerializationError.py) | `MonitorSerializationError`, `ProcessMonitorError` | process monitor serialization error | 500 | 2 |
| [`FailedDeserializeProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorSerializationErrors/failedDeserializeProcessMonitor.py) | `FailedDeserializeMonitor`, `ProcessMonitorSerializationError` | failed deserialize process monitor | 422 | 2 |
| [`FailedSerializeProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorSerializationErrors/failedSerializeProcessMonitor.py) | `FailedSerializeMonitor`, `ProcessMonitorSerializationError` | failed serialize process monitor | 500 | 2 |

### processMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorStateError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/processMonitorStateError.py) | `MonitorStateError`, `ProcessMonitorError` | process monitor state error |  | 0 |
| [`FailedActivateProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/failedActivateProcessMonitor.py) | `FailedActivateMonitor`, `ProcessMonitorStateError` | failed activate process monitor | 500 | 2 |
| [`FailedChangeProcessMonitorPriority`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/failedChangeProcessMonitorPriority.py) | `FailedChangeMonitorPriority`, `ProcessMonitorStateError` | failed change process monitor priority | 500 | 2 |
| [`FailedChangeProcessMonitorState`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/failedChangeProcessMonitorState.py) | `FailedChangeMonitorState`, `ProcessMonitorStateError` | failed change process monitor state | 500 | 2 |
| [`FailedCheckProcessMonitorConformity`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/failedCheckProcessMonitorConformity.py) | `FailedCheckMonitorConformity`, `ProcessMonitorStateError` | failed check process monitor conformity | 500 | 2 |
| [`FailedDisableProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/failedDisableProcessMonitor.py) | `FailedDisableMonitor`, `ProcessMonitorStateError` | failed disable process monitor | 500 | 2 |
| [`FailedLockProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/failedLockProcessMonitor.py) | `FailedLockMonitor`, `ProcessMonitorStateError` | failed lock process monitor | 500 | 2 |
| [`FailedUnlockProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/failedUnlockProcessMonitor.py) | `FailedUnlockMonitor`, `ProcessMonitorStateError` | failed unlock process monitor | 500 | 2 |
| [`ProcessMonitorActiveError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/processMonitorActiveError.py) | `MonitorActiveError`, `ProcessMonitorStateError` | process monitor active error | 409 | 2 |
| [`ProcessMonitorInactiveError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/processMonitorInactiveError.py) | `MonitorInactiveError`, `ProcessMonitorStateError` | process monitor inactive error | 409 | 2 |
| [`ProcessMonitorLockedError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/processMonitorLockedError.py) | `MonitorLockedError`, `ProcessMonitorStateError` | process monitor locked error | 423 | 2 |
| [`ProcessMonitorPriorityError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/processMonitorPriorityError.py) | `MonitorPriorityError`, `ProcessMonitorStateError` | process monitor priority error | 403 | 2 |
| [`ProcessMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/processMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `ProcessMonitorStateError` | process monitor read only error | 403 | 2 |
| [`ProcessMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStateErrors/processMonitorUnlockedError.py) | `MonitorUnlockedError`, `ProcessMonitorStateError` | process monitor unlocked error | 409 | 2 |

### processMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorStorageError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStorageErrors/processMonitorStorageError.py) | `MonitorStorageError`, `ProcessMonitorError` | process monitor storage error | 500 | 2 |
| [`FailedLoadProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStorageErrors/failedLoadProcessMonitor.py) | `FailedLoadMonitor`, `ProcessMonitorStorageError` | failed load process monitor | 500 | 2 |
| [`FailedRegisterProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStorageErrors/failedRegisterProcessMonitor.py) | `FailedRegisterMonitor`, `ProcessMonitorStorageError` | failed register process monitor | 500 | 2 |
| [`FailedSaveProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStorageErrors/failedSaveProcessMonitor.py) | `FailedSaveMonitor`, `ProcessMonitorStorageError` | failed save process monitor | 500 | 2 |
| [`FailedUnregisterProcessMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorStorageErrors/failedUnregisterProcessMonitor.py) | `FailedUnregisterMonitor`, `ProcessMonitorStorageError` | failed unregister process monitor | 500 | 2 |

### processMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMonitorTagsError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorTagsErrors/processMonitorTagsError.py) | `MonitorTagsError`, `ProcessMonitorError` | process monitor tags error | 500 | 2 |
| [`FailedAddProcessMonitorTag`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorTagsErrors/failedAddProcessMonitorTag.py) | `FailedAddMonitorTag`, `ProcessMonitorTagsError` | failed add process monitor tag | 500 | 2 |
| [`FailedRemoveProcessMonitorTag`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorTagsErrors/failedRemoveProcessMonitorTag.py) | `FailedRemoveMonitorTag`, `ProcessMonitorTagsError` | failed remove process monitor tag | 500 | 2 |
| [`FailedUpdateProcessMonitorTags`](../../../classes/events/errors/monitorErrors/processMonitorErrors/processMonitorTagsErrors/failedUpdateProcessMonitorTags.py) | `FailedUpdateMonitorTags`, `ProcessMonitorTagsError` | failed update process monitor tags | 500 | 2 |
