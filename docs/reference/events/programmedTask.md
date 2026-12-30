# Référence : events et erreurs, `programmedTask`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### programmedTaskEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskEvent`](../../../classes/events/programmedTaskEvents/programmedTaskEvent.py) | `ClassEvent` | programmed task event |  | 0 |

Attributs ajoutés par `ProgrammedTaskEvent` :

- `targetProgrammedTaskName` : programmedTaskName of the target programmed task (str)
- `targetProgrammedTaskAction` : programmedTaskAction of the target programmed task, name of the action to launch (str)
- `targetProgrammedTaskState` : programmedTaskState of the target programmed task (str: waiting, running, crashed, finished)
- `targetProgrammedTaskNextExecutionDatetimeIsoFormat` : programmedTaskNextExecutionDatetimeIsoFormat of the target programmed task, in UTC (str, "": no more execution)

### programmedTaskAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskAccessEvent`](../../../classes/events/programmedTaskEvents/programmedTaskAccessEvents/programmedTaskAccessEvent.py) | `ClassAccessEvent`, `ProgrammedTaskEvent` | programmed task access event |  | 0 |
| [`ProgrammedTaskChecksumVerified`](../../../classes/events/programmedTaskEvents/programmedTaskAccessEvents/programmedTaskChecksumVerified.py) | `ProgrammedTaskAccessEvent` | programmed task checksum verified |  | 0 |
| [`ProgrammedTaskInspected`](../../../classes/events/programmedTaskEvents/programmedTaskAccessEvents/programmedTaskInspected.py) | `ProgrammedTaskAccessEvent` | programmed task inspected |  | 0 |

Attributs ajoutés par `ProgrammedTaskChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### programmedTaskComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskComparisonEvent`](../../../classes/events/programmedTaskEvents/programmedTaskComparisonEvents/programmedTaskComparisonEvent.py) | `ClassComparisonEvent`, `ProgrammedTaskEvent` | programmed task comparison event |  | 0 |
| [`ProgrammedTaskDiffChecked`](../../../classes/events/programmedTaskEvents/programmedTaskComparisonEvents/programmedTaskDiffChecked.py) | `ProgrammedTaskComparisonEvent` | programmed task diff checked |  | 0 |
| [`ProgrammedTaskEqualityChecked`](../../../classes/events/programmedTaskEvents/programmedTaskComparisonEvents/programmedTaskEqualityChecked.py) | `ProgrammedTaskComparisonEvent` | programmed task equality checked |  | 0 |

Attributs ajoutés par `ProgrammedTaskDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ProgrammedTaskEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### programmedTaskLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskLifeCycleEvent`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ProgrammedTaskEvent` | programmed task life cycle event |  | 0 |
| [`ProgrammedTaskCloned`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskCloned.py) | `ProgrammedTaskLifeCycleEvent` | programmed task cloned |  | 0 |
| [`ProgrammedTaskCreated`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskCreated.py) | `ProgrammedTaskLifeCycleEvent` | programmed task created |  | 0 |
| [`ProgrammedTaskExpired`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskExpired.py) | `ProgrammedTaskLifeCycleEvent` | programmed task expired |  | 0 |
| [`ProgrammedTaskInitialized`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskInitialized.py) | `ProgrammedTaskLifeCycleEvent` | programmed task initialized |  | 0 |
| [`ProgrammedTaskTimeToLiveUpdated`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskTimeToLiveUpdated.py) | `ProgrammedTaskLifeCycleEvent` | programmed task time to live updated |  | 0 |
| [`ProgrammedTaskUpdated`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskUpdated.py) | `ProgrammedTaskLifeCycleEvent` | programmed task updated |  | 0 |
| [`ProgrammedTaskTimeToLiveResetted`](../../../classes/events/programmedTaskEvents/programmedTaskLifeCycleEvents/programmedTaskTimeToLiveResetted.py) | `ProgrammedTaskTimeToLiveUpdated` | programmed task time to live resetted |  | 0 |

Attributs ajoutés par `ProgrammedTaskCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ProgrammedTaskTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### programmedTaskMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMetadataEvent`](../../../classes/events/programmedTaskEvents/programmedTaskMetadataEvents/programmedTaskMetadataEvent.py) | `ClassMetadataEvent`, `ProgrammedTaskEvent` | programmed task metadata event |  | 0 |
| [`ProgrammedTaskDescriptionUpdated`](../../../classes/events/programmedTaskEvents/programmedTaskMetadataEvents/programmedTaskDescriptionUpdated.py) | `ProgrammedTaskMetadataEvent` | programmed task description updated |  | 0 |
| [`ProgrammedTaskExtraDataUpdated`](../../../classes/events/programmedTaskEvents/programmedTaskMetadataEvents/programmedTaskExtraDataUpdated.py) | `ProgrammedTaskMetadataEvent` | programmed task extra data updated |  | 0 |
| [`ProgrammedTaskIdentityUpdated`](../../../classes/events/programmedTaskEvents/programmedTaskMetadataEvents/programmedTaskIdentityUpdated.py) | `ProgrammedTaskMetadataEvent` | programmed task identity updated |  | 0 |
| [`ProgrammedTaskSourceNameUpdated`](../../../classes/events/programmedTaskEvents/programmedTaskMetadataEvents/programmedTaskSourceNameUpdated.py) | `ProgrammedTaskMetadataEvent` | programmed task source name updated |  | 0 |

### programmedTaskOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskOperationEvent`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskOperationEvent.py) | `ProgrammedTaskEvent` | programmed task operation event |  | 0 |
| [`ProgrammedTaskBlocked`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskBlocked.py) | `ProgrammedTaskOperationEvent` | programmed task blocked |  | 0 |
| [`ProgrammedTaskCrashed`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskCrashed.py) | `ProgrammedTaskOperationEvent` | programmed task crashed |  | 0 |
| [`ProgrammedTaskCrashedRepeatedly`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskCrashedRepeatedly.py) | `ProgrammedTaskOperationEvent` | programmed task crashed repeatedly |  | 0 |
| [`ProgrammedTaskExecuted`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskExecuted.py) | `ProgrammedTaskOperationEvent` | programmed task executed |  | 0 |
| [`ProgrammedTaskLate`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskLate.py) | `ProgrammedTaskOperationEvent` | programmed task late |  | 0 |
| [`ProgrammedTaskMissed`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskMissed.py) | `ProgrammedTaskOperationEvent` | programmed task missed |  | 0 |
| [`ProgrammedTaskRecovered`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskRecovered.py) | `ProgrammedTaskOperationEvent` | programmed task recovered |  | 0 |
| [`ProgrammedTaskStarted`](../../../classes/events/programmedTaskEvents/programmedTaskOperationEvents/programmedTaskStarted.py) | `ProgrammedTaskOperationEvent` | programmed task started |  | 0 |

Attributs ajoutés par `ProgrammedTaskOperationEvent` :

- `programmedTaskOperation` : operation performed on the task (str: start, end, skip, search, watch)

Attributs ajoutés par `ProgrammedTaskBlocked` :

- `programmedTaskDuration` : duration since the start of the action, which is still in progress, in seconds (float)

Attributs ajoutés par `ProgrammedTaskCrashed` :

- `programmedTaskErrorName` : name of the class of the error, never its message: it can contain a secret (str, example: "ZeroDivisionError")

Attributs ajoutés par `ProgrammedTaskCrashedRepeatedly` :

- `programmedTaskCrashesCount` : number of executions which have crashed, one after the other (int)

Attributs ajoutés par `ProgrammedTaskExecuted` :

- `programmedTaskDuration` : duration of the action, in seconds (float)

Attributs ajoutés par `ProgrammedTaskLate` :

- `programmedTaskDelay` : duration since the planned hour of the execution, in seconds (float)

Attributs ajoutés par `ProgrammedTaskMissed` :

- `programmedTaskMissedDatetimeIsoFormat` : datetime of the execution which was not done, iso text in UTC (str)

Attributs ajoutés par `ProgrammedTaskRecovered` :

- `programmedTaskProblem` : problem which is ended, see PROGRAMMED\_TASK\_PROBLEMS (str: blocked, late, crashed)

### programmedTaskSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskSerializationEvent`](../../../classes/events/programmedTaskEvents/programmedTaskSerializationEvents/programmedTaskSerializationEvent.py) | `ClassSerializationEvent`, `ProgrammedTaskEvent` | programmed task serialization event |  | 0 |
| [`ProgrammedTaskDeserialized`](../../../classes/events/programmedTaskEvents/programmedTaskSerializationEvents/programmedTaskDeserialized.py) | `ProgrammedTaskSerializationEvent` | programmed task deserialized |  | 0 |
| [`ProgrammedTaskSerialized`](../../../classes/events/programmedTaskEvents/programmedTaskSerializationEvents/programmedTaskSerialized.py) | `ProgrammedTaskSerializationEvent` | programmed task serialized |  | 0 |

### programmedTaskStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskStateEvent`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskStateEvent.py) | `ClassStateEvent`, `ProgrammedTaskEvent` | programmed task state event |  | 0 |
| [`ProgrammedTaskModificationDenied`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskModificationDenied.py) | `ProgrammedTaskStateEvent` | programmed task modification denied |  | 2 |
| [`ProgrammedTaskStateChanged`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskStateChanged.py) | `ProgrammedTaskStateEvent` | programmed task state changed |  | 0 |
| [`ProgrammedTaskActivated`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskActivated.py) | `ProgrammedTaskStateChanged` | programmed task activated |  | 0 |
| [`ProgrammedTaskConformityChecked`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskConformityChecked.py) | `ProgrammedTaskStateChanged` | programmed task conformity checked |  | 0 |
| [`ProgrammedTaskDisabled`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskDisabled.py) | `ProgrammedTaskStateChanged` | programmed task disabled |  | 0 |
| [`ProgrammedTaskLocked`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskLocked.py) | `ProgrammedTaskStateChanged` | programmed task locked |  | 0 |
| [`ProgrammedTaskPriorityChanged`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskPriorityChanged.py) | `ProgrammedTaskStateChanged` | programmed task priority changed |  | 0 |
| [`ProgrammedTaskUnlocked`](../../../classes/events/programmedTaskEvents/programmedTaskStateEvents/programmedTaskUnlocked.py) | `ProgrammedTaskStateChanged` | programmed task unlocked |  | 0 |

### programmedTaskStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskStorageEvent`](../../../classes/events/programmedTaskEvents/programmedTaskStorageEvents/programmedTaskStorageEvent.py) | `ClassStorageEvent`, `ProgrammedTaskEvent` | programmed task storage event |  | 0 |
| [`ProgrammedTaskLoaded`](../../../classes/events/programmedTaskEvents/programmedTaskStorageEvents/programmedTaskLoaded.py) | `ProgrammedTaskStorageEvent` | programmed task loaded |  | 0 |
| [`ProgrammedTaskRegistered`](../../../classes/events/programmedTaskEvents/programmedTaskStorageEvents/programmedTaskRegistered.py) | `ProgrammedTaskStorageEvent` | programmed task registered |  | 0 |
| [`ProgrammedTaskSaved`](../../../classes/events/programmedTaskEvents/programmedTaskStorageEvents/programmedTaskSaved.py) | `ProgrammedTaskStorageEvent` | programmed task saved |  | 0 |
| [`ProgrammedTaskUnregistered`](../../../classes/events/programmedTaskEvents/programmedTaskStorageEvents/programmedTaskUnregistered.py) | `ProgrammedTaskStorageEvent` | programmed task unregistered |  | 0 |

### programmedTaskTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskTagsEvent`](../../../classes/events/programmedTaskEvents/programmedTaskTagsEvents/programmedTaskTagsEvent.py) | `ClassTagsEvent`, `ProgrammedTaskEvent` | programmed task tags event |  | 0 |
| [`ProgrammedTaskTagAdded`](../../../classes/events/programmedTaskEvents/programmedTaskTagsEvents/programmedTaskTagAdded.py) | `ProgrammedTaskTagsEvent` | programmed task tag added |  | 0 |
| [`ProgrammedTaskTagRemoved`](../../../classes/events/programmedTaskEvents/programmedTaskTagsEvents/programmedTaskTagRemoved.py) | `ProgrammedTaskTagsEvent` | programmed task tag removed |  | 0 |
| [`ProgrammedTaskTagsUpdated`](../../../classes/events/programmedTaskEvents/programmedTaskTagsEvents/programmedTaskTagsUpdated.py) | `ProgrammedTaskTagsEvent` | programmed task tags updated |  | 0 |

