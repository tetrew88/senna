# Référence : events et erreurs, `measureMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### measureMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorEvent.py) | `MonitorEvent` | measure monitor event |  | 0 |

Attributs ajoutés par `MeasureMonitorEvent` :

- `targetMonitorSensorCount` : monitorSensorCount of the target measure monitor: number of devices which gave a measure at its last check (int)
- `targetMonitorMeasureCount` : monitorMeasureCount of the target measure monitor: number of measures recorded at its last check (int)

### measureMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorAccessEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorAccessEvents/measureMonitorAccessEvent.py) | `MonitorAccessEvent`, `MeasureMonitorEvent` | measure monitor access event |  | 0 |
| [`MeasureMonitorChecksumVerified`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorAccessEvents/measureMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `MeasureMonitorAccessEvent` | measure monitor checksum verified |  | 0 |
| [`MeasureMonitorInspected`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorAccessEvents/measureMonitorInspected.py) | `MonitorInspected`, `MeasureMonitorAccessEvent` | measure monitor inspected |  | 0 |

### measureMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorComparisonEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorComparisonEvents/measureMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `MeasureMonitorEvent` | measure monitor comparison event |  | 0 |
| [`MeasureMonitorDiffChecked`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorComparisonEvents/measureMonitorDiffChecked.py) | `MonitorDiffChecked`, `MeasureMonitorComparisonEvent` | measure monitor diff checked |  | 0 |
| [`MeasureMonitorEqualityChecked`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorComparisonEvents/measureMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `MeasureMonitorComparisonEvent` | measure monitor equality checked |  | 0 |

### measureMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `MeasureMonitorEvent` | measure monitor life cycle event |  | 0 |
| [`MeasureMonitorCloned`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorCloned.py) | `MonitorCloned`, `MeasureMonitorLifeCycleEvent` | measure monitor cloned |  | 0 |
| [`MeasureMonitorCreated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorCreated.py) | `MonitorCreated`, `MeasureMonitorLifeCycleEvent` | measure monitor created |  | 0 |
| [`MeasureMonitorExpired`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorExpired.py) | `MonitorExpired`, `MeasureMonitorLifeCycleEvent` | measure monitor expired |  | 0 |
| [`MeasureMonitorInitialized`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorInitialized.py) | `MonitorInitialized`, `MeasureMonitorLifeCycleEvent` | measure monitor initialized |  | 0 |
| [`MeasureMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `MeasureMonitorLifeCycleEvent` | measure monitor time to live updated |  | 0 |
| [`MeasureMonitorUpdated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorUpdated.py) | `MonitorUpdated`, `MeasureMonitorLifeCycleEvent` | measure monitor updated |  | 0 |
| [`MeasureMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorLifeCycleEvents/measureMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `MeasureMonitorTimeToLiveUpdated` | measure monitor time to live resetted |  | 0 |

### measureMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorMetadataEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorMetadataEvents/measureMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `MeasureMonitorEvent` | measure monitor metadata event |  | 0 |
| [`MeasureMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorMetadataEvents/measureMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `MeasureMonitorMetadataEvent` | measure monitor description updated |  | 0 |
| [`MeasureMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorMetadataEvents/measureMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `MeasureMonitorMetadataEvent` | measure monitor extra data updated |  | 0 |
| [`MeasureMonitorIdentityUpdated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorMetadataEvents/measureMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `MeasureMonitorMetadataEvent` | measure monitor identity updated |  | 0 |
| [`MeasureMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorMetadataEvents/measureMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `MeasureMonitorMetadataEvent` | measure monitor source name updated |  | 0 |

### measureMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorOperationEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorOperationEvents/measureMonitorOperationEvent.py) | `MonitorOperationEvent`, `MeasureMonitorEvent` | measure monitor operation event |  | 0 |
| [`MeasureMonitorStarted`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorOperationEvents/measureMonitorStarted.py) | `MonitorStarted`, `MeasureMonitorOperationEvent` | measure monitor started |  | 0 |
| [`MeasureMonitorStopped`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorOperationEvents/measureMonitorStopped.py) | `MonitorStopped`, `MeasureMonitorOperationEvent` | measure monitor stopped |  | 0 |

### measureMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorSerializationEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorSerializationEvents/measureMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `MeasureMonitorEvent` | measure monitor serialization event |  | 0 |
| [`MeasureMonitorDeserialized`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorSerializationEvents/measureMonitorDeserialized.py) | `MonitorDeserialized`, `MeasureMonitorSerializationEvent` | measure monitor deserialized |  | 0 |
| [`MeasureMonitorSerialized`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorSerializationEvents/measureMonitorSerialized.py) | `MonitorSerialized`, `MeasureMonitorSerializationEvent` | measure monitor serialized |  | 0 |

### measureMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorStateEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorStateEvent.py) | `MonitorStateEvent`, `MeasureMonitorEvent` | measure monitor state event |  | 0 |
| [`MeasureMonitorModificationDenied`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorModificationDenied.py) | `MonitorModificationDenied`, `MeasureMonitorStateEvent` | measure monitor modification denied |  | 2 |
| [`MeasureMonitorStateChanged`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorStateChanged.py) | `MonitorStateChanged`, `MeasureMonitorStateEvent` | measure monitor state changed |  | 0 |
| [`MeasureMonitorActivated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorActivated.py) | `MonitorActivated`, `MeasureMonitorStateChanged` | measure monitor activated |  | 0 |
| [`MeasureMonitorConformityChecked`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorConformityChecked.py) | `MonitorConformityChecked`, `MeasureMonitorStateChanged` | measure monitor conformity checked |  | 0 |
| [`MeasureMonitorDisabled`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorDisabled.py) | `MonitorDisabled`, `MeasureMonitorStateChanged` | measure monitor disabled |  | 0 |
| [`MeasureMonitorLocked`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorLocked.py) | `MonitorLocked`, `MeasureMonitorStateChanged` | measure monitor locked |  | 0 |
| [`MeasureMonitorPriorityChanged`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `MeasureMonitorStateChanged` | measure monitor priority changed |  | 0 |
| [`MeasureMonitorUnlocked`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStateEvents/measureMonitorUnlocked.py) | `MonitorUnlocked`, `MeasureMonitorStateChanged` | measure monitor unlocked |  | 0 |

### measureMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorStorageEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStorageEvents/measureMonitorStorageEvent.py) | `MonitorStorageEvent`, `MeasureMonitorEvent` | measure monitor storage event |  | 0 |
| [`MeasureMonitorLoaded`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStorageEvents/measureMonitorLoaded.py) | `MonitorLoaded`, `MeasureMonitorStorageEvent` | measure monitor loaded |  | 0 |
| [`MeasureMonitorRegistered`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStorageEvents/measureMonitorRegistered.py) | `MonitorRegistered`, `MeasureMonitorStorageEvent` | measure monitor registered |  | 0 |
| [`MeasureMonitorSaved`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStorageEvents/measureMonitorSaved.py) | `MonitorSaved`, `MeasureMonitorStorageEvent` | measure monitor saved |  | 0 |
| [`MeasureMonitorUnregistered`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorStorageEvents/measureMonitorUnregistered.py) | `MonitorUnregistered`, `MeasureMonitorStorageEvent` | measure monitor unregistered |  | 0 |

### measureMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorTagsEvent`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorTagsEvents/measureMonitorTagsEvent.py) | `MonitorTagsEvent`, `MeasureMonitorEvent` | measure monitor tags event |  | 0 |
| [`MeasureMonitorTagAdded`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorTagsEvents/measureMonitorTagAdded.py) | `MonitorTagAdded`, `MeasureMonitorTagsEvent` | measure monitor tag added |  | 0 |
| [`MeasureMonitorTagRemoved`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorTagsEvents/measureMonitorTagRemoved.py) | `MonitorTagRemoved`, `MeasureMonitorTagsEvent` | measure monitor tag removed |  | 0 |
| [`MeasureMonitorTagsUpdated`](../../../classes/events/monitorEvents/measureMonitorEvents/measureMonitorTagsEvents/measureMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `MeasureMonitorTagsEvent` | measure monitor tags updated |  | 0 |

## Erreurs

### measureMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorError.py) | `MeasureMonitorEvent`, `MonitorError` | measure monitor error |  | 0 |
| [`MeasureMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `MeasureMonitorError` | measure monitor attribute not conform | 422 | 2 |
| [`MeasureMonitorNotConform`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorNotConform.py) | `MonitorNotConform`, `MeasureMonitorError` | measure monitor not conform | 422 | 3 |

### measureMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorAccessError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorAccessErrors/measureMonitorAccessError.py) | `MonitorAccessError`, `MeasureMonitorError` | measure monitor access error | 403 | 2 |
| [`FailedCheckMeasureMonitorChecksum`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorAccessErrors/failedCheckMeasureMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `MeasureMonitorAccessError` | failed check measure monitor checksum | 500 | 2 |
| [`FailedInspectMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorAccessErrors/failedInspectMeasureMonitor.py) | `FailedInspectMonitor`, `MeasureMonitorAccessError` | failed inspect measure monitor | 500 | 2 |
| [`InvalidMeasureMonitorChecksum`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorAccessErrors/invalidMeasureMonitorChecksum.py) | `InvalidMonitorChecksum`, `MeasureMonitorAccessError` | invalid measure monitor checksum | 422 | 3 |
| [`MeasureMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorAccessErrors/measureMonitorAccessDenied.py) | `MonitorAccessDenied`, `MeasureMonitorAccessError` | measure monitor access denied | 403 | 3 |

### measureMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorComparisonError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorComparisonErrors/measureMonitorComparisonError.py) | `MonitorComparisonError`, `MeasureMonitorError` | measure monitor comparison error | 500 | 2 |
| [`FailedCheckMeasureMonitorDiff`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorComparisonErrors/failedCheckMeasureMonitorDiff.py) | `FailedCheckMonitorDiff`, `MeasureMonitorComparisonError` | failed check measure monitor diff | 500 | 2 |
| [`FailedCheckMeasureMonitorEquality`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorComparisonErrors/failedCheckMeasureMonitorEquality.py) | `FailedCheckMonitorEquality`, `MeasureMonitorComparisonError` | failed check measure monitor equality | 500 | 2 |
| [`IncompatibleMeasureMonitorComparison`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorComparisonErrors/incompatibleMeasureMonitorComparison.py) | `IncompatibleMonitorComparison`, `MeasureMonitorComparisonError` | incompatible measure monitor comparison | 422 | 2 |

### measureMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/measureMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `MeasureMonitorError` | measure monitor life cycle error | 500 | 2 |
| [`FailedCloneMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/failedCloneMeasureMonitor.py) | `FailedCloneMonitor`, `MeasureMonitorLifeCycleError` | failed clone measure monitor | 500 | 2 |
| [`FailedCreateMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/failedCreateMeasureMonitor.py) | `FailedCreateMonitor`, `MeasureMonitorLifeCycleError` | failed create measure monitor | 500 | 2 |
| [`FailedInitializeMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/failedInitializeMeasureMonitor.py) | `FailedInitializeMonitor`, `MeasureMonitorLifeCycleError` | failed initialize measure monitor | 500 | 2 |
| [`FailedResetMeasureMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/failedResetMeasureMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `MeasureMonitorLifeCycleError` | failed reset measure monitor time to live | 500 | 2 |
| [`FailedUpdateMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/failedUpdateMeasureMonitor.py) | `FailedUpdateMonitor`, `MeasureMonitorLifeCycleError` | failed update measure monitor | 500 | 2 |
| [`FailedUpdateMeasureMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/failedUpdateMeasureMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `MeasureMonitorLifeCycleError` | failed update measure monitor time to live | 500 | 2 |
| [`MeasureMonitorExpiredError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorLifeCycleErrors/measureMonitorExpiredError.py) | `MonitorExpiredError`, `MeasureMonitorLifeCycleError` | measure monitor expired error | 410 | 2 |

### measureMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorMetadataError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorMetadataErrors/measureMonitorMetadataError.py) | `MonitorMetadataError`, `MeasureMonitorError` | measure monitor metadata error | 500 | 2 |
| [`FailedUpdateMeasureMonitorDescription`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorMetadataErrors/failedUpdateMeasureMonitorDescription.py) | `FailedUpdateMonitorDescription`, `MeasureMonitorMetadataError` | failed update measure monitor description | 500 | 2 |
| [`FailedUpdateMeasureMonitorExtraData`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorMetadataErrors/failedUpdateMeasureMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `MeasureMonitorMetadataError` | failed update measure monitor extra data | 500 | 2 |
| [`FailedUpdateMeasureMonitorIdentity`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorMetadataErrors/failedUpdateMeasureMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `MeasureMonitorMetadataError` | failed update measure monitor identity | 500 | 2 |
| [`FailedUpdateMeasureMonitorSourceName`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorMetadataErrors/failedUpdateMeasureMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `MeasureMonitorMetadataError` | failed update measure monitor source name | 500 | 2 |

### measureMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorOperationError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorOperationErrors/measureMonitorOperationError.py) | `MonitorOperationError`, `MeasureMonitorError` | measure monitor operation error |  | 0 |
| [`FailedCheckMeasures`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorOperationErrors/failedCheckMeasures.py) | `FailedExecuteMonitorCheck`, `MeasureMonitorOperationError` | failed check measures | 500 | 2 |
| [`FailedStartMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorOperationErrors/failedStartMeasureMonitor.py) | `FailedStartMonitor`, `MeasureMonitorOperationError` | failed start measure monitor | 500 | 2 |
| [`FailedStopMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorOperationErrors/failedStopMeasureMonitor.py) | `FailedStopMonitor`, `MeasureMonitorOperationError` | failed stop measure monitor | 500 | 2 |

### measureMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorSerializationError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorSerializationErrors/measureMonitorSerializationError.py) | `MonitorSerializationError`, `MeasureMonitorError` | measure monitor serialization error | 500 | 2 |
| [`FailedDeserializeMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorSerializationErrors/failedDeserializeMeasureMonitor.py) | `FailedDeserializeMonitor`, `MeasureMonitorSerializationError` | failed deserialize measure monitor | 422 | 2 |
| [`FailedSerializeMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorSerializationErrors/failedSerializeMeasureMonitor.py) | `FailedSerializeMonitor`, `MeasureMonitorSerializationError` | failed serialize measure monitor | 500 | 2 |

### measureMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorStateError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/measureMonitorStateError.py) | `MonitorStateError`, `MeasureMonitorError` | measure monitor state error |  | 0 |
| [`FailedActivateMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/failedActivateMeasureMonitor.py) | `FailedActivateMonitor`, `MeasureMonitorStateError` | failed activate measure monitor | 500 | 2 |
| [`FailedChangeMeasureMonitorPriority`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/failedChangeMeasureMonitorPriority.py) | `FailedChangeMonitorPriority`, `MeasureMonitorStateError` | failed change measure monitor priority | 500 | 2 |
| [`FailedChangeMeasureMonitorState`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/failedChangeMeasureMonitorState.py) | `FailedChangeMonitorState`, `MeasureMonitorStateError` | failed change measure monitor state | 500 | 2 |
| [`FailedCheckMeasureMonitorConformity`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/failedCheckMeasureMonitorConformity.py) | `FailedCheckMonitorConformity`, `MeasureMonitorStateError` | failed check measure monitor conformity | 500 | 2 |
| [`FailedDisableMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/failedDisableMeasureMonitor.py) | `FailedDisableMonitor`, `MeasureMonitorStateError` | failed disable measure monitor | 500 | 2 |
| [`FailedLockMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/failedLockMeasureMonitor.py) | `FailedLockMonitor`, `MeasureMonitorStateError` | failed lock measure monitor | 500 | 2 |
| [`FailedUnlockMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/failedUnlockMeasureMonitor.py) | `FailedUnlockMonitor`, `MeasureMonitorStateError` | failed unlock measure monitor | 500 | 2 |
| [`MeasureMonitorActiveError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/measureMonitorActiveError.py) | `MonitorActiveError`, `MeasureMonitorStateError` | measure monitor active error | 409 | 2 |
| [`MeasureMonitorInactiveError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/measureMonitorInactiveError.py) | `MonitorInactiveError`, `MeasureMonitorStateError` | measure monitor inactive error | 409 | 2 |
| [`MeasureMonitorLockedError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/measureMonitorLockedError.py) | `MonitorLockedError`, `MeasureMonitorStateError` | measure monitor locked error | 423 | 2 |
| [`MeasureMonitorPriorityError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/measureMonitorPriorityError.py) | `MonitorPriorityError`, `MeasureMonitorStateError` | measure monitor priority error | 403 | 2 |
| [`MeasureMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/measureMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `MeasureMonitorStateError` | measure monitor read only error | 403 | 2 |
| [`MeasureMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStateErrors/measureMonitorUnlockedError.py) | `MonitorUnlockedError`, `MeasureMonitorStateError` | measure monitor unlocked error | 409 | 2 |

### measureMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorStorageError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStorageErrors/measureMonitorStorageError.py) | `MonitorStorageError`, `MeasureMonitorError` | measure monitor storage error | 500 | 2 |
| [`FailedLoadMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStorageErrors/failedLoadMeasureMonitor.py) | `FailedLoadMonitor`, `MeasureMonitorStorageError` | failed load measure monitor | 500 | 2 |
| [`FailedRegisterMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStorageErrors/failedRegisterMeasureMonitor.py) | `FailedRegisterMonitor`, `MeasureMonitorStorageError` | failed register measure monitor | 500 | 2 |
| [`FailedSaveMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStorageErrors/failedSaveMeasureMonitor.py) | `FailedSaveMonitor`, `MeasureMonitorStorageError` | failed save measure monitor | 500 | 2 |
| [`FailedUnregisterMeasureMonitor`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorStorageErrors/failedUnregisterMeasureMonitor.py) | `FailedUnregisterMonitor`, `MeasureMonitorStorageError` | failed unregister measure monitor | 500 | 2 |

### measureMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MeasureMonitorTagsError`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorTagsErrors/measureMonitorTagsError.py) | `MonitorTagsError`, `MeasureMonitorError` | measure monitor tags error | 500 | 2 |
| [`FailedAddMeasureMonitorTag`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorTagsErrors/failedAddMeasureMonitorTag.py) | `FailedAddMonitorTag`, `MeasureMonitorTagsError` | failed add measure monitor tag | 500 | 2 |
| [`FailedRemoveMeasureMonitorTag`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorTagsErrors/failedRemoveMeasureMonitorTag.py) | `FailedRemoveMonitorTag`, `MeasureMonitorTagsError` | failed remove measure monitor tag | 500 | 2 |
| [`FailedUpdateMeasureMonitorTags`](../../../classes/events/errors/monitorErrors/measureMonitorErrors/measureMonitorTagsErrors/failedUpdateMeasureMonitorTags.py) | `FailedUpdateMonitorTags`, `MeasureMonitorTagsError` | failed update measure monitor tags | 500 | 2 |
