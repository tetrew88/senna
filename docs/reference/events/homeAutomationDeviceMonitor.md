# Référence : events et erreurs, `homeAutomationDeviceMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### homeAutomationDeviceMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorEvent.py) | `MonitorEvent` | home automation device monitor event |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceMonitorEvent` :

- `targetMonitorDeviceCount` : monitorDeviceCount of the target home automation device monitor: number of watched devices, seen at the last check (int)
- `targetMonitorReachableDeviceCount` : monitorReachableDeviceCount of the target home automation device monitor: number of watched devices which answer, seen at the last check (int)

### homeAutomationDeviceMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorAccessEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorAccessEvents/homeAutomationDeviceMonitorAccessEvent.py) | `MonitorAccessEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor access event |  | 0 |
| [`HomeAutomationDeviceMonitorChecksumVerified`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorAccessEvents/homeAutomationDeviceMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `HomeAutomationDeviceMonitorAccessEvent` | home automation device monitor checksum verified |  | 0 |
| [`HomeAutomationDeviceMonitorInspected`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorAccessEvents/homeAutomationDeviceMonitorInspected.py) | `MonitorInspected`, `HomeAutomationDeviceMonitorAccessEvent` | home automation device monitor inspected |  | 0 |

### homeAutomationDeviceMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorComparisonEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorComparisonEvents/homeAutomationDeviceMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor comparison event |  | 0 |
| [`HomeAutomationDeviceMonitorDiffChecked`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorComparisonEvents/homeAutomationDeviceMonitorDiffChecked.py) | `MonitorDiffChecked`, `HomeAutomationDeviceMonitorComparisonEvent` | home automation device monitor diff checked |  | 0 |
| [`HomeAutomationDeviceMonitorEqualityChecked`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorComparisonEvents/homeAutomationDeviceMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `HomeAutomationDeviceMonitorComparisonEvent` | home automation device monitor equality checked |  | 0 |

### homeAutomationDeviceMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor life cycle event |  | 0 |
| [`HomeAutomationDeviceMonitorCloned`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorCloned.py) | `MonitorCloned`, `HomeAutomationDeviceMonitorLifeCycleEvent` | home automation device monitor cloned |  | 0 |
| [`HomeAutomationDeviceMonitorCreated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorCreated.py) | `MonitorCreated`, `HomeAutomationDeviceMonitorLifeCycleEvent` | home automation device monitor created |  | 0 |
| [`HomeAutomationDeviceMonitorExpired`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorExpired.py) | `MonitorExpired`, `HomeAutomationDeviceMonitorLifeCycleEvent` | home automation device monitor expired |  | 0 |
| [`HomeAutomationDeviceMonitorInitialized`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorInitialized.py) | `MonitorInitialized`, `HomeAutomationDeviceMonitorLifeCycleEvent` | home automation device monitor initialized |  | 0 |
| [`HomeAutomationDeviceMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `HomeAutomationDeviceMonitorLifeCycleEvent` | home automation device monitor time to live updated |  | 0 |
| [`HomeAutomationDeviceMonitorUpdated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorUpdated.py) | `MonitorUpdated`, `HomeAutomationDeviceMonitorLifeCycleEvent` | home automation device monitor updated |  | 0 |
| [`HomeAutomationDeviceMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorLifeCycleEvents/homeAutomationDeviceMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `HomeAutomationDeviceMonitorTimeToLiveUpdated` | home automation device monitor time to live resetted |  | 0 |

### homeAutomationDeviceMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorMetadataEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorMetadataEvents/homeAutomationDeviceMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor metadata event |  | 0 |
| [`HomeAutomationDeviceMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorMetadataEvents/homeAutomationDeviceMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `HomeAutomationDeviceMonitorMetadataEvent` | home automation device monitor description updated |  | 0 |
| [`HomeAutomationDeviceMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorMetadataEvents/homeAutomationDeviceMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `HomeAutomationDeviceMonitorMetadataEvent` | home automation device monitor extra data updated |  | 0 |
| [`HomeAutomationDeviceMonitorIdentityUpdated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorMetadataEvents/homeAutomationDeviceMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `HomeAutomationDeviceMonitorMetadataEvent` | home automation device monitor identity updated |  | 0 |
| [`HomeAutomationDeviceMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorMetadataEvents/homeAutomationDeviceMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `HomeAutomationDeviceMonitorMetadataEvent` | home automation device monitor source name updated |  | 0 |

### homeAutomationDeviceMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorOperationEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorOperationEvents/homeAutomationDeviceMonitorOperationEvent.py) | `MonitorOperationEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor operation event |  | 0 |
| [`HomeAutomationDeviceMonitorStarted`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorOperationEvents/homeAutomationDeviceMonitorStarted.py) | `MonitorStarted`, `HomeAutomationDeviceMonitorOperationEvent` | home automation device monitor started |  | 0 |
| [`HomeAutomationDeviceMonitorStopped`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorOperationEvents/homeAutomationDeviceMonitorStopped.py) | `MonitorStopped`, `HomeAutomationDeviceMonitorOperationEvent` | home automation device monitor stopped |  | 0 |

### homeAutomationDeviceMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorSerializationEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorSerializationEvents/homeAutomationDeviceMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor serialization event |  | 0 |
| [`HomeAutomationDeviceMonitorDeserialized`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorSerializationEvents/homeAutomationDeviceMonitorDeserialized.py) | `MonitorDeserialized`, `HomeAutomationDeviceMonitorSerializationEvent` | home automation device monitor deserialized |  | 0 |
| [`HomeAutomationDeviceMonitorSerialized`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorSerializationEvents/homeAutomationDeviceMonitorSerialized.py) | `MonitorSerialized`, `HomeAutomationDeviceMonitorSerializationEvent` | home automation device monitor serialized |  | 0 |

### homeAutomationDeviceMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorStateEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorStateEvent.py) | `MonitorStateEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor state event |  | 0 |
| [`HomeAutomationDeviceMonitorModificationDenied`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorModificationDenied.py) | `MonitorModificationDenied`, `HomeAutomationDeviceMonitorStateEvent` | home automation device monitor modification denied |  | 2 |
| [`HomeAutomationDeviceMonitorStateChanged`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorStateChanged.py) | `MonitorStateChanged`, `HomeAutomationDeviceMonitorStateEvent` | home automation device monitor state changed |  | 0 |
| [`HomeAutomationDeviceMonitorActivated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorActivated.py) | `MonitorActivated`, `HomeAutomationDeviceMonitorStateChanged` | home automation device monitor activated |  | 0 |
| [`HomeAutomationDeviceMonitorConformityChecked`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorConformityChecked.py) | `MonitorConformityChecked`, `HomeAutomationDeviceMonitorStateChanged` | home automation device monitor conformity checked |  | 0 |
| [`HomeAutomationDeviceMonitorDisabled`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorDisabled.py) | `MonitorDisabled`, `HomeAutomationDeviceMonitorStateChanged` | home automation device monitor disabled |  | 0 |
| [`HomeAutomationDeviceMonitorLocked`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorLocked.py) | `MonitorLocked`, `HomeAutomationDeviceMonitorStateChanged` | home automation device monitor locked |  | 0 |
| [`HomeAutomationDeviceMonitorPriorityChanged`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `HomeAutomationDeviceMonitorStateChanged` | home automation device monitor priority changed |  | 0 |
| [`HomeAutomationDeviceMonitorUnlocked`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStateEvents/homeAutomationDeviceMonitorUnlocked.py) | `MonitorUnlocked`, `HomeAutomationDeviceMonitorStateChanged` | home automation device monitor unlocked |  | 0 |

### homeAutomationDeviceMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorStorageEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStorageEvents/homeAutomationDeviceMonitorStorageEvent.py) | `MonitorStorageEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor storage event |  | 0 |
| [`HomeAutomationDeviceMonitorLoaded`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStorageEvents/homeAutomationDeviceMonitorLoaded.py) | `MonitorLoaded`, `HomeAutomationDeviceMonitorStorageEvent` | home automation device monitor loaded |  | 0 |
| [`HomeAutomationDeviceMonitorRegistered`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStorageEvents/homeAutomationDeviceMonitorRegistered.py) | `MonitorRegistered`, `HomeAutomationDeviceMonitorStorageEvent` | home automation device monitor registered |  | 0 |
| [`HomeAutomationDeviceMonitorSaved`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStorageEvents/homeAutomationDeviceMonitorSaved.py) | `MonitorSaved`, `HomeAutomationDeviceMonitorStorageEvent` | home automation device monitor saved |  | 0 |
| [`HomeAutomationDeviceMonitorUnregistered`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorStorageEvents/homeAutomationDeviceMonitorUnregistered.py) | `MonitorUnregistered`, `HomeAutomationDeviceMonitorStorageEvent` | home automation device monitor unregistered |  | 0 |

### homeAutomationDeviceMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorTagsEvent`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorTagsEvents/homeAutomationDeviceMonitorTagsEvent.py) | `MonitorTagsEvent`, `HomeAutomationDeviceMonitorEvent` | home automation device monitor tags event |  | 0 |
| [`HomeAutomationDeviceMonitorTagAdded`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorTagsEvents/homeAutomationDeviceMonitorTagAdded.py) | `MonitorTagAdded`, `HomeAutomationDeviceMonitorTagsEvent` | home automation device monitor tag added |  | 0 |
| [`HomeAutomationDeviceMonitorTagRemoved`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorTagsEvents/homeAutomationDeviceMonitorTagRemoved.py) | `MonitorTagRemoved`, `HomeAutomationDeviceMonitorTagsEvent` | home automation device monitor tag removed |  | 0 |
| [`HomeAutomationDeviceMonitorTagsUpdated`](../../../classes/events/monitorEvents/homeAutomationDeviceMonitorEvents/homeAutomationDeviceMonitorTagsEvents/homeAutomationDeviceMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `HomeAutomationDeviceMonitorTagsEvent` | home automation device monitor tags updated |  | 0 |

## Erreurs

### homeAutomationDeviceMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorError.py) | `HomeAutomationDeviceMonitorEvent`, `MonitorError` | home automation device monitor error |  | 0 |
| [`HomeAutomationDeviceMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `HomeAutomationDeviceMonitorError` | home automation device monitor attribute not conform | 422 | 2 |
| [`HomeAutomationDeviceMonitorNotConform`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorNotConform.py) | `MonitorNotConform`, `HomeAutomationDeviceMonitorError` | home automation device monitor not conform | 422 | 3 |

### homeAutomationDeviceMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorAccessError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorAccessErrors/homeAutomationDeviceMonitorAccessError.py) | `MonitorAccessError`, `HomeAutomationDeviceMonitorError` | home automation device monitor access error | 403 | 2 |
| [`FailedCheckHomeAutomationDeviceMonitorChecksum`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorAccessErrors/failedCheckHomeAutomationDeviceMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `HomeAutomationDeviceMonitorAccessError` | failed check home automation device monitor checksum | 500 | 2 |
| [`FailedInspectHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorAccessErrors/failedInspectHomeAutomationDeviceMonitor.py) | `FailedInspectMonitor`, `HomeAutomationDeviceMonitorAccessError` | failed inspect home automation device monitor | 500 | 2 |
| [`HomeAutomationDeviceMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorAccessErrors/homeAutomationDeviceMonitorAccessDenied.py) | `MonitorAccessDenied`, `HomeAutomationDeviceMonitorAccessError` | home automation device monitor access denied | 403 | 3 |
| [`InvalidHomeAutomationDeviceMonitorChecksum`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorAccessErrors/invalidHomeAutomationDeviceMonitorChecksum.py) | `InvalidMonitorChecksum`, `HomeAutomationDeviceMonitorAccessError` | invalid home automation device monitor checksum | 422 | 3 |

### homeAutomationDeviceMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorComparisonError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorComparisonErrors/homeAutomationDeviceMonitorComparisonError.py) | `MonitorComparisonError`, `HomeAutomationDeviceMonitorError` | home automation device monitor comparison error | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceMonitorDiff`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorComparisonErrors/failedCheckHomeAutomationDeviceMonitorDiff.py) | `FailedCheckMonitorDiff`, `HomeAutomationDeviceMonitorComparisonError` | failed check home automation device monitor diff | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceMonitorEquality`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorComparisonErrors/failedCheckHomeAutomationDeviceMonitorEquality.py) | `FailedCheckMonitorEquality`, `HomeAutomationDeviceMonitorComparisonError` | failed check home automation device monitor equality | 500 | 2 |
| [`IncompatibleHomeAutomationDeviceMonitorComparison`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorComparisonErrors/incompatibleHomeAutomationDeviceMonitorComparison.py) | `IncompatibleMonitorComparison`, `HomeAutomationDeviceMonitorComparisonError` | incompatible home automation device monitor comparison | 422 | 2 |

### homeAutomationDeviceMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/homeAutomationDeviceMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `HomeAutomationDeviceMonitorError` | home automation device monitor life cycle error | 500 | 2 |
| [`FailedCloneHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/failedCloneHomeAutomationDeviceMonitor.py) | `FailedCloneMonitor`, `HomeAutomationDeviceMonitorLifeCycleError` | failed clone home automation device monitor | 500 | 2 |
| [`FailedCreateHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/failedCreateHomeAutomationDeviceMonitor.py) | `FailedCreateMonitor`, `HomeAutomationDeviceMonitorLifeCycleError` | failed create home automation device monitor | 500 | 2 |
| [`FailedInitializeHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/failedInitializeHomeAutomationDeviceMonitor.py) | `FailedInitializeMonitor`, `HomeAutomationDeviceMonitorLifeCycleError` | failed initialize home automation device monitor | 500 | 2 |
| [`FailedResetHomeAutomationDeviceMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/failedResetHomeAutomationDeviceMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `HomeAutomationDeviceMonitorLifeCycleError` | failed reset home automation device monitor time to live | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/failedUpdateHomeAutomationDeviceMonitor.py) | `FailedUpdateMonitor`, `HomeAutomationDeviceMonitorLifeCycleError` | failed update home automation device monitor | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/failedUpdateHomeAutomationDeviceMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `HomeAutomationDeviceMonitorLifeCycleError` | failed update home automation device monitor time to live | 500 | 2 |
| [`HomeAutomationDeviceMonitorExpiredError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorLifeCycleErrors/homeAutomationDeviceMonitorExpiredError.py) | `MonitorExpiredError`, `HomeAutomationDeviceMonitorLifeCycleError` | home automation device monitor expired error | 410 | 2 |

### homeAutomationDeviceMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorMetadataError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorMetadataErrors/homeAutomationDeviceMonitorMetadataError.py) | `MonitorMetadataError`, `HomeAutomationDeviceMonitorError` | home automation device monitor metadata error | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceMonitorDescription`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorMetadataErrors/failedUpdateHomeAutomationDeviceMonitorDescription.py) | `FailedUpdateMonitorDescription`, `HomeAutomationDeviceMonitorMetadataError` | failed update home automation device monitor description | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceMonitorExtraData`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorMetadataErrors/failedUpdateHomeAutomationDeviceMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `HomeAutomationDeviceMonitorMetadataError` | failed update home automation device monitor extra data | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceMonitorIdentity`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorMetadataErrors/failedUpdateHomeAutomationDeviceMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `HomeAutomationDeviceMonitorMetadataError` | failed update home automation device monitor identity | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceMonitorSourceName`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorMetadataErrors/failedUpdateHomeAutomationDeviceMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `HomeAutomationDeviceMonitorMetadataError` | failed update home automation device monitor source name | 500 | 2 |

### homeAutomationDeviceMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorOperationError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorOperationErrors/homeAutomationDeviceMonitorOperationError.py) | `MonitorOperationError`, `HomeAutomationDeviceMonitorError` | home automation device monitor operation error |  | 0 |
| [`FailedCheckHomeAutomationDevices`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorOperationErrors/failedCheckHomeAutomationDevices.py) | `FailedExecuteMonitorCheck`, `HomeAutomationDeviceMonitorOperationError` | failed check home automation devices | 500 | 2 |
| [`FailedStartHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorOperationErrors/failedStartHomeAutomationDeviceMonitor.py) | `FailedStartMonitor`, `HomeAutomationDeviceMonitorOperationError` | failed start home automation device monitor | 500 | 2 |
| [`FailedStopHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorOperationErrors/failedStopHomeAutomationDeviceMonitor.py) | `FailedStopMonitor`, `HomeAutomationDeviceMonitorOperationError` | failed stop home automation device monitor | 500 | 2 |

### homeAutomationDeviceMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorSerializationError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorSerializationErrors/homeAutomationDeviceMonitorSerializationError.py) | `MonitorSerializationError`, `HomeAutomationDeviceMonitorError` | home automation device monitor serialization error | 500 | 2 |
| [`FailedDeserializeHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorSerializationErrors/failedDeserializeHomeAutomationDeviceMonitor.py) | `FailedDeserializeMonitor`, `HomeAutomationDeviceMonitorSerializationError` | failed deserialize home automation device monitor | 422 | 2 |
| [`FailedSerializeHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorSerializationErrors/failedSerializeHomeAutomationDeviceMonitor.py) | `FailedSerializeMonitor`, `HomeAutomationDeviceMonitorSerializationError` | failed serialize home automation device monitor | 500 | 2 |

### homeAutomationDeviceMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorStateError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/homeAutomationDeviceMonitorStateError.py) | `MonitorStateError`, `HomeAutomationDeviceMonitorError` | home automation device monitor state error |  | 0 |
| [`FailedActivateHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/failedActivateHomeAutomationDeviceMonitor.py) | `FailedActivateMonitor`, `HomeAutomationDeviceMonitorStateError` | failed activate home automation device monitor | 500 | 2 |
| [`FailedChangeHomeAutomationDeviceMonitorPriority`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/failedChangeHomeAutomationDeviceMonitorPriority.py) | `FailedChangeMonitorPriority`, `HomeAutomationDeviceMonitorStateError` | failed change home automation device monitor priority | 500 | 2 |
| [`FailedChangeHomeAutomationDeviceMonitorState`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/failedChangeHomeAutomationDeviceMonitorState.py) | `FailedChangeMonitorState`, `HomeAutomationDeviceMonitorStateError` | failed change home automation device monitor state | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceMonitorConformity`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/failedCheckHomeAutomationDeviceMonitorConformity.py) | `FailedCheckMonitorConformity`, `HomeAutomationDeviceMonitorStateError` | failed check home automation device monitor conformity | 500 | 2 |
| [`FailedDisableHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/failedDisableHomeAutomationDeviceMonitor.py) | `FailedDisableMonitor`, `HomeAutomationDeviceMonitorStateError` | failed disable home automation device monitor | 500 | 2 |
| [`FailedLockHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/failedLockHomeAutomationDeviceMonitor.py) | `FailedLockMonitor`, `HomeAutomationDeviceMonitorStateError` | failed lock home automation device monitor | 500 | 2 |
| [`FailedUnlockHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/failedUnlockHomeAutomationDeviceMonitor.py) | `FailedUnlockMonitor`, `HomeAutomationDeviceMonitorStateError` | failed unlock home automation device monitor | 500 | 2 |
| [`HomeAutomationDeviceMonitorActiveError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/homeAutomationDeviceMonitorActiveError.py) | `MonitorActiveError`, `HomeAutomationDeviceMonitorStateError` | home automation device monitor active error | 409 | 2 |
| [`HomeAutomationDeviceMonitorInactiveError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/homeAutomationDeviceMonitorInactiveError.py) | `MonitorInactiveError`, `HomeAutomationDeviceMonitorStateError` | home automation device monitor inactive error | 409 | 2 |
| [`HomeAutomationDeviceMonitorLockedError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/homeAutomationDeviceMonitorLockedError.py) | `MonitorLockedError`, `HomeAutomationDeviceMonitorStateError` | home automation device monitor locked error | 423 | 2 |
| [`HomeAutomationDeviceMonitorPriorityError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/homeAutomationDeviceMonitorPriorityError.py) | `MonitorPriorityError`, `HomeAutomationDeviceMonitorStateError` | home automation device monitor priority error | 403 | 2 |
| [`HomeAutomationDeviceMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/homeAutomationDeviceMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `HomeAutomationDeviceMonitorStateError` | home automation device monitor read only error | 403 | 2 |
| [`HomeAutomationDeviceMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStateErrors/homeAutomationDeviceMonitorUnlockedError.py) | `MonitorUnlockedError`, `HomeAutomationDeviceMonitorStateError` | home automation device monitor unlocked error | 409 | 2 |

### homeAutomationDeviceMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorStorageError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStorageErrors/homeAutomationDeviceMonitorStorageError.py) | `MonitorStorageError`, `HomeAutomationDeviceMonitorError` | home automation device monitor storage error | 500 | 2 |
| [`FailedLoadHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStorageErrors/failedLoadHomeAutomationDeviceMonitor.py) | `FailedLoadMonitor`, `HomeAutomationDeviceMonitorStorageError` | failed load home automation device monitor | 500 | 2 |
| [`FailedRegisterHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStorageErrors/failedRegisterHomeAutomationDeviceMonitor.py) | `FailedRegisterMonitor`, `HomeAutomationDeviceMonitorStorageError` | failed register home automation device monitor | 500 | 2 |
| [`FailedSaveHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStorageErrors/failedSaveHomeAutomationDeviceMonitor.py) | `FailedSaveMonitor`, `HomeAutomationDeviceMonitorStorageError` | failed save home automation device monitor | 500 | 2 |
| [`FailedUnregisterHomeAutomationDeviceMonitor`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorStorageErrors/failedUnregisterHomeAutomationDeviceMonitor.py) | `FailedUnregisterMonitor`, `HomeAutomationDeviceMonitorStorageError` | failed unregister home automation device monitor | 500 | 2 |

### homeAutomationDeviceMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMonitorTagsError`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorTagsErrors/homeAutomationDeviceMonitorTagsError.py) | `MonitorTagsError`, `HomeAutomationDeviceMonitorError` | home automation device monitor tags error | 500 | 2 |
| [`FailedAddHomeAutomationDeviceMonitorTag`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorTagsErrors/failedAddHomeAutomationDeviceMonitorTag.py) | `FailedAddMonitorTag`, `HomeAutomationDeviceMonitorTagsError` | failed add home automation device monitor tag | 500 | 2 |
| [`FailedRemoveHomeAutomationDeviceMonitorTag`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorTagsErrors/failedRemoveHomeAutomationDeviceMonitorTag.py) | `FailedRemoveMonitorTag`, `HomeAutomationDeviceMonitorTagsError` | failed remove home automation device monitor tag | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceMonitorTags`](../../../classes/events/errors/monitorErrors/homeAutomationDeviceMonitorErrors/homeAutomationDeviceMonitorTagsErrors/failedUpdateHomeAutomationDeviceMonitorTags.py) | `FailedUpdateMonitorTags`, `HomeAutomationDeviceMonitorTagsError` | failed update home automation device monitor tags | 500 | 2 |
