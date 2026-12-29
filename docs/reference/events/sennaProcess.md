# Référence : events et erreurs, `sennaProcess`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### sennaProcessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessEvent.py) | `ProcessEvent` | senna process event |  | 0 |

### sennaProcessAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessAccessEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessAccessEvents/sennaProcessAccessEvent.py) | `ProcessAccessEvent`, `SennaProcessEvent` | senna process access event |  | 0 |
| [`SennaProcessChecksumVerified`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessAccessEvents/sennaProcessChecksumVerified.py) | `ProcessChecksumVerified`, `SennaProcessAccessEvent` | senna process checksum verified |  | 0 |
| [`SennaProcessInspected`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessAccessEvents/sennaProcessInspected.py) | `ProcessInspected`, `SennaProcessAccessEvent` | senna process inspected |  | 0 |

### sennaProcessComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessComparisonEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessComparisonEvents/sennaProcessComparisonEvent.py) | `ProcessComparisonEvent`, `SennaProcessEvent` | senna process comparison event |  | 0 |
| [`SennaProcessDiffChecked`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessComparisonEvents/sennaProcessDiffChecked.py) | `ProcessDiffChecked`, `SennaProcessComparisonEvent` | senna process diff checked |  | 0 |
| [`SennaProcessEqualityChecked`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessComparisonEvents/sennaProcessEqualityChecked.py) | `ProcessEqualityChecked`, `SennaProcessComparisonEvent` | senna process equality checked |  | 0 |

### sennaProcessLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessLifeCycleEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessLifeCycleEvent.py) | `ProcessLifeCycleEvent`, `SennaProcessEvent` | senna process life cycle event |  | 0 |
| [`SennaProcessCloned`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessCloned.py) | `ProcessCloned`, `SennaProcessLifeCycleEvent` | senna process cloned |  | 0 |
| [`SennaProcessCreated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessCreated.py) | `ProcessCreated`, `SennaProcessLifeCycleEvent` | senna process created |  | 0 |
| [`SennaProcessExpired`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessExpired.py) | `ProcessExpired`, `SennaProcessLifeCycleEvent` | senna process expired |  | 0 |
| [`SennaProcessInitialized`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessInitialized.py) | `ProcessInitialized`, `SennaProcessLifeCycleEvent` | senna process initialized |  | 0 |
| [`SennaProcessRefreshed`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessRefreshed.py) | `ProcessRefreshed`, `SennaProcessLifeCycleEvent` | senna process refreshed |  | 0 |
| [`SennaProcessTimeToLiveUpdated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessTimeToLiveUpdated.py) | `ProcessTimeToLiveUpdated`, `SennaProcessLifeCycleEvent` | senna process time to live updated |  | 0 |
| [`SennaProcessUpdated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessUpdated.py) | `ProcessUpdated`, `SennaProcessLifeCycleEvent` | senna process updated |  | 0 |
| [`SennaProcessTimeToLiveResetted`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessLifeCycleEvents/sennaProcessTimeToLiveResetted.py) | `ProcessTimeToLiveResetted`, `SennaProcessTimeToLiveUpdated` | senna process time to live resetted |  | 0 |

### sennaProcessMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessMetadataEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessMetadataEvents/sennaProcessMetadataEvent.py) | `ProcessMetadataEvent`, `SennaProcessEvent` | senna process metadata event |  | 0 |
| [`SennaProcessDescriptionUpdated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessMetadataEvents/sennaProcessDescriptionUpdated.py) | `ProcessDescriptionUpdated`, `SennaProcessMetadataEvent` | senna process description updated |  | 0 |
| [`SennaProcessExtraDataUpdated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessMetadataEvents/sennaProcessExtraDataUpdated.py) | `ProcessExtraDataUpdated`, `SennaProcessMetadataEvent` | senna process extra data updated |  | 0 |
| [`SennaProcessIdentityUpdated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessMetadataEvents/sennaProcessIdentityUpdated.py) | `ProcessIdentityUpdated`, `SennaProcessMetadataEvent` | senna process identity updated |  | 0 |
| [`SennaProcessSourceNameUpdated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessMetadataEvents/sennaProcessSourceNameUpdated.py) | `ProcessSourceNameUpdated`, `SennaProcessMetadataEvent` | senna process source name updated |  | 0 |

### sennaProcessOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessOperationEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessOperationEvent.py) | `ProcessOperationEvent`, `SennaProcessEvent` | senna process operation event |  | 0 |
| [`SennaProcessCrashed`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessCrashed.py) | `ProcessCrashed`, `SennaProcessOperationEvent` | senna process crashed |  | 0 |
| [`SennaProcessKilled`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessKilled.py) | `ProcessKilled`, `SennaProcessOperationEvent` | senna process killed |  | 0 |
| [`SennaProcessRestarted`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessRestarted.py) | `ProcessRestarted`, `SennaProcessOperationEvent` | senna process restarted |  | 0 |
| [`SennaProcessResumed`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessResumed.py) | `ProcessResumed`, `SennaProcessOperationEvent` | senna process resumed |  | 0 |
| [`SennaProcessStarted`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessStarted.py) | `ProcessStarted`, `SennaProcessOperationEvent` | senna process started |  | 0 |
| [`SennaProcessStopped`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessStopped.py) | `ProcessStopped`, `SennaProcessOperationEvent` | senna process stopped |  | 0 |
| [`SennaProcessSuspended`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessOperationEvents/sennaProcessSuspended.py) | `ProcessSuspended`, `SennaProcessOperationEvent` | senna process suspended |  | 0 |

### sennaProcessSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessSerializationEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessSerializationEvents/sennaProcessSerializationEvent.py) | `ProcessSerializationEvent`, `SennaProcessEvent` | senna process serialization event |  | 0 |
| [`SennaProcessDeserialized`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessSerializationEvents/sennaProcessDeserialized.py) | `ProcessDeserialized`, `SennaProcessSerializationEvent` | senna process deserialized |  | 0 |
| [`SennaProcessSerialized`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessSerializationEvents/sennaProcessSerialized.py) | `ProcessSerialized`, `SennaProcessSerializationEvent` | senna process serialized |  | 0 |

### sennaProcessStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessStateEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessStateEvent.py) | `ProcessStateEvent`, `SennaProcessEvent` | senna process state event |  | 0 |
| [`SennaProcessModificationDenied`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessModificationDenied.py) | `ProcessModificationDenied`, `SennaProcessStateEvent` | senna process modification denied |  | 2 |
| [`SennaProcessStateChanged`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessStateChanged.py) | `ProcessStateChanged`, `SennaProcessStateEvent` | senna process state changed |  | 0 |
| [`SennaProcessActivated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessActivated.py) | `ProcessActivated`, `SennaProcessStateChanged` | senna process activated |  | 0 |
| [`SennaProcessConformityChecked`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessConformityChecked.py) | `ProcessConformityChecked`, `SennaProcessStateChanged` | senna process conformity checked |  | 0 |
| [`SennaProcessDisabled`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessDisabled.py) | `ProcessDisabled`, `SennaProcessStateChanged` | senna process disabled |  | 0 |
| [`SennaProcessLocked`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessLocked.py) | `ProcessLocked`, `SennaProcessStateChanged` | senna process locked |  | 0 |
| [`SennaProcessPriorityChanged`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessPriorityChanged.py) | `ProcessPriorityChanged`, `SennaProcessStateChanged` | senna process priority changed |  | 0 |
| [`SennaProcessUnlocked`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStateEvents/sennaProcessUnlocked.py) | `ProcessUnlocked`, `SennaProcessStateChanged` | senna process unlocked |  | 0 |

### sennaProcessStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessStorageEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStorageEvents/sennaProcessStorageEvent.py) | `ProcessStorageEvent`, `SennaProcessEvent` | senna process storage event |  | 0 |
| [`SennaProcessLoaded`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStorageEvents/sennaProcessLoaded.py) | `ProcessLoaded`, `SennaProcessStorageEvent` | senna process loaded |  | 0 |
| [`SennaProcessRegistered`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStorageEvents/sennaProcessRegistered.py) | `ProcessRegistered`, `SennaProcessStorageEvent` | senna process registered |  | 0 |
| [`SennaProcessSaved`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStorageEvents/sennaProcessSaved.py) | `ProcessSaved`, `SennaProcessStorageEvent` | senna process saved |  | 0 |
| [`SennaProcessUnregistered`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessStorageEvents/sennaProcessUnregistered.py) | `ProcessUnregistered`, `SennaProcessStorageEvent` | senna process unregistered |  | 0 |

### sennaProcessTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessTagsEvent`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessTagsEvents/sennaProcessTagsEvent.py) | `ProcessTagsEvent`, `SennaProcessEvent` | senna process tags event |  | 0 |
| [`SennaProcessTagAdded`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessTagsEvents/sennaProcessTagAdded.py) | `ProcessTagAdded`, `SennaProcessTagsEvent` | senna process tag added |  | 0 |
| [`SennaProcessTagRemoved`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessTagsEvents/sennaProcessTagRemoved.py) | `ProcessTagRemoved`, `SennaProcessTagsEvent` | senna process tag removed |  | 0 |
| [`SennaProcessTagsUpdated`](../../../classes/events/processEvents/sennaProcessEvents/sennaProcessTagsEvents/sennaProcessTagsUpdated.py) | `ProcessTagsUpdated`, `SennaProcessTagsEvent` | senna process tags updated |  | 0 |

