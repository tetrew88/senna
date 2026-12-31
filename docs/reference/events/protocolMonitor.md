# Référence : events et erreurs, `protocolMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### protocolMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorEvent.py) | `MonitorEvent` | protocol monitor event |  | 0 |

Attributs ajoutés par `ProtocolMonitorEvent` :

- `targetMonitorProtocolCount` : monitorProtocolCount of the target protocol monitor: number of watched protocols, seen at the last check (int)
- `targetMonitorStartedProtocolCount` : monitorStartedProtocolCount of the target protocol monitor: number of watched protocols connected to their hardware, seen at the last check (int)

### protocolMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorAccessEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorAccessEvents/protocolMonitorAccessEvent.py) | `MonitorAccessEvent`, `ProtocolMonitorEvent` | protocol monitor access event |  | 0 |
| [`ProtocolMonitorChecksumVerified`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorAccessEvents/protocolMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `ProtocolMonitorAccessEvent` | protocol monitor checksum verified |  | 0 |
| [`ProtocolMonitorInspected`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorAccessEvents/protocolMonitorInspected.py) | `MonitorInspected`, `ProtocolMonitorAccessEvent` | protocol monitor inspected |  | 0 |

### protocolMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorComparisonEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorComparisonEvents/protocolMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `ProtocolMonitorEvent` | protocol monitor comparison event |  | 0 |
| [`ProtocolMonitorDiffChecked`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorComparisonEvents/protocolMonitorDiffChecked.py) | `MonitorDiffChecked`, `ProtocolMonitorComparisonEvent` | protocol monitor diff checked |  | 0 |
| [`ProtocolMonitorEqualityChecked`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorComparisonEvents/protocolMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `ProtocolMonitorComparisonEvent` | protocol monitor equality checked |  | 0 |

### protocolMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `ProtocolMonitorEvent` | protocol monitor life cycle event |  | 0 |
| [`ProtocolMonitorCloned`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorCloned.py) | `MonitorCloned`, `ProtocolMonitorLifeCycleEvent` | protocol monitor cloned |  | 0 |
| [`ProtocolMonitorCreated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorCreated.py) | `MonitorCreated`, `ProtocolMonitorLifeCycleEvent` | protocol monitor created |  | 0 |
| [`ProtocolMonitorExpired`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorExpired.py) | `MonitorExpired`, `ProtocolMonitorLifeCycleEvent` | protocol monitor expired |  | 0 |
| [`ProtocolMonitorInitialized`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorInitialized.py) | `MonitorInitialized`, `ProtocolMonitorLifeCycleEvent` | protocol monitor initialized |  | 0 |
| [`ProtocolMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `ProtocolMonitorLifeCycleEvent` | protocol monitor time to live updated |  | 0 |
| [`ProtocolMonitorUpdated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorUpdated.py) | `MonitorUpdated`, `ProtocolMonitorLifeCycleEvent` | protocol monitor updated |  | 0 |
| [`ProtocolMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorLifeCycleEvents/protocolMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `ProtocolMonitorTimeToLiveUpdated` | protocol monitor time to live resetted |  | 0 |

### protocolMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorMetadataEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorMetadataEvents/protocolMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `ProtocolMonitorEvent` | protocol monitor metadata event |  | 0 |
| [`ProtocolMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorMetadataEvents/protocolMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `ProtocolMonitorMetadataEvent` | protocol monitor description updated |  | 0 |
| [`ProtocolMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorMetadataEvents/protocolMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `ProtocolMonitorMetadataEvent` | protocol monitor extra data updated |  | 0 |
| [`ProtocolMonitorIdentityUpdated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorMetadataEvents/protocolMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `ProtocolMonitorMetadataEvent` | protocol monitor identity updated |  | 0 |
| [`ProtocolMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorMetadataEvents/protocolMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `ProtocolMonitorMetadataEvent` | protocol monitor source name updated |  | 0 |

### protocolMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorOperationEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorOperationEvents/protocolMonitorOperationEvent.py) | `MonitorOperationEvent`, `ProtocolMonitorEvent` | protocol monitor operation event |  | 0 |
| [`ProtocolMonitorStarted`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorOperationEvents/protocolMonitorStarted.py) | `MonitorStarted`, `ProtocolMonitorOperationEvent` | protocol monitor started |  | 0 |
| [`ProtocolMonitorStopped`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorOperationEvents/protocolMonitorStopped.py) | `MonitorStopped`, `ProtocolMonitorOperationEvent` | protocol monitor stopped |  | 0 |

### protocolMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorSerializationEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorSerializationEvents/protocolMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `ProtocolMonitorEvent` | protocol monitor serialization event |  | 0 |
| [`ProtocolMonitorDeserialized`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorSerializationEvents/protocolMonitorDeserialized.py) | `MonitorDeserialized`, `ProtocolMonitorSerializationEvent` | protocol monitor deserialized |  | 0 |
| [`ProtocolMonitorSerialized`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorSerializationEvents/protocolMonitorSerialized.py) | `MonitorSerialized`, `ProtocolMonitorSerializationEvent` | protocol monitor serialized |  | 0 |

### protocolMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorStateEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorStateEvent.py) | `MonitorStateEvent`, `ProtocolMonitorEvent` | protocol monitor state event |  | 0 |
| [`ProtocolMonitorModificationDenied`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorModificationDenied.py) | `MonitorModificationDenied`, `ProtocolMonitorStateEvent` | protocol monitor modification denied |  | 2 |
| [`ProtocolMonitorStateChanged`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorStateChanged.py) | `MonitorStateChanged`, `ProtocolMonitorStateEvent` | protocol monitor state changed |  | 0 |
| [`ProtocolMonitorActivated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorActivated.py) | `MonitorActivated`, `ProtocolMonitorStateChanged` | protocol monitor activated |  | 0 |
| [`ProtocolMonitorConformityChecked`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorConformityChecked.py) | `MonitorConformityChecked`, `ProtocolMonitorStateChanged` | protocol monitor conformity checked |  | 0 |
| [`ProtocolMonitorDisabled`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorDisabled.py) | `MonitorDisabled`, `ProtocolMonitorStateChanged` | protocol monitor disabled |  | 0 |
| [`ProtocolMonitorLocked`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorLocked.py) | `MonitorLocked`, `ProtocolMonitorStateChanged` | protocol monitor locked |  | 0 |
| [`ProtocolMonitorPriorityChanged`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `ProtocolMonitorStateChanged` | protocol monitor priority changed |  | 0 |
| [`ProtocolMonitorUnlocked`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStateEvents/protocolMonitorUnlocked.py) | `MonitorUnlocked`, `ProtocolMonitorStateChanged` | protocol monitor unlocked |  | 0 |

### protocolMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorStorageEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStorageEvents/protocolMonitorStorageEvent.py) | `MonitorStorageEvent`, `ProtocolMonitorEvent` | protocol monitor storage event |  | 0 |
| [`ProtocolMonitorLoaded`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStorageEvents/protocolMonitorLoaded.py) | `MonitorLoaded`, `ProtocolMonitorStorageEvent` | protocol monitor loaded |  | 0 |
| [`ProtocolMonitorRegistered`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStorageEvents/protocolMonitorRegistered.py) | `MonitorRegistered`, `ProtocolMonitorStorageEvent` | protocol monitor registered |  | 0 |
| [`ProtocolMonitorSaved`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStorageEvents/protocolMonitorSaved.py) | `MonitorSaved`, `ProtocolMonitorStorageEvent` | protocol monitor saved |  | 0 |
| [`ProtocolMonitorUnregistered`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorStorageEvents/protocolMonitorUnregistered.py) | `MonitorUnregistered`, `ProtocolMonitorStorageEvent` | protocol monitor unregistered |  | 0 |

### protocolMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorTagsEvent`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorTagsEvents/protocolMonitorTagsEvent.py) | `MonitorTagsEvent`, `ProtocolMonitorEvent` | protocol monitor tags event |  | 0 |
| [`ProtocolMonitorTagAdded`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorTagsEvents/protocolMonitorTagAdded.py) | `MonitorTagAdded`, `ProtocolMonitorTagsEvent` | protocol monitor tag added |  | 0 |
| [`ProtocolMonitorTagRemoved`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorTagsEvents/protocolMonitorTagRemoved.py) | `MonitorTagRemoved`, `ProtocolMonitorTagsEvent` | protocol monitor tag removed |  | 0 |
| [`ProtocolMonitorTagsUpdated`](../../../classes/events/monitorEvents/protocolMonitorEvents/protocolMonitorTagsEvents/protocolMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `ProtocolMonitorTagsEvent` | protocol monitor tags updated |  | 0 |

## Erreurs

### protocolMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorError.py) | `ProtocolMonitorEvent`, `MonitorError` | protocol monitor error |  | 0 |
| [`ProtocolMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `ProtocolMonitorError` | protocol monitor attribute not conform | 422 | 2 |
| [`ProtocolMonitorNotConform`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorNotConform.py) | `MonitorNotConform`, `ProtocolMonitorError` | protocol monitor not conform | 422 | 3 |

### protocolMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorAccessError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorAccessErrors/protocolMonitorAccessError.py) | `MonitorAccessError`, `ProtocolMonitorError` | protocol monitor access error | 403 | 2 |
| [`FailedCheckProtocolMonitorChecksum`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorAccessErrors/failedCheckProtocolMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `ProtocolMonitorAccessError` | failed check protocol monitor checksum | 500 | 2 |
| [`FailedInspectProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorAccessErrors/failedInspectProtocolMonitor.py) | `FailedInspectMonitor`, `ProtocolMonitorAccessError` | failed inspect protocol monitor | 500 | 2 |
| [`InvalidProtocolMonitorChecksum`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorAccessErrors/invalidProtocolMonitorChecksum.py) | `InvalidMonitorChecksum`, `ProtocolMonitorAccessError` | invalid protocol monitor checksum | 422 | 3 |
| [`ProtocolMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorAccessErrors/protocolMonitorAccessDenied.py) | `MonitorAccessDenied`, `ProtocolMonitorAccessError` | protocol monitor access denied | 403 | 3 |

### protocolMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorComparisonError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorComparisonErrors/protocolMonitorComparisonError.py) | `MonitorComparisonError`, `ProtocolMonitorError` | protocol monitor comparison error | 500 | 2 |
| [`FailedCheckProtocolMonitorDiff`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorComparisonErrors/failedCheckProtocolMonitorDiff.py) | `FailedCheckMonitorDiff`, `ProtocolMonitorComparisonError` | failed check protocol monitor diff | 500 | 2 |
| [`FailedCheckProtocolMonitorEquality`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorComparisonErrors/failedCheckProtocolMonitorEquality.py) | `FailedCheckMonitorEquality`, `ProtocolMonitorComparisonError` | failed check protocol monitor equality | 500 | 2 |
| [`IncompatibleProtocolMonitorComparison`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorComparisonErrors/incompatibleProtocolMonitorComparison.py) | `IncompatibleMonitorComparison`, `ProtocolMonitorComparisonError` | incompatible protocol monitor comparison | 422 | 2 |

### protocolMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/protocolMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `ProtocolMonitorError` | protocol monitor life cycle error | 500 | 2 |
| [`FailedCloneProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/failedCloneProtocolMonitor.py) | `FailedCloneMonitor`, `ProtocolMonitorLifeCycleError` | failed clone protocol monitor | 500 | 2 |
| [`FailedCreateProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/failedCreateProtocolMonitor.py) | `FailedCreateMonitor`, `ProtocolMonitorLifeCycleError` | failed create protocol monitor | 500 | 2 |
| [`FailedInitializeProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/failedInitializeProtocolMonitor.py) | `FailedInitializeMonitor`, `ProtocolMonitorLifeCycleError` | failed initialize protocol monitor | 500 | 2 |
| [`FailedResetProtocolMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/failedResetProtocolMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `ProtocolMonitorLifeCycleError` | failed reset protocol monitor time to live | 500 | 2 |
| [`FailedUpdateProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/failedUpdateProtocolMonitor.py) | `FailedUpdateMonitor`, `ProtocolMonitorLifeCycleError` | failed update protocol monitor | 500 | 2 |
| [`FailedUpdateProtocolMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/failedUpdateProtocolMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `ProtocolMonitorLifeCycleError` | failed update protocol monitor time to live | 500 | 2 |
| [`ProtocolMonitorExpiredError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorLifeCycleErrors/protocolMonitorExpiredError.py) | `MonitorExpiredError`, `ProtocolMonitorLifeCycleError` | protocol monitor expired error | 410 | 2 |

### protocolMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorMetadataError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorMetadataErrors/protocolMonitorMetadataError.py) | `MonitorMetadataError`, `ProtocolMonitorError` | protocol monitor metadata error | 500 | 2 |
| [`FailedUpdateProtocolMonitorDescription`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorMetadataErrors/failedUpdateProtocolMonitorDescription.py) | `FailedUpdateMonitorDescription`, `ProtocolMonitorMetadataError` | failed update protocol monitor description | 500 | 2 |
| [`FailedUpdateProtocolMonitorExtraData`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorMetadataErrors/failedUpdateProtocolMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `ProtocolMonitorMetadataError` | failed update protocol monitor extra data | 500 | 2 |
| [`FailedUpdateProtocolMonitorIdentity`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorMetadataErrors/failedUpdateProtocolMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `ProtocolMonitorMetadataError` | failed update protocol monitor identity | 500 | 2 |
| [`FailedUpdateProtocolMonitorSourceName`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorMetadataErrors/failedUpdateProtocolMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `ProtocolMonitorMetadataError` | failed update protocol monitor source name | 500 | 2 |

### protocolMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorOperationError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorOperationErrors/protocolMonitorOperationError.py) | `MonitorOperationError`, `ProtocolMonitorError` | protocol monitor operation error |  | 0 |
| [`FailedCheckProtocols`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorOperationErrors/failedCheckProtocols.py) | `FailedExecuteMonitorCheck`, `ProtocolMonitorOperationError` | failed check protocols | 500 | 2 |
| [`FailedStartProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorOperationErrors/failedStartProtocolMonitor.py) | `FailedStartMonitor`, `ProtocolMonitorOperationError` | failed start protocol monitor | 500 | 2 |
| [`FailedStopProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorOperationErrors/failedStopProtocolMonitor.py) | `FailedStopMonitor`, `ProtocolMonitorOperationError` | failed stop protocol monitor | 500 | 2 |

### protocolMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorSerializationError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorSerializationErrors/protocolMonitorSerializationError.py) | `MonitorSerializationError`, `ProtocolMonitorError` | protocol monitor serialization error | 500 | 2 |
| [`FailedDeserializeProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorSerializationErrors/failedDeserializeProtocolMonitor.py) | `FailedDeserializeMonitor`, `ProtocolMonitorSerializationError` | failed deserialize protocol monitor | 422 | 2 |
| [`FailedSerializeProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorSerializationErrors/failedSerializeProtocolMonitor.py) | `FailedSerializeMonitor`, `ProtocolMonitorSerializationError` | failed serialize protocol monitor | 500 | 2 |

### protocolMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorStateError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/protocolMonitorStateError.py) | `MonitorStateError`, `ProtocolMonitorError` | protocol monitor state error |  | 0 |
| [`FailedActivateProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/failedActivateProtocolMonitor.py) | `FailedActivateMonitor`, `ProtocolMonitorStateError` | failed activate protocol monitor | 500 | 2 |
| [`FailedChangeProtocolMonitorPriority`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/failedChangeProtocolMonitorPriority.py) | `FailedChangeMonitorPriority`, `ProtocolMonitorStateError` | failed change protocol monitor priority | 500 | 2 |
| [`FailedChangeProtocolMonitorState`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/failedChangeProtocolMonitorState.py) | `FailedChangeMonitorState`, `ProtocolMonitorStateError` | failed change protocol monitor state | 500 | 2 |
| [`FailedCheckProtocolMonitorConformity`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/failedCheckProtocolMonitorConformity.py) | `FailedCheckMonitorConformity`, `ProtocolMonitorStateError` | failed check protocol monitor conformity | 500 | 2 |
| [`FailedDisableProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/failedDisableProtocolMonitor.py) | `FailedDisableMonitor`, `ProtocolMonitorStateError` | failed disable protocol monitor | 500 | 2 |
| [`FailedLockProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/failedLockProtocolMonitor.py) | `FailedLockMonitor`, `ProtocolMonitorStateError` | failed lock protocol monitor | 500 | 2 |
| [`FailedUnlockProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/failedUnlockProtocolMonitor.py) | `FailedUnlockMonitor`, `ProtocolMonitorStateError` | failed unlock protocol monitor | 500 | 2 |
| [`ProtocolMonitorActiveError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/protocolMonitorActiveError.py) | `MonitorActiveError`, `ProtocolMonitorStateError` | protocol monitor active error | 409 | 2 |
| [`ProtocolMonitorInactiveError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/protocolMonitorInactiveError.py) | `MonitorInactiveError`, `ProtocolMonitorStateError` | protocol monitor inactive error | 409 | 2 |
| [`ProtocolMonitorLockedError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/protocolMonitorLockedError.py) | `MonitorLockedError`, `ProtocolMonitorStateError` | protocol monitor locked error | 423 | 2 |
| [`ProtocolMonitorPriorityError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/protocolMonitorPriorityError.py) | `MonitorPriorityError`, `ProtocolMonitorStateError` | protocol monitor priority error | 403 | 2 |
| [`ProtocolMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/protocolMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `ProtocolMonitorStateError` | protocol monitor read only error | 403 | 2 |
| [`ProtocolMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStateErrors/protocolMonitorUnlockedError.py) | `MonitorUnlockedError`, `ProtocolMonitorStateError` | protocol monitor unlocked error | 409 | 2 |

### protocolMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorStorageError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStorageErrors/protocolMonitorStorageError.py) | `MonitorStorageError`, `ProtocolMonitorError` | protocol monitor storage error | 500 | 2 |
| [`FailedLoadProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStorageErrors/failedLoadProtocolMonitor.py) | `FailedLoadMonitor`, `ProtocolMonitorStorageError` | failed load protocol monitor | 500 | 2 |
| [`FailedRegisterProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStorageErrors/failedRegisterProtocolMonitor.py) | `FailedRegisterMonitor`, `ProtocolMonitorStorageError` | failed register protocol monitor | 500 | 2 |
| [`FailedSaveProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStorageErrors/failedSaveProtocolMonitor.py) | `FailedSaveMonitor`, `ProtocolMonitorStorageError` | failed save protocol monitor | 500 | 2 |
| [`FailedUnregisterProtocolMonitor`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorStorageErrors/failedUnregisterProtocolMonitor.py) | `FailedUnregisterMonitor`, `ProtocolMonitorStorageError` | failed unregister protocol monitor | 500 | 2 |

### protocolMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMonitorTagsError`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorTagsErrors/protocolMonitorTagsError.py) | `MonitorTagsError`, `ProtocolMonitorError` | protocol monitor tags error | 500 | 2 |
| [`FailedAddProtocolMonitorTag`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorTagsErrors/failedAddProtocolMonitorTag.py) | `FailedAddMonitorTag`, `ProtocolMonitorTagsError` | failed add protocol monitor tag | 500 | 2 |
| [`FailedRemoveProtocolMonitorTag`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorTagsErrors/failedRemoveProtocolMonitorTag.py) | `FailedRemoveMonitorTag`, `ProtocolMonitorTagsError` | failed remove protocol monitor tag | 500 | 2 |
| [`FailedUpdateProtocolMonitorTags`](../../../classes/events/errors/monitorErrors/protocolMonitorErrors/protocolMonitorTagsErrors/failedUpdateProtocolMonitorTags.py) | `FailedUpdateMonitorTags`, `ProtocolMonitorTagsError` | failed update protocol monitor tags | 500 | 2 |
