# Référence : events et erreurs, `placeMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### placeMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorEvent.py) | `MonitorEvent` | place monitor event |  | 0 |

Attributs ajoutés par `PlaceMonitorEvent` :

- `targetMonitorSensorCount` : monitorSensorCount of the target place monitor: number of sensors in the watched places (the silent ones too), seen at the last check (int)
- `targetMonitorPlaceCount` : monitorPlaceCount of the target place monitor: number of places, seen at the last check (int)

### placeMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorAccessEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorAccessEvents/placeMonitorAccessEvent.py) | `MonitorAccessEvent`, `PlaceMonitorEvent` | place monitor access event |  | 0 |
| [`PlaceMonitorChecksumVerified`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorAccessEvents/placeMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `PlaceMonitorAccessEvent` | place monitor checksum verified |  | 0 |
| [`PlaceMonitorInspected`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorAccessEvents/placeMonitorInspected.py) | `MonitorInspected`, `PlaceMonitorAccessEvent` | place monitor inspected |  | 0 |

### placeMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorComparisonEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorComparisonEvents/placeMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `PlaceMonitorEvent` | place monitor comparison event |  | 0 |
| [`PlaceMonitorDiffChecked`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorComparisonEvents/placeMonitorDiffChecked.py) | `MonitorDiffChecked`, `PlaceMonitorComparisonEvent` | place monitor diff checked |  | 0 |
| [`PlaceMonitorEqualityChecked`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorComparisonEvents/placeMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `PlaceMonitorComparisonEvent` | place monitor equality checked |  | 0 |

### placeMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `PlaceMonitorEvent` | place monitor life cycle event |  | 0 |
| [`PlaceMonitorCloned`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorCloned.py) | `MonitorCloned`, `PlaceMonitorLifeCycleEvent` | place monitor cloned |  | 0 |
| [`PlaceMonitorCreated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorCreated.py) | `MonitorCreated`, `PlaceMonitorLifeCycleEvent` | place monitor created |  | 0 |
| [`PlaceMonitorExpired`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorExpired.py) | `MonitorExpired`, `PlaceMonitorLifeCycleEvent` | place monitor expired |  | 0 |
| [`PlaceMonitorInitialized`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorInitialized.py) | `MonitorInitialized`, `PlaceMonitorLifeCycleEvent` | place monitor initialized |  | 0 |
| [`PlaceMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `PlaceMonitorLifeCycleEvent` | place monitor time to live updated |  | 0 |
| [`PlaceMonitorUpdated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorUpdated.py) | `MonitorUpdated`, `PlaceMonitorLifeCycleEvent` | place monitor updated |  | 0 |
| [`PlaceMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorLifeCycleEvents/placeMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `PlaceMonitorTimeToLiveUpdated` | place monitor time to live resetted |  | 0 |

### placeMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorMetadataEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorMetadataEvents/placeMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `PlaceMonitorEvent` | place monitor metadata event |  | 0 |
| [`PlaceMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorMetadataEvents/placeMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `PlaceMonitorMetadataEvent` | place monitor description updated |  | 0 |
| [`PlaceMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorMetadataEvents/placeMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `PlaceMonitorMetadataEvent` | place monitor extra data updated |  | 0 |
| [`PlaceMonitorIdentityUpdated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorMetadataEvents/placeMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `PlaceMonitorMetadataEvent` | place monitor identity updated |  | 0 |
| [`PlaceMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorMetadataEvents/placeMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `PlaceMonitorMetadataEvent` | place monitor source name updated |  | 0 |

### placeMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorOperationEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorOperationEvents/placeMonitorOperationEvent.py) | `MonitorOperationEvent`, `PlaceMonitorEvent` | place monitor operation event |  | 0 |
| [`PlaceMonitorStarted`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorOperationEvents/placeMonitorStarted.py) | `MonitorStarted`, `PlaceMonitorOperationEvent` | place monitor started |  | 0 |
| [`PlaceMonitorStopped`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorOperationEvents/placeMonitorStopped.py) | `MonitorStopped`, `PlaceMonitorOperationEvent` | place monitor stopped |  | 0 |

### placeMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorSerializationEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorSerializationEvents/placeMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `PlaceMonitorEvent` | place monitor serialization event |  | 0 |
| [`PlaceMonitorDeserialized`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorSerializationEvents/placeMonitorDeserialized.py) | `MonitorDeserialized`, `PlaceMonitorSerializationEvent` | place monitor deserialized |  | 0 |
| [`PlaceMonitorSerialized`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorSerializationEvents/placeMonitorSerialized.py) | `MonitorSerialized`, `PlaceMonitorSerializationEvent` | place monitor serialized |  | 0 |

### placeMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorStateEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorStateEvent.py) | `MonitorStateEvent`, `PlaceMonitorEvent` | place monitor state event |  | 0 |
| [`PlaceMonitorModificationDenied`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorModificationDenied.py) | `MonitorModificationDenied`, `PlaceMonitorStateEvent` | place monitor modification denied |  | 2 |
| [`PlaceMonitorStateChanged`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorStateChanged.py) | `MonitorStateChanged`, `PlaceMonitorStateEvent` | place monitor state changed |  | 0 |
| [`PlaceMonitorActivated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorActivated.py) | `MonitorActivated`, `PlaceMonitorStateChanged` | place monitor activated |  | 0 |
| [`PlaceMonitorConformityChecked`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorConformityChecked.py) | `MonitorConformityChecked`, `PlaceMonitorStateChanged` | place monitor conformity checked |  | 0 |
| [`PlaceMonitorDisabled`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorDisabled.py) | `MonitorDisabled`, `PlaceMonitorStateChanged` | place monitor disabled |  | 0 |
| [`PlaceMonitorLocked`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorLocked.py) | `MonitorLocked`, `PlaceMonitorStateChanged` | place monitor locked |  | 0 |
| [`PlaceMonitorPriorityChanged`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `PlaceMonitorStateChanged` | place monitor priority changed |  | 0 |
| [`PlaceMonitorUnlocked`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStateEvents/placeMonitorUnlocked.py) | `MonitorUnlocked`, `PlaceMonitorStateChanged` | place monitor unlocked |  | 0 |

### placeMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorStorageEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStorageEvents/placeMonitorStorageEvent.py) | `MonitorStorageEvent`, `PlaceMonitorEvent` | place monitor storage event |  | 0 |
| [`PlaceMonitorLoaded`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStorageEvents/placeMonitorLoaded.py) | `MonitorLoaded`, `PlaceMonitorStorageEvent` | place monitor loaded |  | 0 |
| [`PlaceMonitorRegistered`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStorageEvents/placeMonitorRegistered.py) | `MonitorRegistered`, `PlaceMonitorStorageEvent` | place monitor registered |  | 0 |
| [`PlaceMonitorSaved`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStorageEvents/placeMonitorSaved.py) | `MonitorSaved`, `PlaceMonitorStorageEvent` | place monitor saved |  | 0 |
| [`PlaceMonitorUnregistered`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorStorageEvents/placeMonitorUnregistered.py) | `MonitorUnregistered`, `PlaceMonitorStorageEvent` | place monitor unregistered |  | 0 |

### placeMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorTagsEvent`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorTagsEvents/placeMonitorTagsEvent.py) | `MonitorTagsEvent`, `PlaceMonitorEvent` | place monitor tags event |  | 0 |
| [`PlaceMonitorTagAdded`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorTagsEvents/placeMonitorTagAdded.py) | `MonitorTagAdded`, `PlaceMonitorTagsEvent` | place monitor tag added |  | 0 |
| [`PlaceMonitorTagRemoved`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorTagsEvents/placeMonitorTagRemoved.py) | `MonitorTagRemoved`, `PlaceMonitorTagsEvent` | place monitor tag removed |  | 0 |
| [`PlaceMonitorTagsUpdated`](../../../classes/events/monitorEvents/placeMonitorEvents/placeMonitorTagsEvents/placeMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `PlaceMonitorTagsEvent` | place monitor tags updated |  | 0 |

## Erreurs

### placeMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorError.py) | `PlaceMonitorEvent`, `MonitorError` | place monitor error |  | 0 |
| [`PlaceMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `PlaceMonitorError` | place monitor attribute not conform | 422 | 2 |
| [`PlaceMonitorNotConform`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorNotConform.py) | `MonitorNotConform`, `PlaceMonitorError` | place monitor not conform | 422 | 3 |

### placeMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorAccessError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorAccessErrors/placeMonitorAccessError.py) | `MonitorAccessError`, `PlaceMonitorError` | place monitor access error | 403 | 2 |
| [`FailedCheckPlaceMonitorChecksum`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorAccessErrors/failedCheckPlaceMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `PlaceMonitorAccessError` | failed check place monitor checksum | 500 | 2 |
| [`FailedInspectPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorAccessErrors/failedInspectPlaceMonitor.py) | `FailedInspectMonitor`, `PlaceMonitorAccessError` | failed inspect place monitor | 500 | 2 |
| [`InvalidPlaceMonitorChecksum`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorAccessErrors/invalidPlaceMonitorChecksum.py) | `InvalidMonitorChecksum`, `PlaceMonitorAccessError` | invalid place monitor checksum | 422 | 3 |
| [`PlaceMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorAccessErrors/placeMonitorAccessDenied.py) | `MonitorAccessDenied`, `PlaceMonitorAccessError` | place monitor access denied | 403 | 3 |

### placeMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorComparisonError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorComparisonErrors/placeMonitorComparisonError.py) | `MonitorComparisonError`, `PlaceMonitorError` | place monitor comparison error | 500 | 2 |
| [`FailedCheckPlaceMonitorDiff`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorComparisonErrors/failedCheckPlaceMonitorDiff.py) | `FailedCheckMonitorDiff`, `PlaceMonitorComparisonError` | failed check place monitor diff | 500 | 2 |
| [`FailedCheckPlaceMonitorEquality`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorComparisonErrors/failedCheckPlaceMonitorEquality.py) | `FailedCheckMonitorEquality`, `PlaceMonitorComparisonError` | failed check place monitor equality | 500 | 2 |
| [`IncompatiblePlaceMonitorComparison`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorComparisonErrors/incompatiblePlaceMonitorComparison.py) | `IncompatibleMonitorComparison`, `PlaceMonitorComparisonError` | incompatible place monitor comparison | 422 | 2 |

### placeMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/placeMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `PlaceMonitorError` | place monitor life cycle error | 500 | 2 |
| [`FailedClonePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/failedClonePlaceMonitor.py) | `FailedCloneMonitor`, `PlaceMonitorLifeCycleError` | failed clone place monitor | 500 | 2 |
| [`FailedCreatePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/failedCreatePlaceMonitor.py) | `FailedCreateMonitor`, `PlaceMonitorLifeCycleError` | failed create place monitor | 500 | 2 |
| [`FailedInitializePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/failedInitializePlaceMonitor.py) | `FailedInitializeMonitor`, `PlaceMonitorLifeCycleError` | failed initialize place monitor | 500 | 2 |
| [`FailedResetPlaceMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/failedResetPlaceMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `PlaceMonitorLifeCycleError` | failed reset place monitor time to live | 500 | 2 |
| [`FailedUpdatePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/failedUpdatePlaceMonitor.py) | `FailedUpdateMonitor`, `PlaceMonitorLifeCycleError` | failed update place monitor | 500 | 2 |
| [`FailedUpdatePlaceMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/failedUpdatePlaceMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `PlaceMonitorLifeCycleError` | failed update place monitor time to live | 500 | 2 |
| [`PlaceMonitorExpiredError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorLifeCycleErrors/placeMonitorExpiredError.py) | `MonitorExpiredError`, `PlaceMonitorLifeCycleError` | place monitor expired error | 410 | 2 |

### placeMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorMetadataError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorMetadataErrors/placeMonitorMetadataError.py) | `MonitorMetadataError`, `PlaceMonitorError` | place monitor metadata error | 500 | 2 |
| [`FailedUpdatePlaceMonitorDescription`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorMetadataErrors/failedUpdatePlaceMonitorDescription.py) | `FailedUpdateMonitorDescription`, `PlaceMonitorMetadataError` | failed update place monitor description | 500 | 2 |
| [`FailedUpdatePlaceMonitorExtraData`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorMetadataErrors/failedUpdatePlaceMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `PlaceMonitorMetadataError` | failed update place monitor extra data | 500 | 2 |
| [`FailedUpdatePlaceMonitorIdentity`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorMetadataErrors/failedUpdatePlaceMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `PlaceMonitorMetadataError` | failed update place monitor identity | 500 | 2 |
| [`FailedUpdatePlaceMonitorSourceName`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorMetadataErrors/failedUpdatePlaceMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `PlaceMonitorMetadataError` | failed update place monitor source name | 500 | 2 |

### placeMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorOperationError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorOperationErrors/placeMonitorOperationError.py) | `MonitorOperationError`, `PlaceMonitorError` | place monitor operation error |  | 0 |
| [`FailedCheckPlaces`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorOperationErrors/failedCheckPlaces.py) | `FailedExecuteMonitorCheck`, `PlaceMonitorOperationError` | failed check places | 500 | 2 |
| [`FailedStartPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorOperationErrors/failedStartPlaceMonitor.py) | `FailedStartMonitor`, `PlaceMonitorOperationError` | failed start place monitor | 500 | 2 |
| [`FailedStopPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorOperationErrors/failedStopPlaceMonitor.py) | `FailedStopMonitor`, `PlaceMonitorOperationError` | failed stop place monitor | 500 | 2 |

### placeMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorSerializationError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorSerializationErrors/placeMonitorSerializationError.py) | `MonitorSerializationError`, `PlaceMonitorError` | place monitor serialization error | 500 | 2 |
| [`FailedDeserializePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorSerializationErrors/failedDeserializePlaceMonitor.py) | `FailedDeserializeMonitor`, `PlaceMonitorSerializationError` | failed deserialize place monitor | 422 | 2 |
| [`FailedSerializePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorSerializationErrors/failedSerializePlaceMonitor.py) | `FailedSerializeMonitor`, `PlaceMonitorSerializationError` | failed serialize place monitor | 500 | 2 |

### placeMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorStateError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/placeMonitorStateError.py) | `MonitorStateError`, `PlaceMonitorError` | place monitor state error |  | 0 |
| [`FailedActivatePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/failedActivatePlaceMonitor.py) | `FailedActivateMonitor`, `PlaceMonitorStateError` | failed activate place monitor | 500 | 2 |
| [`FailedChangePlaceMonitorPriority`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/failedChangePlaceMonitorPriority.py) | `FailedChangeMonitorPriority`, `PlaceMonitorStateError` | failed change place monitor priority | 500 | 2 |
| [`FailedChangePlaceMonitorState`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/failedChangePlaceMonitorState.py) | `FailedChangeMonitorState`, `PlaceMonitorStateError` | failed change place monitor state | 500 | 2 |
| [`FailedCheckPlaceMonitorConformity`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/failedCheckPlaceMonitorConformity.py) | `FailedCheckMonitorConformity`, `PlaceMonitorStateError` | failed check place monitor conformity | 500 | 2 |
| [`FailedDisablePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/failedDisablePlaceMonitor.py) | `FailedDisableMonitor`, `PlaceMonitorStateError` | failed disable place monitor | 500 | 2 |
| [`FailedLockPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/failedLockPlaceMonitor.py) | `FailedLockMonitor`, `PlaceMonitorStateError` | failed lock place monitor | 500 | 2 |
| [`FailedUnlockPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/failedUnlockPlaceMonitor.py) | `FailedUnlockMonitor`, `PlaceMonitorStateError` | failed unlock place monitor | 500 | 2 |
| [`PlaceMonitorActiveError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/placeMonitorActiveError.py) | `MonitorActiveError`, `PlaceMonitorStateError` | place monitor active error | 409 | 2 |
| [`PlaceMonitorInactiveError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/placeMonitorInactiveError.py) | `MonitorInactiveError`, `PlaceMonitorStateError` | place monitor inactive error | 409 | 2 |
| [`PlaceMonitorLockedError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/placeMonitorLockedError.py) | `MonitorLockedError`, `PlaceMonitorStateError` | place monitor locked error | 423 | 2 |
| [`PlaceMonitorPriorityError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/placeMonitorPriorityError.py) | `MonitorPriorityError`, `PlaceMonitorStateError` | place monitor priority error | 403 | 2 |
| [`PlaceMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/placeMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `PlaceMonitorStateError` | place monitor read only error | 403 | 2 |
| [`PlaceMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStateErrors/placeMonitorUnlockedError.py) | `MonitorUnlockedError`, `PlaceMonitorStateError` | place monitor unlocked error | 409 | 2 |

### placeMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorStorageError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStorageErrors/placeMonitorStorageError.py) | `MonitorStorageError`, `PlaceMonitorError` | place monitor storage error | 500 | 2 |
| [`FailedLoadPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStorageErrors/failedLoadPlaceMonitor.py) | `FailedLoadMonitor`, `PlaceMonitorStorageError` | failed load place monitor | 500 | 2 |
| [`FailedRegisterPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStorageErrors/failedRegisterPlaceMonitor.py) | `FailedRegisterMonitor`, `PlaceMonitorStorageError` | failed register place monitor | 500 | 2 |
| [`FailedSavePlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStorageErrors/failedSavePlaceMonitor.py) | `FailedSaveMonitor`, `PlaceMonitorStorageError` | failed save place monitor | 500 | 2 |
| [`FailedUnregisterPlaceMonitor`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorStorageErrors/failedUnregisterPlaceMonitor.py) | `FailedUnregisterMonitor`, `PlaceMonitorStorageError` | failed unregister place monitor | 500 | 2 |

### placeMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PlaceMonitorTagsError`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorTagsErrors/placeMonitorTagsError.py) | `MonitorTagsError`, `PlaceMonitorError` | place monitor tags error | 500 | 2 |
| [`FailedAddPlaceMonitorTag`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorTagsErrors/failedAddPlaceMonitorTag.py) | `FailedAddMonitorTag`, `PlaceMonitorTagsError` | failed add place monitor tag | 500 | 2 |
| [`FailedRemovePlaceMonitorTag`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorTagsErrors/failedRemovePlaceMonitorTag.py) | `FailedRemoveMonitorTag`, `PlaceMonitorTagsError` | failed remove place monitor tag | 500 | 2 |
| [`FailedUpdatePlaceMonitorTags`](../../../classes/events/errors/monitorErrors/placeMonitorErrors/placeMonitorTagsErrors/failedUpdatePlaceMonitorTags.py) | `FailedUpdateMonitorTags`, `PlaceMonitorTagsError` | failed update place monitor tags | 500 | 2 |
