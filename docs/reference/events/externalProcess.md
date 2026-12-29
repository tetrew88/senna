# Référence : events et erreurs, `externalProcess`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### externalProcessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessEvent.py) | `ProcessEvent` | external process event |  | 0 |

### externalProcessAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessAccessEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessAccessEvents/externalProcessAccessEvent.py) | `ProcessAccessEvent`, `ExternalProcessEvent` | external process access event |  | 0 |
| [`ExternalProcessChecksumVerified`](../../../classes/events/processEvents/externalProcessEvents/externalProcessAccessEvents/externalProcessChecksumVerified.py) | `ProcessChecksumVerified`, `ExternalProcessAccessEvent` | external process checksum verified |  | 0 |
| [`ExternalProcessInspected`](../../../classes/events/processEvents/externalProcessEvents/externalProcessAccessEvents/externalProcessInspected.py) | `ProcessInspected`, `ExternalProcessAccessEvent` | external process inspected |  | 0 |

### externalProcessComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessComparisonEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessComparisonEvents/externalProcessComparisonEvent.py) | `ProcessComparisonEvent`, `ExternalProcessEvent` | external process comparison event |  | 0 |
| [`ExternalProcessDiffChecked`](../../../classes/events/processEvents/externalProcessEvents/externalProcessComparisonEvents/externalProcessDiffChecked.py) | `ProcessDiffChecked`, `ExternalProcessComparisonEvent` | external process diff checked |  | 0 |
| [`ExternalProcessEqualityChecked`](../../../classes/events/processEvents/externalProcessEvents/externalProcessComparisonEvents/externalProcessEqualityChecked.py) | `ProcessEqualityChecked`, `ExternalProcessComparisonEvent` | external process equality checked |  | 0 |

### externalProcessLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessLifeCycleEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessLifeCycleEvent.py) | `ProcessLifeCycleEvent`, `ExternalProcessEvent` | external process life cycle event |  | 0 |
| [`ExternalProcessCloned`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessCloned.py) | `ProcessCloned`, `ExternalProcessLifeCycleEvent` | external process cloned |  | 0 |
| [`ExternalProcessCreated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessCreated.py) | `ProcessCreated`, `ExternalProcessLifeCycleEvent` | external process created |  | 0 |
| [`ExternalProcessExpired`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessExpired.py) | `ProcessExpired`, `ExternalProcessLifeCycleEvent` | external process expired |  | 0 |
| [`ExternalProcessInitialized`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessInitialized.py) | `ProcessInitialized`, `ExternalProcessLifeCycleEvent` | external process initialized |  | 0 |
| [`ExternalProcessRefreshed`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessRefreshed.py) | `ProcessRefreshed`, `ExternalProcessLifeCycleEvent` | external process refreshed |  | 0 |
| [`ExternalProcessTimeToLiveUpdated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessTimeToLiveUpdated.py) | `ProcessTimeToLiveUpdated`, `ExternalProcessLifeCycleEvent` | external process time to live updated |  | 0 |
| [`ExternalProcessUpdated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessUpdated.py) | `ProcessUpdated`, `ExternalProcessLifeCycleEvent` | external process updated |  | 0 |
| [`ExternalProcessTimeToLiveResetted`](../../../classes/events/processEvents/externalProcessEvents/externalProcessLifeCycleEvents/externalProcessTimeToLiveResetted.py) | `ProcessTimeToLiveResetted`, `ExternalProcessTimeToLiveUpdated` | external process time to live resetted |  | 0 |

### externalProcessMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessMetadataEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessMetadataEvents/externalProcessMetadataEvent.py) | `ProcessMetadataEvent`, `ExternalProcessEvent` | external process metadata event |  | 0 |
| [`ExternalProcessDescriptionUpdated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessMetadataEvents/externalProcessDescriptionUpdated.py) | `ProcessDescriptionUpdated`, `ExternalProcessMetadataEvent` | external process description updated |  | 0 |
| [`ExternalProcessExtraDataUpdated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessMetadataEvents/externalProcessExtraDataUpdated.py) | `ProcessExtraDataUpdated`, `ExternalProcessMetadataEvent` | external process extra data updated |  | 0 |
| [`ExternalProcessIdentityUpdated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessMetadataEvents/externalProcessIdentityUpdated.py) | `ProcessIdentityUpdated`, `ExternalProcessMetadataEvent` | external process identity updated |  | 0 |
| [`ExternalProcessSourceNameUpdated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessMetadataEvents/externalProcessSourceNameUpdated.py) | `ProcessSourceNameUpdated`, `ExternalProcessMetadataEvent` | external process source name updated |  | 0 |

### externalProcessOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessOperationEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessOperationEvent.py) | `ProcessOperationEvent`, `ExternalProcessEvent` | external process operation event |  | 0 |
| [`ExternalProcessCrashed`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessCrashed.py) | `ProcessCrashed`, `ExternalProcessOperationEvent` | external process crashed |  | 0 |
| [`ExternalProcessKilled`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessKilled.py) | `ProcessKilled`, `ExternalProcessOperationEvent` | external process killed |  | 0 |
| [`ExternalProcessRestarted`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessRestarted.py) | `ProcessRestarted`, `ExternalProcessOperationEvent` | external process restarted |  | 0 |
| [`ExternalProcessResumed`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessResumed.py) | `ProcessResumed`, `ExternalProcessOperationEvent` | external process resumed |  | 0 |
| [`ExternalProcessStarted`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessStarted.py) | `ProcessStarted`, `ExternalProcessOperationEvent` | external process started |  | 0 |
| [`ExternalProcessStopped`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessStopped.py) | `ProcessStopped`, `ExternalProcessOperationEvent` | external process stopped |  | 0 |
| [`ExternalProcessSuspended`](../../../classes/events/processEvents/externalProcessEvents/externalProcessOperationEvents/externalProcessSuspended.py) | `ProcessSuspended`, `ExternalProcessOperationEvent` | external process suspended |  | 0 |

### externalProcessSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessSerializationEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessSerializationEvents/externalProcessSerializationEvent.py) | `ProcessSerializationEvent`, `ExternalProcessEvent` | external process serialization event |  | 0 |
| [`ExternalProcessDeserialized`](../../../classes/events/processEvents/externalProcessEvents/externalProcessSerializationEvents/externalProcessDeserialized.py) | `ProcessDeserialized`, `ExternalProcessSerializationEvent` | external process deserialized |  | 0 |
| [`ExternalProcessSerialized`](../../../classes/events/processEvents/externalProcessEvents/externalProcessSerializationEvents/externalProcessSerialized.py) | `ProcessSerialized`, `ExternalProcessSerializationEvent` | external process serialized |  | 0 |

### externalProcessStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessStateEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessStateEvent.py) | `ProcessStateEvent`, `ExternalProcessEvent` | external process state event |  | 0 |
| [`ExternalProcessModificationDenied`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessModificationDenied.py) | `ProcessModificationDenied`, `ExternalProcessStateEvent` | external process modification denied |  | 2 |
| [`ExternalProcessStateChanged`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessStateChanged.py) | `ProcessStateChanged`, `ExternalProcessStateEvent` | external process state changed |  | 0 |
| [`ExternalProcessActivated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessActivated.py) | `ProcessActivated`, `ExternalProcessStateChanged` | external process activated |  | 0 |
| [`ExternalProcessConformityChecked`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessConformityChecked.py) | `ProcessConformityChecked`, `ExternalProcessStateChanged` | external process conformity checked |  | 0 |
| [`ExternalProcessDisabled`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessDisabled.py) | `ProcessDisabled`, `ExternalProcessStateChanged` | external process disabled |  | 0 |
| [`ExternalProcessLocked`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessLocked.py) | `ProcessLocked`, `ExternalProcessStateChanged` | external process locked |  | 0 |
| [`ExternalProcessPriorityChanged`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessPriorityChanged.py) | `ProcessPriorityChanged`, `ExternalProcessStateChanged` | external process priority changed |  | 0 |
| [`ExternalProcessUnlocked`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStateEvents/externalProcessUnlocked.py) | `ProcessUnlocked`, `ExternalProcessStateChanged` | external process unlocked |  | 0 |

### externalProcessStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessStorageEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStorageEvents/externalProcessStorageEvent.py) | `ProcessStorageEvent`, `ExternalProcessEvent` | external process storage event |  | 0 |
| [`ExternalProcessLoaded`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStorageEvents/externalProcessLoaded.py) | `ProcessLoaded`, `ExternalProcessStorageEvent` | external process loaded |  | 0 |
| [`ExternalProcessRegistered`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStorageEvents/externalProcessRegistered.py) | `ProcessRegistered`, `ExternalProcessStorageEvent` | external process registered |  | 0 |
| [`ExternalProcessSaved`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStorageEvents/externalProcessSaved.py) | `ProcessSaved`, `ExternalProcessStorageEvent` | external process saved |  | 0 |
| [`ExternalProcessUnregistered`](../../../classes/events/processEvents/externalProcessEvents/externalProcessStorageEvents/externalProcessUnregistered.py) | `ProcessUnregistered`, `ExternalProcessStorageEvent` | external process unregistered |  | 0 |

### externalProcessTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessTagsEvent`](../../../classes/events/processEvents/externalProcessEvents/externalProcessTagsEvents/externalProcessTagsEvent.py) | `ProcessTagsEvent`, `ExternalProcessEvent` | external process tags event |  | 0 |
| [`ExternalProcessTagAdded`](../../../classes/events/processEvents/externalProcessEvents/externalProcessTagsEvents/externalProcessTagAdded.py) | `ProcessTagAdded`, `ExternalProcessTagsEvent` | external process tag added |  | 0 |
| [`ExternalProcessTagRemoved`](../../../classes/events/processEvents/externalProcessEvents/externalProcessTagsEvents/externalProcessTagRemoved.py) | `ProcessTagRemoved`, `ExternalProcessTagsEvent` | external process tag removed |  | 0 |
| [`ExternalProcessTagsUpdated`](../../../classes/events/processEvents/externalProcessEvents/externalProcessTagsEvents/externalProcessTagsUpdated.py) | `ProcessTagsUpdated`, `ExternalProcessTagsEvent` | external process tags updated |  | 0 |

## Erreurs

### externalProcessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessError.py) | `ExternalProcessEvent`, `ProcessError` | external process error |  | 0 |
| [`ExternalProcessAttributeNotConform`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessAttributeNotConform.py) | `ProcessAttributeNotConform`, `ExternalProcessError` | external process attribute not conform | 422 | 2 |
| [`ExternalProcessNotConform`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessNotConform.py) | `ProcessNotConform`, `ExternalProcessError` | external process not conform | 422 | 3 |

### externalProcessAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessAccessError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessAccessErrors/externalProcessAccessError.py) | `ProcessAccessError`, `ExternalProcessError` | external process access error | 403 | 2 |
| [`ExternalProcessAccessDenied`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessAccessErrors/externalProcessAccessDenied.py) | `ProcessAccessDenied`, `ExternalProcessAccessError` | external process access denied | 403 | 3 |
| [`FailedCheckExternalProcessChecksum`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessAccessErrors/failedCheckExternalProcessChecksum.py) | `FailedCheckProcessChecksum`, `ExternalProcessAccessError` | failed check external process checksum | 500 | 2 |
| [`FailedGetExternalProcessInformations`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessAccessErrors/failedGetExternalProcessInformations.py) | `FailedGetProcessInformations`, `ExternalProcessAccessError` | failed get external process informations | 500 | 2 |
| [`FailedInspectExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessAccessErrors/failedInspectExternalProcess.py) | `FailedInspectProcess`, `ExternalProcessAccessError` | failed inspect external process | 500 | 2 |
| [`InvalidExternalProcessChecksum`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessAccessErrors/invalidExternalProcessChecksum.py) | `InvalidProcessChecksum`, `ExternalProcessAccessError` | invalid external process checksum | 422 | 3 |

### externalProcessComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessComparisonError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessComparisonErrors/externalProcessComparisonError.py) | `ProcessComparisonError`, `ExternalProcessError` | external process comparison error | 500 | 2 |
| [`FailedCheckExternalProcessDiff`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessComparisonErrors/failedCheckExternalProcessDiff.py) | `FailedCheckProcessDiff`, `ExternalProcessComparisonError` | failed check external process diff | 500 | 2 |
| [`FailedCheckExternalProcessEquality`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessComparisonErrors/failedCheckExternalProcessEquality.py) | `FailedCheckProcessEquality`, `ExternalProcessComparisonError` | failed check external process equality | 500 | 2 |
| [`IncompatibleExternalProcessComparison`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessComparisonErrors/incompatibleExternalProcessComparison.py) | `IncompatibleProcessComparison`, `ExternalProcessComparisonError` | incompatible external process comparison | 422 | 2 |

### externalProcessLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessLifeCycleError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/externalProcessLifeCycleError.py) | `ProcessLifeCycleError`, `ExternalProcessError` | external process life cycle error | 500 | 2 |
| [`ExternalProcessExpiredError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/externalProcessExpiredError.py) | `ProcessExpiredError`, `ExternalProcessLifeCycleError` | external process expired error | 410 | 2 |
| [`FailedCloneExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/failedCloneExternalProcess.py) | `FailedCloneProcess`, `ExternalProcessLifeCycleError` | failed clone external process | 500 | 2 |
| [`FailedCreateExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/failedCreateExternalProcess.py) | `FailedCreateProcess`, `ExternalProcessLifeCycleError` | failed create external process | 500 | 2 |
| [`FailedInitializeExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/failedInitializeExternalProcess.py) | `FailedInitializeProcess`, `ExternalProcessLifeCycleError` | failed initialize external process | 500 | 2 |
| [`FailedRefreshExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/failedRefreshExternalProcess.py) | `FailedRefreshProcess`, `ExternalProcessLifeCycleError` | failed refresh external process | 500 | 2 |
| [`FailedResetExternalProcessTimeToLive`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/failedResetExternalProcessTimeToLive.py) | `FailedResetProcessTimeToLive`, `ExternalProcessLifeCycleError` | failed reset external process time to live | 500 | 2 |
| [`FailedUpdateExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/failedUpdateExternalProcess.py) | `FailedUpdateProcess`, `ExternalProcessLifeCycleError` | failed update external process | 500 | 2 |
| [`FailedUpdateExternalProcessTimeToLive`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessLifeCycleErrors/failedUpdateExternalProcessTimeToLive.py) | `FailedUpdateProcessTimeToLive`, `ExternalProcessLifeCycleError` | failed update external process time to live | 500 | 2 |

### externalProcessMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessMetadataError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessMetadataErrors/externalProcessMetadataError.py) | `ProcessMetadataError`, `ExternalProcessError` | external process metadata error | 500 | 2 |
| [`FailedUpdateExternalProcessDescription`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessMetadataErrors/failedUpdateExternalProcessDescription.py) | `FailedUpdateProcessDescription`, `ExternalProcessMetadataError` | failed update external process description | 500 | 2 |
| [`FailedUpdateExternalProcessExtraData`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessMetadataErrors/failedUpdateExternalProcessExtraData.py) | `FailedUpdateProcessExtraData`, `ExternalProcessMetadataError` | failed update external process extra data | 500 | 2 |
| [`FailedUpdateExternalProcessIdentity`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessMetadataErrors/failedUpdateExternalProcessIdentity.py) | `FailedUpdateProcessIdentity`, `ExternalProcessMetadataError` | failed update external process identity | 500 | 2 |
| [`FailedUpdateExternalProcessSourceName`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessMetadataErrors/failedUpdateExternalProcessSourceName.py) | `FailedUpdateProcessSourceName`, `ExternalProcessMetadataError` | failed update external process source name | 500 | 2 |

### externalProcessOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessOperationError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/externalProcessOperationError.py) | `ProcessOperationError`, `ExternalProcessOperationEvent`, `ExternalProcessError` | external process operation error |  | 0 |
| [`ExternalProcessAlreadyRunning`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/externalProcessAlreadyRunning.py) | `ProcessAlreadyRunning`, `ExternalProcessOperationError` | external process already running | 409 | 2 |
| [`ExternalProcessNotFound`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/externalProcessNotFound.py) | `ProcessNotFound`, `ExternalProcessOperationError` | external process not found | 404 | 2 |
| [`ExternalProcessProtected`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/externalProcessProtected.py) | `ProcessProtected`, `ExternalProcessOperationError` | external process protected | 403 | 2 |
| [`ExternalProcessRestartLimitReached`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/externalProcessRestartLimitReached.py) | `ProcessRestartLimitReached`, `ExternalProcessOperationError` | external process restart limit reached | 500 | 3 |
| [`ExternalProcessTimeout`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/externalProcessTimeout.py) | `ProcessTimeout`, `ExternalProcessOperationError` | external process timeout | 408 | 2 |
| [`FailedKillExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/failedKillExternalProcess.py) | `FailedKillProcess`, `ExternalProcessOperationError` | failed kill external process | 500 | 2 |
| [`FailedRestartExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/failedRestartExternalProcess.py) | `FailedRestartProcess`, `ExternalProcessOperationError` | failed restart external process | 500 | 2 |
| [`FailedResumeExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/failedResumeExternalProcess.py) | `FailedResumeProcess`, `ExternalProcessOperationError` | failed resume external process | 500 | 2 |
| [`FailedStartExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/failedStartExternalProcess.py) | `FailedStartProcess`, `ExternalProcessOperationError` | failed start external process | 500 | 2 |
| [`FailedStopExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/failedStopExternalProcess.py) | `FailedStopProcess`, `ExternalProcessOperationError` | failed stop external process | 500 | 2 |
| [`FailedSuspendExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/failedSuspendExternalProcess.py) | `FailedSuspendProcess`, `ExternalProcessOperationError` | failed suspend external process | 500 | 2 |
| [`FailedWaitExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/failedWaitExternalProcess.py) | `FailedWaitProcess`, `ExternalProcessOperationError` | failed wait external process | 500 | 2 |
| [`InvalidExternalProcessCommand`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessOperationErrors/invalidExternalProcessCommand.py) | `InvalidProcessCommand`, `ExternalProcessOperationError` | invalid external process command | 400 | 2 |

### externalProcessSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessSerializationError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessSerializationErrors/externalProcessSerializationError.py) | `ProcessSerializationError`, `ExternalProcessError` | external process serialization error | 500 | 2 |
| [`FailedDeserializeExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessSerializationErrors/failedDeserializeExternalProcess.py) | `FailedDeserializeProcess`, `ExternalProcessSerializationError` | failed deserialize external process | 422 | 2 |
| [`FailedSerializeExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessSerializationErrors/failedSerializeExternalProcess.py) | `FailedSerializeProcess`, `ExternalProcessSerializationError` | failed serialize external process | 500 | 2 |

### externalProcessStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessStateError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/externalProcessStateError.py) | `ProcessStateError`, `ExternalProcessError` | external process state error |  | 0 |
| [`ExternalProcessActiveError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/externalProcessActiveError.py) | `ProcessActiveError`, `ExternalProcessStateError` | external process active error | 409 | 2 |
| [`ExternalProcessInactiveError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/externalProcessInactiveError.py) | `ProcessInactiveError`, `ExternalProcessStateError` | external process inactive error | 409 | 2 |
| [`ExternalProcessLockedError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/externalProcessLockedError.py) | `ProcessLockedError`, `ExternalProcessStateError` | external process locked error | 423 | 2 |
| [`ExternalProcessPriorityError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/externalProcessPriorityError.py) | `ProcessPriorityError`, `ExternalProcessStateError` | external process priority error | 403 | 2 |
| [`ExternalProcessReadOnlyError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/externalProcessReadOnlyError.py) | `ProcessReadOnlyError`, `ExternalProcessStateError` | external process read only error | 403 | 2 |
| [`ExternalProcessUnlockedError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/externalProcessUnlockedError.py) | `ProcessUnlockedError`, `ExternalProcessStateError` | external process unlocked error | 409 | 2 |
| [`FailedActivateExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/failedActivateExternalProcess.py) | `FailedActivateProcess`, `ExternalProcessStateError` | failed activate external process | 500 | 2 |
| [`FailedChangeExternalProcessPriority`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/failedChangeExternalProcessPriority.py) | `FailedChangeProcessPriority`, `ExternalProcessStateError` | failed change external process priority | 500 | 2 |
| [`FailedChangeExternalProcessState`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/failedChangeExternalProcessState.py) | `FailedChangeProcessState`, `ExternalProcessStateError` | failed change external process state | 500 | 2 |
| [`FailedCheckExternalProcessConformity`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/failedCheckExternalProcessConformity.py) | `FailedCheckProcessConformity`, `ExternalProcessStateError` | failed check external process conformity | 500 | 2 |
| [`FailedDisableExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/failedDisableExternalProcess.py) | `FailedDisableProcess`, `ExternalProcessStateError` | failed disable external process | 500 | 2 |
| [`FailedLockExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/failedLockExternalProcess.py) | `FailedLockProcess`, `ExternalProcessStateError` | failed lock external process | 500 | 2 |
| [`FailedUnlockExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStateErrors/failedUnlockExternalProcess.py) | `FailedUnlockProcess`, `ExternalProcessStateError` | failed unlock external process | 500 | 2 |

### externalProcessStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessStorageError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStorageErrors/externalProcessStorageError.py) | `ProcessStorageError`, `ExternalProcessError` | external process storage error | 500 | 2 |
| [`FailedLoadExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStorageErrors/failedLoadExternalProcess.py) | `FailedLoadProcess`, `ExternalProcessStorageError` | failed load external process | 500 | 2 |
| [`FailedRegisterExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStorageErrors/failedRegisterExternalProcess.py) | `FailedRegisterProcess`, `ExternalProcessStorageError` | failed register external process | 500 | 2 |
| [`FailedSaveExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStorageErrors/failedSaveExternalProcess.py) | `FailedSaveProcess`, `ExternalProcessStorageError` | failed save external process | 500 | 2 |
| [`FailedUnregisterExternalProcess`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessStorageErrors/failedUnregisterExternalProcess.py) | `FailedUnregisterProcess`, `ExternalProcessStorageError` | failed unregister external process | 500 | 2 |

### externalProcessTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalProcessTagsError`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessTagsErrors/externalProcessTagsError.py) | `ProcessTagsError`, `ExternalProcessError` | external process tags error | 500 | 2 |
| [`FailedAddExternalProcessTag`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessTagsErrors/failedAddExternalProcessTag.py) | `FailedAddProcessTag`, `ExternalProcessTagsError` | failed add external process tag | 500 | 2 |
| [`FailedRemoveExternalProcessTag`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessTagsErrors/failedRemoveExternalProcessTag.py) | `FailedRemoveProcessTag`, `ExternalProcessTagsError` | failed remove external process tag | 500 | 2 |
| [`FailedUpdateExternalProcessTags`](../../../classes/events/errors/processErrors/externalProcessErrors/externalProcessTagsErrors/failedUpdateExternalProcessTags.py) | `FailedUpdateProcessTags`, `ExternalProcessTagsError` | failed update external process tags | 500 | 2 |
