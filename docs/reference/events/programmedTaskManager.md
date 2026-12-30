# Référence : events et erreurs, `programmedTaskManager`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### programmedTaskManagerEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerEvent.py) | `ClassEvent` | programmed task manager event |  | 0 |

Attributs ajoutés par `ProgrammedTaskManagerEvent` :

- `targetProgrammedTaskManagerName` : programmedTaskManagerName of the target programmed task manager (str)
- `targetProgrammedTaskManagerTasksCount` : programmedTasksCount of the target programmed task manager: number of tasks (int)
- `targetProgrammedTaskManagerRunningTasksCount` : runningProgrammedTasksCount of the target programmed task manager: number of tasks whose action is in progress (int)
- `targetProgrammedTaskManagerIsRunning` : programmedTaskManagerIsRunning of the target programmed task manager (bool)

### programmedTaskManagerAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerAccessEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerAccessEvents/programmedTaskManagerAccessEvent.py) | `ClassAccessEvent`, `ProgrammedTaskManagerEvent` | programmed task manager access event |  | 0 |
| [`ProgrammedTaskManagerChecksumVerified`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerAccessEvents/programmedTaskManagerChecksumVerified.py) | `ProgrammedTaskManagerAccessEvent` | programmed task manager checksum verified |  | 0 |
| [`ProgrammedTaskManagerInspected`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerAccessEvents/programmedTaskManagerInspected.py) | `ProgrammedTaskManagerAccessEvent` | programmed task manager inspected |  | 0 |

