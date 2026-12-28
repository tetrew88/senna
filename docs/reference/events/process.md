# Référence : events et erreurs, `process`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### processEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessEvent`](../../../classes/events/processEvents/processEvent.py) | `ClassEvent` | process event |  | 0 |

Attributs ajoutés par `ProcessEvent` :

- `targetProcessPid` : processPid of the target process (int(-1: program not started))
- `targetProcessName` : processName of the target process (str)
- `targetProcessStatus` : processStatus of the target process (str("": program not in progress))
- `targetProcessStartDatetimeIsoFormat` : processStartDatetimeIsoFormat of the target process, in UTC (str("": start unknown))

### processAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessAccessEvent`](../../../classes/events/processEvents/processAccessEvents/processAccessEvent.py) | `ClassAccessEvent`, `ProcessEvent` | process access event |  | 0 |
| [`ProcessChecksumVerified`](../../../classes/events/processEvents/processAccessEvents/processChecksumVerified.py) | `ProcessAccessEvent` | process checksum verified |  | 0 |
| [`ProcessInspected`](../../../classes/events/processEvents/processAccessEvents/processInspected.py) | `ProcessAccessEvent` | process inspected |  | 0 |

Attributs ajoutés par `ProcessChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### processComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessComparisonEvent`](../../../classes/events/processEvents/processComparisonEvents/processComparisonEvent.py) | `ClassComparisonEvent`, `ProcessEvent` | process comparison event |  | 0 |
| [`ProcessDiffChecked`](../../../classes/events/processEvents/processComparisonEvents/processDiffChecked.py) | `ProcessComparisonEvent` | process diff checked |  | 0 |
| [`ProcessEqualityChecked`](../../../classes/events/processEvents/processComparisonEvents/processEqualityChecked.py) | `ProcessComparisonEvent` | process equality checked |  | 0 |

