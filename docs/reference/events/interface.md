# Référence : events et erreurs, `interface`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### interfaceEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceEvent`](../../../classes/events/interfaceEvents/interfaceEvent.py) | `ClassEvent` | interface event |  | 0 |

Attributs ajoutés par `InterfaceEvent` :

- `targetInterfaceName` : interfaceName of the target interface (str)
- `targetInterfaceState` : interfaceState of the target interface (str: closed, open, crashed, spared)

### interfaceAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceAccessEvent`](../../../classes/events/interfaceEvents/interfaceAccessEvents/interfaceAccessEvent.py) | `ClassAccessEvent`, `InterfaceEvent` | interface access event |  | 0 |
| [`InterfaceChecksumVerified`](../../../classes/events/interfaceEvents/interfaceAccessEvents/interfaceChecksumVerified.py) | `InterfaceAccessEvent` | interface checksum verified |  | 0 |
| [`InterfaceInspected`](../../../classes/events/interfaceEvents/interfaceAccessEvents/interfaceInspected.py) | `InterfaceAccessEvent` | interface inspected |  | 0 |

Attributs ajoutés par `InterfaceChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### interfaceComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceComparisonEvent`](../../../classes/events/interfaceEvents/interfaceComparisonEvents/interfaceComparisonEvent.py) | `ClassComparisonEvent`, `InterfaceEvent` | interface comparison event |  | 0 |
| [`InterfaceDiffChecked`](../../../classes/events/interfaceEvents/interfaceComparisonEvents/interfaceDiffChecked.py) | `InterfaceComparisonEvent` | interface diff checked |  | 0 |
| [`InterfaceEqualityChecked`](../../../classes/events/interfaceEvents/interfaceComparisonEvents/interfaceEqualityChecked.py) | `InterfaceComparisonEvent` | interface equality checked |  | 0 |

Attributs ajoutés par `InterfaceDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `InterfaceEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### interfaceLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceLifeCycleEvent`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceLifeCycleEvent.py) | `ClassLifeCycleEvent`, `InterfaceEvent` | interface life cycle event |  | 0 |
| [`InterfaceCloned`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceCloned.py) | `InterfaceLifeCycleEvent` | interface cloned |  | 0 |
| [`InterfaceCreated`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceCreated.py) | `InterfaceLifeCycleEvent` | interface created |  | 0 |
| [`InterfaceExpired`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceExpired.py) | `InterfaceLifeCycleEvent` | interface expired |  | 0 |
| [`InterfaceInitialized`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceInitialized.py) | `InterfaceLifeCycleEvent` | interface initialized |  | 0 |
| [`InterfaceTimeToLiveUpdated`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceTimeToLiveUpdated.py) | `InterfaceLifeCycleEvent` | interface time to live updated |  | 0 |
| [`InterfaceUpdated`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceUpdated.py) | `InterfaceLifeCycleEvent` | interface updated |  | 0 |
| [`InterfaceTimeToLiveResetted`](../../../classes/events/interfaceEvents/interfaceLifeCycleEvents/interfaceTimeToLiveResetted.py) | `InterfaceTimeToLiveUpdated` | interface time to live resetted |  | 0 |

Attributs ajoutés par `InterfaceCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `InterfaceTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### interfaceMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceMetadataEvent`](../../../classes/events/interfaceEvents/interfaceMetadataEvents/interfaceMetadataEvent.py) | `ClassMetadataEvent`, `InterfaceEvent` | interface metadata event |  | 0 |
| [`InterfaceDescriptionUpdated`](../../../classes/events/interfaceEvents/interfaceMetadataEvents/interfaceDescriptionUpdated.py) | `InterfaceMetadataEvent` | interface description updated |  | 0 |
| [`InterfaceExtraDataUpdated`](../../../classes/events/interfaceEvents/interfaceMetadataEvents/interfaceExtraDataUpdated.py) | `InterfaceMetadataEvent` | interface extra data updated |  | 0 |
| [`InterfaceIdentityUpdated`](../../../classes/events/interfaceEvents/interfaceMetadataEvents/interfaceIdentityUpdated.py) | `InterfaceMetadataEvent` | interface identity updated |  | 0 |
| [`InterfaceSourceNameUpdated`](../../../classes/events/interfaceEvents/interfaceMetadataEvents/interfaceSourceNameUpdated.py) | `InterfaceMetadataEvent` | interface source name updated |  | 0 |

### interfaceOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceOperationEvent`](../../../classes/events/interfaceEvents/interfaceOperationEvents/interfaceOperationEvent.py) | `InterfaceEvent` | interface operation event |  | 0 |
| [`InterfaceClosed`](../../../classes/events/interfaceEvents/interfaceOperationEvents/interfaceClosed.py) | `InterfaceOperationEvent` | interface closed |  | 0 |
| [`InterfaceCrashed`](../../../classes/events/interfaceEvents/interfaceOperationEvents/interfaceCrashed.py) | `InterfaceOperationEvent` | interface crashed |  | 0 |
| [`InterfaceOpened`](../../../classes/events/interfaceEvents/interfaceOperationEvents/interfaceOpened.py) | `InterfaceOperationEvent` | interface opened |  | 0 |
| [`InterfaceRestarted`](../../../classes/events/interfaceEvents/interfaceOperationEvents/interfaceRestarted.py) | `InterfaceOperationEvent` | interface restarted |  | 0 |
| [`SpareInterfaceOpened`](../../../classes/events/interfaceEvents/interfaceOperationEvents/spareInterfaceOpened.py) | `InterfaceOperationEvent` | spare interface opened |  | 0 |

Attributs ajoutés par `InterfaceOperationEvent` :

- `interfaceAction` : interface operation performed (str: start, stop, restart, authorize, revokeAuthorization, search)

Attributs ajoutés par `InterfaceCrashed` :

- `exitCode` : code given by the program of the interface when it ended, see processExitCode of interfaceProcess (int(0: code unknown))

### interfaceSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceSerializationEvent`](../../../classes/events/interfaceEvents/interfaceSerializationEvents/interfaceSerializationEvent.py) | `ClassSerializationEvent`, `InterfaceEvent` | interface serialization event |  | 0 |
| [`InterfaceDeserialized`](../../../classes/events/interfaceEvents/interfaceSerializationEvents/interfaceDeserialized.py) | `InterfaceSerializationEvent` | interface deserialized |  | 0 |
| [`InterfaceSerialized`](../../../classes/events/interfaceEvents/interfaceSerializationEvents/interfaceSerialized.py) | `InterfaceSerializationEvent` | interface serialized |  | 0 |

### interfaceStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceStateEvent`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceStateEvent.py) | `ClassStateEvent`, `InterfaceEvent` | interface state event |  | 0 |
| [`InterfaceModificationDenied`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceModificationDenied.py) | `InterfaceStateEvent` | interface modification denied |  | 2 |
| [`InterfaceStateChanged`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceStateChanged.py) | `InterfaceStateEvent` | interface state changed |  | 0 |
| [`InterfaceActivated`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceActivated.py) | `InterfaceStateChanged` | interface activated |  | 0 |
| [`InterfaceConformityChecked`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceConformityChecked.py) | `InterfaceStateChanged` | interface conformity checked |  | 0 |
| [`InterfaceDisabled`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceDisabled.py) | `InterfaceStateChanged` | interface disabled |  | 0 |
| [`InterfaceLocked`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceLocked.py) | `InterfaceStateChanged` | interface locked |  | 0 |
| [`InterfacePriorityChanged`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfacePriorityChanged.py) | `InterfaceStateChanged` | interface priority changed |  | 0 |
| [`InterfaceUnlocked`](../../../classes/events/interfaceEvents/interfaceStateEvents/interfaceUnlocked.py) | `InterfaceStateChanged` | interface unlocked |  | 0 |

### interfaceStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceStorageEvent`](../../../classes/events/interfaceEvents/interfaceStorageEvents/interfaceStorageEvent.py) | `ClassStorageEvent`, `InterfaceEvent` | interface storage event |  | 0 |
| [`InterfaceLoaded`](../../../classes/events/interfaceEvents/interfaceStorageEvents/interfaceLoaded.py) | `InterfaceStorageEvent` | interface loaded |  | 0 |
| [`InterfaceRegistered`](../../../classes/events/interfaceEvents/interfaceStorageEvents/interfaceRegistered.py) | `InterfaceStorageEvent` | interface registered |  | 0 |
| [`InterfaceSaved`](../../../classes/events/interfaceEvents/interfaceStorageEvents/interfaceSaved.py) | `InterfaceStorageEvent` | interface saved |  | 0 |
| [`InterfaceUnregistered`](../../../classes/events/interfaceEvents/interfaceStorageEvents/interfaceUnregistered.py) | `InterfaceStorageEvent` | interface unregistered |  | 0 |

### interfaceTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceTagsEvent`](../../../classes/events/interfaceEvents/interfaceTagsEvents/interfaceTagsEvent.py) | `ClassTagsEvent`, `InterfaceEvent` | interface tags event |  | 0 |
| [`InterfaceTagAdded`](../../../classes/events/interfaceEvents/interfaceTagsEvents/interfaceTagAdded.py) | `InterfaceTagsEvent` | interface tag added |  | 0 |
| [`InterfaceTagRemoved`](../../../classes/events/interfaceEvents/interfaceTagsEvents/interfaceTagRemoved.py) | `InterfaceTagsEvent` | interface tag removed |  | 0 |
| [`InterfaceTagsUpdated`](../../../classes/events/interfaceEvents/interfaceTagsEvents/interfaceTagsUpdated.py) | `InterfaceTagsEvent` | interface tags updated |  | 0 |

## Erreurs

### interfaceErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceError`](../../../classes/events/errors/interfaceErrors/interfaceError.py) | `InterfaceEvent`, `ClassError` | interface error |  | 0 |
| [`InterfaceAttributeNotConform`](../../../classes/events/errors/interfaceErrors/interfaceAttributeNotConform.py) | `ClassAttributeNotConform`, `InterfaceError` | interface attribute not conform | 422 | 2 |
| [`InterfaceNotConform`](../../../classes/events/errors/interfaceErrors/interfaceNotConform.py) | `ClassNotConform`, `InterfaceError` | interface not conform | 422 | 3 |

### interfaceAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceAccessError`](../../../classes/events/errors/interfaceErrors/interfaceAccessErrors/interfaceAccessError.py) | `ClassAccessError`, `InterfaceError` | interface access error | 403 | 2 |
| [`FailedCheckInterfaceChecksum`](../../../classes/events/errors/interfaceErrors/interfaceAccessErrors/failedCheckInterfaceChecksum.py) | `InterfaceAccessError` | failed check interface checksum | 500 | 2 |
| [`FailedInspectInterface`](../../../classes/events/errors/interfaceErrors/interfaceAccessErrors/failedInspectInterface.py) | `InterfaceAccessError` | failed inspect interface | 500 | 2 |
| [`InterfaceAccessDenied`](../../../classes/events/errors/interfaceErrors/interfaceAccessErrors/interfaceAccessDenied.py) | `InterfaceAccessError` | interface access denied | 403 | 3 |
| [`InvalidInterfaceChecksum`](../../../classes/events/errors/interfaceErrors/interfaceAccessErrors/invalidInterfaceChecksum.py) | `InterfaceAccessError` | invalid interface checksum | 422 | 3 |

Attributs ajoutés par `InvalidInterfaceChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### interfaceComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceComparisonError`](../../../classes/events/errors/interfaceErrors/interfaceComparisonErrors/interfaceComparisonError.py) | `ClassComparisonError`, `InterfaceError` | interface comparison error | 500 | 2 |
| [`FailedCheckInterfaceDiff`](../../../classes/events/errors/interfaceErrors/interfaceComparisonErrors/failedCheckInterfaceDiff.py) | `InterfaceComparisonError` | failed check interface diff | 500 | 2 |
| [`FailedCheckInterfaceEquality`](../../../classes/events/errors/interfaceErrors/interfaceComparisonErrors/failedCheckInterfaceEquality.py) | `InterfaceComparisonError` | failed check interface equality | 500 | 2 |
| [`IncompatibleInterfaceComparison`](../../../classes/events/errors/interfaceErrors/interfaceComparisonErrors/incompatibleInterfaceComparison.py) | `InterfaceComparisonError` | incompatible interface comparison | 422 | 2 |

### interfaceLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceLifeCycleError`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/interfaceLifeCycleError.py) | `ClassLifeCycleError`, `InterfaceError` | interface life cycle error | 500 | 2 |
| [`FailedCloneInterface`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/failedCloneInterface.py) | `InterfaceLifeCycleError` | failed clone interface | 500 | 2 |
| [`FailedCreateInterface`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/failedCreateInterface.py) | `InterfaceLifeCycleError` | failed create interface | 500 | 2 |
| [`FailedInitializeInterface`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/failedInitializeInterface.py) | `InterfaceLifeCycleError` | failed initialize interface | 500 | 2 |
| [`FailedResetInterfaceTimeToLive`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/failedResetInterfaceTimeToLive.py) | `InterfaceLifeCycleError` | failed reset interface time to live | 500 | 2 |
| [`FailedUpdateInterface`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/failedUpdateInterface.py) | `InterfaceLifeCycleError` | failed update interface | 500 | 2 |
| [`FailedUpdateInterfaceTimeToLive`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/failedUpdateInterfaceTimeToLive.py) | `InterfaceLifeCycleError` | failed update interface time to live | 500 | 2 |
| [`InterfaceExpiredError`](../../../classes/events/errors/interfaceErrors/interfaceLifeCycleErrors/interfaceExpiredError.py) | `InterfaceLifeCycleError` | interface expired error | 410 | 2 |

### interfaceMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceMetadataError`](../../../classes/events/errors/interfaceErrors/interfaceMetadataErrors/interfaceMetadataError.py) | `ClassMetadataError`, `InterfaceError` | interface metadata error | 500 | 2 |
| [`FailedUpdateInterfaceDescription`](../../../classes/events/errors/interfaceErrors/interfaceMetadataErrors/failedUpdateInterfaceDescription.py) | `InterfaceMetadataError` | failed update interface description | 500 | 2 |
| [`FailedUpdateInterfaceExtraData`](../../../classes/events/errors/interfaceErrors/interfaceMetadataErrors/failedUpdateInterfaceExtraData.py) | `InterfaceMetadataError` | failed update interface extra data | 500 | 2 |
| [`FailedUpdateInterfaceIdentity`](../../../classes/events/errors/interfaceErrors/interfaceMetadataErrors/failedUpdateInterfaceIdentity.py) | `InterfaceMetadataError` | failed update interface identity | 500 | 2 |
| [`FailedUpdateInterfaceSourceName`](../../../classes/events/errors/interfaceErrors/interfaceMetadataErrors/failedUpdateInterfaceSourceName.py) | `InterfaceMetadataError` | failed update interface source name | 500 | 2 |

### interfaceOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceOperationError`](../../../classes/events/errors/interfaceErrors/interfaceOperationErrors/interfaceOperationError.py) | `InterfaceOperationEvent`, `InterfaceError` | interface operation error |  | 0 |
| [`FailedCloseInterface`](../../../classes/events/errors/interfaceErrors/interfaceOperationErrors/failedCloseInterface.py) | `InterfaceOperationError` | failed close interface | 500 | 2 |
| [`FailedOpenInterface`](../../../classes/events/errors/interfaceErrors/interfaceOperationErrors/failedOpenInterface.py) | `InterfaceOperationError` | failed open interface | 500 | 2 |
| [`InterfaceRestartLimitReached`](../../../classes/events/errors/interfaceErrors/interfaceOperationErrors/interfaceRestartLimitReached.py) | `InterfaceOperationError` | interface restart limit reached | 500 | 3 |

Attributs ajoutés par `InterfaceRestartLimitReached` :

- `restartCount` : number of restarts done during the period (int)
- `restartPeriod` : duration of the period, in seconds (float)

### interfaceSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceSerializationError`](../../../classes/events/errors/interfaceErrors/interfaceSerializationErrors/interfaceSerializationError.py) | `ClassSerializationError`, `InterfaceError` | interface serialization error | 500 | 2 |
| [`FailedDeserializeInterface`](../../../classes/events/errors/interfaceErrors/interfaceSerializationErrors/failedDeserializeInterface.py) | `InterfaceSerializationError` | failed deserialize interface | 422 | 2 |
| [`FailedSerializeInterface`](../../../classes/events/errors/interfaceErrors/interfaceSerializationErrors/failedSerializeInterface.py) | `InterfaceSerializationError` | failed serialize interface | 500 | 2 |

### interfaceStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceStateError`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/interfaceStateError.py) | `ClassStateError`, `InterfaceError` | interface state error |  | 0 |
| [`FailedActivateInterface`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/failedActivateInterface.py) | `InterfaceStateError` | failed activate interface | 500 | 2 |
| [`FailedChangeInterfacePriority`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/failedChangeInterfacePriority.py) | `InterfaceStateError` | failed change interface priority | 500 | 2 |
| [`FailedChangeInterfaceState`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/failedChangeInterfaceState.py) | `InterfaceStateError` | failed change interface state | 500 | 2 |
| [`FailedCheckInterfaceConformity`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/failedCheckInterfaceConformity.py) | `InterfaceStateError` | failed check interface conformity | 500 | 2 |
| [`FailedDisableInterface`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/failedDisableInterface.py) | `InterfaceStateError` | failed disable interface | 500 | 2 |
| [`FailedLockInterface`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/failedLockInterface.py) | `InterfaceStateError` | failed lock interface | 500 | 2 |
| [`FailedUnlockInterface`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/failedUnlockInterface.py) | `InterfaceStateError` | failed unlock interface | 500 | 2 |
| [`InterfaceActiveError`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/interfaceActiveError.py) | `InterfaceStateError` | interface active error | 409 | 2 |
| [`InterfaceInactiveError`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/interfaceInactiveError.py) | `InterfaceStateError` | interface inactive error | 409 | 2 |
| [`InterfaceLockedError`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/interfaceLockedError.py) | `InterfaceStateError` | interface locked error | 423 | 2 |
| [`InterfacePriorityError`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/interfacePriorityError.py) | `InterfaceStateError` | interface priority error | 403 | 2 |
| [`InterfaceReadOnlyError`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/interfaceReadOnlyError.py) | `InterfaceStateError` | interface read only error | 403 | 2 |
| [`InterfaceUnlockedError`](../../../classes/events/errors/interfaceErrors/interfaceStateErrors/interfaceUnlockedError.py) | `InterfaceStateError` | interface unlocked error | 409 | 2 |

### interfaceStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceStorageError`](../../../classes/events/errors/interfaceErrors/interfaceStorageErrors/interfaceStorageError.py) | `ClassStorageError`, `InterfaceError` | interface storage error | 500 | 2 |
| [`FailedLoadInterface`](../../../classes/events/errors/interfaceErrors/interfaceStorageErrors/failedLoadInterface.py) | `InterfaceStorageError` | failed load interface | 500 | 2 |
| [`FailedRegisterInterface`](../../../classes/events/errors/interfaceErrors/interfaceStorageErrors/failedRegisterInterface.py) | `InterfaceStorageError` | failed register interface | 500 | 2 |
| [`FailedSaveInterface`](../../../classes/events/errors/interfaceErrors/interfaceStorageErrors/failedSaveInterface.py) | `InterfaceStorageError` | failed save interface | 500 | 2 |
| [`FailedUnregisterInterface`](../../../classes/events/errors/interfaceErrors/interfaceStorageErrors/failedUnregisterInterface.py) | `InterfaceStorageError` | failed unregister interface | 500 | 2 |

### interfaceTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`InterfaceTagsError`](../../../classes/events/errors/interfaceErrors/interfaceTagsErrors/interfaceTagsError.py) | `ClassTagsError`, `InterfaceError` | interface tags error | 500 | 2 |
| [`FailedAddInterfaceTag`](../../../classes/events/errors/interfaceErrors/interfaceTagsErrors/failedAddInterfaceTag.py) | `InterfaceTagsError` | failed add interface tag | 500 | 2 |
| [`FailedRemoveInterfaceTag`](../../../classes/events/errors/interfaceErrors/interfaceTagsErrors/failedRemoveInterfaceTag.py) | `InterfaceTagsError` | failed remove interface tag | 500 | 2 |
| [`FailedUpdateInterfaceTags`](../../../classes/events/errors/interfaceErrors/interfaceTagsErrors/failedUpdateInterfaceTags.py) | `InterfaceTagsError` | failed update interface tags | 500 | 2 |
