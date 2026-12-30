# Référence : events et erreurs, `homeAutomationManager`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### homeAutomationManagerEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerEvent.py) | `ClassEvent` | home automation manager event |  | 0 |

Attributs ajoutés par `HomeAutomationManagerEvent` :

- `targetManagerName` : managerName of the target home automation manager (str)
- `targetManagerIsOpen` : managerIsOpen of the target home automation manager (bool)

### homeAutomationManagerAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerAccessEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerAccessEvents/homeAutomationManagerAccessEvent.py) | `ClassAccessEvent`, `HomeAutomationManagerEvent` | home automation manager access event |  | 0 |
| [`HomeAutomationManagerChecksumVerified`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerAccessEvents/homeAutomationManagerChecksumVerified.py) | `HomeAutomationManagerAccessEvent` | home automation manager checksum verified |  | 0 |
| [`HomeAutomationManagerInspected`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerAccessEvents/homeAutomationManagerInspected.py) | `HomeAutomationManagerAccessEvent` | home automation manager inspected |  | 0 |

Attributs ajoutés par `HomeAutomationManagerChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### homeAutomationManagerComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerComparisonEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerComparisonEvents/homeAutomationManagerComparisonEvent.py) | `ClassComparisonEvent`, `HomeAutomationManagerEvent` | home automation manager comparison event |  | 0 |
| [`HomeAutomationManagerDiffChecked`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerComparisonEvents/homeAutomationManagerDiffChecked.py) | `HomeAutomationManagerComparisonEvent` | home automation manager diff checked |  | 0 |
| [`HomeAutomationManagerEqualityChecked`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerComparisonEvents/homeAutomationManagerEqualityChecked.py) | `HomeAutomationManagerComparisonEvent` | home automation manager equality checked |  | 0 |

Attributs ajoutés par `HomeAutomationManagerDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `HomeAutomationManagerEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### homeAutomationManagerLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerLifeCycleEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerLifeCycleEvent.py) | `ClassLifeCycleEvent`, `HomeAutomationManagerEvent` | home automation manager life cycle event |  | 0 |
| [`HomeAutomationManagerCloned`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerCloned.py) | `HomeAutomationManagerLifeCycleEvent` | home automation manager cloned |  | 0 |
| [`HomeAutomationManagerCreated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerCreated.py) | `HomeAutomationManagerLifeCycleEvent` | home automation manager created |  | 0 |
| [`HomeAutomationManagerExpired`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerExpired.py) | `HomeAutomationManagerLifeCycleEvent` | home automation manager expired |  | 0 |
| [`HomeAutomationManagerInitialized`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerInitialized.py) | `HomeAutomationManagerLifeCycleEvent` | home automation manager initialized |  | 0 |
| [`HomeAutomationManagerTimeToLiveUpdated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerTimeToLiveUpdated.py) | `HomeAutomationManagerLifeCycleEvent` | home automation manager time to live updated |  | 0 |
| [`HomeAutomationManagerUpdated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerUpdated.py) | `HomeAutomationManagerLifeCycleEvent` | home automation manager updated |  | 0 |
| [`HomeAutomationManagerTimeToLiveResetted`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerLifeCycleEvents/homeAutomationManagerTimeToLiveResetted.py) | `HomeAutomationManagerTimeToLiveUpdated` | home automation manager time to live resetted |  | 0 |

Attributs ajoutés par `HomeAutomationManagerCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `HomeAutomationManagerTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### homeAutomationManagerMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerMetadataEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerMetadataEvents/homeAutomationManagerMetadataEvent.py) | `ClassMetadataEvent`, `HomeAutomationManagerEvent` | home automation manager metadata event |  | 0 |
| [`HomeAutomationManagerDescriptionUpdated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerMetadataEvents/homeAutomationManagerDescriptionUpdated.py) | `HomeAutomationManagerMetadataEvent` | home automation manager description updated |  | 0 |
| [`HomeAutomationManagerExtraDataUpdated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerMetadataEvents/homeAutomationManagerExtraDataUpdated.py) | `HomeAutomationManagerMetadataEvent` | home automation manager extra data updated |  | 0 |
| [`HomeAutomationManagerIdentityUpdated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerMetadataEvents/homeAutomationManagerIdentityUpdated.py) | `HomeAutomationManagerMetadataEvent` | home automation manager identity updated |  | 0 |
| [`HomeAutomationManagerSourceNameUpdated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerMetadataEvents/homeAutomationManagerSourceNameUpdated.py) | `HomeAutomationManagerMetadataEvent` | home automation manager source name updated |  | 0 |

### homeAutomationManagerOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerOperationEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerOperationEvents/homeAutomationManagerOperationEvent.py) | `HomeAutomationManagerEvent` | home automation manager operation event |  | 0 |
| [`HomeAutomationManagerOpened`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerOperationEvents/homeAutomationManagerOpened.py) | `HomeAutomationManagerOperationEvent` | home automation manager opened |  | 0 |

Attributs ajoutés par `HomeAutomationManagerOperationEvent` :

- `homeAutomationManagerAction` : home automation manager operation performed (str: open)

### homeAutomationManagerSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerSerializationEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerSerializationEvents/homeAutomationManagerSerializationEvent.py) | `ClassSerializationEvent`, `HomeAutomationManagerEvent` | home automation manager serialization event |  | 0 |
| [`HomeAutomationManagerDeserialized`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerSerializationEvents/homeAutomationManagerDeserialized.py) | `HomeAutomationManagerSerializationEvent` | home automation manager deserialized |  | 0 |
| [`HomeAutomationManagerSerialized`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerSerializationEvents/homeAutomationManagerSerialized.py) | `HomeAutomationManagerSerializationEvent` | home automation manager serialized |  | 0 |

### homeAutomationManagerStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerStateEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerStateEvent.py) | `ClassStateEvent`, `HomeAutomationManagerEvent` | home automation manager state event |  | 0 |
| [`HomeAutomationManagerModificationDenied`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerModificationDenied.py) | `HomeAutomationManagerStateEvent` | home automation manager modification denied |  | 2 |
| [`HomeAutomationManagerStateChanged`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerStateChanged.py) | `HomeAutomationManagerStateEvent` | home automation manager state changed |  | 0 |
| [`HomeAutomationManagerActivated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerActivated.py) | `HomeAutomationManagerStateChanged` | home automation manager activated |  | 0 |
| [`HomeAutomationManagerConformityChecked`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerConformityChecked.py) | `HomeAutomationManagerStateChanged` | home automation manager conformity checked |  | 0 |
| [`HomeAutomationManagerDisabled`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerDisabled.py) | `HomeAutomationManagerStateChanged` | home automation manager disabled |  | 0 |
| [`HomeAutomationManagerLocked`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerLocked.py) | `HomeAutomationManagerStateChanged` | home automation manager locked |  | 0 |
| [`HomeAutomationManagerPriorityChanged`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerPriorityChanged.py) | `HomeAutomationManagerStateChanged` | home automation manager priority changed |  | 0 |
| [`HomeAutomationManagerUnlocked`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStateEvents/homeAutomationManagerUnlocked.py) | `HomeAutomationManagerStateChanged` | home automation manager unlocked |  | 0 |

### homeAutomationManagerStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerStorageEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStorageEvents/homeAutomationManagerStorageEvent.py) | `ClassStorageEvent`, `HomeAutomationManagerEvent` | home automation manager storage event |  | 0 |
| [`HomeAutomationManagerLoaded`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStorageEvents/homeAutomationManagerLoaded.py) | `HomeAutomationManagerStorageEvent` | home automation manager loaded |  | 0 |
| [`HomeAutomationManagerRegistered`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStorageEvents/homeAutomationManagerRegistered.py) | `HomeAutomationManagerStorageEvent` | home automation manager registered |  | 0 |
| [`HomeAutomationManagerSaved`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStorageEvents/homeAutomationManagerSaved.py) | `HomeAutomationManagerStorageEvent` | home automation manager saved |  | 0 |
| [`HomeAutomationManagerUnregistered`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerStorageEvents/homeAutomationManagerUnregistered.py) | `HomeAutomationManagerStorageEvent` | home automation manager unregistered |  | 0 |

### homeAutomationManagerTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerTagsEvent`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerTagsEvents/homeAutomationManagerTagsEvent.py) | `ClassTagsEvent`, `HomeAutomationManagerEvent` | home automation manager tags event |  | 0 |
| [`HomeAutomationManagerTagAdded`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerTagsEvents/homeAutomationManagerTagAdded.py) | `HomeAutomationManagerTagsEvent` | home automation manager tag added |  | 0 |
| [`HomeAutomationManagerTagRemoved`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerTagsEvents/homeAutomationManagerTagRemoved.py) | `HomeAutomationManagerTagsEvent` | home automation manager tag removed |  | 0 |
| [`HomeAutomationManagerTagsUpdated`](../../../classes/events/homeAutomationManagerEvents/homeAutomationManagerTagsEvents/homeAutomationManagerTagsUpdated.py) | `HomeAutomationManagerTagsEvent` | home automation manager tags updated |  | 0 |

