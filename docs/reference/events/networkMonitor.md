# Référence : events et erreurs, `networkMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### networkMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorEvent.py) | `MonitorEvent` | network monitor event |  | 0 |

Attributs ajoutés par `NetworkMonitorEvent` :

- `targetMonitorHostCount` : monitorHostCount of the target network monitor: number of watched computers (int)
- `targetMonitorReachableHostCount` : monitorReachableHostCount of the target network monitor: number of watched computers which answer (int)

### networkMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorAccessEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorAccessEvents/networkMonitorAccessEvent.py) | `MonitorAccessEvent`, `NetworkMonitorEvent` | network monitor access event |  | 0 |
| [`NetworkMonitorChecksumVerified`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorAccessEvents/networkMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `NetworkMonitorAccessEvent` | network monitor checksum verified |  | 0 |
| [`NetworkMonitorInspected`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorAccessEvents/networkMonitorInspected.py) | `MonitorInspected`, `NetworkMonitorAccessEvent` | network monitor inspected |  | 0 |

### networkMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorComparisonEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorComparisonEvents/networkMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `NetworkMonitorEvent` | network monitor comparison event |  | 0 |
| [`NetworkMonitorDiffChecked`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorComparisonEvents/networkMonitorDiffChecked.py) | `MonitorDiffChecked`, `NetworkMonitorComparisonEvent` | network monitor diff checked |  | 0 |
| [`NetworkMonitorEqualityChecked`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorComparisonEvents/networkMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `NetworkMonitorComparisonEvent` | network monitor equality checked |  | 0 |

### networkMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `NetworkMonitorEvent` | network monitor life cycle event |  | 0 |
| [`NetworkMonitorCloned`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorCloned.py) | `MonitorCloned`, `NetworkMonitorLifeCycleEvent` | network monitor cloned |  | 0 |
| [`NetworkMonitorCreated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorCreated.py) | `MonitorCreated`, `NetworkMonitorLifeCycleEvent` | network monitor created |  | 0 |
| [`NetworkMonitorExpired`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorExpired.py) | `MonitorExpired`, `NetworkMonitorLifeCycleEvent` | network monitor expired |  | 0 |
| [`NetworkMonitorInitialized`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorInitialized.py) | `MonitorInitialized`, `NetworkMonitorLifeCycleEvent` | network monitor initialized |  | 0 |
| [`NetworkMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `NetworkMonitorLifeCycleEvent` | network monitor time to live updated |  | 0 |
| [`NetworkMonitorUpdated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorUpdated.py) | `MonitorUpdated`, `NetworkMonitorLifeCycleEvent` | network monitor updated |  | 0 |
| [`NetworkMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorLifeCycleEvents/networkMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `NetworkMonitorTimeToLiveUpdated` | network monitor time to live resetted |  | 0 |

### networkMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorMetadataEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorMetadataEvents/networkMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `NetworkMonitorEvent` | network monitor metadata event |  | 0 |
| [`NetworkMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorMetadataEvents/networkMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `NetworkMonitorMetadataEvent` | network monitor description updated |  | 0 |
| [`NetworkMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorMetadataEvents/networkMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `NetworkMonitorMetadataEvent` | network monitor extra data updated |  | 0 |
| [`NetworkMonitorIdentityUpdated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorMetadataEvents/networkMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `NetworkMonitorMetadataEvent` | network monitor identity updated |  | 0 |
| [`NetworkMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorMetadataEvents/networkMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `NetworkMonitorMetadataEvent` | network monitor source name updated |  | 0 |

### networkMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorOperationEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorOperationEvents/networkMonitorOperationEvent.py) | `MonitorOperationEvent`, `NetworkMonitorEvent` | network monitor operation event |  | 0 |
| [`NetworkMonitorStarted`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorOperationEvents/networkMonitorStarted.py) | `MonitorStarted`, `NetworkMonitorOperationEvent` | network monitor started |  | 0 |
| [`NetworkMonitorStopped`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorOperationEvents/networkMonitorStopped.py) | `MonitorStopped`, `NetworkMonitorOperationEvent` | network monitor stopped |  | 0 |

### networkMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorSerializationEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorSerializationEvents/networkMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `NetworkMonitorEvent` | network monitor serialization event |  | 0 |
| [`NetworkMonitorDeserialized`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorSerializationEvents/networkMonitorDeserialized.py) | `MonitorDeserialized`, `NetworkMonitorSerializationEvent` | network monitor deserialized |  | 0 |
| [`NetworkMonitorSerialized`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorSerializationEvents/networkMonitorSerialized.py) | `MonitorSerialized`, `NetworkMonitorSerializationEvent` | network monitor serialized |  | 0 |

### networkMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorStateEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorStateEvent.py) | `MonitorStateEvent`, `NetworkMonitorEvent` | network monitor state event |  | 0 |
| [`NetworkMonitorModificationDenied`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorModificationDenied.py) | `MonitorModificationDenied`, `NetworkMonitorStateEvent` | network monitor modification denied |  | 2 |
| [`NetworkMonitorStateChanged`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorStateChanged.py) | `MonitorStateChanged`, `NetworkMonitorStateEvent` | network monitor state changed |  | 0 |
| [`NetworkMonitorActivated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorActivated.py) | `MonitorActivated`, `NetworkMonitorStateChanged` | network monitor activated |  | 0 |
| [`NetworkMonitorConformityChecked`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorConformityChecked.py) | `MonitorConformityChecked`, `NetworkMonitorStateChanged` | network monitor conformity checked |  | 0 |
| [`NetworkMonitorDisabled`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorDisabled.py) | `MonitorDisabled`, `NetworkMonitorStateChanged` | network monitor disabled |  | 0 |
| [`NetworkMonitorLocked`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorLocked.py) | `MonitorLocked`, `NetworkMonitorStateChanged` | network monitor locked |  | 0 |
| [`NetworkMonitorPriorityChanged`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `NetworkMonitorStateChanged` | network monitor priority changed |  | 0 |
| [`NetworkMonitorUnlocked`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStateEvents/networkMonitorUnlocked.py) | `MonitorUnlocked`, `NetworkMonitorStateChanged` | network monitor unlocked |  | 0 |

### networkMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorStorageEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStorageEvents/networkMonitorStorageEvent.py) | `MonitorStorageEvent`, `NetworkMonitorEvent` | network monitor storage event |  | 0 |
| [`NetworkMonitorLoaded`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStorageEvents/networkMonitorLoaded.py) | `MonitorLoaded`, `NetworkMonitorStorageEvent` | network monitor loaded |  | 0 |
| [`NetworkMonitorRegistered`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStorageEvents/networkMonitorRegistered.py) | `MonitorRegistered`, `NetworkMonitorStorageEvent` | network monitor registered |  | 0 |
| [`NetworkMonitorSaved`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStorageEvents/networkMonitorSaved.py) | `MonitorSaved`, `NetworkMonitorStorageEvent` | network monitor saved |  | 0 |
| [`NetworkMonitorUnregistered`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorStorageEvents/networkMonitorUnregistered.py) | `MonitorUnregistered`, `NetworkMonitorStorageEvent` | network monitor unregistered |  | 0 |

### networkMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorTagsEvent`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorTagsEvents/networkMonitorTagsEvent.py) | `MonitorTagsEvent`, `NetworkMonitorEvent` | network monitor tags event |  | 0 |
| [`NetworkMonitorTagAdded`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorTagsEvents/networkMonitorTagAdded.py) | `MonitorTagAdded`, `NetworkMonitorTagsEvent` | network monitor tag added |  | 0 |
| [`NetworkMonitorTagRemoved`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorTagsEvents/networkMonitorTagRemoved.py) | `MonitorTagRemoved`, `NetworkMonitorTagsEvent` | network monitor tag removed |  | 0 |
| [`NetworkMonitorTagsUpdated`](../../../classes/events/monitorEvents/networkMonitorEvents/networkMonitorTagsEvents/networkMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `NetworkMonitorTagsEvent` | network monitor tags updated |  | 0 |

## Erreurs

### networkMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorError.py) | `NetworkMonitorEvent`, `MonitorError` | network monitor error |  | 0 |
| [`NetworkMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `NetworkMonitorError` | network monitor attribute not conform | 422 | 2 |
| [`NetworkMonitorNotConform`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorNotConform.py) | `MonitorNotConform`, `NetworkMonitorError` | network monitor not conform | 422 | 3 |

### networkMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorAccessError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorAccessErrors/networkMonitorAccessError.py) | `MonitorAccessError`, `NetworkMonitorError` | network monitor access error | 403 | 2 |
| [`FailedCheckNetworkMonitorChecksum`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorAccessErrors/failedCheckNetworkMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `NetworkMonitorAccessError` | failed check network monitor checksum | 500 | 2 |
| [`FailedInspectNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorAccessErrors/failedInspectNetworkMonitor.py) | `FailedInspectMonitor`, `NetworkMonitorAccessError` | failed inspect network monitor | 500 | 2 |
| [`InvalidNetworkMonitorChecksum`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorAccessErrors/invalidNetworkMonitorChecksum.py) | `InvalidMonitorChecksum`, `NetworkMonitorAccessError` | invalid network monitor checksum | 422 | 3 |
| [`NetworkMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorAccessErrors/networkMonitorAccessDenied.py) | `MonitorAccessDenied`, `NetworkMonitorAccessError` | network monitor access denied | 403 | 3 |

### networkMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorComparisonError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorComparisonErrors/networkMonitorComparisonError.py) | `MonitorComparisonError`, `NetworkMonitorError` | network monitor comparison error | 500 | 2 |
| [`FailedCheckNetworkMonitorDiff`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorComparisonErrors/failedCheckNetworkMonitorDiff.py) | `FailedCheckMonitorDiff`, `NetworkMonitorComparisonError` | failed check network monitor diff | 500 | 2 |
| [`FailedCheckNetworkMonitorEquality`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorComparisonErrors/failedCheckNetworkMonitorEquality.py) | `FailedCheckMonitorEquality`, `NetworkMonitorComparisonError` | failed check network monitor equality | 500 | 2 |
| [`IncompatibleNetworkMonitorComparison`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorComparisonErrors/incompatibleNetworkMonitorComparison.py) | `IncompatibleMonitorComparison`, `NetworkMonitorComparisonError` | incompatible network monitor comparison | 422 | 2 |

### networkMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/networkMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `NetworkMonitorError` | network monitor life cycle error | 500 | 2 |
| [`FailedCloneNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/failedCloneNetworkMonitor.py) | `FailedCloneMonitor`, `NetworkMonitorLifeCycleError` | failed clone network monitor | 500 | 2 |
| [`FailedCreateNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/failedCreateNetworkMonitor.py) | `FailedCreateMonitor`, `NetworkMonitorLifeCycleError` | failed create network monitor | 500 | 2 |
| [`FailedInitializeNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/failedInitializeNetworkMonitor.py) | `FailedInitializeMonitor`, `NetworkMonitorLifeCycleError` | failed initialize network monitor | 500 | 2 |
| [`FailedResetNetworkMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/failedResetNetworkMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `NetworkMonitorLifeCycleError` | failed reset network monitor time to live | 500 | 2 |
| [`FailedUpdateNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/failedUpdateNetworkMonitor.py) | `FailedUpdateMonitor`, `NetworkMonitorLifeCycleError` | failed update network monitor | 500 | 2 |
| [`FailedUpdateNetworkMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/failedUpdateNetworkMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `NetworkMonitorLifeCycleError` | failed update network monitor time to live | 500 | 2 |
| [`NetworkMonitorExpiredError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorLifeCycleErrors/networkMonitorExpiredError.py) | `MonitorExpiredError`, `NetworkMonitorLifeCycleError` | network monitor expired error | 410 | 2 |

### networkMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorMetadataError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorMetadataErrors/networkMonitorMetadataError.py) | `MonitorMetadataError`, `NetworkMonitorError` | network monitor metadata error | 500 | 2 |
| [`FailedUpdateNetworkMonitorDescription`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorMetadataErrors/failedUpdateNetworkMonitorDescription.py) | `FailedUpdateMonitorDescription`, `NetworkMonitorMetadataError` | failed update network monitor description | 500 | 2 |
| [`FailedUpdateNetworkMonitorExtraData`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorMetadataErrors/failedUpdateNetworkMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `NetworkMonitorMetadataError` | failed update network monitor extra data | 500 | 2 |
| [`FailedUpdateNetworkMonitorIdentity`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorMetadataErrors/failedUpdateNetworkMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `NetworkMonitorMetadataError` | failed update network monitor identity | 500 | 2 |
| [`FailedUpdateNetworkMonitorSourceName`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorMetadataErrors/failedUpdateNetworkMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `NetworkMonitorMetadataError` | failed update network monitor source name | 500 | 2 |

### networkMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorOperationError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorOperationErrors/networkMonitorOperationError.py) | `MonitorOperationError`, `NetworkMonitorError` | network monitor operation error |  | 0 |
| [`FailedCheckHosts`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorOperationErrors/failedCheckHosts.py) | `FailedExecuteMonitorCheck`, `NetworkMonitorOperationError` | failed check hosts | 500 | 2 |
| [`FailedStartNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorOperationErrors/failedStartNetworkMonitor.py) | `FailedStartMonitor`, `NetworkMonitorOperationError` | failed start network monitor | 500 | 2 |
| [`FailedStopNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorOperationErrors/failedStopNetworkMonitor.py) | `FailedStopMonitor`, `NetworkMonitorOperationError` | failed stop network monitor | 500 | 2 |

### networkMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorSerializationError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorSerializationErrors/networkMonitorSerializationError.py) | `MonitorSerializationError`, `NetworkMonitorError` | network monitor serialization error | 500 | 2 |
| [`FailedDeserializeNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorSerializationErrors/failedDeserializeNetworkMonitor.py) | `FailedDeserializeMonitor`, `NetworkMonitorSerializationError` | failed deserialize network monitor | 422 | 2 |
| [`FailedSerializeNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorSerializationErrors/failedSerializeNetworkMonitor.py) | `FailedSerializeMonitor`, `NetworkMonitorSerializationError` | failed serialize network monitor | 500 | 2 |

### networkMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorStateError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/networkMonitorStateError.py) | `MonitorStateError`, `NetworkMonitorError` | network monitor state error |  | 0 |
| [`FailedActivateNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/failedActivateNetworkMonitor.py) | `FailedActivateMonitor`, `NetworkMonitorStateError` | failed activate network monitor | 500 | 2 |
| [`FailedChangeNetworkMonitorPriority`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/failedChangeNetworkMonitorPriority.py) | `FailedChangeMonitorPriority`, `NetworkMonitorStateError` | failed change network monitor priority | 500 | 2 |
| [`FailedChangeNetworkMonitorState`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/failedChangeNetworkMonitorState.py) | `FailedChangeMonitorState`, `NetworkMonitorStateError` | failed change network monitor state | 500 | 2 |
| [`FailedCheckNetworkMonitorConformity`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/failedCheckNetworkMonitorConformity.py) | `FailedCheckMonitorConformity`, `NetworkMonitorStateError` | failed check network monitor conformity | 500 | 2 |
| [`FailedDisableNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/failedDisableNetworkMonitor.py) | `FailedDisableMonitor`, `NetworkMonitorStateError` | failed disable network monitor | 500 | 2 |
| [`FailedLockNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/failedLockNetworkMonitor.py) | `FailedLockMonitor`, `NetworkMonitorStateError` | failed lock network monitor | 500 | 2 |
| [`FailedUnlockNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/failedUnlockNetworkMonitor.py) | `FailedUnlockMonitor`, `NetworkMonitorStateError` | failed unlock network monitor | 500 | 2 |
| [`NetworkMonitorActiveError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/networkMonitorActiveError.py) | `MonitorActiveError`, `NetworkMonitorStateError` | network monitor active error | 409 | 2 |
| [`NetworkMonitorInactiveError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/networkMonitorInactiveError.py) | `MonitorInactiveError`, `NetworkMonitorStateError` | network monitor inactive error | 409 | 2 |
| [`NetworkMonitorLockedError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/networkMonitorLockedError.py) | `MonitorLockedError`, `NetworkMonitorStateError` | network monitor locked error | 423 | 2 |
| [`NetworkMonitorPriorityError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/networkMonitorPriorityError.py) | `MonitorPriorityError`, `NetworkMonitorStateError` | network monitor priority error | 403 | 2 |
| [`NetworkMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/networkMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `NetworkMonitorStateError` | network monitor read only error | 403 | 2 |
| [`NetworkMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStateErrors/networkMonitorUnlockedError.py) | `MonitorUnlockedError`, `NetworkMonitorStateError` | network monitor unlocked error | 409 | 2 |

### networkMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorStorageError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStorageErrors/networkMonitorStorageError.py) | `MonitorStorageError`, `NetworkMonitorError` | network monitor storage error | 500 | 2 |
| [`FailedLoadNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStorageErrors/failedLoadNetworkMonitor.py) | `FailedLoadMonitor`, `NetworkMonitorStorageError` | failed load network monitor | 500 | 2 |
| [`FailedRegisterNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStorageErrors/failedRegisterNetworkMonitor.py) | `FailedRegisterMonitor`, `NetworkMonitorStorageError` | failed register network monitor | 500 | 2 |
| [`FailedSaveNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStorageErrors/failedSaveNetworkMonitor.py) | `FailedSaveMonitor`, `NetworkMonitorStorageError` | failed save network monitor | 500 | 2 |
| [`FailedUnregisterNetworkMonitor`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorStorageErrors/failedUnregisterNetworkMonitor.py) | `FailedUnregisterMonitor`, `NetworkMonitorStorageError` | failed unregister network monitor | 500 | 2 |

### networkMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkMonitorTagsError`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorTagsErrors/networkMonitorTagsError.py) | `MonitorTagsError`, `NetworkMonitorError` | network monitor tags error | 500 | 2 |
| [`FailedAddNetworkMonitorTag`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorTagsErrors/failedAddNetworkMonitorTag.py) | `FailedAddMonitorTag`, `NetworkMonitorTagsError` | failed add network monitor tag | 500 | 2 |
| [`FailedRemoveNetworkMonitorTag`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorTagsErrors/failedRemoveNetworkMonitorTag.py) | `FailedRemoveMonitorTag`, `NetworkMonitorTagsError` | failed remove network monitor tag | 500 | 2 |
| [`FailedUpdateNetworkMonitorTags`](../../../classes/events/errors/monitorErrors/networkMonitorErrors/networkMonitorTagsErrors/failedUpdateNetworkMonitorTags.py) | `FailedUpdateMonitorTags`, `NetworkMonitorTagsError` | failed update network monitor tags | 500 | 2 |
