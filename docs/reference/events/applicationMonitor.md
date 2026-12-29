# Référence : events et erreurs, `applicationMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### applicationMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorEvent.py) | `ProcessMonitorEvent` | application monitor event |  | 0 |

### applicationMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorAccessEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorAccessEvents/applicationMonitorAccessEvent.py) | `ProcessMonitorAccessEvent`, `ApplicationMonitorEvent` | application monitor access event |  | 0 |
| [`ApplicationMonitorChecksumVerified`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorAccessEvents/applicationMonitorChecksumVerified.py) | `ProcessMonitorChecksumVerified`, `ApplicationMonitorAccessEvent` | application monitor checksum verified |  | 0 |
| [`ApplicationMonitorInspected`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorAccessEvents/applicationMonitorInspected.py) | `ProcessMonitorInspected`, `ApplicationMonitorAccessEvent` | application monitor inspected |  | 0 |

### applicationMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorComparisonEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorComparisonEvents/applicationMonitorComparisonEvent.py) | `ProcessMonitorComparisonEvent`, `ApplicationMonitorEvent` | application monitor comparison event |  | 0 |
| [`ApplicationMonitorDiffChecked`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorComparisonEvents/applicationMonitorDiffChecked.py) | `ProcessMonitorDiffChecked`, `ApplicationMonitorComparisonEvent` | application monitor diff checked |  | 0 |
| [`ApplicationMonitorEqualityChecked`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorComparisonEvents/applicationMonitorEqualityChecked.py) | `ProcessMonitorEqualityChecked`, `ApplicationMonitorComparisonEvent` | application monitor equality checked |  | 0 |

### applicationMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorLifeCycleEvent.py) | `ProcessMonitorLifeCycleEvent`, `ApplicationMonitorEvent` | application monitor life cycle event |  | 0 |
| [`ApplicationMonitorCloned`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorCloned.py) | `ProcessMonitorCloned`, `ApplicationMonitorLifeCycleEvent` | application monitor cloned |  | 0 |
| [`ApplicationMonitorCreated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorCreated.py) | `ProcessMonitorCreated`, `ApplicationMonitorLifeCycleEvent` | application monitor created |  | 0 |
| [`ApplicationMonitorExpired`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorExpired.py) | `ProcessMonitorExpired`, `ApplicationMonitorLifeCycleEvent` | application monitor expired |  | 0 |
| [`ApplicationMonitorInitialized`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorInitialized.py) | `ProcessMonitorInitialized`, `ApplicationMonitorLifeCycleEvent` | application monitor initialized |  | 0 |
| [`ApplicationMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorTimeToLiveUpdated.py) | `ProcessMonitorTimeToLiveUpdated`, `ApplicationMonitorLifeCycleEvent` | application monitor time to live updated |  | 0 |
| [`ApplicationMonitorUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorUpdated.py) | `ProcessMonitorUpdated`, `ApplicationMonitorLifeCycleEvent` | application monitor updated |  | 0 |
| [`ApplicationMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorLifeCycleEvents/applicationMonitorTimeToLiveResetted.py) | `ProcessMonitorTimeToLiveResetted`, `ApplicationMonitorTimeToLiveUpdated` | application monitor time to live resetted |  | 0 |

### applicationMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorMetadataEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorMetadataEvents/applicationMonitorMetadataEvent.py) | `ProcessMonitorMetadataEvent`, `ApplicationMonitorEvent` | application monitor metadata event |  | 0 |
| [`ApplicationMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorMetadataEvents/applicationMonitorDescriptionUpdated.py) | `ProcessMonitorDescriptionUpdated`, `ApplicationMonitorMetadataEvent` | application monitor description updated |  | 0 |
| [`ApplicationMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorMetadataEvents/applicationMonitorExtraDataUpdated.py) | `ProcessMonitorExtraDataUpdated`, `ApplicationMonitorMetadataEvent` | application monitor extra data updated |  | 0 |
| [`ApplicationMonitorIdentityUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorMetadataEvents/applicationMonitorIdentityUpdated.py) | `ProcessMonitorIdentityUpdated`, `ApplicationMonitorMetadataEvent` | application monitor identity updated |  | 0 |
| [`ApplicationMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorMetadataEvents/applicationMonitorSourceNameUpdated.py) | `ProcessMonitorSourceNameUpdated`, `ApplicationMonitorMetadataEvent` | application monitor source name updated |  | 0 |

### applicationMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorOperationEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorOperationEvents/applicationMonitorOperationEvent.py) | `ProcessMonitorOperationEvent`, `ApplicationMonitorEvent` | application monitor operation event |  | 0 |
| [`ApplicationMonitorStarted`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorOperationEvents/applicationMonitorStarted.py) | `ProcessMonitorStarted`, `ApplicationMonitorOperationEvent` | application monitor started |  | 0 |
| [`ApplicationMonitorStopped`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorOperationEvents/applicationMonitorStopped.py) | `ProcessMonitorStopped`, `ApplicationMonitorOperationEvent` | application monitor stopped |  | 0 |

### applicationMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorSerializationEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorSerializationEvents/applicationMonitorSerializationEvent.py) | `ProcessMonitorSerializationEvent`, `ApplicationMonitorEvent` | application monitor serialization event |  | 0 |
| [`ApplicationMonitorDeserialized`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorSerializationEvents/applicationMonitorDeserialized.py) | `ProcessMonitorDeserialized`, `ApplicationMonitorSerializationEvent` | application monitor deserialized |  | 0 |
| [`ApplicationMonitorSerialized`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorSerializationEvents/applicationMonitorSerialized.py) | `ProcessMonitorSerialized`, `ApplicationMonitorSerializationEvent` | application monitor serialized |  | 0 |

### applicationMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorStateEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorStateEvent.py) | `ProcessMonitorStateEvent`, `ApplicationMonitorEvent` | application monitor state event |  | 0 |
| [`ApplicationMonitorModificationDenied`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorModificationDenied.py) | `ProcessMonitorModificationDenied`, `ApplicationMonitorStateEvent` | application monitor modification denied |  | 2 |
| [`ApplicationMonitorStateChanged`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorStateChanged.py) | `ProcessMonitorStateChanged`, `ApplicationMonitorStateEvent` | application monitor state changed |  | 0 |
| [`ApplicationMonitorActivated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorActivated.py) | `ProcessMonitorActivated`, `ApplicationMonitorStateChanged` | application monitor activated |  | 0 |
| [`ApplicationMonitorConformityChecked`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorConformityChecked.py) | `ProcessMonitorConformityChecked`, `ApplicationMonitorStateChanged` | application monitor conformity checked |  | 0 |
| [`ApplicationMonitorDisabled`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorDisabled.py) | `ProcessMonitorDisabled`, `ApplicationMonitorStateChanged` | application monitor disabled |  | 0 |
| [`ApplicationMonitorLocked`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorLocked.py) | `ProcessMonitorLocked`, `ApplicationMonitorStateChanged` | application monitor locked |  | 0 |
| [`ApplicationMonitorPriorityChanged`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorPriorityChanged.py) | `ProcessMonitorPriorityChanged`, `ApplicationMonitorStateChanged` | application monitor priority changed |  | 0 |
| [`ApplicationMonitorUnlocked`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStateEvents/applicationMonitorUnlocked.py) | `ProcessMonitorUnlocked`, `ApplicationMonitorStateChanged` | application monitor unlocked |  | 0 |

### applicationMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorStorageEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStorageEvents/applicationMonitorStorageEvent.py) | `ProcessMonitorStorageEvent`, `ApplicationMonitorEvent` | application monitor storage event |  | 0 |
| [`ApplicationMonitorLoaded`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStorageEvents/applicationMonitorLoaded.py) | `ProcessMonitorLoaded`, `ApplicationMonitorStorageEvent` | application monitor loaded |  | 0 |
| [`ApplicationMonitorRegistered`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStorageEvents/applicationMonitorRegistered.py) | `ProcessMonitorRegistered`, `ApplicationMonitorStorageEvent` | application monitor registered |  | 0 |
| [`ApplicationMonitorSaved`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStorageEvents/applicationMonitorSaved.py) | `ProcessMonitorSaved`, `ApplicationMonitorStorageEvent` | application monitor saved |  | 0 |
| [`ApplicationMonitorUnregistered`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorStorageEvents/applicationMonitorUnregistered.py) | `ProcessMonitorUnregistered`, `ApplicationMonitorStorageEvent` | application monitor unregistered |  | 0 |

### applicationMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorTagsEvent`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorTagsEvents/applicationMonitorTagsEvent.py) | `ProcessMonitorTagsEvent`, `ApplicationMonitorEvent` | application monitor tags event |  | 0 |
| [`ApplicationMonitorTagAdded`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorTagsEvents/applicationMonitorTagAdded.py) | `ProcessMonitorTagAdded`, `ApplicationMonitorTagsEvent` | application monitor tag added |  | 0 |
| [`ApplicationMonitorTagRemoved`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorTagsEvents/applicationMonitorTagRemoved.py) | `ProcessMonitorTagRemoved`, `ApplicationMonitorTagsEvent` | application monitor tag removed |  | 0 |
| [`ApplicationMonitorTagsUpdated`](../../../classes/events/monitorEvents/processMonitorEvents/applicationMonitorEvents/applicationMonitorTagsEvents/applicationMonitorTagsUpdated.py) | `ProcessMonitorTagsUpdated`, `ApplicationMonitorTagsEvent` | application monitor tags updated |  | 0 |

