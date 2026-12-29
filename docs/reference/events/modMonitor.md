# Référence : events et erreurs, `modMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### modMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorEvent.py) | `MonitorEvent` | mod monitor event |  | 0 |

Attributs ajoutés par `ModMonitorEvent` :

- `targetMonitorModCount` : monitorModCount of the target mod monitor: number of watched mods (int)
- `targetMonitorEnabledModCount` : monitorEnabledModCount of the target mod monitor: number of watched mods which answer (int)

### modMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorAccessEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorAccessEvents/modMonitorAccessEvent.py) | `MonitorAccessEvent`, `ModMonitorEvent` | mod monitor access event |  | 0 |
| [`ModMonitorChecksumVerified`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorAccessEvents/modMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `ModMonitorAccessEvent` | mod monitor checksum verified |  | 0 |
| [`ModMonitorInspected`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorAccessEvents/modMonitorInspected.py) | `MonitorInspected`, `ModMonitorAccessEvent` | mod monitor inspected |  | 0 |

### modMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorComparisonEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorComparisonEvents/modMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `ModMonitorEvent` | mod monitor comparison event |  | 0 |
| [`ModMonitorDiffChecked`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorComparisonEvents/modMonitorDiffChecked.py) | `MonitorDiffChecked`, `ModMonitorComparisonEvent` | mod monitor diff checked |  | 0 |
| [`ModMonitorEqualityChecked`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorComparisonEvents/modMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `ModMonitorComparisonEvent` | mod monitor equality checked |  | 0 |

### modMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `ModMonitorEvent` | mod monitor life cycle event |  | 0 |
| [`ModMonitorCloned`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorCloned.py) | `MonitorCloned`, `ModMonitorLifeCycleEvent` | mod monitor cloned |  | 0 |
| [`ModMonitorCreated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorCreated.py) | `MonitorCreated`, `ModMonitorLifeCycleEvent` | mod monitor created |  | 0 |
| [`ModMonitorExpired`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorExpired.py) | `MonitorExpired`, `ModMonitorLifeCycleEvent` | mod monitor expired |  | 0 |
| [`ModMonitorInitialized`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorInitialized.py) | `MonitorInitialized`, `ModMonitorLifeCycleEvent` | mod monitor initialized |  | 0 |
| [`ModMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `ModMonitorLifeCycleEvent` | mod monitor time to live updated |  | 0 |
| [`ModMonitorUpdated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorUpdated.py) | `MonitorUpdated`, `ModMonitorLifeCycleEvent` | mod monitor updated |  | 0 |
| [`ModMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorLifeCycleEvents/modMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `ModMonitorTimeToLiveUpdated` | mod monitor time to live resetted |  | 0 |

### modMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorMetadataEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorMetadataEvents/modMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `ModMonitorEvent` | mod monitor metadata event |  | 0 |
| [`ModMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorMetadataEvents/modMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `ModMonitorMetadataEvent` | mod monitor description updated |  | 0 |
| [`ModMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorMetadataEvents/modMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `ModMonitorMetadataEvent` | mod monitor extra data updated |  | 0 |
| [`ModMonitorIdentityUpdated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorMetadataEvents/modMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `ModMonitorMetadataEvent` | mod monitor identity updated |  | 0 |
| [`ModMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorMetadataEvents/modMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `ModMonitorMetadataEvent` | mod monitor source name updated |  | 0 |

### modMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorOperationEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorOperationEvents/modMonitorOperationEvent.py) | `MonitorOperationEvent`, `ModMonitorEvent` | mod monitor operation event |  | 0 |
| [`ModMonitorStarted`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorOperationEvents/modMonitorStarted.py) | `MonitorStarted`, `ModMonitorOperationEvent` | mod monitor started |  | 0 |
| [`ModMonitorStopped`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorOperationEvents/modMonitorStopped.py) | `MonitorStopped`, `ModMonitorOperationEvent` | mod monitor stopped |  | 0 |

### modMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorSerializationEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorSerializationEvents/modMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `ModMonitorEvent` | mod monitor serialization event |  | 0 |
| [`ModMonitorDeserialized`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorSerializationEvents/modMonitorDeserialized.py) | `MonitorDeserialized`, `ModMonitorSerializationEvent` | mod monitor deserialized |  | 0 |
| [`ModMonitorSerialized`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorSerializationEvents/modMonitorSerialized.py) | `MonitorSerialized`, `ModMonitorSerializationEvent` | mod monitor serialized |  | 0 |

### modMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorStateEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorStateEvent.py) | `MonitorStateEvent`, `ModMonitorEvent` | mod monitor state event |  | 0 |
| [`ModMonitorModificationDenied`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorModificationDenied.py) | `MonitorModificationDenied`, `ModMonitorStateEvent` | mod monitor modification denied |  | 2 |
| [`ModMonitorStateChanged`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorStateChanged.py) | `MonitorStateChanged`, `ModMonitorStateEvent` | mod monitor state changed |  | 0 |
| [`ModMonitorActivated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorActivated.py) | `MonitorActivated`, `ModMonitorStateChanged` | mod monitor activated |  | 0 |
| [`ModMonitorConformityChecked`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorConformityChecked.py) | `MonitorConformityChecked`, `ModMonitorStateChanged` | mod monitor conformity checked |  | 0 |
| [`ModMonitorDisabled`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorDisabled.py) | `MonitorDisabled`, `ModMonitorStateChanged` | mod monitor disabled |  | 0 |
| [`ModMonitorLocked`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorLocked.py) | `MonitorLocked`, `ModMonitorStateChanged` | mod monitor locked |  | 0 |
| [`ModMonitorPriorityChanged`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `ModMonitorStateChanged` | mod monitor priority changed |  | 0 |
| [`ModMonitorUnlocked`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStateEvents/modMonitorUnlocked.py) | `MonitorUnlocked`, `ModMonitorStateChanged` | mod monitor unlocked |  | 0 |

### modMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorStorageEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStorageEvents/modMonitorStorageEvent.py) | `MonitorStorageEvent`, `ModMonitorEvent` | mod monitor storage event |  | 0 |
| [`ModMonitorLoaded`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStorageEvents/modMonitorLoaded.py) | `MonitorLoaded`, `ModMonitorStorageEvent` | mod monitor loaded |  | 0 |
| [`ModMonitorRegistered`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStorageEvents/modMonitorRegistered.py) | `MonitorRegistered`, `ModMonitorStorageEvent` | mod monitor registered |  | 0 |
| [`ModMonitorSaved`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStorageEvents/modMonitorSaved.py) | `MonitorSaved`, `ModMonitorStorageEvent` | mod monitor saved |  | 0 |
| [`ModMonitorUnregistered`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorStorageEvents/modMonitorUnregistered.py) | `MonitorUnregistered`, `ModMonitorStorageEvent` | mod monitor unregistered |  | 0 |

### modMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorTagsEvent`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorTagsEvents/modMonitorTagsEvent.py) | `MonitorTagsEvent`, `ModMonitorEvent` | mod monitor tags event |  | 0 |
| [`ModMonitorTagAdded`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorTagsEvents/modMonitorTagAdded.py) | `MonitorTagAdded`, `ModMonitorTagsEvent` | mod monitor tag added |  | 0 |
| [`ModMonitorTagRemoved`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorTagsEvents/modMonitorTagRemoved.py) | `MonitorTagRemoved`, `ModMonitorTagsEvent` | mod monitor tag removed |  | 0 |
| [`ModMonitorTagsUpdated`](../../../classes/events/monitorEvents/modMonitorEvents/modMonitorTagsEvents/modMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `ModMonitorTagsEvent` | mod monitor tags updated |  | 0 |

## Erreurs

### modMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorError.py) | `ModMonitorEvent`, `MonitorError` | mod monitor error |  | 0 |
| [`ModMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `ModMonitorError` | mod monitor attribute not conform | 422 | 2 |
| [`ModMonitorNotConform`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorNotConform.py) | `MonitorNotConform`, `ModMonitorError` | mod monitor not conform | 422 | 3 |

### modMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorAccessError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorAccessErrors/modMonitorAccessError.py) | `MonitorAccessError`, `ModMonitorError` | mod monitor access error | 403 | 2 |
| [`FailedCheckModMonitorChecksum`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorAccessErrors/failedCheckModMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `ModMonitorAccessError` | failed check mod monitor checksum | 500 | 2 |
| [`FailedInspectModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorAccessErrors/failedInspectModMonitor.py) | `FailedInspectMonitor`, `ModMonitorAccessError` | failed inspect mod monitor | 500 | 2 |
| [`InvalidModMonitorChecksum`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorAccessErrors/invalidModMonitorChecksum.py) | `InvalidMonitorChecksum`, `ModMonitorAccessError` | invalid mod monitor checksum | 422 | 3 |
| [`ModMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorAccessErrors/modMonitorAccessDenied.py) | `MonitorAccessDenied`, `ModMonitorAccessError` | mod monitor access denied | 403 | 3 |

### modMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorComparisonError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorComparisonErrors/modMonitorComparisonError.py) | `MonitorComparisonError`, `ModMonitorError` | mod monitor comparison error | 500 | 2 |
| [`FailedCheckModMonitorDiff`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorComparisonErrors/failedCheckModMonitorDiff.py) | `FailedCheckMonitorDiff`, `ModMonitorComparisonError` | failed check mod monitor diff | 500 | 2 |
| [`FailedCheckModMonitorEquality`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorComparisonErrors/failedCheckModMonitorEquality.py) | `FailedCheckMonitorEquality`, `ModMonitorComparisonError` | failed check mod monitor equality | 500 | 2 |
| [`IncompatibleModMonitorComparison`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorComparisonErrors/incompatibleModMonitorComparison.py) | `IncompatibleMonitorComparison`, `ModMonitorComparisonError` | incompatible mod monitor comparison | 422 | 2 |

### modMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/modMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `ModMonitorError` | mod monitor life cycle error | 500 | 2 |
| [`FailedCloneModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/failedCloneModMonitor.py) | `FailedCloneMonitor`, `ModMonitorLifeCycleError` | failed clone mod monitor | 500 | 2 |
| [`FailedCreateModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/failedCreateModMonitor.py) | `FailedCreateMonitor`, `ModMonitorLifeCycleError` | failed create mod monitor | 500 | 2 |
| [`FailedInitializeModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/failedInitializeModMonitor.py) | `FailedInitializeMonitor`, `ModMonitorLifeCycleError` | failed initialize mod monitor | 500 | 2 |
| [`FailedResetModMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/failedResetModMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `ModMonitorLifeCycleError` | failed reset mod monitor time to live | 500 | 2 |
| [`FailedUpdateModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/failedUpdateModMonitor.py) | `FailedUpdateMonitor`, `ModMonitorLifeCycleError` | failed update mod monitor | 500 | 2 |
| [`FailedUpdateModMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/failedUpdateModMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `ModMonitorLifeCycleError` | failed update mod monitor time to live | 500 | 2 |
| [`ModMonitorExpiredError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorLifeCycleErrors/modMonitorExpiredError.py) | `MonitorExpiredError`, `ModMonitorLifeCycleError` | mod monitor expired error | 410 | 2 |

### modMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorMetadataError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorMetadataErrors/modMonitorMetadataError.py) | `MonitorMetadataError`, `ModMonitorError` | mod monitor metadata error | 500 | 2 |
| [`FailedUpdateModMonitorDescription`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorMetadataErrors/failedUpdateModMonitorDescription.py) | `FailedUpdateMonitorDescription`, `ModMonitorMetadataError` | failed update mod monitor description | 500 | 2 |
| [`FailedUpdateModMonitorExtraData`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorMetadataErrors/failedUpdateModMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `ModMonitorMetadataError` | failed update mod monitor extra data | 500 | 2 |
| [`FailedUpdateModMonitorIdentity`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorMetadataErrors/failedUpdateModMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `ModMonitorMetadataError` | failed update mod monitor identity | 500 | 2 |
| [`FailedUpdateModMonitorSourceName`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorMetadataErrors/failedUpdateModMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `ModMonitorMetadataError` | failed update mod monitor source name | 500 | 2 |

### modMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorOperationError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorOperationErrors/modMonitorOperationError.py) | `MonitorOperationError`, `ModMonitorError` | mod monitor operation error |  | 0 |
| [`FailedCheckMods`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorOperationErrors/failedCheckMods.py) | `FailedExecuteMonitorCheck`, `ModMonitorOperationError` | failed check mods | 500 | 2 |
| [`FailedStartModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorOperationErrors/failedStartModMonitor.py) | `FailedStartMonitor`, `ModMonitorOperationError` | failed start mod monitor | 500 | 2 |
| [`FailedStopModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorOperationErrors/failedStopModMonitor.py) | `FailedStopMonitor`, `ModMonitorOperationError` | failed stop mod monitor | 500 | 2 |

### modMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorSerializationError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorSerializationErrors/modMonitorSerializationError.py) | `MonitorSerializationError`, `ModMonitorError` | mod monitor serialization error | 500 | 2 |
| [`FailedDeserializeModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorSerializationErrors/failedDeserializeModMonitor.py) | `FailedDeserializeMonitor`, `ModMonitorSerializationError` | failed deserialize mod monitor | 422 | 2 |
| [`FailedSerializeModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorSerializationErrors/failedSerializeModMonitor.py) | `FailedSerializeMonitor`, `ModMonitorSerializationError` | failed serialize mod monitor | 500 | 2 |

### modMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorStateError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/modMonitorStateError.py) | `MonitorStateError`, `ModMonitorError` | mod monitor state error |  | 0 |
| [`FailedActivateModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/failedActivateModMonitor.py) | `FailedActivateMonitor`, `ModMonitorStateError` | failed activate mod monitor | 500 | 2 |
| [`FailedChangeModMonitorPriority`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/failedChangeModMonitorPriority.py) | `FailedChangeMonitorPriority`, `ModMonitorStateError` | failed change mod monitor priority | 500 | 2 |
| [`FailedChangeModMonitorState`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/failedChangeModMonitorState.py) | `FailedChangeMonitorState`, `ModMonitorStateError` | failed change mod monitor state | 500 | 2 |
| [`FailedCheckModMonitorConformity`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/failedCheckModMonitorConformity.py) | `FailedCheckMonitorConformity`, `ModMonitorStateError` | failed check mod monitor conformity | 500 | 2 |
| [`FailedDisableModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/failedDisableModMonitor.py) | `FailedDisableMonitor`, `ModMonitorStateError` | failed disable mod monitor | 500 | 2 |
| [`FailedLockModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/failedLockModMonitor.py) | `FailedLockMonitor`, `ModMonitorStateError` | failed lock mod monitor | 500 | 2 |
| [`FailedUnlockModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/failedUnlockModMonitor.py) | `FailedUnlockMonitor`, `ModMonitorStateError` | failed unlock mod monitor | 500 | 2 |
| [`ModMonitorActiveError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/modMonitorActiveError.py) | `MonitorActiveError`, `ModMonitorStateError` | mod monitor active error | 409 | 2 |
| [`ModMonitorInactiveError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/modMonitorInactiveError.py) | `MonitorInactiveError`, `ModMonitorStateError` | mod monitor inactive error | 409 | 2 |
| [`ModMonitorLockedError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/modMonitorLockedError.py) | `MonitorLockedError`, `ModMonitorStateError` | mod monitor locked error | 423 | 2 |
| [`ModMonitorPriorityError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/modMonitorPriorityError.py) | `MonitorPriorityError`, `ModMonitorStateError` | mod monitor priority error | 403 | 2 |
| [`ModMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/modMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `ModMonitorStateError` | mod monitor read only error | 403 | 2 |
| [`ModMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStateErrors/modMonitorUnlockedError.py) | `MonitorUnlockedError`, `ModMonitorStateError` | mod monitor unlocked error | 409 | 2 |

### modMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorStorageError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStorageErrors/modMonitorStorageError.py) | `MonitorStorageError`, `ModMonitorError` | mod monitor storage error | 500 | 2 |
| [`FailedLoadModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStorageErrors/failedLoadModMonitor.py) | `FailedLoadMonitor`, `ModMonitorStorageError` | failed load mod monitor | 500 | 2 |
| [`FailedRegisterModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStorageErrors/failedRegisterModMonitor.py) | `FailedRegisterMonitor`, `ModMonitorStorageError` | failed register mod monitor | 500 | 2 |
| [`FailedSaveModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStorageErrors/failedSaveModMonitor.py) | `FailedSaveMonitor`, `ModMonitorStorageError` | failed save mod monitor | 500 | 2 |
| [`FailedUnregisterModMonitor`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorStorageErrors/failedUnregisterModMonitor.py) | `FailedUnregisterMonitor`, `ModMonitorStorageError` | failed unregister mod monitor | 500 | 2 |

### modMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMonitorTagsError`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorTagsErrors/modMonitorTagsError.py) | `MonitorTagsError`, `ModMonitorError` | mod monitor tags error | 500 | 2 |
| [`FailedAddModMonitorTag`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorTagsErrors/failedAddModMonitorTag.py) | `FailedAddMonitorTag`, `ModMonitorTagsError` | failed add mod monitor tag | 500 | 2 |
| [`FailedRemoveModMonitorTag`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorTagsErrors/failedRemoveModMonitorTag.py) | `FailedRemoveMonitorTag`, `ModMonitorTagsError` | failed remove mod monitor tag | 500 | 2 |
| [`FailedUpdateModMonitorTags`](../../../classes/events/errors/monitorErrors/modMonitorErrors/modMonitorTagsErrors/failedUpdateModMonitorTags.py) | `FailedUpdateMonitorTags`, `ModMonitorTagsError` | failed update mod monitor tags | 500 | 2 |
