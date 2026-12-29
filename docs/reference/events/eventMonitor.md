# Référence : events et erreurs, `eventMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### eventMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorEvent.py) | `MonitorEvent` | event monitor event |  | 0 |

Attributs ajoutés par `EventMonitorEvent` :

- `targetMonitorEventCount` : monitorEventCount of the target event monitor: number of received events (int)
- `targetMonitorAlertCount` : monitorAlertCount of the target event monitor: number of alerts in progress (int)

### eventMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorAccessEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAccessEvents/eventMonitorAccessEvent.py) | `MonitorAccessEvent`, `EventMonitorEvent` | event monitor access event |  | 0 |
| [`EventMonitorChecksumVerified`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAccessEvents/eventMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `EventMonitorAccessEvent` | event monitor checksum verified |  | 0 |
| [`EventMonitorInspected`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAccessEvents/eventMonitorInspected.py) | `MonitorInspected`, `EventMonitorAccessEvent` | event monitor inspected |  | 0 |

### eventMonitorAlertEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorAlertEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/eventMonitorAlertEvent.py) | `EventMonitorEvent` | event monitor alert event |  | 0 |
| [`EventFloodDetected`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/eventFloodDetected.py) | `EventMonitorAlertEvent` | event flood detected |  | 2 |
| [`EventFloodEnded`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/eventFloodEnded.py) | `EventMonitorAlertEvent` | event flood ended |  | 0 |
| [`RepeatedErrorDetected`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/repeatedErrorDetected.py) | `EventMonitorAlertEvent` | repeated error detected |  | 2 |
| [`RepeatedErrorEnded`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/repeatedErrorEnded.py) | `EventMonitorAlertEvent` | repeated error ended |  | 0 |
| [`SilentSourceDetected`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/silentSourceDetected.py) | `EventMonitorAlertEvent` | silent source detected |  | 2 |
| [`SilentSourceEnded`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/silentSourceEnded.py) | `EventMonitorAlertEvent` | silent source ended |  | 0 |
| [`UntreatedErrorDetected`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/untreatedErrorDetected.py) | `EventMonitorAlertEvent` | untreated error detected |  | 2 |
| [`UntreatedErrorEnded`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorAlertEvents/untreatedErrorEnded.py) | `EventMonitorAlertEvent` | untreated error ended |  | 0 |

Attributs ajoutés par `EventMonitorAlertEvent` :

- `alertName` : name of the alert, it is its key in get\_alerts of the monitor (str)
- `alertEventName` : name of the class of the event which gave the alert, "" if several classes gave it (str)
- `alertSourceName` : sourceName of the events which gave the alert, "" if several sources gave it (str)
- `alertEventCount` : number of events which gave the alert (int)

### eventMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorComparisonEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorComparisonEvents/eventMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `EventMonitorEvent` | event monitor comparison event |  | 0 |
| [`EventMonitorDiffChecked`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorComparisonEvents/eventMonitorDiffChecked.py) | `MonitorDiffChecked`, `EventMonitorComparisonEvent` | event monitor diff checked |  | 0 |
| [`EventMonitorEqualityChecked`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorComparisonEvents/eventMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `EventMonitorComparisonEvent` | event monitor equality checked |  | 0 |

### eventMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `EventMonitorEvent` | event monitor life cycle event |  | 0 |
| [`EventMonitorCloned`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorCloned.py) | `MonitorCloned`, `EventMonitorLifeCycleEvent` | event monitor cloned |  | 0 |
| [`EventMonitorCreated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorCreated.py) | `MonitorCreated`, `EventMonitorLifeCycleEvent` | event monitor created |  | 0 |
| [`EventMonitorExpired`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorExpired.py) | `MonitorExpired`, `EventMonitorLifeCycleEvent` | event monitor expired |  | 0 |
| [`EventMonitorInitialized`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorInitialized.py) | `MonitorInitialized`, `EventMonitorLifeCycleEvent` | event monitor initialized |  | 0 |
| [`EventMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `EventMonitorLifeCycleEvent` | event monitor time to live updated |  | 0 |
| [`EventMonitorUpdated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorUpdated.py) | `MonitorUpdated`, `EventMonitorLifeCycleEvent` | event monitor updated |  | 0 |
| [`EventMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorLifeCycleEvents/eventMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `EventMonitorTimeToLiveUpdated` | event monitor time to live resetted |  | 0 |

### eventMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorMetadataEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorMetadataEvents/eventMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `EventMonitorEvent` | event monitor metadata event |  | 0 |
| [`EventMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorMetadataEvents/eventMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `EventMonitorMetadataEvent` | event monitor description updated |  | 0 |
| [`EventMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorMetadataEvents/eventMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `EventMonitorMetadataEvent` | event monitor extra data updated |  | 0 |
| [`EventMonitorIdentityUpdated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorMetadataEvents/eventMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `EventMonitorMetadataEvent` | event monitor identity updated |  | 0 |
| [`EventMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorMetadataEvents/eventMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `EventMonitorMetadataEvent` | event monitor source name updated |  | 0 |

### eventMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorOperationEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorOperationEvents/eventMonitorOperationEvent.py) | `MonitorOperationEvent`, `EventMonitorEvent` | event monitor operation event |  | 0 |
| [`EventMonitorStarted`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorOperationEvents/eventMonitorStarted.py) | `MonitorStarted`, `EventMonitorOperationEvent` | event monitor started |  | 0 |
| [`EventMonitorStopped`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorOperationEvents/eventMonitorStopped.py) | `MonitorStopped`, `EventMonitorOperationEvent` | event monitor stopped |  | 0 |

### eventMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorSerializationEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorSerializationEvents/eventMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `EventMonitorEvent` | event monitor serialization event |  | 0 |
| [`EventMonitorDeserialized`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorSerializationEvents/eventMonitorDeserialized.py) | `MonitorDeserialized`, `EventMonitorSerializationEvent` | event monitor deserialized |  | 0 |
| [`EventMonitorSerialized`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorSerializationEvents/eventMonitorSerialized.py) | `MonitorSerialized`, `EventMonitorSerializationEvent` | event monitor serialized |  | 0 |

### eventMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorStateEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorStateEvent.py) | `MonitorStateEvent`, `EventMonitorEvent` | event monitor state event |  | 0 |
| [`EventMonitorModificationDenied`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorModificationDenied.py) | `MonitorModificationDenied`, `EventMonitorStateEvent` | event monitor modification denied |  | 2 |
| [`EventMonitorStateChanged`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorStateChanged.py) | `MonitorStateChanged`, `EventMonitorStateEvent` | event monitor state changed |  | 0 |
| [`EventMonitorActivated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorActivated.py) | `MonitorActivated`, `EventMonitorStateChanged` | event monitor activated |  | 0 |
| [`EventMonitorConformityChecked`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorConformityChecked.py) | `MonitorConformityChecked`, `EventMonitorStateChanged` | event monitor conformity checked |  | 0 |
| [`EventMonitorDisabled`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorDisabled.py) | `MonitorDisabled`, `EventMonitorStateChanged` | event monitor disabled |  | 0 |
| [`EventMonitorLocked`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorLocked.py) | `MonitorLocked`, `EventMonitorStateChanged` | event monitor locked |  | 0 |
| [`EventMonitorPriorityChanged`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `EventMonitorStateChanged` | event monitor priority changed |  | 0 |
| [`EventMonitorUnlocked`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStateEvents/eventMonitorUnlocked.py) | `MonitorUnlocked`, `EventMonitorStateChanged` | event monitor unlocked |  | 0 |

### eventMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorStorageEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStorageEvents/eventMonitorStorageEvent.py) | `MonitorStorageEvent`, `EventMonitorEvent` | event monitor storage event |  | 0 |
| [`EventMonitorLoaded`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStorageEvents/eventMonitorLoaded.py) | `MonitorLoaded`, `EventMonitorStorageEvent` | event monitor loaded |  | 0 |
| [`EventMonitorRegistered`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStorageEvents/eventMonitorRegistered.py) | `MonitorRegistered`, `EventMonitorStorageEvent` | event monitor registered |  | 0 |
| [`EventMonitorSaved`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStorageEvents/eventMonitorSaved.py) | `MonitorSaved`, `EventMonitorStorageEvent` | event monitor saved |  | 0 |
| [`EventMonitorUnregistered`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorStorageEvents/eventMonitorUnregistered.py) | `MonitorUnregistered`, `EventMonitorStorageEvent` | event monitor unregistered |  | 0 |

### eventMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorTagsEvent`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorTagsEvents/eventMonitorTagsEvent.py) | `MonitorTagsEvent`, `EventMonitorEvent` | event monitor tags event |  | 0 |
| [`EventMonitorTagAdded`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorTagsEvents/eventMonitorTagAdded.py) | `MonitorTagAdded`, `EventMonitorTagsEvent` | event monitor tag added |  | 0 |
| [`EventMonitorTagRemoved`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorTagsEvents/eventMonitorTagRemoved.py) | `MonitorTagRemoved`, `EventMonitorTagsEvent` | event monitor tag removed |  | 0 |
| [`EventMonitorTagsUpdated`](../../../classes/events/monitorEvents/eventMonitorEvents/eventMonitorTagsEvents/eventMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `EventMonitorTagsEvent` | event monitor tags updated |  | 0 |

## Erreurs

### eventMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorError.py) | `EventMonitorEvent`, `MonitorError` | event monitor error |  | 0 |
| [`EventMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `EventMonitorError` | event monitor attribute not conform | 422 | 2 |
| [`EventMonitorNotConform`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorNotConform.py) | `MonitorNotConform`, `EventMonitorError` | event monitor not conform | 422 | 3 |

### eventMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorAccessError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorAccessErrors/eventMonitorAccessError.py) | `MonitorAccessError`, `EventMonitorError` | event monitor access error | 403 | 2 |
| [`EventMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorAccessErrors/eventMonitorAccessDenied.py) | `MonitorAccessDenied`, `EventMonitorAccessError` | event monitor access denied | 403 | 3 |
| [`FailedCheckEventMonitorChecksum`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorAccessErrors/failedCheckEventMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `EventMonitorAccessError` | failed check event monitor checksum | 500 | 2 |
| [`FailedInspectEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorAccessErrors/failedInspectEventMonitor.py) | `FailedInspectMonitor`, `EventMonitorAccessError` | failed inspect event monitor | 500 | 2 |
| [`InvalidEventMonitorChecksum`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorAccessErrors/invalidEventMonitorChecksum.py) | `InvalidMonitorChecksum`, `EventMonitorAccessError` | invalid event monitor checksum | 422 | 3 |

### eventMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorComparisonError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorComparisonErrors/eventMonitorComparisonError.py) | `MonitorComparisonError`, `EventMonitorError` | event monitor comparison error | 500 | 2 |
| [`FailedCheckEventMonitorDiff`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorComparisonErrors/failedCheckEventMonitorDiff.py) | `FailedCheckMonitorDiff`, `EventMonitorComparisonError` | failed check event monitor diff | 500 | 2 |
| [`FailedCheckEventMonitorEquality`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorComparisonErrors/failedCheckEventMonitorEquality.py) | `FailedCheckMonitorEquality`, `EventMonitorComparisonError` | failed check event monitor equality | 500 | 2 |
| [`IncompatibleEventMonitorComparison`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorComparisonErrors/incompatibleEventMonitorComparison.py) | `IncompatibleMonitorComparison`, `EventMonitorComparisonError` | incompatible event monitor comparison | 422 | 2 |

### eventMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/eventMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `EventMonitorError` | event monitor life cycle error | 500 | 2 |
| [`EventMonitorExpiredError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/eventMonitorExpiredError.py) | `MonitorExpiredError`, `EventMonitorLifeCycleError` | event monitor expired error | 410 | 2 |
| [`FailedCloneEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/failedCloneEventMonitor.py) | `FailedCloneMonitor`, `EventMonitorLifeCycleError` | failed clone event monitor | 500 | 2 |
| [`FailedCreateEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/failedCreateEventMonitor.py) | `FailedCreateMonitor`, `EventMonitorLifeCycleError` | failed create event monitor | 500 | 2 |
| [`FailedInitializeEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/failedInitializeEventMonitor.py) | `FailedInitializeMonitor`, `EventMonitorLifeCycleError` | failed initialize event monitor | 500 | 2 |
| [`FailedResetEventMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/failedResetEventMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `EventMonitorLifeCycleError` | failed reset event monitor time to live | 500 | 2 |
| [`FailedUpdateEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/failedUpdateEventMonitor.py) | `FailedUpdateMonitor`, `EventMonitorLifeCycleError` | failed update event monitor | 500 | 2 |
| [`FailedUpdateEventMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorLifeCycleErrors/failedUpdateEventMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `EventMonitorLifeCycleError` | failed update event monitor time to live | 500 | 2 |

### eventMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorMetadataError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorMetadataErrors/eventMonitorMetadataError.py) | `MonitorMetadataError`, `EventMonitorError` | event monitor metadata error | 500 | 2 |
| [`FailedUpdateEventMonitorDescription`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorMetadataErrors/failedUpdateEventMonitorDescription.py) | `FailedUpdateMonitorDescription`, `EventMonitorMetadataError` | failed update event monitor description | 500 | 2 |
| [`FailedUpdateEventMonitorExtraData`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorMetadataErrors/failedUpdateEventMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `EventMonitorMetadataError` | failed update event monitor extra data | 500 | 2 |
| [`FailedUpdateEventMonitorIdentity`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorMetadataErrors/failedUpdateEventMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `EventMonitorMetadataError` | failed update event monitor identity | 500 | 2 |
| [`FailedUpdateEventMonitorSourceName`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorMetadataErrors/failedUpdateEventMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `EventMonitorMetadataError` | failed update event monitor source name | 500 | 2 |

### eventMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorOperationError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorOperationErrors/eventMonitorOperationError.py) | `MonitorOperationError`, `EventMonitorError` | event monitor operation error |  | 0 |
| [`FailedCheckEvents`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorOperationErrors/failedCheckEvents.py) | `FailedExecuteMonitorCheck`, `EventMonitorOperationError` | failed check events | 500 | 2 |
| [`FailedStartEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorOperationErrors/failedStartEventMonitor.py) | `FailedStartMonitor`, `EventMonitorOperationError` | failed start event monitor | 500 | 2 |
| [`FailedStopEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorOperationErrors/failedStopEventMonitor.py) | `FailedStopMonitor`, `EventMonitorOperationError` | failed stop event monitor | 500 | 2 |

### eventMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorSerializationError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorSerializationErrors/eventMonitorSerializationError.py) | `MonitorSerializationError`, `EventMonitorError` | event monitor serialization error | 500 | 2 |
| [`FailedDeserializeEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorSerializationErrors/failedDeserializeEventMonitor.py) | `FailedDeserializeMonitor`, `EventMonitorSerializationError` | failed deserialize event monitor | 422 | 2 |
| [`FailedSerializeEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorSerializationErrors/failedSerializeEventMonitor.py) | `FailedSerializeMonitor`, `EventMonitorSerializationError` | failed serialize event monitor | 500 | 2 |

### eventMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorStateError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/eventMonitorStateError.py) | `MonitorStateError`, `EventMonitorError` | event monitor state error |  | 0 |
| [`EventMonitorActiveError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/eventMonitorActiveError.py) | `MonitorActiveError`, `EventMonitorStateError` | event monitor active error | 409 | 2 |
| [`EventMonitorInactiveError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/eventMonitorInactiveError.py) | `MonitorInactiveError`, `EventMonitorStateError` | event monitor inactive error | 409 | 2 |
| [`EventMonitorLockedError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/eventMonitorLockedError.py) | `MonitorLockedError`, `EventMonitorStateError` | event monitor locked error | 423 | 2 |
| [`EventMonitorPriorityError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/eventMonitorPriorityError.py) | `MonitorPriorityError`, `EventMonitorStateError` | event monitor priority error | 403 | 2 |
| [`EventMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/eventMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `EventMonitorStateError` | event monitor read only error | 403 | 2 |
| [`EventMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/eventMonitorUnlockedError.py) | `MonitorUnlockedError`, `EventMonitorStateError` | event monitor unlocked error | 409 | 2 |
| [`FailedActivateEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/failedActivateEventMonitor.py) | `FailedActivateMonitor`, `EventMonitorStateError` | failed activate event monitor | 500 | 2 |
| [`FailedChangeEventMonitorPriority`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/failedChangeEventMonitorPriority.py) | `FailedChangeMonitorPriority`, `EventMonitorStateError` | failed change event monitor priority | 500 | 2 |
| [`FailedChangeEventMonitorState`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/failedChangeEventMonitorState.py) | `FailedChangeMonitorState`, `EventMonitorStateError` | failed change event monitor state | 500 | 2 |
| [`FailedCheckEventMonitorConformity`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/failedCheckEventMonitorConformity.py) | `FailedCheckMonitorConformity`, `EventMonitorStateError` | failed check event monitor conformity | 500 | 2 |
| [`FailedDisableEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/failedDisableEventMonitor.py) | `FailedDisableMonitor`, `EventMonitorStateError` | failed disable event monitor | 500 | 2 |
| [`FailedLockEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/failedLockEventMonitor.py) | `FailedLockMonitor`, `EventMonitorStateError` | failed lock event monitor | 500 | 2 |
| [`FailedUnlockEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStateErrors/failedUnlockEventMonitor.py) | `FailedUnlockMonitor`, `EventMonitorStateError` | failed unlock event monitor | 500 | 2 |

### eventMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorStorageError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStorageErrors/eventMonitorStorageError.py) | `MonitorStorageError`, `EventMonitorError` | event monitor storage error | 500 | 2 |
| [`FailedLoadEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStorageErrors/failedLoadEventMonitor.py) | `FailedLoadMonitor`, `EventMonitorStorageError` | failed load event monitor | 500 | 2 |
| [`FailedRegisterEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStorageErrors/failedRegisterEventMonitor.py) | `FailedRegisterMonitor`, `EventMonitorStorageError` | failed register event monitor | 500 | 2 |
| [`FailedSaveEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStorageErrors/failedSaveEventMonitor.py) | `FailedSaveMonitor`, `EventMonitorStorageError` | failed save event monitor | 500 | 2 |
| [`FailedUnregisterEventMonitor`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorStorageErrors/failedUnregisterEventMonitor.py) | `FailedUnregisterMonitor`, `EventMonitorStorageError` | failed unregister event monitor | 500 | 2 |

### eventMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMonitorTagsError`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorTagsErrors/eventMonitorTagsError.py) | `MonitorTagsError`, `EventMonitorError` | event monitor tags error | 500 | 2 |
| [`FailedAddEventMonitorTag`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorTagsErrors/failedAddEventMonitorTag.py) | `FailedAddMonitorTag`, `EventMonitorTagsError` | failed add event monitor tag | 500 | 2 |
| [`FailedRemoveEventMonitorTag`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorTagsErrors/failedRemoveEventMonitorTag.py) | `FailedRemoveMonitorTag`, `EventMonitorTagsError` | failed remove event monitor tag | 500 | 2 |
| [`FailedUpdateEventMonitorTags`](../../../classes/events/errors/monitorErrors/eventMonitorErrors/eventMonitorTagsErrors/failedUpdateEventMonitorTags.py) | `FailedUpdateMonitorTags`, `EventMonitorTagsError` | failed update event monitor tags | 500 | 2 |