## Erreurs

### applicationMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorError.py) | `ApplicationMonitorEvent`, `ProcessMonitorError` | application monitor error |  | 0 |
| [`ApplicationMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorAttributeNotConform.py) | `ProcessMonitorAttributeNotConform`, `ApplicationMonitorError` | application monitor attribute not conform | 422 | 2 |
| [`ApplicationMonitorNotConform`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorNotConform.py) | `ProcessMonitorNotConform`, `ApplicationMonitorError` | application monitor not conform | 422 | 3 |

### applicationMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorAccessError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorAccessErrors/applicationMonitorAccessError.py) | `ProcessMonitorAccessError`, `ApplicationMonitorError` | application monitor access error | 403 | 2 |
| [`ApplicationMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorAccessErrors/applicationMonitorAccessDenied.py) | `ProcessMonitorAccessDenied`, `ApplicationMonitorAccessError` | application monitor access denied | 403 | 3 |
| [`FailedCheckApplicationMonitorChecksum`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorAccessErrors/failedCheckApplicationMonitorChecksum.py) | `FailedCheckProcessMonitorChecksum`, `ApplicationMonitorAccessError` | failed check application monitor checksum | 500 | 2 |
| [`FailedInspectApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorAccessErrors/failedInspectApplicationMonitor.py) | `FailedInspectProcessMonitor`, `ApplicationMonitorAccessError` | failed inspect application monitor | 500 | 2 |
| [`InvalidApplicationMonitorChecksum`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorAccessErrors/invalidApplicationMonitorChecksum.py) | `InvalidProcessMonitorChecksum`, `ApplicationMonitorAccessError` | invalid application monitor checksum | 422 | 3 |

### applicationMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorComparisonError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorComparisonErrors/applicationMonitorComparisonError.py) | `ProcessMonitorComparisonError`, `ApplicationMonitorError` | application monitor comparison error | 500 | 2 |
| [`FailedCheckApplicationMonitorDiff`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorComparisonErrors/failedCheckApplicationMonitorDiff.py) | `FailedCheckProcessMonitorDiff`, `ApplicationMonitorComparisonError` | failed check application monitor diff | 500 | 2 |
| [`FailedCheckApplicationMonitorEquality`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorComparisonErrors/failedCheckApplicationMonitorEquality.py) | `FailedCheckProcessMonitorEquality`, `ApplicationMonitorComparisonError` | failed check application monitor equality | 500 | 2 |
| [`IncompatibleApplicationMonitorComparison`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorComparisonErrors/incompatibleApplicationMonitorComparison.py) | `IncompatibleProcessMonitorComparison`, `ApplicationMonitorComparisonError` | incompatible application monitor comparison | 422 | 2 |

### applicationMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/applicationMonitorLifeCycleError.py) | `ProcessMonitorLifeCycleError`, `ApplicationMonitorError` | application monitor life cycle error | 500 | 2 |
| [`ApplicationMonitorExpiredError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/applicationMonitorExpiredError.py) | `ProcessMonitorExpiredError`, `ApplicationMonitorLifeCycleError` | application monitor expired error | 410 | 2 |
| [`FailedCloneApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/failedCloneApplicationMonitor.py) | `FailedCloneProcessMonitor`, `ApplicationMonitorLifeCycleError` | failed clone application monitor | 500 | 2 |
| [`FailedCreateApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/failedCreateApplicationMonitor.py) | `FailedCreateProcessMonitor`, `ApplicationMonitorLifeCycleError` | failed create application monitor | 500 | 2 |
| [`FailedInitializeApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/failedInitializeApplicationMonitor.py) | `FailedInitializeProcessMonitor`, `ApplicationMonitorLifeCycleError` | failed initialize application monitor | 500 | 2 |
| [`FailedResetApplicationMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/failedResetApplicationMonitorTimeToLive.py) | `FailedResetProcessMonitorTimeToLive`, `ApplicationMonitorLifeCycleError` | failed reset application monitor time to live | 500 | 2 |
| [`FailedUpdateApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/failedUpdateApplicationMonitor.py) | `FailedUpdateProcessMonitor`, `ApplicationMonitorLifeCycleError` | failed update application monitor | 500 | 2 |
| [`FailedUpdateApplicationMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorLifeCycleErrors/failedUpdateApplicationMonitorTimeToLive.py) | `FailedUpdateProcessMonitorTimeToLive`, `ApplicationMonitorLifeCycleError` | failed update application monitor time to live | 500 | 2 |

### applicationMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorMetadataError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorMetadataErrors/applicationMonitorMetadataError.py) | `ProcessMonitorMetadataError`, `ApplicationMonitorError` | application monitor metadata error | 500 | 2 |
| [`FailedUpdateApplicationMonitorDescription`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorMetadataErrors/failedUpdateApplicationMonitorDescription.py) | `FailedUpdateProcessMonitorDescription`, `ApplicationMonitorMetadataError` | failed update application monitor description | 500 | 2 |
| [`FailedUpdateApplicationMonitorExtraData`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorMetadataErrors/failedUpdateApplicationMonitorExtraData.py) | `FailedUpdateProcessMonitorExtraData`, `ApplicationMonitorMetadataError` | failed update application monitor extra data | 500 | 2 |
| [`FailedUpdateApplicationMonitorIdentity`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorMetadataErrors/failedUpdateApplicationMonitorIdentity.py) | `FailedUpdateProcessMonitorIdentity`, `ApplicationMonitorMetadataError` | failed update application monitor identity | 500 | 2 |
| [`FailedUpdateApplicationMonitorSourceName`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorMetadataErrors/failedUpdateApplicationMonitorSourceName.py) | `FailedUpdateProcessMonitorSourceName`, `ApplicationMonitorMetadataError` | failed update application monitor source name | 500 | 2 |

### applicationMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorOperationError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorOperationErrors/applicationMonitorOperationError.py) | `ProcessMonitorOperationError`, `ApplicationMonitorError` | application monitor operation error |  | 0 |
| [`FailedCheckApplications`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorOperationErrors/failedCheckApplications.py) | `FailedCheckProcesses`, `ApplicationMonitorOperationError` | failed check applications | 500 | 2 |
| [`FailedStartApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorOperationErrors/failedStartApplicationMonitor.py) | `FailedStartProcessMonitor`, `ApplicationMonitorOperationError` | failed start application monitor | 500 | 2 |
| [`FailedStopApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorOperationErrors/failedStopApplicationMonitor.py) | `FailedStopProcessMonitor`, `ApplicationMonitorOperationError` | failed stop application monitor | 500 | 2 |

### applicationMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorSerializationError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorSerializationErrors/applicationMonitorSerializationError.py) | `ProcessMonitorSerializationError`, `ApplicationMonitorError` | application monitor serialization error | 500 | 2 |
| [`FailedDeserializeApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorSerializationErrors/failedDeserializeApplicationMonitor.py) | `FailedDeserializeProcessMonitor`, `ApplicationMonitorSerializationError` | failed deserialize application monitor | 422 | 2 |
| [`FailedSerializeApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorSerializationErrors/failedSerializeApplicationMonitor.py) | `FailedSerializeProcessMonitor`, `ApplicationMonitorSerializationError` | failed serialize application monitor | 500 | 2 |

### applicationMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorStateError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/applicationMonitorStateError.py) | `ProcessMonitorStateError`, `ApplicationMonitorError` | application monitor state error |  | 0 |
| [`ApplicationMonitorActiveError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/applicationMonitorActiveError.py) | `ProcessMonitorActiveError`, `ApplicationMonitorStateError` | application monitor active error | 409 | 2 |
| [`ApplicationMonitorInactiveError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/applicationMonitorInactiveError.py) | `ProcessMonitorInactiveError`, `ApplicationMonitorStateError` | application monitor inactive error | 409 | 2 |
| [`ApplicationMonitorLockedError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/applicationMonitorLockedError.py) | `ProcessMonitorLockedError`, `ApplicationMonitorStateError` | application monitor locked error | 423 | 2 |
| [`ApplicationMonitorPriorityError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/applicationMonitorPriorityError.py) | `ProcessMonitorPriorityError`, `ApplicationMonitorStateError` | application monitor priority error | 403 | 2 |
| [`ApplicationMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/applicationMonitorReadOnlyError.py) | `ProcessMonitorReadOnlyError`, `ApplicationMonitorStateError` | application monitor read only error | 403 | 2 |
| [`ApplicationMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/applicationMonitorUnlockedError.py) | `ProcessMonitorUnlockedError`, `ApplicationMonitorStateError` | application monitor unlocked error | 409 | 2 |
| [`FailedActivateApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/failedActivateApplicationMonitor.py) | `FailedActivateProcessMonitor`, `ApplicationMonitorStateError` | failed activate application monitor | 500 | 2 |
| [`FailedChangeApplicationMonitorPriority`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/failedChangeApplicationMonitorPriority.py) | `FailedChangeProcessMonitorPriority`, `ApplicationMonitorStateError` | failed change application monitor priority | 500 | 2 |
| [`FailedChangeApplicationMonitorState`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/failedChangeApplicationMonitorState.py) | `FailedChangeProcessMonitorState`, `ApplicationMonitorStateError` | failed change application monitor state | 500 | 2 |
| [`FailedCheckApplicationMonitorConformity`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/failedCheckApplicationMonitorConformity.py) | `FailedCheckProcessMonitorConformity`, `ApplicationMonitorStateError` | failed check application monitor conformity | 500 | 2 |
| [`FailedDisableApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/failedDisableApplicationMonitor.py) | `FailedDisableProcessMonitor`, `ApplicationMonitorStateError` | failed disable application monitor | 500 | 2 |
| [`FailedLockApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/failedLockApplicationMonitor.py) | `FailedLockProcessMonitor`, `ApplicationMonitorStateError` | failed lock application monitor | 500 | 2 |
| [`FailedUnlockApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStateErrors/failedUnlockApplicationMonitor.py) | `FailedUnlockProcessMonitor`, `ApplicationMonitorStateError` | failed unlock application monitor | 500 | 2 |

### applicationMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorStorageError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStorageErrors/applicationMonitorStorageError.py) | `ProcessMonitorStorageError`, `ApplicationMonitorError` | application monitor storage error | 500 | 2 |
| [`FailedLoadApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStorageErrors/failedLoadApplicationMonitor.py) | `FailedLoadProcessMonitor`, `ApplicationMonitorStorageError` | failed load application monitor | 500 | 2 |
| [`FailedRegisterApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStorageErrors/failedRegisterApplicationMonitor.py) | `FailedRegisterProcessMonitor`, `ApplicationMonitorStorageError` | failed register application monitor | 500 | 2 |
| [`FailedSaveApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStorageErrors/failedSaveApplicationMonitor.py) | `FailedSaveProcessMonitor`, `ApplicationMonitorStorageError` | failed save application monitor | 500 | 2 |
| [`FailedUnregisterApplicationMonitor`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorStorageErrors/failedUnregisterApplicationMonitor.py) | `FailedUnregisterProcessMonitor`, `ApplicationMonitorStorageError` | failed unregister application monitor | 500 | 2 |

### applicationMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMonitorTagsError`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorTagsErrors/applicationMonitorTagsError.py) | `ProcessMonitorTagsError`, `ApplicationMonitorError` | application monitor tags error | 500 | 2 |
| [`FailedAddApplicationMonitorTag`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorTagsErrors/failedAddApplicationMonitorTag.py) | `FailedAddProcessMonitorTag`, `ApplicationMonitorTagsError` | failed add application monitor tag | 500 | 2 |
| [`FailedRemoveApplicationMonitorTag`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorTagsErrors/failedRemoveApplicationMonitorTag.py) | `FailedRemoveProcessMonitorTag`, `ApplicationMonitorTagsError` | failed remove application monitor tag | 500 | 2 |
| [`FailedUpdateApplicationMonitorTags`](../../../classes/events/errors/monitorErrors/processMonitorErrors/applicationMonitorErrors/applicationMonitorTagsErrors/failedUpdateApplicationMonitorTags.py) | `FailedUpdateProcessMonitorTags`, `ApplicationMonitorTagsError` | failed update application monitor tags | 500 | 2 |