Attributs ajoutés par `ProgrammedTaskManagerChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### programmedTaskManagerComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerComparisonEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerComparisonEvents/programmedTaskManagerComparisonEvent.py) | `ClassComparisonEvent`, `ProgrammedTaskManagerEvent` | programmed task manager comparison event |  | 0 |
| [`ProgrammedTaskManagerDiffChecked`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerComparisonEvents/programmedTaskManagerDiffChecked.py) | `ProgrammedTaskManagerComparisonEvent` | programmed task manager diff checked |  | 0 |
| [`ProgrammedTaskManagerEqualityChecked`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerComparisonEvents/programmedTaskManagerEqualityChecked.py) | `ProgrammedTaskManagerComparisonEvent` | programmed task manager equality checked |  | 0 |

Attributs ajoutés par `ProgrammedTaskManagerDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ProgrammedTaskManagerEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### programmedTaskManagerLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerLifeCycleEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ProgrammedTaskManagerEvent` | programmed task manager life cycle event |  | 0 |
| [`ProgrammedTaskManagerCloned`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerCloned.py) | `ProgrammedTaskManagerLifeCycleEvent` | programmed task manager cloned |  | 0 |
| [`ProgrammedTaskManagerCreated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerCreated.py) | `ProgrammedTaskManagerLifeCycleEvent` | programmed task manager created |  | 0 |
| [`ProgrammedTaskManagerExpired`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerExpired.py) | `ProgrammedTaskManagerLifeCycleEvent` | programmed task manager expired |  | 0 |
| [`ProgrammedTaskManagerInitialized`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerInitialized.py) | `ProgrammedTaskManagerLifeCycleEvent` | programmed task manager initialized |  | 0 |
| [`ProgrammedTaskManagerTimeToLiveUpdated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerTimeToLiveUpdated.py) | `ProgrammedTaskManagerLifeCycleEvent` | programmed task manager time to live updated |  | 0 |
| [`ProgrammedTaskManagerUpdated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerUpdated.py) | `ProgrammedTaskManagerLifeCycleEvent` | programmed task manager updated |  | 0 |
| [`ProgrammedTaskManagerTimeToLiveResetted`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerLifeCycleEvents/programmedTaskManagerTimeToLiveResetted.py) | `ProgrammedTaskManagerTimeToLiveUpdated` | programmed task manager time to live resetted |  | 0 |

Attributs ajoutés par `ProgrammedTaskManagerCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ProgrammedTaskManagerTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### programmedTaskManagerMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerMetadataEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerMetadataEvents/programmedTaskManagerMetadataEvent.py) | `ClassMetadataEvent`, `ProgrammedTaskManagerEvent` | programmed task manager metadata event |  | 0 |
| [`ProgrammedTaskManagerDescriptionUpdated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerMetadataEvents/programmedTaskManagerDescriptionUpdated.py) | `ProgrammedTaskManagerMetadataEvent` | programmed task manager description updated |  | 0 |
| [`ProgrammedTaskManagerExtraDataUpdated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerMetadataEvents/programmedTaskManagerExtraDataUpdated.py) | `ProgrammedTaskManagerMetadataEvent` | programmed task manager extra data updated |  | 0 |
| [`ProgrammedTaskManagerIdentityUpdated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerMetadataEvents/programmedTaskManagerIdentityUpdated.py) | `ProgrammedTaskManagerMetadataEvent` | programmed task manager identity updated |  | 0 |
| [`ProgrammedTaskManagerSourceNameUpdated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerMetadataEvents/programmedTaskManagerSourceNameUpdated.py) | `ProgrammedTaskManagerMetadataEvent` | programmed task manager source name updated |  | 0 |

### programmedTaskManagerOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerOperationEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerOperationEvents/programmedTaskManagerOperationEvent.py) | `ProgrammedTaskManagerEvent` | programmed task manager operation event |  | 0 |
| [`ProgrammedTaskManagerStarted`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerOperationEvents/programmedTaskManagerStarted.py) | `ProgrammedTaskManagerOperationEvent` | programmed task manager started |  | 0 |
| [`ProgrammedTaskManagerStopped`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerOperationEvents/programmedTaskManagerStopped.py) | `ProgrammedTaskManagerOperationEvent` | programmed task manager stopped |  | 0 |

Attributs ajoutés par `ProgrammedTaskManagerOperationEvent` :

- `programmedTaskManagerOperation` : operation performed on the manager (str: start, stop)

### programmedTaskManagerSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerSerializationEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerSerializationEvents/programmedTaskManagerSerializationEvent.py) | `ClassSerializationEvent`, `ProgrammedTaskManagerEvent` | programmed task manager serialization event |  | 0 |
| [`ProgrammedTaskManagerDeserialized`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerSerializationEvents/programmedTaskManagerDeserialized.py) | `ProgrammedTaskManagerSerializationEvent` | programmed task manager deserialized |  | 0 |
| [`ProgrammedTaskManagerSerialized`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerSerializationEvents/programmedTaskManagerSerialized.py) | `ProgrammedTaskManagerSerializationEvent` | programmed task manager serialized |  | 0 |

### programmedTaskManagerStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerStateEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerStateEvent.py) | `ClassStateEvent`, `ProgrammedTaskManagerEvent` | programmed task manager state event |  | 0 |
| [`ProgrammedTaskManagerModificationDenied`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerModificationDenied.py) | `ProgrammedTaskManagerStateEvent` | programmed task manager modification denied |  | 2 |
| [`ProgrammedTaskManagerStateChanged`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerStateChanged.py) | `ProgrammedTaskManagerStateEvent` | programmed task manager state changed |  | 0 |
| [`ProgrammedTaskManagerActivated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerActivated.py) | `ProgrammedTaskManagerStateChanged` | programmed task manager activated |  | 0 |
| [`ProgrammedTaskManagerConformityChecked`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerConformityChecked.py) | `ProgrammedTaskManagerStateChanged` | programmed task manager conformity checked |  | 0 |
| [`ProgrammedTaskManagerDisabled`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerDisabled.py) | `ProgrammedTaskManagerStateChanged` | programmed task manager disabled |  | 0 |
| [`ProgrammedTaskManagerLocked`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerLocked.py) | `ProgrammedTaskManagerStateChanged` | programmed task manager locked |  | 0 |
| [`ProgrammedTaskManagerPriorityChanged`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerPriorityChanged.py) | `ProgrammedTaskManagerStateChanged` | programmed task manager priority changed |  | 0 |
| [`ProgrammedTaskManagerUnlocked`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStateEvents/programmedTaskManagerUnlocked.py) | `ProgrammedTaskManagerStateChanged` | programmed task manager unlocked |  | 0 |

### programmedTaskManagerStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerStorageEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStorageEvents/programmedTaskManagerStorageEvent.py) | `ClassStorageEvent`, `ProgrammedTaskManagerEvent` | programmed task manager storage event |  | 0 |
| [`ProgrammedTaskManagerLoaded`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStorageEvents/programmedTaskManagerLoaded.py) | `ProgrammedTaskManagerStorageEvent` | programmed task manager loaded |  | 0 |
| [`ProgrammedTaskManagerRegistered`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStorageEvents/programmedTaskManagerRegistered.py) | `ProgrammedTaskManagerStorageEvent` | programmed task manager registered |  | 0 |
| [`ProgrammedTaskManagerSaved`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStorageEvents/programmedTaskManagerSaved.py) | `ProgrammedTaskManagerStorageEvent` | programmed task manager saved |  | 0 |
| [`ProgrammedTaskManagerUnregistered`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerStorageEvents/programmedTaskManagerUnregistered.py) | `ProgrammedTaskManagerStorageEvent` | programmed task manager unregistered |  | 0 |

### programmedTaskManagerTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerTagsEvent`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerTagsEvents/programmedTaskManagerTagsEvent.py) | `ClassTagsEvent`, `ProgrammedTaskManagerEvent` | programmed task manager tags event |  | 0 |
| [`ProgrammedTaskManagerTagAdded`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerTagsEvents/programmedTaskManagerTagAdded.py) | `ProgrammedTaskManagerTagsEvent` | programmed task manager tag added |  | 0 |
| [`ProgrammedTaskManagerTagRemoved`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerTagsEvents/programmedTaskManagerTagRemoved.py) | `ProgrammedTaskManagerTagsEvent` | programmed task manager tag removed |  | 0 |
| [`ProgrammedTaskManagerTagsUpdated`](../../../classes/events/programmedTaskManagerEvents/programmedTaskManagerTagsEvents/programmedTaskManagerTagsUpdated.py) | `ProgrammedTaskManagerTagsEvent` | programmed task manager tags updated |  | 0 |

## Erreurs

### programmedTaskManagerErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerError.py) | `ProgrammedTaskManagerEvent`, `ClassError` | programmed task manager error |  | 0 |
| [`ProgrammedTaskManagerAttributeNotConform`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerAttributeNotConform.py) | `ClassAttributeNotConform`, `ProgrammedTaskManagerError` | programmed task manager attribute not conform | 422 | 2 |
| [`ProgrammedTaskManagerNotConform`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerNotConform.py) | `ClassNotConform`, `ProgrammedTaskManagerError` | programmed task manager not conform | 422 | 3 |

### programmedTaskManagerAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerAccessError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerAccessErrors/programmedTaskManagerAccessError.py) | `ClassAccessError`, `ProgrammedTaskManagerError` | programmed task manager access error | 403 | 2 |
| [`FailedCheckProgrammedTaskManagerChecksum`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerAccessErrors/failedCheckProgrammedTaskManagerChecksum.py) | `ProgrammedTaskManagerAccessError` | failed check programmed task manager checksum | 500 | 2 |
| [`FailedInspectProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerAccessErrors/failedInspectProgrammedTaskManager.py) | `ProgrammedTaskManagerAccessError` | failed inspect programmed task manager | 500 | 2 |
| [`InvalidProgrammedTaskManagerChecksum`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerAccessErrors/invalidProgrammedTaskManagerChecksum.py) | `ProgrammedTaskManagerAccessError` | invalid programmed task manager checksum | 422 | 3 |
| [`ProgrammedTaskManagerAccessDenied`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerAccessErrors/programmedTaskManagerAccessDenied.py) | `ProgrammedTaskManagerAccessError` | programmed task manager access denied | 403 | 3 |

Attributs ajoutés par `InvalidProgrammedTaskManagerChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### programmedTaskManagerComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerComparisonError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerComparisonErrors/programmedTaskManagerComparisonError.py) | `ClassComparisonError`, `ProgrammedTaskManagerError` | programmed task manager comparison error | 500 | 2 |
| [`FailedCheckProgrammedTaskManagerDiff`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerComparisonErrors/failedCheckProgrammedTaskManagerDiff.py) | `ProgrammedTaskManagerComparisonError` | failed check programmed task manager diff | 500 | 2 |
| [`FailedCheckProgrammedTaskManagerEquality`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerComparisonErrors/failedCheckProgrammedTaskManagerEquality.py) | `ProgrammedTaskManagerComparisonError` | failed check programmed task manager equality | 500 | 2 |
| [`IncompatibleProgrammedTaskManagerComparison`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerComparisonErrors/incompatibleProgrammedTaskManagerComparison.py) | `ProgrammedTaskManagerComparisonError` | incompatible programmed task manager comparison | 422 | 2 |

### programmedTaskManagerLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerLifeCycleError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/programmedTaskManagerLifeCycleError.py) | `ClassLifeCycleError`, `ProgrammedTaskManagerError` | programmed task manager life cycle error | 500 | 2 |
| [`FailedCloneProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/failedCloneProgrammedTaskManager.py) | `ProgrammedTaskManagerLifeCycleError` | failed clone programmed task manager | 500 | 2 |
| [`FailedCreateProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/failedCreateProgrammedTaskManager.py) | `ProgrammedTaskManagerLifeCycleError` | failed create programmed task manager | 500 | 2 |
| [`FailedInitializeProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/failedInitializeProgrammedTaskManager.py) | `ProgrammedTaskManagerLifeCycleError` | failed initialize programmed task manager | 500 | 2 |
| [`FailedResetProgrammedTaskManagerTimeToLive`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/failedResetProgrammedTaskManagerTimeToLive.py) | `ProgrammedTaskManagerLifeCycleError` | failed reset programmed task manager time to live | 500 | 2 |
| [`FailedUpdateProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/failedUpdateProgrammedTaskManager.py) | `ProgrammedTaskManagerLifeCycleError` | failed update programmed task manager | 500 | 2 |
| [`FailedUpdateProgrammedTaskManagerTimeToLive`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/failedUpdateProgrammedTaskManagerTimeToLive.py) | `ProgrammedTaskManagerLifeCycleError` | failed update programmed task manager time to live | 500 | 2 |
| [`ProgrammedTaskManagerExpiredError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerLifeCycleErrors/programmedTaskManagerExpiredError.py) | `ProgrammedTaskManagerLifeCycleError` | programmed task manager expired error | 410 | 2 |

### programmedTaskManagerMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerMetadataError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerMetadataErrors/programmedTaskManagerMetadataError.py) | `ClassMetadataError`, `ProgrammedTaskManagerError` | programmed task manager metadata error | 500 | 2 |
| [`FailedUpdateProgrammedTaskManagerDescription`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerMetadataErrors/failedUpdateProgrammedTaskManagerDescription.py) | `ProgrammedTaskManagerMetadataError` | failed update programmed task manager description | 500 | 2 |
| [`FailedUpdateProgrammedTaskManagerExtraData`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerMetadataErrors/failedUpdateProgrammedTaskManagerExtraData.py) | `ProgrammedTaskManagerMetadataError` | failed update programmed task manager extra data | 500 | 2 |
| [`FailedUpdateProgrammedTaskManagerIdentity`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerMetadataErrors/failedUpdateProgrammedTaskManagerIdentity.py) | `ProgrammedTaskManagerMetadataError` | failed update programmed task manager identity | 500 | 2 |
| [`FailedUpdateProgrammedTaskManagerSourceName`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerMetadataErrors/failedUpdateProgrammedTaskManagerSourceName.py) | `ProgrammedTaskManagerMetadataError` | failed update programmed task manager source name | 500 | 2 |

### programmedTaskManagerOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerOperationError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerOperationErrors/programmedTaskManagerOperationError.py) | `ProgrammedTaskManagerOperationEvent`, `ProgrammedTaskManagerError` | programmed task manager operation error |  | 0 |
| [`FailedStartProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerOperationErrors/failedStartProgrammedTaskManager.py) | `ProgrammedTaskManagerOperationError` | failed start programmed task manager | 500 | 2 |
| [`FailedStopProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerOperationErrors/failedStopProgrammedTaskManager.py) | `ProgrammedTaskManagerOperationError` | failed stop programmed task manager | 500 | 2 |

### programmedTaskManagerSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerSerializationError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerSerializationErrors/programmedTaskManagerSerializationError.py) | `ClassSerializationError`, `ProgrammedTaskManagerError` | programmed task manager serialization error | 500 | 2 |
| [`FailedDeserializeProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerSerializationErrors/failedDeserializeProgrammedTaskManager.py) | `ProgrammedTaskManagerSerializationError` | failed deserialize programmed task manager | 422 | 2 |
| [`FailedSerializeProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerSerializationErrors/failedSerializeProgrammedTaskManager.py) | `ProgrammedTaskManagerSerializationError` | failed serialize programmed task manager | 500 | 2 |

### programmedTaskManagerStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerStateError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/programmedTaskManagerStateError.py) | `ClassStateError`, `ProgrammedTaskManagerError` | programmed task manager state error |  | 0 |
| [`FailedActivateProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/failedActivateProgrammedTaskManager.py) | `ProgrammedTaskManagerStateError` | failed activate programmed task manager | 500 | 2 |
| [`FailedChangeProgrammedTaskManagerPriority`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/failedChangeProgrammedTaskManagerPriority.py) | `ProgrammedTaskManagerStateError` | failed change programmed task manager priority | 500 | 2 |
| [`FailedChangeProgrammedTaskManagerState`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/failedChangeProgrammedTaskManagerState.py) | `ProgrammedTaskManagerStateError` | failed change programmed task manager state | 500 | 2 |
| [`FailedCheckProgrammedTaskManagerConformity`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/failedCheckProgrammedTaskManagerConformity.py) | `ProgrammedTaskManagerStateError` | failed check programmed task manager conformity | 500 | 2 |
| [`FailedDisableProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/failedDisableProgrammedTaskManager.py) | `ProgrammedTaskManagerStateError` | failed disable programmed task manager | 500 | 2 |
| [`FailedLockProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/failedLockProgrammedTaskManager.py) | `ProgrammedTaskManagerStateError` | failed lock programmed task manager | 500 | 2 |
| [`FailedUnlockProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/failedUnlockProgrammedTaskManager.py) | `ProgrammedTaskManagerStateError` | failed unlock programmed task manager | 500 | 2 |
| [`ProgrammedTaskManagerActiveError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/programmedTaskManagerActiveError.py) | `ProgrammedTaskManagerStateError` | programmed task manager active error | 409 | 2 |
| [`ProgrammedTaskManagerInactiveError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/programmedTaskManagerInactiveError.py) | `ProgrammedTaskManagerStateError` | programmed task manager inactive error | 409 | 2 |
| [`ProgrammedTaskManagerLockedError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/programmedTaskManagerLockedError.py) | `ProgrammedTaskManagerStateError` | programmed task manager locked error | 423 | 2 |
| [`ProgrammedTaskManagerPriorityError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/programmedTaskManagerPriorityError.py) | `ProgrammedTaskManagerStateError` | programmed task manager priority error | 403 | 2 |
| [`ProgrammedTaskManagerReadOnlyError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/programmedTaskManagerReadOnlyError.py) | `ProgrammedTaskManagerStateError` | programmed task manager read only error | 403 | 2 |
| [`ProgrammedTaskManagerUnlockedError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStateErrors/programmedTaskManagerUnlockedError.py) | `ProgrammedTaskManagerStateError` | programmed task manager unlocked error | 409 | 2 |

### programmedTaskManagerStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerStorageError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStorageErrors/programmedTaskManagerStorageError.py) | `ClassStorageError`, `ProgrammedTaskManagerError` | programmed task manager storage error | 500 | 2 |
| [`FailedLoadProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStorageErrors/failedLoadProgrammedTaskManager.py) | `ProgrammedTaskManagerStorageError` | failed load programmed task manager | 500 | 2 |
| [`FailedRegisterProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStorageErrors/failedRegisterProgrammedTaskManager.py) | `ProgrammedTaskManagerStorageError` | failed register programmed task manager | 500 | 2 |
| [`FailedSaveProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStorageErrors/failedSaveProgrammedTaskManager.py) | `ProgrammedTaskManagerStorageError` | failed save programmed task manager | 500 | 2 |
| [`FailedUnregisterProgrammedTaskManager`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerStorageErrors/failedUnregisterProgrammedTaskManager.py) | `ProgrammedTaskManagerStorageError` | failed unregister programmed task manager | 500 | 2 |

### programmedTaskManagerTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProgrammedTaskManagerTagsError`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerTagsErrors/programmedTaskManagerTagsError.py) | `ClassTagsError`, `ProgrammedTaskManagerError` | programmed task manager tags error | 500 | 2 |
| [`FailedAddProgrammedTaskManagerTag`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerTagsErrors/failedAddProgrammedTaskManagerTag.py) | `ProgrammedTaskManagerTagsError` | failed add programmed task manager tag | 500 | 2 |
| [`FailedRemoveProgrammedTaskManagerTag`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerTagsErrors/failedRemoveProgrammedTaskManagerTag.py) | `ProgrammedTaskManagerTagsError` | failed remove programmed task manager tag | 500 | 2 |
| [`FailedUpdateProgrammedTaskManagerTags`](../../../classes/events/errors/programmedTaskManagerErrors/programmedTaskManagerTagsErrors/failedUpdateProgrammedTaskManagerTags.py) | `ProgrammedTaskManagerTagsError` | failed update programmed task manager tags | 500 | 2 |