Attributs ajoutés par `ProcessDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ProcessEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### processLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessLifeCycleEvent`](../../../classes/events/processEvents/processLifeCycleEvents/processLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ProcessEvent` | process life cycle event |  | 0 |
| [`ProcessCloned`](../../../classes/events/processEvents/processLifeCycleEvents/processCloned.py) | `ProcessLifeCycleEvent` | process cloned |  | 0 |
| [`ProcessCreated`](../../../classes/events/processEvents/processLifeCycleEvents/processCreated.py) | `ProcessLifeCycleEvent` | process created |  | 0 |
| [`ProcessExpired`](../../../classes/events/processEvents/processLifeCycleEvents/processExpired.py) | `ProcessLifeCycleEvent` | process expired |  | 0 |
| [`ProcessInitialized`](../../../classes/events/processEvents/processLifeCycleEvents/processInitialized.py) | `ProcessLifeCycleEvent` | process initialized |  | 0 |
| [`ProcessRefreshed`](../../../classes/events/processEvents/processLifeCycleEvents/processRefreshed.py) | `ProcessLifeCycleEvent` | process refreshed |  | 0 |
| [`ProcessTimeToLiveUpdated`](../../../classes/events/processEvents/processLifeCycleEvents/processTimeToLiveUpdated.py) | `ProcessLifeCycleEvent` | process time to live updated |  | 0 |
| [`ProcessUpdated`](../../../classes/events/processEvents/processLifeCycleEvents/processUpdated.py) | `ProcessLifeCycleEvent` | process updated |  | 0 |
| [`ProcessTimeToLiveResetted`](../../../classes/events/processEvents/processLifeCycleEvents/processTimeToLiveResetted.py) | `ProcessTimeToLiveUpdated` | process time to live resetted |  | 0 |

Attributs ajoutés par `ProcessCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ProcessTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### processMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMetadataEvent`](../../../classes/events/processEvents/processMetadataEvents/processMetadataEvent.py) | `ClassMetadataEvent`, `ProcessEvent` | process metadata event |  | 0 |
| [`ProcessDescriptionUpdated`](../../../classes/events/processEvents/processMetadataEvents/processDescriptionUpdated.py) | `ProcessMetadataEvent` | process description updated |  | 0 |
| [`ProcessExtraDataUpdated`](../../../classes/events/processEvents/processMetadataEvents/processExtraDataUpdated.py) | `ProcessMetadataEvent` | process extra data updated |  | 0 |
| [`ProcessIdentityUpdated`](../../../classes/events/processEvents/processMetadataEvents/processIdentityUpdated.py) | `ProcessMetadataEvent` | process identity updated |  | 0 |
| [`ProcessSourceNameUpdated`](../../../classes/events/processEvents/processMetadataEvents/processSourceNameUpdated.py) | `ProcessMetadataEvent` | process source name updated |  | 0 |

### processOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessOperationEvent`](../../../classes/events/processEvents/processOperationEvents/processOperationEvent.py) | `ProcessEvent` | process operation event |  | 0 |
| [`ProcessCrashed`](../../../classes/events/processEvents/processOperationEvents/processCrashed.py) | `ProcessOperationEvent` | process crashed |  | 0 |
| [`ProcessKilled`](../../../classes/events/processEvents/processOperationEvents/processKilled.py) | `ProcessOperationEvent` | process killed |  | 0 |
| [`ProcessRestarted`](../../../classes/events/processEvents/processOperationEvents/processRestarted.py) | `ProcessOperationEvent` | process restarted |  | 0 |
| [`ProcessResumed`](../../../classes/events/processEvents/processOperationEvents/processResumed.py) | `ProcessOperationEvent` | process resumed |  | 0 |
| [`ProcessStarted`](../../../classes/events/processEvents/processOperationEvents/processStarted.py) | `ProcessOperationEvent` | process started |  | 0 |
| [`ProcessStopped`](../../../classes/events/processEvents/processOperationEvents/processStopped.py) | `ProcessOperationEvent` | process stopped |  | 0 |
| [`ProcessSuspended`](../../../classes/events/processEvents/processOperationEvents/processSuspended.py) | `ProcessOperationEvent` | process suspended |  | 0 |

Attributs ajoutés par `ProcessOperationEvent` :

- `processAction` : process operation performed (str: start, stop, kill, restart, suspend, resume, wait)

Attributs ajoutés par `ProcessCrashed` :

- `exitCode` : code given by the program when it ended, see get\_process\_exit\_code of the ProcessTool (int(0: code unknown))

Attributs ajoutés par `ProcessRestarted` :

- `oldProcessPid` : number of the process before the restart (int(-1: number unknown))

### processSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessSerializationEvent`](../../../classes/events/processEvents/processSerializationEvents/processSerializationEvent.py) | `ClassSerializationEvent`, `ProcessEvent` | process serialization event |  | 0 |
| [`ProcessDeserialized`](../../../classes/events/processEvents/processSerializationEvents/processDeserialized.py) | `ProcessSerializationEvent` | process deserialized |  | 0 |
| [`ProcessSerialized`](../../../classes/events/processEvents/processSerializationEvents/processSerialized.py) | `ProcessSerializationEvent` | process serialized |  | 0 |

### processStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessStateEvent`](../../../classes/events/processEvents/processStateEvents/processStateEvent.py) | `ClassStateEvent`, `ProcessEvent` | process state event |  | 0 |
| [`ProcessModificationDenied`](../../../classes/events/processEvents/processStateEvents/processModificationDenied.py) | `ProcessStateEvent` | process modification denied |  | 2 |
| [`ProcessStateChanged`](../../../classes/events/processEvents/processStateEvents/processStateChanged.py) | `ProcessStateEvent` | process state changed |  | 0 |
| [`ProcessActivated`](../../../classes/events/processEvents/processStateEvents/processActivated.py) | `ProcessStateChanged` | process activated |  | 0 |
| [`ProcessConformityChecked`](../../../classes/events/processEvents/processStateEvents/processConformityChecked.py) | `ProcessStateChanged` | process conformity checked |  | 0 |
| [`ProcessDisabled`](../../../classes/events/processEvents/processStateEvents/processDisabled.py) | `ProcessStateChanged` | process disabled |  | 0 |
| [`ProcessLocked`](../../../classes/events/processEvents/processStateEvents/processLocked.py) | `ProcessStateChanged` | process locked |  | 0 |
| [`ProcessPriorityChanged`](../../../classes/events/processEvents/processStateEvents/processPriorityChanged.py) | `ProcessStateChanged` | process priority changed |  | 0 |
| [`ProcessUnlocked`](../../../classes/events/processEvents/processStateEvents/processUnlocked.py) | `ProcessStateChanged` | process unlocked |  | 0 |

### processStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessStorageEvent`](../../../classes/events/processEvents/processStorageEvents/processStorageEvent.py) | `ClassStorageEvent`, `ProcessEvent` | process storage event |  | 0 |
| [`ProcessLoaded`](../../../classes/events/processEvents/processStorageEvents/processLoaded.py) | `ProcessStorageEvent` | process loaded |  | 0 |
| [`ProcessRegistered`](../../../classes/events/processEvents/processStorageEvents/processRegistered.py) | `ProcessStorageEvent` | process registered |  | 0 |
| [`ProcessSaved`](../../../classes/events/processEvents/processStorageEvents/processSaved.py) | `ProcessStorageEvent` | process saved |  | 0 |
| [`ProcessUnregistered`](../../../classes/events/processEvents/processStorageEvents/processUnregistered.py) | `ProcessStorageEvent` | process unregistered |  | 0 |

### processTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessTagsEvent`](../../../classes/events/processEvents/processTagsEvents/processTagsEvent.py) | `ClassTagsEvent`, `ProcessEvent` | process tags event |  | 0 |
| [`ProcessTagAdded`](../../../classes/events/processEvents/processTagsEvents/processTagAdded.py) | `ProcessTagsEvent` | process tag added |  | 0 |
| [`ProcessTagRemoved`](../../../classes/events/processEvents/processTagsEvents/processTagRemoved.py) | `ProcessTagsEvent` | process tag removed |  | 0 |
| [`ProcessTagsUpdated`](../../../classes/events/processEvents/processTagsEvents/processTagsUpdated.py) | `ProcessTagsEvent` | process tags updated |  | 0 |

## Erreurs

### processErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessError`](../../../classes/events/errors/processErrors/processError.py) | `ProcessEvent`, `ClassError` | process error |  | 0 |
| [`ProcessAttributeNotConform`](../../../classes/events/errors/processErrors/processAttributeNotConform.py) | `ClassAttributeNotConform`, `ProcessError` | process attribute not conform | 422 | 2 |
| [`ProcessNotConform`](../../../classes/events/errors/processErrors/processNotConform.py) | `ClassNotConform`, `ProcessError` | process not conform | 422 | 3 |

### processAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessAccessError`](../../../classes/events/errors/processErrors/processAccessErrors/processAccessError.py) | `ClassAccessError`, `ProcessError` | process access error | 403 | 2 |
| [`FailedCheckProcessChecksum`](../../../classes/events/errors/processErrors/processAccessErrors/failedCheckProcessChecksum.py) | `ProcessAccessError` | failed check process checksum | 500 | 2 |
| [`FailedGetProcessInformations`](../../../classes/events/errors/processErrors/processAccessErrors/failedGetProcessInformations.py) | `ProcessAccessError` | failed get process informations | 500 | 2 |
| [`FailedInspectProcess`](../../../classes/events/errors/processErrors/processAccessErrors/failedInspectProcess.py) | `ProcessAccessError` | failed inspect process | 500 | 2 |
| [`InvalidProcessChecksum`](../../../classes/events/errors/processErrors/processAccessErrors/invalidProcessChecksum.py) | `ProcessAccessError` | invalid process checksum | 422 | 3 |
| [`ProcessAccessDenied`](../../../classes/events/errors/processErrors/processAccessErrors/processAccessDenied.py) | `ProcessAccessError` | process access denied | 403 | 3 |

Attributs ajoutés par `InvalidProcessChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### processComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessComparisonError`](../../../classes/events/errors/processErrors/processComparisonErrors/processComparisonError.py) | `ClassComparisonError`, `ProcessError` | process comparison error | 500 | 2 |
| [`FailedCheckProcessDiff`](../../../classes/events/errors/processErrors/processComparisonErrors/failedCheckProcessDiff.py) | `ProcessComparisonError` | failed check process diff | 500 | 2 |
| [`FailedCheckProcessEquality`](../../../classes/events/errors/processErrors/processComparisonErrors/failedCheckProcessEquality.py) | `ProcessComparisonError` | failed check process equality | 500 | 2 |
| [`IncompatibleProcessComparison`](../../../classes/events/errors/processErrors/processComparisonErrors/incompatibleProcessComparison.py) | `ProcessComparisonError` | incompatible process comparison | 422 | 2 |

### processLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessLifeCycleError`](../../../classes/events/errors/processErrors/processLifeCycleErrors/processLifeCycleError.py) | `ClassLifeCycleError`, `ProcessError` | process life cycle error | 500 | 2 |
| [`FailedCloneProcess`](../../../classes/events/errors/processErrors/processLifeCycleErrors/failedCloneProcess.py) | `ProcessLifeCycleError` | failed clone process | 500 | 2 |
| [`FailedCreateProcess`](../../../classes/events/errors/processErrors/processLifeCycleErrors/failedCreateProcess.py) | `ProcessLifeCycleError` | failed create process | 500 | 2 |
| [`FailedInitializeProcess`](../../../classes/events/errors/processErrors/processLifeCycleErrors/failedInitializeProcess.py) | `ProcessLifeCycleError` | failed initialize process | 500 | 2 |
| [`FailedRefreshProcess`](../../../classes/events/errors/processErrors/processLifeCycleErrors/failedRefreshProcess.py) | `ProcessLifeCycleError` | failed refresh process | 500 | 2 |
| [`FailedResetProcessTimeToLive`](../../../classes/events/errors/processErrors/processLifeCycleErrors/failedResetProcessTimeToLive.py) | `ProcessLifeCycleError` | failed reset process time to live | 500 | 2 |
| [`FailedUpdateProcess`](../../../classes/events/errors/processErrors/processLifeCycleErrors/failedUpdateProcess.py) | `ProcessLifeCycleError` | failed update process | 500 | 2 |
| [`FailedUpdateProcessTimeToLive`](../../../classes/events/errors/processErrors/processLifeCycleErrors/failedUpdateProcessTimeToLive.py) | `ProcessLifeCycleError` | failed update process time to live | 500 | 2 |
| [`ProcessExpiredError`](../../../classes/events/errors/processErrors/processLifeCycleErrors/processExpiredError.py) | `ProcessLifeCycleError` | process expired error | 410 | 2 |

### processMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessMetadataError`](../../../classes/events/errors/processErrors/processMetadataErrors/processMetadataError.py) | `ClassMetadataError`, `ProcessError` | process metadata error | 500 | 2 |
| [`FailedUpdateProcessDescription`](../../../classes/events/errors/processErrors/processMetadataErrors/failedUpdateProcessDescription.py) | `ProcessMetadataError` | failed update process description | 500 | 2 |
| [`FailedUpdateProcessExtraData`](../../../classes/events/errors/processErrors/processMetadataErrors/failedUpdateProcessExtraData.py) | `ProcessMetadataError` | failed update process extra data | 500 | 2 |
| [`FailedUpdateProcessIdentity`](../../../classes/events/errors/processErrors/processMetadataErrors/failedUpdateProcessIdentity.py) | `ProcessMetadataError` | failed update process identity | 500 | 2 |
| [`FailedUpdateProcessSourceName`](../../../classes/events/errors/processErrors/processMetadataErrors/failedUpdateProcessSourceName.py) | `ProcessMetadataError` | failed update process source name | 500 | 2 |

### processOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessOperationError`](../../../classes/events/errors/processErrors/processOperationErrors/processOperationError.py) | `ProcessOperationEvent`, `ProcessError` | process operation error |  | 0 |
| [`FailedKillProcess`](../../../classes/events/errors/processErrors/processOperationErrors/failedKillProcess.py) | `ProcessOperationError` | failed kill process | 500 | 2 |
| [`FailedRestartProcess`](../../../classes/events/errors/processErrors/processOperationErrors/failedRestartProcess.py) | `ProcessOperationError` | failed restart process | 500 | 2 |
| [`FailedResumeProcess`](../../../classes/events/errors/processErrors/processOperationErrors/failedResumeProcess.py) | `ProcessOperationError` | failed resume process | 500 | 2 |
| [`FailedStartProcess`](../../../classes/events/errors/processErrors/processOperationErrors/failedStartProcess.py) | `ProcessOperationError` | failed start process | 500 | 2 |
| [`FailedStopProcess`](../../../classes/events/errors/processErrors/processOperationErrors/failedStopProcess.py) | `ProcessOperationError` | failed stop process | 500 | 2 |
| [`FailedSuspendProcess`](../../../classes/events/errors/processErrors/processOperationErrors/failedSuspendProcess.py) | `ProcessOperationError` | failed suspend process | 500 | 2 |
| [`FailedWaitProcess`](../../../classes/events/errors/processErrors/processOperationErrors/failedWaitProcess.py) | `ProcessOperationError` | failed wait process | 500 | 2 |
| [`InvalidProcessCommand`](../../../classes/events/errors/processErrors/processOperationErrors/invalidProcessCommand.py) | `ProcessOperationError` | invalid process command | 400 | 2 |
| [`ProcessAlreadyRunning`](../../../classes/events/errors/processErrors/processOperationErrors/processAlreadyRunning.py) | `ProcessOperationError` | process already running | 409 | 2 |
| [`ProcessNotFound`](../../../classes/events/errors/processErrors/processOperationErrors/processNotFound.py) | `ProcessOperationError` | process not found | 404 | 2 |
| [`ProcessProtected`](../../../classes/events/errors/processErrors/processOperationErrors/processProtected.py) | `ProcessOperationError` | process protected | 403 | 2 |
| [`ProcessRestartLimitReached`](../../../classes/events/errors/processErrors/processOperationErrors/processRestartLimitReached.py) | `ProcessOperationError` | process restart limit reached | 500 | 3 |
| [`ProcessTimeout`](../../../classes/events/errors/processErrors/processOperationErrors/processTimeout.py) | `ProcessOperationError` | process timeout | 408 | 2 |