## Erreurs

### programmedTaskErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskError.py) | `ProgrammedTaskEvent`, `ClassError` | programmed task error |  | 0 |
| [`ProgrammedTaskAttributeNotConform`](../../../classes/events/errors/programmedTaskErrors/programmedTaskAttributeNotConform.py) | `ClassAttributeNotConform`, `ProgrammedTaskError` | programmed task attribute not conform | 422 | 2 |
| [`ProgrammedTaskNotConform`](../../../classes/events/errors/programmedTaskErrors/programmedTaskNotConform.py) | `ClassNotConform`, `ProgrammedTaskError` | programmed task not conform | 422 | 3 |

### programmedTaskAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskAccessError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskAccessErrors/programmedTaskAccessError.py) | `ClassAccessError`, `ProgrammedTaskError` | programmed task access error | 403 | 2 |
| [`FailedCheckProgrammedTaskChecksum`](../../../classes/events/errors/programmedTaskErrors/programmedTaskAccessErrors/failedCheckProgrammedTaskChecksum.py) | `ProgrammedTaskAccessError` | failed check programmed task checksum | 500 | 2 |
| [`FailedInspectProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskAccessErrors/failedInspectProgrammedTask.py) | `ProgrammedTaskAccessError` | failed inspect programmed task | 500 | 2 |
| [`InvalidProgrammedTaskChecksum`](../../../classes/events/errors/programmedTaskErrors/programmedTaskAccessErrors/invalidProgrammedTaskChecksum.py) | `ProgrammedTaskAccessError` | invalid programmed task checksum | 422 | 3 |
| [`ProgrammedTaskAccessDenied`](../../../classes/events/errors/programmedTaskErrors/programmedTaskAccessErrors/programmedTaskAccessDenied.py) | `ProgrammedTaskAccessError` | programmed task access denied | 403 | 3 |

Attributs ajoutés par `InvalidProgrammedTaskChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### programmedTaskComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskComparisonError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskComparisonErrors/programmedTaskComparisonError.py) | `ClassComparisonError`, `ProgrammedTaskError` | programmed task comparison error | 500 | 2 |
| [`FailedCheckProgrammedTaskDiff`](../../../classes/events/errors/programmedTaskErrors/programmedTaskComparisonErrors/failedCheckProgrammedTaskDiff.py) | `ProgrammedTaskComparisonError` | failed check programmed task diff | 500 | 2 |
| [`FailedCheckProgrammedTaskEquality`](../../../classes/events/errors/programmedTaskErrors/programmedTaskComparisonErrors/failedCheckProgrammedTaskEquality.py) | `ProgrammedTaskComparisonError` | failed check programmed task equality | 500 | 2 |
| [`IncompatibleProgrammedTaskComparison`](../../../classes/events/errors/programmedTaskErrors/programmedTaskComparisonErrors/incompatibleProgrammedTaskComparison.py) | `ProgrammedTaskComparisonError` | incompatible programmed task comparison | 422 | 2 |

### programmedTaskLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskLifeCycleError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/programmedTaskLifeCycleError.py) | `ClassLifeCycleError`, `ProgrammedTaskError` | programmed task life cycle error | 500 | 2 |
| [`FailedCloneProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/failedCloneProgrammedTask.py) | `ProgrammedTaskLifeCycleError` | failed clone programmed task | 500 | 2 |
| [`FailedCreateProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/failedCreateProgrammedTask.py) | `ProgrammedTaskLifeCycleError` | failed create programmed task | 500 | 2 |
| [`FailedInitializeProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/failedInitializeProgrammedTask.py) | `ProgrammedTaskLifeCycleError` | failed initialize programmed task | 500 | 2 |
| [`FailedResetProgrammedTaskTimeToLive`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/failedResetProgrammedTaskTimeToLive.py) | `ProgrammedTaskLifeCycleError` | failed reset programmed task time to live | 500 | 2 |
| [`FailedUpdateProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/failedUpdateProgrammedTask.py) | `ProgrammedTaskLifeCycleError` | failed update programmed task | 500 | 2 |
| [`FailedUpdateProgrammedTaskTimeToLive`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/failedUpdateProgrammedTaskTimeToLive.py) | `ProgrammedTaskLifeCycleError` | failed update programmed task time to live | 500 | 2 |
| [`ProgrammedTaskExpiredError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskLifeCycleErrors/programmedTaskExpiredError.py) | `ProgrammedTaskLifeCycleError` | programmed task expired error | 410 | 2 |

### programmedTaskMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskMetadataError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskMetadataErrors/programmedTaskMetadataError.py) | `ClassMetadataError`, `ProgrammedTaskError` | programmed task metadata error | 500 | 2 |
| [`FailedUpdateProgrammedTaskDescription`](../../../classes/events/errors/programmedTaskErrors/programmedTaskMetadataErrors/failedUpdateProgrammedTaskDescription.py) | `ProgrammedTaskMetadataError` | failed update programmed task description | 500 | 2 |
| [`FailedUpdateProgrammedTaskExtraData`](../../../classes/events/errors/programmedTaskErrors/programmedTaskMetadataErrors/failedUpdateProgrammedTaskExtraData.py) | `ProgrammedTaskMetadataError` | failed update programmed task extra data | 500 | 2 |
| [`FailedUpdateProgrammedTaskIdentity`](../../../classes/events/errors/programmedTaskErrors/programmedTaskMetadataErrors/failedUpdateProgrammedTaskIdentity.py) | `ProgrammedTaskMetadataError` | failed update programmed task identity | 500 | 2 |
| [`FailedUpdateProgrammedTaskSourceName`](../../../classes/events/errors/programmedTaskErrors/programmedTaskMetadataErrors/failedUpdateProgrammedTaskSourceName.py) | `ProgrammedTaskMetadataError` | failed update programmed task source name | 500 | 2 |

### programmedTaskOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskOperationError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskOperationErrors/programmedTaskOperationError.py) | `ProgrammedTaskOperationEvent`, `ProgrammedTaskError` | programmed task operation error |  | 0 |
| [`FailedStartProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskOperationErrors/failedStartProgrammedTask.py) | `ProgrammedTaskOperationError` | failed start programmed task | 500 | 2 |
| [`ProgrammedTaskActionNotFound`](../../../classes/events/errors/programmedTaskErrors/programmedTaskOperationErrors/programmedTaskActionNotFound.py) | `ProgrammedTaskOperationError` | programmed task action not found | 404 | 2 |
| [`ProgrammedTaskNotFound`](../../../classes/events/errors/programmedTaskErrors/programmedTaskOperationErrors/programmedTaskNotFound.py) | `ProgrammedTaskOperationError` | programmed task not found | 404 | 2 |

### programmedTaskSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskSerializationError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskSerializationErrors/programmedTaskSerializationError.py) | `ClassSerializationError`, `ProgrammedTaskError` | programmed task serialization error | 500 | 2 |
| [`FailedDeserializeProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskSerializationErrors/failedDeserializeProgrammedTask.py) | `ProgrammedTaskSerializationError` | failed deserialize programmed task | 422 | 2 |
| [`FailedSerializeProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskSerializationErrors/failedSerializeProgrammedTask.py) | `ProgrammedTaskSerializationError` | failed serialize programmed task | 500 | 2 |

### programmedTaskStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskStateError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/programmedTaskStateError.py) | `ClassStateError`, `ProgrammedTaskError` | programmed task state error |  | 0 |
| [`FailedActivateProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/failedActivateProgrammedTask.py) | `ProgrammedTaskStateError` | failed activate programmed task | 500 | 2 |
| [`FailedChangeProgrammedTaskPriority`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/failedChangeProgrammedTaskPriority.py) | `ProgrammedTaskStateError` | failed change programmed task priority | 500 | 2 |
| [`FailedChangeProgrammedTaskState`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/failedChangeProgrammedTaskState.py) | `ProgrammedTaskStateError` | failed change programmed task state | 500 | 2 |
| [`FailedCheckProgrammedTaskConformity`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/failedCheckProgrammedTaskConformity.py) | `ProgrammedTaskStateError` | failed check programmed task conformity | 500 | 2 |
| [`FailedDisableProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/failedDisableProgrammedTask.py) | `ProgrammedTaskStateError` | failed disable programmed task | 500 | 2 |
| [`FailedLockProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/failedLockProgrammedTask.py) | `ProgrammedTaskStateError` | failed lock programmed task | 500 | 2 |
| [`FailedUnlockProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/failedUnlockProgrammedTask.py) | `ProgrammedTaskStateError` | failed unlock programmed task | 500 | 2 |
| [`ProgrammedTaskActiveError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/programmedTaskActiveError.py) | `ProgrammedTaskStateError` | programmed task active error | 409 | 2 |
| [`ProgrammedTaskInactiveError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/programmedTaskInactiveError.py) | `ProgrammedTaskStateError` | programmed task inactive error | 409 | 2 |
| [`ProgrammedTaskLockedError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/programmedTaskLockedError.py) | `ProgrammedTaskStateError` | programmed task locked error | 423 | 2 |
| [`ProgrammedTaskPriorityError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/programmedTaskPriorityError.py) | `ProgrammedTaskStateError` | programmed task priority error | 403 | 2 |
| [`ProgrammedTaskReadOnlyError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/programmedTaskReadOnlyError.py) | `ProgrammedTaskStateError` | programmed task read only error | 403 | 2 |
| [`ProgrammedTaskUnlockedError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStateErrors/programmedTaskUnlockedError.py) | `ProgrammedTaskStateError` | programmed task unlocked error | 409 | 2 |

### programmedTaskStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskStorageError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStorageErrors/programmedTaskStorageError.py) | `ClassStorageError`, `ProgrammedTaskError` | programmed task storage error | 500 | 2 |
| [`FailedLoadProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStorageErrors/failedLoadProgrammedTask.py) | `ProgrammedTaskStorageError` | failed load programmed task | 500 | 2 |
| [`FailedRegisterProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStorageErrors/failedRegisterProgrammedTask.py) | `ProgrammedTaskStorageError` | failed register programmed task | 500 | 2 |
| [`FailedSaveProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStorageErrors/failedSaveProgrammedTask.py) | `ProgrammedTaskStorageError` | failed save programmed task | 500 | 2 |
| [`FailedUnregisterProgrammedTask`](../../../classes/events/errors/programmedTaskErrors/programmedTaskStorageErrors/failedUnregisterProgrammedTask.py) | `ProgrammedTaskStorageError` | failed unregister programmed task | 500 | 2 |

### programmedTaskTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskTagsError`](../../../classes/events/errors/programmedTaskErrors/programmedTaskTagsErrors/programmedTaskTagsError.py) | `ClassTagsError`, `ProgrammedTaskError` | programmed task tags error | 500 | 2 |
| [`FailedAddProgrammedTaskTag`](../../../classes/events/errors/programmedTaskErrors/programmedTaskTagsErrors/failedAddProgrammedTaskTag.py) | `ProgrammedTaskTagsError` | failed add programmed task tag | 500 | 2 |
| [`FailedRemoveProgrammedTaskTag`](../../../classes/events/errors/programmedTaskErrors/programmedTaskTagsErrors/failedRemoveProgrammedTaskTag.py) | `ProgrammedTaskTagsError` | failed remove programmed task tag | 500 | 2 |
| [`FailedUpdateProgrammedTaskTags`](../../../classes/events/errors/programmedTaskErrors/programmedTaskTagsErrors/failedUpdateProgrammedTaskTags.py) | `ProgrammedTaskTagsError` | failed update programmed task tags | 500 | 2 |
