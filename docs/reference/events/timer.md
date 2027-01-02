# Référence : events et erreurs, `timer`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### timerEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerEvent`](../../../classes/events/timerEvents/timerEvent.py) | `ClassEvent` | timer event |  | 0 |

Attributs ajoutés par `TimerEvent` :

- `targetTimerName` : timerName of the target timer (str)
- `targetTimerState` : timerState of the target timer (str: ready, running, paused, finished)

### timerAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerAccessEvent`](../../../classes/events/timerEvents/timerAccessEvents/timerAccessEvent.py) | `ClassAccessEvent`, `TimerEvent` | timer access event |  | 0 |
| [`TimerChecksumVerified`](../../../classes/events/timerEvents/timerAccessEvents/timerChecksumVerified.py) | `TimerAccessEvent` | timer checksum verified |  | 0 |
| [`TimerInspected`](../../../classes/events/timerEvents/timerAccessEvents/timerInspected.py) | `TimerAccessEvent` | timer inspected |  | 0 |

Attributs ajoutés par `TimerChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### timerComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerComparisonEvent`](../../../classes/events/timerEvents/timerComparisonEvents/timerComparisonEvent.py) | `ClassComparisonEvent`, `TimerEvent` | timer comparison event |  | 0 |
| [`TimerDiffChecked`](../../../classes/events/timerEvents/timerComparisonEvents/timerDiffChecked.py) | `TimerComparisonEvent` | timer diff checked |  | 0 |
| [`TimerEqualityChecked`](../../../classes/events/timerEvents/timerComparisonEvents/timerEqualityChecked.py) | `TimerComparisonEvent` | timer equality checked |  | 0 |

Attributs ajoutés par `TimerDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `TimerEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### timerLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerLifeCycleEvent`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerLifeCycleEvent.py) | `ClassLifeCycleEvent`, `TimerEvent` | timer life cycle event |  | 0 |
| [`TimerCloned`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerCloned.py) | `TimerLifeCycleEvent` | timer cloned |  | 0 |
| [`TimerCreated`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerCreated.py) | `TimerLifeCycleEvent` | timer created |  | 0 |
| [`TimerExpired`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerExpired.py) | `TimerLifeCycleEvent` | timer expired |  | 0 |
| [`TimerInitialized`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerInitialized.py) | `TimerLifeCycleEvent` | timer initialized |  | 0 |
| [`TimerTimeToLiveUpdated`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerTimeToLiveUpdated.py) | `TimerLifeCycleEvent` | timer time to live updated |  | 0 |
| [`TimerUpdated`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerUpdated.py) | `TimerLifeCycleEvent` | timer updated |  | 0 |
| [`TimerTimeToLiveResetted`](../../../classes/events/timerEvents/timerLifeCycleEvents/timerTimeToLiveResetted.py) | `TimerTimeToLiveUpdated` | timer time to live resetted |  | 0 |

Attributs ajoutés par `TimerCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `TimerTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### timerMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerMetadataEvent`](../../../classes/events/timerEvents/timerMetadataEvents/timerMetadataEvent.py) | `ClassMetadataEvent`, `TimerEvent` | timer metadata event |  | 0 |
| [`TimerDescriptionUpdated`](../../../classes/events/timerEvents/timerMetadataEvents/timerDescriptionUpdated.py) | `TimerMetadataEvent` | timer description updated |  | 0 |
| [`TimerExtraDataUpdated`](../../../classes/events/timerEvents/timerMetadataEvents/timerExtraDataUpdated.py) | `TimerMetadataEvent` | timer extra data updated |  | 0 |
| [`TimerIdentityUpdated`](../../../classes/events/timerEvents/timerMetadataEvents/timerIdentityUpdated.py) | `TimerMetadataEvent` | timer identity updated |  | 0 |
| [`TimerSourceNameUpdated`](../../../classes/events/timerEvents/timerMetadataEvents/timerSourceNameUpdated.py) | `TimerMetadataEvent` | timer source name updated |  | 0 |

### timerOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerOperationEvent`](../../../classes/events/timerEvents/timerOperationEvents/timerOperationEvent.py) | `TimerEvent` | timer operation event |  | 0 |
| [`TimerFinished`](../../../classes/events/timerEvents/timerOperationEvents/timerFinished.py) | `TimerOperationEvent` | timer finished |  | 0 |
| [`TimerPaused`](../../../classes/events/timerEvents/timerOperationEvents/timerPaused.py) | `TimerOperationEvent` | timer paused |  | 0 |
| [`TimerResetted`](../../../classes/events/timerEvents/timerOperationEvents/timerResetted.py) | `TimerOperationEvent` | timer resetted |  | 0 |
| [`TimerStarted`](../../../classes/events/timerEvents/timerOperationEvents/timerStarted.py) | `TimerOperationEvent` | timer started |  | 0 |

Attributs ajoutés par `TimerOperationEvent` :

- `timerAction` : timer operation performed (str: start, pause, reset, finish, search)

### timerSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerSerializationEvent`](../../../classes/events/timerEvents/timerSerializationEvents/timerSerializationEvent.py) | `ClassSerializationEvent`, `TimerEvent` | timer serialization event |  | 0 |
| [`TimerDeserialized`](../../../classes/events/timerEvents/timerSerializationEvents/timerDeserialized.py) | `TimerSerializationEvent` | timer deserialized |  | 0 |
| [`TimerSerialized`](../../../classes/events/timerEvents/timerSerializationEvents/timerSerialized.py) | `TimerSerializationEvent` | timer serialized |  | 0 |

### timerStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerStateEvent`](../../../classes/events/timerEvents/timerStateEvents/timerStateEvent.py) | `ClassStateEvent`, `TimerEvent` | timer state event |  | 0 |
| [`TimerModificationDenied`](../../../classes/events/timerEvents/timerStateEvents/timerModificationDenied.py) | `TimerStateEvent` | timer modification denied |  | 2 |
| [`TimerStateChanged`](../../../classes/events/timerEvents/timerStateEvents/timerStateChanged.py) | `TimerStateEvent` | timer state changed |  | 0 |
| [`TimerActivated`](../../../classes/events/timerEvents/timerStateEvents/timerActivated.py) | `TimerStateChanged` | timer activated |  | 0 |
| [`TimerConformityChecked`](../../../classes/events/timerEvents/timerStateEvents/timerConformityChecked.py) | `TimerStateChanged` | timer conformity checked |  | 0 |
| [`TimerDisabled`](../../../classes/events/timerEvents/timerStateEvents/timerDisabled.py) | `TimerStateChanged` | timer disabled |  | 0 |
| [`TimerLocked`](../../../classes/events/timerEvents/timerStateEvents/timerLocked.py) | `TimerStateChanged` | timer locked |  | 0 |
| [`TimerPriorityChanged`](../../../classes/events/timerEvents/timerStateEvents/timerPriorityChanged.py) | `TimerStateChanged` | timer priority changed |  | 0 |
| [`TimerUnlocked`](../../../classes/events/timerEvents/timerStateEvents/timerUnlocked.py) | `TimerStateChanged` | timer unlocked |  | 0 |

### timerStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerStorageEvent`](../../../classes/events/timerEvents/timerStorageEvents/timerStorageEvent.py) | `ClassStorageEvent`, `TimerEvent` | timer storage event |  | 0 |
| [`TimerLoaded`](../../../classes/events/timerEvents/timerStorageEvents/timerLoaded.py) | `TimerStorageEvent` | timer loaded |  | 0 |
| [`TimerRegistered`](../../../classes/events/timerEvents/timerStorageEvents/timerRegistered.py) | `TimerStorageEvent` | timer registered |  | 0 |
| [`TimerSaved`](../../../classes/events/timerEvents/timerStorageEvents/timerSaved.py) | `TimerStorageEvent` | timer saved |  | 0 |
| [`TimerUnregistered`](../../../classes/events/timerEvents/timerStorageEvents/timerUnregistered.py) | `TimerStorageEvent` | timer unregistered |  | 0 |

### timerTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerTagsEvent`](../../../classes/events/timerEvents/timerTagsEvents/timerTagsEvent.py) | `ClassTagsEvent`, `TimerEvent` | timer tags event |  | 0 |
| [`TimerTagAdded`](../../../classes/events/timerEvents/timerTagsEvents/timerTagAdded.py) | `TimerTagsEvent` | timer tag added |  | 0 |
| [`TimerTagRemoved`](../../../classes/events/timerEvents/timerTagsEvents/timerTagRemoved.py) | `TimerTagsEvent` | timer tag removed |  | 0 |
| [`TimerTagsUpdated`](../../../classes/events/timerEvents/timerTagsEvents/timerTagsUpdated.py) | `TimerTagsEvent` | timer tags updated |  | 0 |

## Erreurs

### timerErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerError`](../../../classes/events/errors/timerErrors/timerError.py) | `TimerEvent`, `ClassError` | timer error |  | 0 |
| [`TimerAttributeNotConform`](../../../classes/events/errors/timerErrors/timerAttributeNotConform.py) | `ClassAttributeNotConform`, `TimerError` | timer attribute not conform | 422 | 2 |
| [`TimerNotConform`](../../../classes/events/errors/timerErrors/timerNotConform.py) | `ClassNotConform`, `TimerError` | timer not conform | 422 | 3 |

### timerAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerAccessError`](../../../classes/events/errors/timerErrors/timerAccessErrors/timerAccessError.py) | `ClassAccessError`, `TimerError` | timer access error | 403 | 2 |
| [`FailedCheckTimerChecksum`](../../../classes/events/errors/timerErrors/timerAccessErrors/failedCheckTimerChecksum.py) | `TimerAccessError` | failed check timer checksum | 500 | 2 |
| [`FailedInspectTimer`](../../../classes/events/errors/timerErrors/timerAccessErrors/failedInspectTimer.py) | `TimerAccessError` | failed inspect timer | 500 | 2 |
| [`InvalidTimerChecksum`](../../../classes/events/errors/timerErrors/timerAccessErrors/invalidTimerChecksum.py) | `TimerAccessError` | invalid timer checksum | 422 | 3 |
| [`TimerAccessDenied`](../../../classes/events/errors/timerErrors/timerAccessErrors/timerAccessDenied.py) | `TimerAccessError` | timer access denied | 403 | 3 |

Attributs ajoutés par `InvalidTimerChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### timerComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerComparisonError`](../../../classes/events/errors/timerErrors/timerComparisonErrors/timerComparisonError.py) | `ClassComparisonError`, `TimerError` | timer comparison error | 500 | 2 |
| [`FailedCheckTimerDiff`](../../../classes/events/errors/timerErrors/timerComparisonErrors/failedCheckTimerDiff.py) | `TimerComparisonError` | failed check timer diff | 500 | 2 |
| [`FailedCheckTimerEquality`](../../../classes/events/errors/timerErrors/timerComparisonErrors/failedCheckTimerEquality.py) | `TimerComparisonError` | failed check timer equality | 500 | 2 |
| [`IncompatibleTimerComparison`](../../../classes/events/errors/timerErrors/timerComparisonErrors/incompatibleTimerComparison.py) | `TimerComparisonError` | incompatible timer comparison | 422 | 2 |

### timerLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerLifeCycleError`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/timerLifeCycleError.py) | `ClassLifeCycleError`, `TimerError` | timer life cycle error | 500 | 2 |
| [`FailedCloneTimer`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/failedCloneTimer.py) | `TimerLifeCycleError` | failed clone timer | 500 | 2 |
| [`FailedCreateTimer`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/failedCreateTimer.py) | `TimerLifeCycleError` | failed create timer | 500 | 2 |
| [`FailedInitializeTimer`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/failedInitializeTimer.py) | `TimerLifeCycleError` | failed initialize timer | 500 | 2 |
| [`FailedResetTimerTimeToLive`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/failedResetTimerTimeToLive.py) | `TimerLifeCycleError` | failed reset timer time to live | 500 | 2 |
| [`FailedUpdateTimer`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/failedUpdateTimer.py) | `TimerLifeCycleError` | failed update timer | 500 | 2 |
| [`FailedUpdateTimerTimeToLive`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/failedUpdateTimerTimeToLive.py) | `TimerLifeCycleError` | failed update timer time to live | 500 | 2 |
| [`TimerExpiredError`](../../../classes/events/errors/timerErrors/timerLifeCycleErrors/timerExpiredError.py) | `TimerLifeCycleError` | timer expired error | 410 | 2 |

### timerMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerMetadataError`](../../../classes/events/errors/timerErrors/timerMetadataErrors/timerMetadataError.py) | `ClassMetadataError`, `TimerError` | timer metadata error | 500 | 2 |
| [`FailedUpdateTimerDescription`](../../../classes/events/errors/timerErrors/timerMetadataErrors/failedUpdateTimerDescription.py) | `TimerMetadataError` | failed update timer description | 500 | 2 |
| [`FailedUpdateTimerExtraData`](../../../classes/events/errors/timerErrors/timerMetadataErrors/failedUpdateTimerExtraData.py) | `TimerMetadataError` | failed update timer extra data | 500 | 2 |
| [`FailedUpdateTimerIdentity`](../../../classes/events/errors/timerErrors/timerMetadataErrors/failedUpdateTimerIdentity.py) | `TimerMetadataError` | failed update timer identity | 500 | 2 |
| [`FailedUpdateTimerSourceName`](../../../classes/events/errors/timerErrors/timerMetadataErrors/failedUpdateTimerSourceName.py) | `TimerMetadataError` | failed update timer source name | 500 | 2 |

### timerOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerOperationError`](../../../classes/events/errors/timerErrors/timerOperationErrors/timerOperationError.py) | `TimerOperationEvent`, `TimerError` | timer operation error |  | 0 |
| [`FailedPauseTimer`](../../../classes/events/errors/timerErrors/timerOperationErrors/failedPauseTimer.py) | `TimerOperationError` | failed pause timer | 500 | 2 |
| [`FailedResetTimer`](../../../classes/events/errors/timerErrors/timerOperationErrors/failedResetTimer.py) | `TimerOperationError` | failed reset timer | 500 | 2 |
| [`FailedStartTimer`](../../../classes/events/errors/timerErrors/timerOperationErrors/failedStartTimer.py) | `TimerOperationError` | failed start timer | 500 | 2 |
| [`TimerNotFound`](../../../classes/events/errors/timerErrors/timerOperationErrors/timerNotFound.py) | `TimerOperationError` | timer not found | 404 | 2 |

### timerSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerSerializationError`](../../../classes/events/errors/timerErrors/timerSerializationErrors/timerSerializationError.py) | `ClassSerializationError`, `TimerError` | timer serialization error | 500 | 2 |
| [`FailedDeserializeTimer`](../../../classes/events/errors/timerErrors/timerSerializationErrors/failedDeserializeTimer.py) | `TimerSerializationError` | failed deserialize timer | 422 | 2 |
| [`FailedSerializeTimer`](../../../classes/events/errors/timerErrors/timerSerializationErrors/failedSerializeTimer.py) | `TimerSerializationError` | failed serialize timer | 500 | 2 |

### timerStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerStateError`](../../../classes/events/errors/timerErrors/timerStateErrors/timerStateError.py) | `ClassStateError`, `TimerError` | timer state error |  | 0 |
| [`FailedActivateTimer`](../../../classes/events/errors/timerErrors/timerStateErrors/failedActivateTimer.py) | `TimerStateError` | failed activate timer | 500 | 2 |
| [`FailedChangeTimerPriority`](../../../classes/events/errors/timerErrors/timerStateErrors/failedChangeTimerPriority.py) | `TimerStateError` | failed change timer priority | 500 | 2 |
| [`FailedChangeTimerState`](../../../classes/events/errors/timerErrors/timerStateErrors/failedChangeTimerState.py) | `TimerStateError` | failed change timer state | 500 | 2 |
| [`FailedCheckTimerConformity`](../../../classes/events/errors/timerErrors/timerStateErrors/failedCheckTimerConformity.py) | `TimerStateError` | failed check timer conformity | 500 | 2 |
| [`FailedDisableTimer`](../../../classes/events/errors/timerErrors/timerStateErrors/failedDisableTimer.py) | `TimerStateError` | failed disable timer | 500 | 2 |
| [`FailedLockTimer`](../../../classes/events/errors/timerErrors/timerStateErrors/failedLockTimer.py) | `TimerStateError` | failed lock timer | 500 | 2 |
| [`FailedUnlockTimer`](../../../classes/events/errors/timerErrors/timerStateErrors/failedUnlockTimer.py) | `TimerStateError` | failed unlock timer | 500 | 2 |
| [`TimerActiveError`](../../../classes/events/errors/timerErrors/timerStateErrors/timerActiveError.py) | `TimerStateError` | timer active error | 409 | 2 |
| [`TimerInactiveError`](../../../classes/events/errors/timerErrors/timerStateErrors/timerInactiveError.py) | `TimerStateError` | timer inactive error | 409 | 2 |
| [`TimerLockedError`](../../../classes/events/errors/timerErrors/timerStateErrors/timerLockedError.py) | `TimerStateError` | timer locked error | 423 | 2 |
| [`TimerPriorityError`](../../../classes/events/errors/timerErrors/timerStateErrors/timerPriorityError.py) | `TimerStateError` | timer priority error | 403 | 2 |
| [`TimerReadOnlyError`](../../../classes/events/errors/timerErrors/timerStateErrors/timerReadOnlyError.py) | `TimerStateError` | timer read only error | 403 | 2 |
| [`TimerUnlockedError`](../../../classes/events/errors/timerErrors/timerStateErrors/timerUnlockedError.py) | `TimerStateError` | timer unlocked error | 409 | 2 |

### timerStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerStorageError`](../../../classes/events/errors/timerErrors/timerStorageErrors/timerStorageError.py) | `ClassStorageError`, `TimerError` | timer storage error | 500 | 2 |
| [`FailedLoadTimer`](../../../classes/events/errors/timerErrors/timerStorageErrors/failedLoadTimer.py) | `TimerStorageError` | failed load timer | 500 | 2 |
| [`FailedRegisterTimer`](../../../classes/events/errors/timerErrors/timerStorageErrors/failedRegisterTimer.py) | `TimerStorageError` | failed register timer | 500 | 2 |
| [`FailedSaveTimer`](../../../classes/events/errors/timerErrors/timerStorageErrors/failedSaveTimer.py) | `TimerStorageError` | failed save timer | 500 | 2 |
| [`FailedUnregisterTimer`](../../../classes/events/errors/timerErrors/timerStorageErrors/failedUnregisterTimer.py) | `TimerStorageError` | failed unregister timer | 500 | 2 |

### timerTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`TimerTagsError`](../../../classes/events/errors/timerErrors/timerTagsErrors/timerTagsError.py) | `ClassTagsError`, `TimerError` | timer tags error | 500 | 2 |
| [`FailedAddTimerTag`](../../../classes/events/errors/timerErrors/timerTagsErrors/failedAddTimerTag.py) | `TimerTagsError` | failed add timer tag | 500 | 2 |
| [`FailedRemoveTimerTag`](../../../classes/events/errors/timerErrors/timerTagsErrors/failedRemoveTimerTag.py) | `TimerTagsError` | failed remove timer tag | 500 | 2 |
| [`FailedUpdateTimerTags`](../../../classes/events/errors/timerErrors/timerTagsErrors/failedUpdateTimerTags.py) | `TimerTagsError` | failed update timer tags | 500 | 2 |