## Erreurs

### homeAutomationManagerErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerError.py) | `HomeAutomationManagerEvent`, `ClassError` | home automation manager error |  | 0 |
| [`HomeAutomationManagerAttributeNotConform`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerAttributeNotConform.py) | `ClassAttributeNotConform`, `HomeAutomationManagerError` | home automation manager attribute not conform | 422 | 2 |
| [`HomeAutomationManagerNotConform`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerNotConform.py) | `ClassNotConform`, `HomeAutomationManagerError` | home automation manager not conform | 422 | 3 |

### homeAutomationManagerAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerAccessError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerAccessErrors/homeAutomationManagerAccessError.py) | `ClassAccessError`, `HomeAutomationManagerError` | home automation manager access error | 403 | 2 |
| [`FailedCheckHomeAutomationManagerChecksum`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerAccessErrors/failedCheckHomeAutomationManagerChecksum.py) | `HomeAutomationManagerAccessError` | failed check home automation manager checksum | 500 | 2 |
| [`FailedInspectHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerAccessErrors/failedInspectHomeAutomationManager.py) | `HomeAutomationManagerAccessError` | failed inspect home automation manager | 500 | 2 |
| [`HomeAutomationManagerAccessDenied`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerAccessErrors/homeAutomationManagerAccessDenied.py) | `HomeAutomationManagerAccessError` | home automation manager access denied | 403 | 3 |
| [`InvalidHomeAutomationManagerChecksum`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerAccessErrors/invalidHomeAutomationManagerChecksum.py) | `HomeAutomationManagerAccessError` | invalid home automation manager checksum | 422 | 3 |

Attributs ajoutés par `InvalidHomeAutomationManagerChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### homeAutomationManagerComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerComparisonError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerComparisonErrors/homeAutomationManagerComparisonError.py) | `ClassComparisonError`, `HomeAutomationManagerError` | home automation manager comparison error | 500 | 2 |
| [`FailedCheckHomeAutomationManagerDiff`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerComparisonErrors/failedCheckHomeAutomationManagerDiff.py) | `HomeAutomationManagerComparisonError` | failed check home automation manager diff | 500 | 2 |
| [`FailedCheckHomeAutomationManagerEquality`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerComparisonErrors/failedCheckHomeAutomationManagerEquality.py) | `HomeAutomationManagerComparisonError` | failed check home automation manager equality | 500 | 2 |
| [`IncompatibleHomeAutomationManagerComparison`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerComparisonErrors/incompatibleHomeAutomationManagerComparison.py) | `HomeAutomationManagerComparisonError` | incompatible home automation manager comparison | 422 | 2 |

### homeAutomationManagerLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerLifeCycleError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/homeAutomationManagerLifeCycleError.py) | `ClassLifeCycleError`, `HomeAutomationManagerError` | home automation manager life cycle error | 500 | 2 |
| [`FailedCloneHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/failedCloneHomeAutomationManager.py) | `HomeAutomationManagerLifeCycleError` | failed clone home automation manager | 500 | 2 |
| [`FailedCreateHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/failedCreateHomeAutomationManager.py) | `HomeAutomationManagerLifeCycleError` | failed create home automation manager | 500 | 2 |
| [`FailedInitializeHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/failedInitializeHomeAutomationManager.py) | `HomeAutomationManagerLifeCycleError` | failed initialize home automation manager | 500 | 2 |
| [`FailedResetHomeAutomationManagerTimeToLive`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/failedResetHomeAutomationManagerTimeToLive.py) | `HomeAutomationManagerLifeCycleError` | failed reset home automation manager time to live | 500 | 2 |
| [`FailedUpdateHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/failedUpdateHomeAutomationManager.py) | `HomeAutomationManagerLifeCycleError` | failed update home automation manager | 500 | 2 |
| [`FailedUpdateHomeAutomationManagerTimeToLive`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/failedUpdateHomeAutomationManagerTimeToLive.py) | `HomeAutomationManagerLifeCycleError` | failed update home automation manager time to live | 500 | 2 |
| [`HomeAutomationManagerExpiredError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerLifeCycleErrors/homeAutomationManagerExpiredError.py) | `HomeAutomationManagerLifeCycleError` | home automation manager expired error | 410 | 2 |

### homeAutomationManagerMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerMetadataError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerMetadataErrors/homeAutomationManagerMetadataError.py) | `ClassMetadataError`, `HomeAutomationManagerError` | home automation manager metadata error | 500 | 2 |
| [`FailedUpdateHomeAutomationManagerDescription`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerMetadataErrors/failedUpdateHomeAutomationManagerDescription.py) | `HomeAutomationManagerMetadataError` | failed update home automation manager description | 500 | 2 |
| [`FailedUpdateHomeAutomationManagerExtraData`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerMetadataErrors/failedUpdateHomeAutomationManagerExtraData.py) | `HomeAutomationManagerMetadataError` | failed update home automation manager extra data | 500 | 2 |
| [`FailedUpdateHomeAutomationManagerIdentity`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerMetadataErrors/failedUpdateHomeAutomationManagerIdentity.py) | `HomeAutomationManagerMetadataError` | failed update home automation manager identity | 500 | 2 |
| [`FailedUpdateHomeAutomationManagerSourceName`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerMetadataErrors/failedUpdateHomeAutomationManagerSourceName.py) | `HomeAutomationManagerMetadataError` | failed update home automation manager source name | 500 | 2 |

### homeAutomationManagerOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerOperationError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerOperationErrors/homeAutomationManagerOperationError.py) | `HomeAutomationManagerOperationEvent`, `HomeAutomationManagerError` | home automation manager operation error |  | 0 |
| [`FailedOpenHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerOperationErrors/failedOpenHomeAutomationManager.py) | `HomeAutomationManagerOperationError` | failed open home automation manager | 500 | 2 |

### homeAutomationManagerSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerSerializationError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerSerializationErrors/homeAutomationManagerSerializationError.py) | `ClassSerializationError`, `HomeAutomationManagerError` | home automation manager serialization error | 500 | 2 |
| [`FailedDeserializeHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerSerializationErrors/failedDeserializeHomeAutomationManager.py) | `HomeAutomationManagerSerializationError` | failed deserialize home automation manager | 422 | 2 |
| [`FailedSerializeHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerSerializationErrors/failedSerializeHomeAutomationManager.py) | `HomeAutomationManagerSerializationError` | failed serialize home automation manager | 500 | 2 |

### homeAutomationManagerStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerStateError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/homeAutomationManagerStateError.py) | `ClassStateError`, `HomeAutomationManagerError` | home automation manager state error |  | 0 |
| [`FailedActivateHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/failedActivateHomeAutomationManager.py) | `HomeAutomationManagerStateError` | failed activate home automation manager | 500 | 2 |
| [`FailedChangeHomeAutomationManagerPriority`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/failedChangeHomeAutomationManagerPriority.py) | `HomeAutomationManagerStateError` | failed change home automation manager priority | 500 | 2 |
| [`FailedChangeHomeAutomationManagerState`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/failedChangeHomeAutomationManagerState.py) | `HomeAutomationManagerStateError` | failed change home automation manager state | 500 | 2 |
| [`FailedCheckHomeAutomationManagerConformity`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/failedCheckHomeAutomationManagerConformity.py) | `HomeAutomationManagerStateError` | failed check home automation manager conformity | 500 | 2 |
| [`FailedDisableHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/failedDisableHomeAutomationManager.py) | `HomeAutomationManagerStateError` | failed disable home automation manager | 500 | 2 |
| [`FailedLockHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/failedLockHomeAutomationManager.py) | `HomeAutomationManagerStateError` | failed lock home automation manager | 500 | 2 |
| [`FailedUnlockHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/failedUnlockHomeAutomationManager.py) | `HomeAutomationManagerStateError` | failed unlock home automation manager | 500 | 2 |
| [`HomeAutomationManagerActiveError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/homeAutomationManagerActiveError.py) | `HomeAutomationManagerStateError` | home automation manager active error | 409 | 2 |
| [`HomeAutomationManagerInactiveError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/homeAutomationManagerInactiveError.py) | `HomeAutomationManagerStateError` | home automation manager inactive error | 409 | 2 |
| [`HomeAutomationManagerLockedError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/homeAutomationManagerLockedError.py) | `HomeAutomationManagerStateError` | home automation manager locked error | 423 | 2 |
| [`HomeAutomationManagerPriorityError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/homeAutomationManagerPriorityError.py) | `HomeAutomationManagerStateError` | home automation manager priority error | 403 | 2 |
| [`HomeAutomationManagerReadOnlyError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/homeAutomationManagerReadOnlyError.py) | `HomeAutomationManagerStateError` | home automation manager read only error | 403 | 2 |
| [`HomeAutomationManagerUnlockedError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStateErrors/homeAutomationManagerUnlockedError.py) | `HomeAutomationManagerStateError` | home automation manager unlocked error | 409 | 2 |

### homeAutomationManagerStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerStorageError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStorageErrors/homeAutomationManagerStorageError.py) | `ClassStorageError`, `HomeAutomationManagerError` | home automation manager storage error | 500 | 2 |
| [`FailedLoadHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStorageErrors/failedLoadHomeAutomationManager.py) | `HomeAutomationManagerStorageError` | failed load home automation manager | 500 | 2 |
| [`FailedRegisterHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStorageErrors/failedRegisterHomeAutomationManager.py) | `HomeAutomationManagerStorageError` | failed register home automation manager | 500 | 2 |
| [`FailedSaveHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStorageErrors/failedSaveHomeAutomationManager.py) | `HomeAutomationManagerStorageError` | failed save home automation manager | 500 | 2 |
| [`FailedUnregisterHomeAutomationManager`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerStorageErrors/failedUnregisterHomeAutomationManager.py) | `HomeAutomationManagerStorageError` | failed unregister home automation manager | 500 | 2 |

### homeAutomationManagerTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationManagerTagsError`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerTagsErrors/homeAutomationManagerTagsError.py) | `ClassTagsError`, `HomeAutomationManagerError` | home automation manager tags error | 500 | 2 |
| [`FailedAddHomeAutomationManagerTag`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerTagsErrors/failedAddHomeAutomationManagerTag.py) | `HomeAutomationManagerTagsError` | failed add home automation manager tag | 500 | 2 |
| [`FailedRemoveHomeAutomationManagerTag`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerTagsErrors/failedRemoveHomeAutomationManagerTag.py) | `HomeAutomationManagerTagsError` | failed remove home automation manager tag | 500 | 2 |
| [`FailedUpdateHomeAutomationManagerTags`](../../../classes/events/errors/homeAutomationManagerErrors/homeAutomationManagerTagsErrors/failedUpdateHomeAutomationManagerTags.py) | `HomeAutomationManagerTagsError` | failed update home automation manager tags | 500 | 2 |
