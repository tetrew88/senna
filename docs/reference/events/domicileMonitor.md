# Référence : events et erreurs, `domicileMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### domicileMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorEvent.py) | `MonitorEvent` | domicile monitor event |  | 0 |

Attributs ajoutés par `DomicileMonitorEvent` :

- `targetMonitorDomicileCount` : monitorDomicileCount of the target domicile monitor: number of domiciles, seen at the last check (int)
- `targetMonitorPlaceCount` : monitorPlaceCount of the target domicile monitor: number of places, seen at the last check (int)

### domicileMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorAccessEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorAccessEvents/domicileMonitorAccessEvent.py) | `MonitorAccessEvent`, `DomicileMonitorEvent` | domicile monitor access event |  | 0 |
| [`DomicileMonitorChecksumVerified`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorAccessEvents/domicileMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `DomicileMonitorAccessEvent` | domicile monitor checksum verified |  | 0 |
| [`DomicileMonitorInspected`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorAccessEvents/domicileMonitorInspected.py) | `MonitorInspected`, `DomicileMonitorAccessEvent` | domicile monitor inspected |  | 0 |

### domicileMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorComparisonEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorComparisonEvents/domicileMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `DomicileMonitorEvent` | domicile monitor comparison event |  | 0 |
| [`DomicileMonitorDiffChecked`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorComparisonEvents/domicileMonitorDiffChecked.py) | `MonitorDiffChecked`, `DomicileMonitorComparisonEvent` | domicile monitor diff checked |  | 0 |
| [`DomicileMonitorEqualityChecked`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorComparisonEvents/domicileMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `DomicileMonitorComparisonEvent` | domicile monitor equality checked |  | 0 |

### domicileMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `DomicileMonitorEvent` | domicile monitor life cycle event |  | 0 |
| [`DomicileMonitorCloned`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorCloned.py) | `MonitorCloned`, `DomicileMonitorLifeCycleEvent` | domicile monitor cloned |  | 0 |
| [`DomicileMonitorCreated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorCreated.py) | `MonitorCreated`, `DomicileMonitorLifeCycleEvent` | domicile monitor created |  | 0 |
| [`DomicileMonitorExpired`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorExpired.py) | `MonitorExpired`, `DomicileMonitorLifeCycleEvent` | domicile monitor expired |  | 0 |
| [`DomicileMonitorInitialized`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorInitialized.py) | `MonitorInitialized`, `DomicileMonitorLifeCycleEvent` | domicile monitor initialized |  | 0 |
| [`DomicileMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `DomicileMonitorLifeCycleEvent` | domicile monitor time to live updated |  | 0 |
| [`DomicileMonitorUpdated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorUpdated.py) | `MonitorUpdated`, `DomicileMonitorLifeCycleEvent` | domicile monitor updated |  | 0 |
| [`DomicileMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorLifeCycleEvents/domicileMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `DomicileMonitorTimeToLiveUpdated` | domicile monitor time to live resetted |  | 0 |

### domicileMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorMetadataEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorMetadataEvents/domicileMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `DomicileMonitorEvent` | domicile monitor metadata event |  | 0 |
| [`DomicileMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorMetadataEvents/domicileMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `DomicileMonitorMetadataEvent` | domicile monitor description updated |  | 0 |
| [`DomicileMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorMetadataEvents/domicileMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `DomicileMonitorMetadataEvent` | domicile monitor extra data updated |  | 0 |
| [`DomicileMonitorIdentityUpdated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorMetadataEvents/domicileMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `DomicileMonitorMetadataEvent` | domicile monitor identity updated |  | 0 |
| [`DomicileMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorMetadataEvents/domicileMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `DomicileMonitorMetadataEvent` | domicile monitor source name updated |  | 0 |

### domicileMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorOperationEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorOperationEvents/domicileMonitorOperationEvent.py) | `MonitorOperationEvent`, `DomicileMonitorEvent` | domicile monitor operation event |  | 0 |
| [`DomicileMonitorStarted`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorOperationEvents/domicileMonitorStarted.py) | `MonitorStarted`, `DomicileMonitorOperationEvent` | domicile monitor started |  | 0 |
| [`DomicileMonitorStopped`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorOperationEvents/domicileMonitorStopped.py) | `MonitorStopped`, `DomicileMonitorOperationEvent` | domicile monitor stopped |  | 0 |

### domicileMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorSerializationEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorSerializationEvents/domicileMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `DomicileMonitorEvent` | domicile monitor serialization event |  | 0 |
| [`DomicileMonitorDeserialized`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorSerializationEvents/domicileMonitorDeserialized.py) | `MonitorDeserialized`, `DomicileMonitorSerializationEvent` | domicile monitor deserialized |  | 0 |
| [`DomicileMonitorSerialized`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorSerializationEvents/domicileMonitorSerialized.py) | `MonitorSerialized`, `DomicileMonitorSerializationEvent` | domicile monitor serialized |  | 0 |

### domicileMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorStateEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorStateEvent.py) | `MonitorStateEvent`, `DomicileMonitorEvent` | domicile monitor state event |  | 0 |
| [`DomicileMonitorModificationDenied`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorModificationDenied.py) | `MonitorModificationDenied`, `DomicileMonitorStateEvent` | domicile monitor modification denied |  | 2 |
| [`DomicileMonitorStateChanged`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorStateChanged.py) | `MonitorStateChanged`, `DomicileMonitorStateEvent` | domicile monitor state changed |  | 0 |
| [`DomicileMonitorActivated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorActivated.py) | `MonitorActivated`, `DomicileMonitorStateChanged` | domicile monitor activated |  | 0 |
| [`DomicileMonitorConformityChecked`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorConformityChecked.py) | `MonitorConformityChecked`, `DomicileMonitorStateChanged` | domicile monitor conformity checked |  | 0 |
| [`DomicileMonitorDisabled`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorDisabled.py) | `MonitorDisabled`, `DomicileMonitorStateChanged` | domicile monitor disabled |  | 0 |
| [`DomicileMonitorLocked`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorLocked.py) | `MonitorLocked`, `DomicileMonitorStateChanged` | domicile monitor locked |  | 0 |
| [`DomicileMonitorPriorityChanged`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `DomicileMonitorStateChanged` | domicile monitor priority changed |  | 0 |
| [`DomicileMonitorUnlocked`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStateEvents/domicileMonitorUnlocked.py) | `MonitorUnlocked`, `DomicileMonitorStateChanged` | domicile monitor unlocked |  | 0 |

### domicileMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorStorageEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStorageEvents/domicileMonitorStorageEvent.py) | `MonitorStorageEvent`, `DomicileMonitorEvent` | domicile monitor storage event |  | 0 |
| [`DomicileMonitorLoaded`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStorageEvents/domicileMonitorLoaded.py) | `MonitorLoaded`, `DomicileMonitorStorageEvent` | domicile monitor loaded |  | 0 |
| [`DomicileMonitorRegistered`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStorageEvents/domicileMonitorRegistered.py) | `MonitorRegistered`, `DomicileMonitorStorageEvent` | domicile monitor registered |  | 0 |
| [`DomicileMonitorSaved`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStorageEvents/domicileMonitorSaved.py) | `MonitorSaved`, `DomicileMonitorStorageEvent` | domicile monitor saved |  | 0 |
| [`DomicileMonitorUnregistered`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorStorageEvents/domicileMonitorUnregistered.py) | `MonitorUnregistered`, `DomicileMonitorStorageEvent` | domicile monitor unregistered |  | 0 |

### domicileMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorTagsEvent`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorTagsEvents/domicileMonitorTagsEvent.py) | `MonitorTagsEvent`, `DomicileMonitorEvent` | domicile monitor tags event |  | 0 |
| [`DomicileMonitorTagAdded`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorTagsEvents/domicileMonitorTagAdded.py) | `MonitorTagAdded`, `DomicileMonitorTagsEvent` | domicile monitor tag added |  | 0 |
| [`DomicileMonitorTagRemoved`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorTagsEvents/domicileMonitorTagRemoved.py) | `MonitorTagRemoved`, `DomicileMonitorTagsEvent` | domicile monitor tag removed |  | 0 |
| [`DomicileMonitorTagsUpdated`](../../../classes/events/monitorEvents/domicileMonitorEvents/domicileMonitorTagsEvents/domicileMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `DomicileMonitorTagsEvent` | domicile monitor tags updated |  | 0 |

## Erreurs

### domicileMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorError.py) | `DomicileMonitorEvent`, `MonitorError` | domicile monitor error |  | 0 |
| [`DomicileMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `DomicileMonitorError` | domicile monitor attribute not conform | 422 | 2 |
| [`DomicileMonitorNotConform`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorNotConform.py) | `MonitorNotConform`, `DomicileMonitorError` | domicile monitor not conform | 422 | 3 |

### domicileMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorAccessError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorAccessErrors/domicileMonitorAccessError.py) | `MonitorAccessError`, `DomicileMonitorError` | domicile monitor access error | 403 | 2 |
| [`DomicileMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorAccessErrors/domicileMonitorAccessDenied.py) | `MonitorAccessDenied`, `DomicileMonitorAccessError` | domicile monitor access denied | 403 | 3 |
| [`FailedCheckDomicileMonitorChecksum`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorAccessErrors/failedCheckDomicileMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `DomicileMonitorAccessError` | failed check domicile monitor checksum | 500 | 2 |
| [`FailedInspectDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorAccessErrors/failedInspectDomicileMonitor.py) | `FailedInspectMonitor`, `DomicileMonitorAccessError` | failed inspect domicile monitor | 500 | 2 |
| [`InvalidDomicileMonitorChecksum`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorAccessErrors/invalidDomicileMonitorChecksum.py) | `InvalidMonitorChecksum`, `DomicileMonitorAccessError` | invalid domicile monitor checksum | 422 | 3 |

### domicileMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorComparisonError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorComparisonErrors/domicileMonitorComparisonError.py) | `MonitorComparisonError`, `DomicileMonitorError` | domicile monitor comparison error | 500 | 2 |
| [`FailedCheckDomicileMonitorDiff`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorComparisonErrors/failedCheckDomicileMonitorDiff.py) | `FailedCheckMonitorDiff`, `DomicileMonitorComparisonError` | failed check domicile monitor diff | 500 | 2 |
| [`FailedCheckDomicileMonitorEquality`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorComparisonErrors/failedCheckDomicileMonitorEquality.py) | `FailedCheckMonitorEquality`, `DomicileMonitorComparisonError` | failed check domicile monitor equality | 500 | 2 |
| [`IncompatibleDomicileMonitorComparison`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorComparisonErrors/incompatibleDomicileMonitorComparison.py) | `IncompatibleMonitorComparison`, `DomicileMonitorComparisonError` | incompatible domicile monitor comparison | 422 | 2 |

### domicileMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/domicileMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `DomicileMonitorError` | domicile monitor life cycle error | 500 | 2 |
| [`DomicileMonitorExpiredError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/domicileMonitorExpiredError.py) | `MonitorExpiredError`, `DomicileMonitorLifeCycleError` | domicile monitor expired error | 410 | 2 |
| [`FailedCloneDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/failedCloneDomicileMonitor.py) | `FailedCloneMonitor`, `DomicileMonitorLifeCycleError` | failed clone domicile monitor | 500 | 2 |
| [`FailedCreateDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/failedCreateDomicileMonitor.py) | `FailedCreateMonitor`, `DomicileMonitorLifeCycleError` | failed create domicile monitor | 500 | 2 |
| [`FailedInitializeDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/failedInitializeDomicileMonitor.py) | `FailedInitializeMonitor`, `DomicileMonitorLifeCycleError` | failed initialize domicile monitor | 500 | 2 |
| [`FailedResetDomicileMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/failedResetDomicileMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `DomicileMonitorLifeCycleError` | failed reset domicile monitor time to live | 500 | 2 |
| [`FailedUpdateDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/failedUpdateDomicileMonitor.py) | `FailedUpdateMonitor`, `DomicileMonitorLifeCycleError` | failed update domicile monitor | 500 | 2 |
| [`FailedUpdateDomicileMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorLifeCycleErrors/failedUpdateDomicileMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `DomicileMonitorLifeCycleError` | failed update domicile monitor time to live | 500 | 2 |

### domicileMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorMetadataError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorMetadataErrors/domicileMonitorMetadataError.py) | `MonitorMetadataError`, `DomicileMonitorError` | domicile monitor metadata error | 500 | 2 |
| [`FailedUpdateDomicileMonitorDescription`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorMetadataErrors/failedUpdateDomicileMonitorDescription.py) | `FailedUpdateMonitorDescription`, `DomicileMonitorMetadataError` | failed update domicile monitor description | 500 | 2 |
| [`FailedUpdateDomicileMonitorExtraData`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorMetadataErrors/failedUpdateDomicileMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `DomicileMonitorMetadataError` | failed update domicile monitor extra data | 500 | 2 |
| [`FailedUpdateDomicileMonitorIdentity`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorMetadataErrors/failedUpdateDomicileMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `DomicileMonitorMetadataError` | failed update domicile monitor identity | 500 | 2 |
| [`FailedUpdateDomicileMonitorSourceName`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorMetadataErrors/failedUpdateDomicileMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `DomicileMonitorMetadataError` | failed update domicile monitor source name | 500 | 2 |

### domicileMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorOperationError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorOperationErrors/domicileMonitorOperationError.py) | `MonitorOperationError`, `DomicileMonitorError` | domicile monitor operation error |  | 0 |
| [`FailedCheckDomiciles`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorOperationErrors/failedCheckDomiciles.py) | `FailedExecuteMonitorCheck`, `DomicileMonitorOperationError` | failed check domiciles | 500 | 2 |
| [`FailedStartDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorOperationErrors/failedStartDomicileMonitor.py) | `FailedStartMonitor`, `DomicileMonitorOperationError` | failed start domicile monitor | 500 | 2 |
| [`FailedStopDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorOperationErrors/failedStopDomicileMonitor.py) | `FailedStopMonitor`, `DomicileMonitorOperationError` | failed stop domicile monitor | 500 | 2 |

### domicileMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorSerializationError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorSerializationErrors/domicileMonitorSerializationError.py) | `MonitorSerializationError`, `DomicileMonitorError` | domicile monitor serialization error | 500 | 2 |
| [`FailedDeserializeDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorSerializationErrors/failedDeserializeDomicileMonitor.py) | `FailedDeserializeMonitor`, `DomicileMonitorSerializationError` | failed deserialize domicile monitor | 422 | 2 |
| [`FailedSerializeDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorSerializationErrors/failedSerializeDomicileMonitor.py) | `FailedSerializeMonitor`, `DomicileMonitorSerializationError` | failed serialize domicile monitor | 500 | 2 |

### domicileMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorStateError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/domicileMonitorStateError.py) | `MonitorStateError`, `DomicileMonitorError` | domicile monitor state error |  | 0 |
| [`DomicileMonitorActiveError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/domicileMonitorActiveError.py) | `MonitorActiveError`, `DomicileMonitorStateError` | domicile monitor active error | 409 | 2 |
| [`DomicileMonitorInactiveError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/domicileMonitorInactiveError.py) | `MonitorInactiveError`, `DomicileMonitorStateError` | domicile monitor inactive error | 409 | 2 |
| [`DomicileMonitorLockedError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/domicileMonitorLockedError.py) | `MonitorLockedError`, `DomicileMonitorStateError` | domicile monitor locked error | 423 | 2 |
| [`DomicileMonitorPriorityError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/domicileMonitorPriorityError.py) | `MonitorPriorityError`, `DomicileMonitorStateError` | domicile monitor priority error | 403 | 2 |
| [`DomicileMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/domicileMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `DomicileMonitorStateError` | domicile monitor read only error | 403 | 2 |
| [`DomicileMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/domicileMonitorUnlockedError.py) | `MonitorUnlockedError`, `DomicileMonitorStateError` | domicile monitor unlocked error | 409 | 2 |
| [`FailedActivateDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/failedActivateDomicileMonitor.py) | `FailedActivateMonitor`, `DomicileMonitorStateError` | failed activate domicile monitor | 500 | 2 |
| [`FailedChangeDomicileMonitorPriority`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/failedChangeDomicileMonitorPriority.py) | `FailedChangeMonitorPriority`, `DomicileMonitorStateError` | failed change domicile monitor priority | 500 | 2 |
| [`FailedChangeDomicileMonitorState`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/failedChangeDomicileMonitorState.py) | `FailedChangeMonitorState`, `DomicileMonitorStateError` | failed change domicile monitor state | 500 | 2 |
| [`FailedCheckDomicileMonitorConformity`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/failedCheckDomicileMonitorConformity.py) | `FailedCheckMonitorConformity`, `DomicileMonitorStateError` | failed check domicile monitor conformity | 500 | 2 |
| [`FailedDisableDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/failedDisableDomicileMonitor.py) | `FailedDisableMonitor`, `DomicileMonitorStateError` | failed disable domicile monitor | 500 | 2 |
| [`FailedLockDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/failedLockDomicileMonitor.py) | `FailedLockMonitor`, `DomicileMonitorStateError` | failed lock domicile monitor | 500 | 2 |
| [`FailedUnlockDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStateErrors/failedUnlockDomicileMonitor.py) | `FailedUnlockMonitor`, `DomicileMonitorStateError` | failed unlock domicile monitor | 500 | 2 |

### domicileMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorStorageError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStorageErrors/domicileMonitorStorageError.py) | `MonitorStorageError`, `DomicileMonitorError` | domicile monitor storage error | 500 | 2 |
| [`FailedLoadDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStorageErrors/failedLoadDomicileMonitor.py) | `FailedLoadMonitor`, `DomicileMonitorStorageError` | failed load domicile monitor | 500 | 2 |
| [`FailedRegisterDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStorageErrors/failedRegisterDomicileMonitor.py) | `FailedRegisterMonitor`, `DomicileMonitorStorageError` | failed register domicile monitor | 500 | 2 |
| [`FailedSaveDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStorageErrors/failedSaveDomicileMonitor.py) | `FailedSaveMonitor`, `DomicileMonitorStorageError` | failed save domicile monitor | 500 | 2 |
| [`FailedUnregisterDomicileMonitor`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorStorageErrors/failedUnregisterDomicileMonitor.py) | `FailedUnregisterMonitor`, `DomicileMonitorStorageError` | failed unregister domicile monitor | 500 | 2 |

### domicileMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`DomicileMonitorTagsError`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorTagsErrors/domicileMonitorTagsError.py) | `MonitorTagsError`, `DomicileMonitorError` | domicile monitor tags error | 500 | 2 |
| [`FailedAddDomicileMonitorTag`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorTagsErrors/failedAddDomicileMonitorTag.py) | `FailedAddMonitorTag`, `DomicileMonitorTagsError` | failed add domicile monitor tag | 500 | 2 |
| [`FailedRemoveDomicileMonitorTag`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorTagsErrors/failedRemoveDomicileMonitorTag.py) | `FailedRemoveMonitorTag`, `DomicileMonitorTagsError` | failed remove domicile monitor tag | 500 | 2 |
| [`FailedUpdateDomicileMonitorTags`](../../../classes/events/errors/monitorErrors/domicileMonitorErrors/domicileMonitorTagsErrors/failedUpdateDomicileMonitorTags.py) | `FailedUpdateMonitorTags`, `DomicileMonitorTagsError` | failed update domicile monitor tags | 500 | 2 |
