# Référence : events et erreurs, `systemMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### systemMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorEvent.py) | `MonitorEvent` | system monitor event |  | 0 |

Attributs ajoutés par `SystemMonitorEvent` :

- `targetMonitorAlertCount` : monitorAlertCount of the target system monitor: number of alerts in progress (int)

### systemMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorAccessEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorAccessEvents/systemMonitorAccessEvent.py) | `MonitorAccessEvent`, `SystemMonitorEvent` | system monitor access event |  | 0 |
| [`SystemMonitorChecksumVerified`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorAccessEvents/systemMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `SystemMonitorAccessEvent` | system monitor checksum verified |  | 0 |
| [`SystemMonitorInspected`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorAccessEvents/systemMonitorInspected.py) | `MonitorInspected`, `SystemMonitorAccessEvent` | system monitor inspected |  | 0 |

### systemMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorComparisonEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorComparisonEvents/systemMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `SystemMonitorEvent` | system monitor comparison event |  | 0 |
| [`SystemMonitorDiffChecked`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorComparisonEvents/systemMonitorDiffChecked.py) | `MonitorDiffChecked`, `SystemMonitorComparisonEvent` | system monitor diff checked |  | 0 |
| [`SystemMonitorEqualityChecked`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorComparisonEvents/systemMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `SystemMonitorComparisonEvent` | system monitor equality checked |  | 0 |

### systemMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `SystemMonitorEvent` | system monitor life cycle event |  | 0 |
| [`SystemMonitorCloned`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorCloned.py) | `MonitorCloned`, `SystemMonitorLifeCycleEvent` | system monitor cloned |  | 0 |
| [`SystemMonitorCreated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorCreated.py) | `MonitorCreated`, `SystemMonitorLifeCycleEvent` | system monitor created |  | 0 |
| [`SystemMonitorExpired`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorExpired.py) | `MonitorExpired`, `SystemMonitorLifeCycleEvent` | system monitor expired |  | 0 |
| [`SystemMonitorInitialized`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorInitialized.py) | `MonitorInitialized`, `SystemMonitorLifeCycleEvent` | system monitor initialized |  | 0 |
| [`SystemMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `SystemMonitorLifeCycleEvent` | system monitor time to live updated |  | 0 |
| [`SystemMonitorUpdated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorUpdated.py) | `MonitorUpdated`, `SystemMonitorLifeCycleEvent` | system monitor updated |  | 0 |
| [`SystemMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorLifeCycleEvents/systemMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `SystemMonitorTimeToLiveUpdated` | system monitor time to live resetted |  | 0 |

### systemMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorMetadataEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorMetadataEvents/systemMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `SystemMonitorEvent` | system monitor metadata event |  | 0 |
| [`SystemMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorMetadataEvents/systemMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `SystemMonitorMetadataEvent` | system monitor description updated |  | 0 |
| [`SystemMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorMetadataEvents/systemMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `SystemMonitorMetadataEvent` | system monitor extra data updated |  | 0 |
| [`SystemMonitorIdentityUpdated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorMetadataEvents/systemMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `SystemMonitorMetadataEvent` | system monitor identity updated |  | 0 |
| [`SystemMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorMetadataEvents/systemMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `SystemMonitorMetadataEvent` | system monitor source name updated |  | 0 |

### systemMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorOperationEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorOperationEvents/systemMonitorOperationEvent.py) | `MonitorOperationEvent`, `SystemMonitorEvent` | system monitor operation event |  | 0 |
| [`SystemMonitorStarted`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorOperationEvents/systemMonitorStarted.py) | `MonitorStarted`, `SystemMonitorOperationEvent` | system monitor started |  | 0 |
| [`SystemMonitorStopped`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorOperationEvents/systemMonitorStopped.py) | `MonitorStopped`, `SystemMonitorOperationEvent` | system monitor stopped |  | 0 |

### systemMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorSerializationEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorSerializationEvents/systemMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `SystemMonitorEvent` | system monitor serialization event |  | 0 |
| [`SystemMonitorDeserialized`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorSerializationEvents/systemMonitorDeserialized.py) | `MonitorDeserialized`, `SystemMonitorSerializationEvent` | system monitor deserialized |  | 0 |
| [`SystemMonitorSerialized`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorSerializationEvents/systemMonitorSerialized.py) | `MonitorSerialized`, `SystemMonitorSerializationEvent` | system monitor serialized |  | 0 |

### systemMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorStateEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorStateEvent.py) | `MonitorStateEvent`, `SystemMonitorEvent` | system monitor state event |  | 0 |
| [`SystemMonitorModificationDenied`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorModificationDenied.py) | `MonitorModificationDenied`, `SystemMonitorStateEvent` | system monitor modification denied |  | 2 |
| [`SystemMonitorStateChanged`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorStateChanged.py) | `MonitorStateChanged`, `SystemMonitorStateEvent` | system monitor state changed |  | 0 |
| [`SystemMonitorActivated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorActivated.py) | `MonitorActivated`, `SystemMonitorStateChanged` | system monitor activated |  | 0 |
| [`SystemMonitorConformityChecked`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorConformityChecked.py) | `MonitorConformityChecked`, `SystemMonitorStateChanged` | system monitor conformity checked |  | 0 |
| [`SystemMonitorDisabled`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorDisabled.py) | `MonitorDisabled`, `SystemMonitorStateChanged` | system monitor disabled |  | 0 |
| [`SystemMonitorLocked`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorLocked.py) | `MonitorLocked`, `SystemMonitorStateChanged` | system monitor locked |  | 0 |
| [`SystemMonitorPriorityChanged`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `SystemMonitorStateChanged` | system monitor priority changed |  | 0 |
| [`SystemMonitorUnlocked`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStateEvents/systemMonitorUnlocked.py) | `MonitorUnlocked`, `SystemMonitorStateChanged` | system monitor unlocked |  | 0 |

### systemMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorStorageEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStorageEvents/systemMonitorStorageEvent.py) | `MonitorStorageEvent`, `SystemMonitorEvent` | system monitor storage event |  | 0 |
| [`SystemMonitorLoaded`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStorageEvents/systemMonitorLoaded.py) | `MonitorLoaded`, `SystemMonitorStorageEvent` | system monitor loaded |  | 0 |
| [`SystemMonitorRegistered`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStorageEvents/systemMonitorRegistered.py) | `MonitorRegistered`, `SystemMonitorStorageEvent` | system monitor registered |  | 0 |
| [`SystemMonitorSaved`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStorageEvents/systemMonitorSaved.py) | `MonitorSaved`, `SystemMonitorStorageEvent` | system monitor saved |  | 0 |
| [`SystemMonitorUnregistered`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorStorageEvents/systemMonitorUnregistered.py) | `MonitorUnregistered`, `SystemMonitorStorageEvent` | system monitor unregistered |  | 0 |

### systemMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorTagsEvent`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorTagsEvents/systemMonitorTagsEvent.py) | `MonitorTagsEvent`, `SystemMonitorEvent` | system monitor tags event |  | 0 |
| [`SystemMonitorTagAdded`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorTagsEvents/systemMonitorTagAdded.py) | `MonitorTagAdded`, `SystemMonitorTagsEvent` | system monitor tag added |  | 0 |
| [`SystemMonitorTagRemoved`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorTagsEvents/systemMonitorTagRemoved.py) | `MonitorTagRemoved`, `SystemMonitorTagsEvent` | system monitor tag removed |  | 0 |
| [`SystemMonitorTagsUpdated`](../../../classes/events/monitorEvents/systemMonitorEvents/systemMonitorTagsEvents/systemMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `SystemMonitorTagsEvent` | system monitor tags updated |  | 0 |

## Erreurs

### systemMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorError.py) | `SystemMonitorEvent`, `MonitorError` | system monitor error |  | 0 |
| [`SystemMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `SystemMonitorError` | system monitor attribute not conform | 422 | 2 |
| [`SystemMonitorNotConform`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorNotConform.py) | `MonitorNotConform`, `SystemMonitorError` | system monitor not conform | 422 | 3 |

### systemMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorAccessError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorAccessErrors/systemMonitorAccessError.py) | `MonitorAccessError`, `SystemMonitorError` | system monitor access error | 403 | 2 |
| [`FailedCheckSystemMonitorChecksum`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorAccessErrors/failedCheckSystemMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `SystemMonitorAccessError` | failed check system monitor checksum | 500 | 2 |
| [`FailedInspectSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorAccessErrors/failedInspectSystemMonitor.py) | `FailedInspectMonitor`, `SystemMonitorAccessError` | failed inspect system monitor | 500 | 2 |
| [`InvalidSystemMonitorChecksum`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorAccessErrors/invalidSystemMonitorChecksum.py) | `InvalidMonitorChecksum`, `SystemMonitorAccessError` | invalid system monitor checksum | 422 | 3 |
| [`SystemMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorAccessErrors/systemMonitorAccessDenied.py) | `MonitorAccessDenied`, `SystemMonitorAccessError` | system monitor access denied | 403 | 3 |

### systemMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorComparisonError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorComparisonErrors/systemMonitorComparisonError.py) | `MonitorComparisonError`, `SystemMonitorError` | system monitor comparison error | 500 | 2 |
| [`FailedCheckSystemMonitorDiff`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorComparisonErrors/failedCheckSystemMonitorDiff.py) | `FailedCheckMonitorDiff`, `SystemMonitorComparisonError` | failed check system monitor diff | 500 | 2 |
| [`FailedCheckSystemMonitorEquality`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorComparisonErrors/failedCheckSystemMonitorEquality.py) | `FailedCheckMonitorEquality`, `SystemMonitorComparisonError` | failed check system monitor equality | 500 | 2 |
| [`IncompatibleSystemMonitorComparison`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorComparisonErrors/incompatibleSystemMonitorComparison.py) | `IncompatibleMonitorComparison`, `SystemMonitorComparisonError` | incompatible system monitor comparison | 422 | 2 |

### systemMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/systemMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `SystemMonitorError` | system monitor life cycle error | 500 | 2 |
| [`FailedCloneSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/failedCloneSystemMonitor.py) | `FailedCloneMonitor`, `SystemMonitorLifeCycleError` | failed clone system monitor | 500 | 2 |
| [`FailedCreateSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/failedCreateSystemMonitor.py) | `FailedCreateMonitor`, `SystemMonitorLifeCycleError` | failed create system monitor | 500 | 2 |
| [`FailedInitializeSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/failedInitializeSystemMonitor.py) | `FailedInitializeMonitor`, `SystemMonitorLifeCycleError` | failed initialize system monitor | 500 | 2 |
| [`FailedResetSystemMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/failedResetSystemMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `SystemMonitorLifeCycleError` | failed reset system monitor time to live | 500 | 2 |
| [`FailedUpdateSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/failedUpdateSystemMonitor.py) | `FailedUpdateMonitor`, `SystemMonitorLifeCycleError` | failed update system monitor | 500 | 2 |
| [`FailedUpdateSystemMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/failedUpdateSystemMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `SystemMonitorLifeCycleError` | failed update system monitor time to live | 500 | 2 |
| [`SystemMonitorExpiredError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorLifeCycleErrors/systemMonitorExpiredError.py) | `MonitorExpiredError`, `SystemMonitorLifeCycleError` | system monitor expired error | 410 | 2 |

### systemMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorMetadataError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorMetadataErrors/systemMonitorMetadataError.py) | `MonitorMetadataError`, `SystemMonitorError` | system monitor metadata error | 500 | 2 |
| [`FailedUpdateSystemMonitorDescription`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorMetadataErrors/failedUpdateSystemMonitorDescription.py) | `FailedUpdateMonitorDescription`, `SystemMonitorMetadataError` | failed update system monitor description | 500 | 2 |
| [`FailedUpdateSystemMonitorExtraData`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorMetadataErrors/failedUpdateSystemMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `SystemMonitorMetadataError` | failed update system monitor extra data | 500 | 2 |
| [`FailedUpdateSystemMonitorIdentity`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorMetadataErrors/failedUpdateSystemMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `SystemMonitorMetadataError` | failed update system monitor identity | 500 | 2 |
| [`FailedUpdateSystemMonitorSourceName`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorMetadataErrors/failedUpdateSystemMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `SystemMonitorMetadataError` | failed update system monitor source name | 500 | 2 |

### systemMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorOperationError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorOperationErrors/systemMonitorOperationError.py) | `MonitorOperationError`, `SystemMonitorError` | system monitor operation error |  | 0 |
| [`FailedCheckSystem`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorOperationErrors/failedCheckSystem.py) | `FailedExecuteMonitorCheck`, `SystemMonitorOperationError` | failed check system | 500 | 2 |
| [`FailedStartSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorOperationErrors/failedStartSystemMonitor.py) | `FailedStartMonitor`, `SystemMonitorOperationError` | failed start system monitor | 500 | 2 |
| [`FailedStopSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorOperationErrors/failedStopSystemMonitor.py) | `FailedStopMonitor`, `SystemMonitorOperationError` | failed stop system monitor | 500 | 2 |

### systemMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorSerializationError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorSerializationErrors/systemMonitorSerializationError.py) | `MonitorSerializationError`, `SystemMonitorError` | system monitor serialization error | 500 | 2 |
| [`FailedDeserializeSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorSerializationErrors/failedDeserializeSystemMonitor.py) | `FailedDeserializeMonitor`, `SystemMonitorSerializationError` | failed deserialize system monitor | 422 | 2 |
| [`FailedSerializeSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorSerializationErrors/failedSerializeSystemMonitor.py) | `FailedSerializeMonitor`, `SystemMonitorSerializationError` | failed serialize system monitor | 500 | 2 |

### systemMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorStateError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/systemMonitorStateError.py) | `MonitorStateError`, `SystemMonitorError` | system monitor state error |  | 0 |
| [`FailedActivateSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/failedActivateSystemMonitor.py) | `FailedActivateMonitor`, `SystemMonitorStateError` | failed activate system monitor | 500 | 2 |
| [`FailedChangeSystemMonitorPriority`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/failedChangeSystemMonitorPriority.py) | `FailedChangeMonitorPriority`, `SystemMonitorStateError` | failed change system monitor priority | 500 | 2 |
| [`FailedChangeSystemMonitorState`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/failedChangeSystemMonitorState.py) | `FailedChangeMonitorState`, `SystemMonitorStateError` | failed change system monitor state | 500 | 2 |
| [`FailedCheckSystemMonitorConformity`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/failedCheckSystemMonitorConformity.py) | `FailedCheckMonitorConformity`, `SystemMonitorStateError` | failed check system monitor conformity | 500 | 2 |
| [`FailedDisableSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/failedDisableSystemMonitor.py) | `FailedDisableMonitor`, `SystemMonitorStateError` | failed disable system monitor | 500 | 2 |
| [`FailedLockSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/failedLockSystemMonitor.py) | `FailedLockMonitor`, `SystemMonitorStateError` | failed lock system monitor | 500 | 2 |
| [`FailedUnlockSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/failedUnlockSystemMonitor.py) | `FailedUnlockMonitor`, `SystemMonitorStateError` | failed unlock system monitor | 500 | 2 |
| [`SystemMonitorActiveError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/systemMonitorActiveError.py) | `MonitorActiveError`, `SystemMonitorStateError` | system monitor active error | 409 | 2 |
| [`SystemMonitorInactiveError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/systemMonitorInactiveError.py) | `MonitorInactiveError`, `SystemMonitorStateError` | system monitor inactive error | 409 | 2 |
| [`SystemMonitorLockedError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/systemMonitorLockedError.py) | `MonitorLockedError`, `SystemMonitorStateError` | system monitor locked error | 423 | 2 |
| [`SystemMonitorPriorityError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/systemMonitorPriorityError.py) | `MonitorPriorityError`, `SystemMonitorStateError` | system monitor priority error | 403 | 2 |
| [`SystemMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/systemMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `SystemMonitorStateError` | system monitor read only error | 403 | 2 |
| [`SystemMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStateErrors/systemMonitorUnlockedError.py) | `MonitorUnlockedError`, `SystemMonitorStateError` | system monitor unlocked error | 409 | 2 |

### systemMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorStorageError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStorageErrors/systemMonitorStorageError.py) | `MonitorStorageError`, `SystemMonitorError` | system monitor storage error | 500 | 2 |
| [`FailedLoadSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStorageErrors/failedLoadSystemMonitor.py) | `FailedLoadMonitor`, `SystemMonitorStorageError` | failed load system monitor | 500 | 2 |
| [`FailedRegisterSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStorageErrors/failedRegisterSystemMonitor.py) | `FailedRegisterMonitor`, `SystemMonitorStorageError` | failed register system monitor | 500 | 2 |
| [`FailedSaveSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStorageErrors/failedSaveSystemMonitor.py) | `FailedSaveMonitor`, `SystemMonitorStorageError` | failed save system monitor | 500 | 2 |
| [`FailedUnregisterSystemMonitor`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorStorageErrors/failedUnregisterSystemMonitor.py) | `FailedUnregisterMonitor`, `SystemMonitorStorageError` | failed unregister system monitor | 500 | 2 |

### systemMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMonitorTagsError`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorTagsErrors/systemMonitorTagsError.py) | `MonitorTagsError`, `SystemMonitorError` | system monitor tags error | 500 | 2 |
| [`FailedAddSystemMonitorTag`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorTagsErrors/failedAddSystemMonitorTag.py) | `FailedAddMonitorTag`, `SystemMonitorTagsError` | failed add system monitor tag | 500 | 2 |
| [`FailedRemoveSystemMonitorTag`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorTagsErrors/failedRemoveSystemMonitorTag.py) | `FailedRemoveMonitorTag`, `SystemMonitorTagsError` | failed remove system monitor tag | 500 | 2 |
| [`FailedUpdateSystemMonitorTags`](../../../classes/events/errors/monitorErrors/systemMonitorErrors/systemMonitorTagsErrors/failedUpdateSystemMonitorTags.py) | `FailedUpdateMonitorTags`, `SystemMonitorTagsError` | failed update system monitor tags | 500 | 2 |