Attributs ajoutés par `ProcessRestartLimitReached` :

- `restartCount` : number of restarts done during the period (int)
- `restartPeriod` : duration of the period, in seconds (float)

Attributs ajoutés par `ProcessTimeout` :

- `waitedSeconds` : duration of the wait, in seconds (float)

### processSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessSerializationError`](../../../classes/events/errors/processErrors/processSerializationErrors/processSerializationError.py) | `ClassSerializationError`, `ProcessError` | process serialization error | 500 | 2 |
| [`FailedDeserializeProcess`](../../../classes/events/errors/processErrors/processSerializationErrors/failedDeserializeProcess.py) | `ProcessSerializationError` | failed deserialize process | 422 | 2 |
| [`FailedSerializeProcess`](../../../classes/events/errors/processErrors/processSerializationErrors/failedSerializeProcess.py) | `ProcessSerializationError` | failed serialize process | 500 | 2 |

### processStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessStateError`](../../../classes/events/errors/processErrors/processStateErrors/processStateError.py) | `ClassStateError`, `ProcessError` | process state error |  | 0 |
| [`FailedActivateProcess`](../../../classes/events/errors/processErrors/processStateErrors/failedActivateProcess.py) | `ProcessStateError` | failed activate process | 500 | 2 |
| [`FailedChangeProcessPriority`](../../../classes/events/errors/processErrors/processStateErrors/failedChangeProcessPriority.py) | `ProcessStateError` | failed change process priority | 500 | 2 |
| [`FailedChangeProcessState`](../../../classes/events/errors/processErrors/processStateErrors/failedChangeProcessState.py) | `ProcessStateError` | failed change process state | 500 | 2 |
| [`FailedCheckProcessConformity`](../../../classes/events/errors/processErrors/processStateErrors/failedCheckProcessConformity.py) | `ProcessStateError` | failed check process conformity | 500 | 2 |
| [`FailedDisableProcess`](../../../classes/events/errors/processErrors/processStateErrors/failedDisableProcess.py) | `ProcessStateError` | failed disable process | 500 | 2 |
| [`FailedLockProcess`](../../../classes/events/errors/processErrors/processStateErrors/failedLockProcess.py) | `ProcessStateError` | failed lock process | 500 | 2 |
| [`FailedUnlockProcess`](../../../classes/events/errors/processErrors/processStateErrors/failedUnlockProcess.py) | `ProcessStateError` | failed unlock process | 500 | 2 |
| [`ProcessActiveError`](../../../classes/events/errors/processErrors/processStateErrors/processActiveError.py) | `ProcessStateError` | process active error | 409 | 2 |
| [`ProcessInactiveError`](../../../classes/events/errors/processErrors/processStateErrors/processInactiveError.py) | `ProcessStateError` | process inactive error | 409 | 2 |
| [`ProcessLockedError`](../../../classes/events/errors/processErrors/processStateErrors/processLockedError.py) | `ProcessStateError` | process locked error | 423 | 2 |
| [`ProcessPriorityError`](../../../classes/events/errors/processErrors/processStateErrors/processPriorityError.py) | `ProcessStateError` | process priority error | 403 | 2 |
| [`ProcessReadOnlyError`](../../../classes/events/errors/processErrors/processStateErrors/processReadOnlyError.py) | `ProcessStateError` | process read only error | 403 | 2 |
| [`ProcessUnlockedError`](../../../classes/events/errors/processErrors/processStateErrors/processUnlockedError.py) | `ProcessStateError` | process unlocked error | 409 | 2 |

### processStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessStorageError`](../../../classes/events/errors/processErrors/processStorageErrors/processStorageError.py) | `ClassStorageError`, `ProcessError` | process storage error | 500 | 2 |
| [`FailedLoadProcess`](../../../classes/events/errors/processErrors/processStorageErrors/failedLoadProcess.py) | `ProcessStorageError` | failed load process | 500 | 2 |
| [`FailedRegisterProcess`](../../../classes/events/errors/processErrors/processStorageErrors/failedRegisterProcess.py) | `ProcessStorageError` | failed register process | 500 | 2 |
| [`FailedSaveProcess`](../../../classes/events/errors/processErrors/processStorageErrors/failedSaveProcess.py) | `ProcessStorageError` | failed save process | 500 | 2 |
| [`FailedUnregisterProcess`](../../../classes/events/errors/processErrors/processStorageErrors/failedUnregisterProcess.py) | `ProcessStorageError` | failed unregister process | 500 | 2 |

### processTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessTagsError`](../../../classes/events/errors/processErrors/processTagsErrors/processTagsError.py) | `ClassTagsError`, `ProcessError` | process tags error | 500 | 2 |
| [`FailedAddProcessTag`](../../../classes/events/errors/processErrors/processTagsErrors/failedAddProcessTag.py) | `ProcessTagsError` | failed add process tag | 500 | 2 |
| [`FailedRemoveProcessTag`](../../../classes/events/errors/processErrors/processTagsErrors/failedRemoveProcessTag.py) | `ProcessTagsError` | failed remove process tag | 500 | 2 |
| [`FailedUpdateProcessTags`](../../../classes/events/errors/processErrors/processTagsErrors/failedUpdateProcessTags.py) | `ProcessTagsError` | failed update process tags | 500 | 2 |