## Erreurs

### sennaProcessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessError.py) | `SennaProcessEvent`, `ProcessError` | senna process error |  | 0 |
| [`SennaProcessAttributeNotConform`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessAttributeNotConform.py) | `ProcessAttributeNotConform`, `SennaProcessError` | senna process attribute not conform | 422 | 2 |
| [`SennaProcessNotConform`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessNotConform.py) | `ProcessNotConform`, `SennaProcessError` | senna process not conform | 422 | 3 |

### sennaProcessAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessAccessError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessAccessErrors/sennaProcessAccessError.py) | `ProcessAccessError`, `SennaProcessError` | senna process access error | 403 | 2 |
| [`FailedCheckSennaProcessChecksum`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessAccessErrors/failedCheckSennaProcessChecksum.py) | `FailedCheckProcessChecksum`, `SennaProcessAccessError` | failed check senna process checksum | 500 | 2 |
| [`FailedGetSennaProcessInformations`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessAccessErrors/failedGetSennaProcessInformations.py) | `FailedGetProcessInformations`, `SennaProcessAccessError` | failed get senna process informations | 500 | 2 |
| [`FailedInspectSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessAccessErrors/failedInspectSennaProcess.py) | `FailedInspectProcess`, `SennaProcessAccessError` | failed inspect senna process | 500 | 2 |
| [`InvalidSennaProcessChecksum`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessAccessErrors/invalidSennaProcessChecksum.py) | `InvalidProcessChecksum`, `SennaProcessAccessError` | invalid senna process checksum | 422 | 3 |
| [`SennaProcessAccessDenied`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessAccessErrors/sennaProcessAccessDenied.py) | `ProcessAccessDenied`, `SennaProcessAccessError` | senna process access denied | 403 | 3 |

### sennaProcessComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessComparisonError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessComparisonErrors/sennaProcessComparisonError.py) | `ProcessComparisonError`, `SennaProcessError` | senna process comparison error | 500 | 2 |
| [`FailedCheckSennaProcessDiff`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessComparisonErrors/failedCheckSennaProcessDiff.py) | `FailedCheckProcessDiff`, `SennaProcessComparisonError` | failed check senna process diff | 500 | 2 |
| [`FailedCheckSennaProcessEquality`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessComparisonErrors/failedCheckSennaProcessEquality.py) | `FailedCheckProcessEquality`, `SennaProcessComparisonError` | failed check senna process equality | 500 | 2 |
| [`IncompatibleSennaProcessComparison`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessComparisonErrors/incompatibleSennaProcessComparison.py) | `IncompatibleProcessComparison`, `SennaProcessComparisonError` | incompatible senna process comparison | 422 | 2 |

### sennaProcessLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessLifeCycleError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/sennaProcessLifeCycleError.py) | `ProcessLifeCycleError`, `SennaProcessError` | senna process life cycle error | 500 | 2 |
| [`FailedCloneSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/failedCloneSennaProcess.py) | `FailedCloneProcess`, `SennaProcessLifeCycleError` | failed clone senna process | 500 | 2 |
| [`FailedCreateSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/failedCreateSennaProcess.py) | `FailedCreateProcess`, `SennaProcessLifeCycleError` | failed create senna process | 500 | 2 |
| [`FailedInitializeSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/failedInitializeSennaProcess.py) | `FailedInitializeProcess`, `SennaProcessLifeCycleError` | failed initialize senna process | 500 | 2 |
| [`FailedRefreshSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/failedRefreshSennaProcess.py) | `FailedRefreshProcess`, `SennaProcessLifeCycleError` | failed refresh senna process | 500 | 2 |
| [`FailedResetSennaProcessTimeToLive`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/failedResetSennaProcessTimeToLive.py) | `FailedResetProcessTimeToLive`, `SennaProcessLifeCycleError` | failed reset senna process time to live | 500 | 2 |
| [`FailedUpdateSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/failedUpdateSennaProcess.py) | `FailedUpdateProcess`, `SennaProcessLifeCycleError` | failed update senna process | 500 | 2 |
| [`FailedUpdateSennaProcessTimeToLive`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/failedUpdateSennaProcessTimeToLive.py) | `FailedUpdateProcessTimeToLive`, `SennaProcessLifeCycleError` | failed update senna process time to live | 500 | 2 |
| [`SennaProcessExpiredError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessLifeCycleErrors/sennaProcessExpiredError.py) | `ProcessExpiredError`, `SennaProcessLifeCycleError` | senna process expired error | 410 | 2 |

### sennaProcessMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessMetadataError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessMetadataErrors/sennaProcessMetadataError.py) | `ProcessMetadataError`, `SennaProcessError` | senna process metadata error | 500 | 2 |
| [`FailedUpdateSennaProcessDescription`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessMetadataErrors/failedUpdateSennaProcessDescription.py) | `FailedUpdateProcessDescription`, `SennaProcessMetadataError` | failed update senna process description | 500 | 2 |
| [`FailedUpdateSennaProcessExtraData`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessMetadataErrors/failedUpdateSennaProcessExtraData.py) | `FailedUpdateProcessExtraData`, `SennaProcessMetadataError` | failed update senna process extra data | 500 | 2 |
| [`FailedUpdateSennaProcessIdentity`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessMetadataErrors/failedUpdateSennaProcessIdentity.py) | `FailedUpdateProcessIdentity`, `SennaProcessMetadataError` | failed update senna process identity | 500 | 2 |
| [`FailedUpdateSennaProcessSourceName`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessMetadataErrors/failedUpdateSennaProcessSourceName.py) | `FailedUpdateProcessSourceName`, `SennaProcessMetadataError` | failed update senna process source name | 500 | 2 |

### sennaProcessOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessOperationError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/sennaProcessOperationError.py) | `ProcessOperationError`, `SennaProcessOperationEvent`, `SennaProcessError` | senna process operation error |  | 0 |
| [`FailedKillSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/failedKillSennaProcess.py) | `FailedKillProcess`, `SennaProcessOperationError` | failed kill senna process | 500 | 2 |
| [`FailedRestartSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/failedRestartSennaProcess.py) | `FailedRestartProcess`, `SennaProcessOperationError` | failed restart senna process | 500 | 2 |
| [`FailedResumeSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/failedResumeSennaProcess.py) | `FailedResumeProcess`, `SennaProcessOperationError` | failed resume senna process | 500 | 2 |
| [`FailedStartSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/failedStartSennaProcess.py) | `FailedStartProcess`, `SennaProcessOperationError` | failed start senna process | 500 | 2 |
| [`FailedStopSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/failedStopSennaProcess.py) | `FailedStopProcess`, `SennaProcessOperationError` | failed stop senna process | 500 | 2 |
| [`FailedSuspendSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/failedSuspendSennaProcess.py) | `FailedSuspendProcess`, `SennaProcessOperationError` | failed suspend senna process | 500 | 2 |
| [`FailedWaitSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/failedWaitSennaProcess.py) | `FailedWaitProcess`, `SennaProcessOperationError` | failed wait senna process | 500 | 2 |
| [`InvalidSennaProcessCommand`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/invalidSennaProcessCommand.py) | `InvalidProcessCommand`, `SennaProcessOperationError` | invalid senna process command | 400 | 2 |
| [`SennaProcessAlreadyRunning`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/sennaProcessAlreadyRunning.py) | `ProcessAlreadyRunning`, `SennaProcessOperationError` | senna process already running | 409 | 2 |
| [`SennaProcessNotFound`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/sennaProcessNotFound.py) | `ProcessNotFound`, `SennaProcessOperationError` | senna process not found | 404 | 2 |
| [`SennaProcessProtected`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/sennaProcessProtected.py) | `ProcessProtected`, `SennaProcessOperationError` | senna process protected | 403 | 2 |
| [`SennaProcessRestartLimitReached`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/sennaProcessRestartLimitReached.py) | `ProcessRestartLimitReached`, `SennaProcessOperationError` | senna process restart limit reached | 500 | 3 |
| [`SennaProcessTimeout`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessOperationErrors/sennaProcessTimeout.py) | `ProcessTimeout`, `SennaProcessOperationError` | senna process timeout | 408 | 2 |

### sennaProcessSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessSerializationError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessSerializationErrors/sennaProcessSerializationError.py) | `ProcessSerializationError`, `SennaProcessError` | senna process serialization error | 500 | 2 |
| [`FailedDeserializeSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessSerializationErrors/failedDeserializeSennaProcess.py) | `FailedDeserializeProcess`, `SennaProcessSerializationError` | failed deserialize senna process | 422 | 2 |
| [`FailedSerializeSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessSerializationErrors/failedSerializeSennaProcess.py) | `FailedSerializeProcess`, `SennaProcessSerializationError` | failed serialize senna process | 500 | 2 |

### sennaProcessStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessStateError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/sennaProcessStateError.py) | `ProcessStateError`, `SennaProcessError` | senna process state error |  | 0 |
| [`FailedActivateSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/failedActivateSennaProcess.py) | `FailedActivateProcess`, `SennaProcessStateError` | failed activate senna process | 500 | 2 |
| [`FailedChangeSennaProcessPriority`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/failedChangeSennaProcessPriority.py) | `FailedChangeProcessPriority`, `SennaProcessStateError` | failed change senna process priority | 500 | 2 |
| [`FailedChangeSennaProcessState`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/failedChangeSennaProcessState.py) | `FailedChangeProcessState`, `SennaProcessStateError` | failed change senna process state | 500 | 2 |
| [`FailedCheckSennaProcessConformity`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/failedCheckSennaProcessConformity.py) | `FailedCheckProcessConformity`, `SennaProcessStateError` | failed check senna process conformity | 500 | 2 |
| [`FailedDisableSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/failedDisableSennaProcess.py) | `FailedDisableProcess`, `SennaProcessStateError` | failed disable senna process | 500 | 2 |
| [`FailedLockSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/failedLockSennaProcess.py) | `FailedLockProcess`, `SennaProcessStateError` | failed lock senna process | 500 | 2 |
| [`FailedUnlockSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/failedUnlockSennaProcess.py) | `FailedUnlockProcess`, `SennaProcessStateError` | failed unlock senna process | 500 | 2 |
| [`SennaProcessActiveError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/sennaProcessActiveError.py) | `ProcessActiveError`, `SennaProcessStateError` | senna process active error | 409 | 2 |
| [`SennaProcessInactiveError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/sennaProcessInactiveError.py) | `ProcessInactiveError`, `SennaProcessStateError` | senna process inactive error | 409 | 2 |
| [`SennaProcessLockedError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/sennaProcessLockedError.py) | `ProcessLockedError`, `SennaProcessStateError` | senna process locked error | 423 | 2 |
| [`SennaProcessPriorityError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/sennaProcessPriorityError.py) | `ProcessPriorityError`, `SennaProcessStateError` | senna process priority error | 403 | 2 |
| [`SennaProcessReadOnlyError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/sennaProcessReadOnlyError.py) | `ProcessReadOnlyError`, `SennaProcessStateError` | senna process read only error | 403 | 2 |
| [`SennaProcessUnlockedError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStateErrors/sennaProcessUnlockedError.py) | `ProcessUnlockedError`, `SennaProcessStateError` | senna process unlocked error | 409 | 2 |

### sennaProcessStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessStorageError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStorageErrors/sennaProcessStorageError.py) | `ProcessStorageError`, `SennaProcessError` | senna process storage error | 500 | 2 |
| [`FailedLoadSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStorageErrors/failedLoadSennaProcess.py) | `FailedLoadProcess`, `SennaProcessStorageError` | failed load senna process | 500 | 2 |
| [`FailedRegisterSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStorageErrors/failedRegisterSennaProcess.py) | `FailedRegisterProcess`, `SennaProcessStorageError` | failed register senna process | 500 | 2 |
| [`FailedSaveSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStorageErrors/failedSaveSennaProcess.py) | `FailedSaveProcess`, `SennaProcessStorageError` | failed save senna process | 500 | 2 |
| [`FailedUnregisterSennaProcess`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessStorageErrors/failedUnregisterSennaProcess.py) | `FailedUnregisterProcess`, `SennaProcessStorageError` | failed unregister senna process | 500 | 2 |

### sennaProcessTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaProcessTagsError`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessTagsErrors/sennaProcessTagsError.py) | `ProcessTagsError`, `SennaProcessError` | senna process tags error | 500 | 2 |
| [`FailedAddSennaProcessTag`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessTagsErrors/failedAddSennaProcessTag.py) | `FailedAddProcessTag`, `SennaProcessTagsError` | failed add senna process tag | 500 | 2 |
| [`FailedRemoveSennaProcessTag`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessTagsErrors/failedRemoveSennaProcessTag.py) | `FailedRemoveProcessTag`, `SennaProcessTagsError` | failed remove senna process tag | 500 | 2 |
| [`FailedUpdateSennaProcessTags`](../../../classes/events/errors/processErrors/sennaProcessErrors/sennaProcessTagsErrors/failedUpdateSennaProcessTags.py) | `FailedUpdateProcessTags`, `SennaProcessTagsError` | failed update senna process tags | 500 | 2 |
