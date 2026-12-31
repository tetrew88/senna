# Référence : events et erreurs, `elementManager`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### elementManagerEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerEvent`](../../../classes/events/elementManagerEvents/elementManagerEvent.py) | `ClassEvent` | element manager event |  | 0 |

Attributs ajoutés par `ElementManagerEvent` :

- `targetManagerName` : managerName of the target element manager (str)
- `targetManagerIsOpen` : managerIsOpen of the target element manager (bool)

### elementManagerAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerAccessEvent`](../../../classes/events/elementManagerEvents/elementManagerAccessEvents/elementManagerAccessEvent.py) | `ClassAccessEvent`, `ElementManagerEvent` | element manager access event |  | 0 |
| [`ElementManagerChecksumVerified`](../../../classes/events/elementManagerEvents/elementManagerAccessEvents/elementManagerChecksumVerified.py) | `ElementManagerAccessEvent` | element manager checksum verified |  | 0 |
| [`ElementManagerInspected`](../../../classes/events/elementManagerEvents/elementManagerAccessEvents/elementManagerInspected.py) | `ElementManagerAccessEvent` | element manager inspected |  | 0 |

Attributs ajoutés par `ElementManagerChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### elementManagerComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerComparisonEvent`](../../../classes/events/elementManagerEvents/elementManagerComparisonEvents/elementManagerComparisonEvent.py) | `ClassComparisonEvent`, `ElementManagerEvent` | element manager comparison event |  | 0 |
| [`ElementManagerDiffChecked`](../../../classes/events/elementManagerEvents/elementManagerComparisonEvents/elementManagerDiffChecked.py) | `ElementManagerComparisonEvent` | element manager diff checked |  | 0 |
| [`ElementManagerEqualityChecked`](../../../classes/events/elementManagerEvents/elementManagerComparisonEvents/elementManagerEqualityChecked.py) | `ElementManagerComparisonEvent` | element manager equality checked |  | 0 |

Attributs ajoutés par `ElementManagerDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ElementManagerEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### elementManagerLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerLifeCycleEvent`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ElementManagerEvent` | element manager life cycle event |  | 0 |
| [`ElementManagerCloned`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerCloned.py) | `ElementManagerLifeCycleEvent` | element manager cloned |  | 0 |
| [`ElementManagerCreated`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerCreated.py) | `ElementManagerLifeCycleEvent` | element manager created |  | 0 |
| [`ElementManagerExpired`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerExpired.py) | `ElementManagerLifeCycleEvent` | element manager expired |  | 0 |
| [`ElementManagerInitialized`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerInitialized.py) | `ElementManagerLifeCycleEvent` | element manager initialized |  | 0 |
| [`ElementManagerTimeToLiveUpdated`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerTimeToLiveUpdated.py) | `ElementManagerLifeCycleEvent` | element manager time to live updated |  | 0 |
| [`ElementManagerUpdated`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerUpdated.py) | `ElementManagerLifeCycleEvent` | element manager updated |  | 0 |
| [`ElementManagerTimeToLiveResetted`](../../../classes/events/elementManagerEvents/elementManagerLifeCycleEvents/elementManagerTimeToLiveResetted.py) | `ElementManagerTimeToLiveUpdated` | element manager time to live resetted |  | 0 |

Attributs ajoutés par `ElementManagerCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ElementManagerTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### elementManagerMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerMetadataEvent`](../../../classes/events/elementManagerEvents/elementManagerMetadataEvents/elementManagerMetadataEvent.py) | `ClassMetadataEvent`, `ElementManagerEvent` | element manager metadata event |  | 0 |
| [`ElementManagerDescriptionUpdated`](../../../classes/events/elementManagerEvents/elementManagerMetadataEvents/elementManagerDescriptionUpdated.py) | `ElementManagerMetadataEvent` | element manager description updated |  | 0 |
| [`ElementManagerExtraDataUpdated`](../../../classes/events/elementManagerEvents/elementManagerMetadataEvents/elementManagerExtraDataUpdated.py) | `ElementManagerMetadataEvent` | element manager extra data updated |  | 0 |
| [`ElementManagerIdentityUpdated`](../../../classes/events/elementManagerEvents/elementManagerMetadataEvents/elementManagerIdentityUpdated.py) | `ElementManagerMetadataEvent` | element manager identity updated |  | 0 |
| [`ElementManagerSourceNameUpdated`](../../../classes/events/elementManagerEvents/elementManagerMetadataEvents/elementManagerSourceNameUpdated.py) | `ElementManagerMetadataEvent` | element manager source name updated |  | 0 |

### elementManagerOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerOperationEvent`](../../../classes/events/elementManagerEvents/elementManagerOperationEvents/elementManagerOperationEvent.py) | `ElementManagerEvent` | element manager operation event |  | 0 |
| [`ElementManagerOpened`](../../../classes/events/elementManagerEvents/elementManagerOperationEvents/elementManagerOpened.py) | `ElementManagerOperationEvent` | element manager opened |  | 0 |

Attributs ajoutés par `ElementManagerOperationEvent` :

- `elementManagerAction` : element manager operation performed (str: open)

### elementManagerSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerSerializationEvent`](../../../classes/events/elementManagerEvents/elementManagerSerializationEvents/elementManagerSerializationEvent.py) | `ClassSerializationEvent`, `ElementManagerEvent` | element manager serialization event |  | 0 |
| [`ElementManagerDeserialized`](../../../classes/events/elementManagerEvents/elementManagerSerializationEvents/elementManagerDeserialized.py) | `ElementManagerSerializationEvent` | element manager deserialized |  | 0 |
| [`ElementManagerSerialized`](../../../classes/events/elementManagerEvents/elementManagerSerializationEvents/elementManagerSerialized.py) | `ElementManagerSerializationEvent` | element manager serialized |  | 0 |

### elementManagerStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerStateEvent`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerStateEvent.py) | `ClassStateEvent`, `ElementManagerEvent` | element manager state event |  | 0 |
| [`ElementManagerModificationDenied`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerModificationDenied.py) | `ElementManagerStateEvent` | element manager modification denied |  | 2 |
| [`ElementManagerStateChanged`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerStateChanged.py) | `ElementManagerStateEvent` | element manager state changed |  | 0 |
| [`ElementManagerActivated`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerActivated.py) | `ElementManagerStateChanged` | element manager activated |  | 0 |
| [`ElementManagerConformityChecked`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerConformityChecked.py) | `ElementManagerStateChanged` | element manager conformity checked |  | 0 |
| [`ElementManagerDisabled`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerDisabled.py) | `ElementManagerStateChanged` | element manager disabled |  | 0 |
| [`ElementManagerLocked`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerLocked.py) | `ElementManagerStateChanged` | element manager locked |  | 0 |
| [`ElementManagerPriorityChanged`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerPriorityChanged.py) | `ElementManagerStateChanged` | element manager priority changed |  | 0 |
| [`ElementManagerUnlocked`](../../../classes/events/elementManagerEvents/elementManagerStateEvents/elementManagerUnlocked.py) | `ElementManagerStateChanged` | element manager unlocked |  | 0 |

### elementManagerStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerStorageEvent`](../../../classes/events/elementManagerEvents/elementManagerStorageEvents/elementManagerStorageEvent.py) | `ClassStorageEvent`, `ElementManagerEvent` | element manager storage event |  | 0 |
| [`ElementManagerLoaded`](../../../classes/events/elementManagerEvents/elementManagerStorageEvents/elementManagerLoaded.py) | `ElementManagerStorageEvent` | element manager loaded |  | 0 |
| [`ElementManagerRegistered`](../../../classes/events/elementManagerEvents/elementManagerStorageEvents/elementManagerRegistered.py) | `ElementManagerStorageEvent` | element manager registered |  | 0 |
| [`ElementManagerSaved`](../../../classes/events/elementManagerEvents/elementManagerStorageEvents/elementManagerSaved.py) | `ElementManagerStorageEvent` | element manager saved |  | 0 |
| [`ElementManagerUnregistered`](../../../classes/events/elementManagerEvents/elementManagerStorageEvents/elementManagerUnregistered.py) | `ElementManagerStorageEvent` | element manager unregistered |  | 0 |

### elementManagerTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerTagsEvent`](../../../classes/events/elementManagerEvents/elementManagerTagsEvents/elementManagerTagsEvent.py) | `ClassTagsEvent`, `ElementManagerEvent` | element manager tags event |  | 0 |
| [`ElementManagerTagAdded`](../../../classes/events/elementManagerEvents/elementManagerTagsEvents/elementManagerTagAdded.py) | `ElementManagerTagsEvent` | element manager tag added |  | 0 |
| [`ElementManagerTagRemoved`](../../../classes/events/elementManagerEvents/elementManagerTagsEvents/elementManagerTagRemoved.py) | `ElementManagerTagsEvent` | element manager tag removed |  | 0 |
| [`ElementManagerTagsUpdated`](../../../classes/events/elementManagerEvents/elementManagerTagsEvents/elementManagerTagsUpdated.py) | `ElementManagerTagsEvent` | element manager tags updated |  | 0 |

## Erreurs

### elementManagerErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerError`](../../../classes/events/errors/elementManagerErrors/elementManagerError.py) | `ElementManagerEvent`, `ClassError` | element manager error |  | 0 |
| [`ElementManagerAttributeNotConform`](../../../classes/events/errors/elementManagerErrors/elementManagerAttributeNotConform.py) | `ClassAttributeNotConform`, `ElementManagerError` | element manager attribute not conform | 422 | 2 |
| [`ElementManagerNotConform`](../../../classes/events/errors/elementManagerErrors/elementManagerNotConform.py) | `ClassNotConform`, `ElementManagerError` | element manager not conform | 422 | 3 |

### elementManagerAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerAccessError`](../../../classes/events/errors/elementManagerErrors/elementManagerAccessErrors/elementManagerAccessError.py) | `ClassAccessError`, `ElementManagerError` | element manager access error | 403 | 2 |
| [`ElementManagerAccessDenied`](../../../classes/events/errors/elementManagerErrors/elementManagerAccessErrors/elementManagerAccessDenied.py) | `ElementManagerAccessError` | element manager access denied | 403 | 3 |
| [`FailedCheckElementManagerChecksum`](../../../classes/events/errors/elementManagerErrors/elementManagerAccessErrors/failedCheckElementManagerChecksum.py) | `ElementManagerAccessError` | failed check element manager checksum | 500 | 2 |
| [`FailedInspectElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerAccessErrors/failedInspectElementManager.py) | `ElementManagerAccessError` | failed inspect element manager | 500 | 2 |
| [`InvalidElementManagerChecksum`](../../../classes/events/errors/elementManagerErrors/elementManagerAccessErrors/invalidElementManagerChecksum.py) | `ElementManagerAccessError` | invalid element manager checksum | 422 | 3 |

Attributs ajoutés par `InvalidElementManagerChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### elementManagerComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerComparisonError`](../../../classes/events/errors/elementManagerErrors/elementManagerComparisonErrors/elementManagerComparisonError.py) | `ClassComparisonError`, `ElementManagerError` | element manager comparison error | 500 | 2 |
| [`FailedCheckElementManagerDiff`](../../../classes/events/errors/elementManagerErrors/elementManagerComparisonErrors/failedCheckElementManagerDiff.py) | `ElementManagerComparisonError` | failed check element manager diff | 500 | 2 |
| [`FailedCheckElementManagerEquality`](../../../classes/events/errors/elementManagerErrors/elementManagerComparisonErrors/failedCheckElementManagerEquality.py) | `ElementManagerComparisonError` | failed check element manager equality | 500 | 2 |
| [`IncompatibleElementManagerComparison`](../../../classes/events/errors/elementManagerErrors/elementManagerComparisonErrors/incompatibleElementManagerComparison.py) | `ElementManagerComparisonError` | incompatible element manager comparison | 422 | 2 |

### elementManagerLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerLifeCycleError`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/elementManagerLifeCycleError.py) | `ClassLifeCycleError`, `ElementManagerError` | element manager life cycle error | 500 | 2 |
| [`ElementManagerExpiredError`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/elementManagerExpiredError.py) | `ElementManagerLifeCycleError` | element manager expired error | 410 | 2 |
| [`FailedCloneElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/failedCloneElementManager.py) | `ElementManagerLifeCycleError` | failed clone element manager | 500 | 2 |
| [`FailedCreateElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/failedCreateElementManager.py) | `ElementManagerLifeCycleError` | failed create element manager | 500 | 2 |
| [`FailedInitializeElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/failedInitializeElementManager.py) | `ElementManagerLifeCycleError` | failed initialize element manager | 500 | 2 |
| [`FailedResetElementManagerTimeToLive`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/failedResetElementManagerTimeToLive.py) | `ElementManagerLifeCycleError` | failed reset element manager time to live | 500 | 2 |
| [`FailedUpdateElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/failedUpdateElementManager.py) | `ElementManagerLifeCycleError` | failed update element manager | 500 | 2 |
| [`FailedUpdateElementManagerTimeToLive`](../../../classes/events/errors/elementManagerErrors/elementManagerLifeCycleErrors/failedUpdateElementManagerTimeToLive.py) | `ElementManagerLifeCycleError` | failed update element manager time to live | 500 | 2 |

### elementManagerMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerMetadataError`](../../../classes/events/errors/elementManagerErrors/elementManagerMetadataErrors/elementManagerMetadataError.py) | `ClassMetadataError`, `ElementManagerError` | element manager metadata error | 500 | 2 |
| [`FailedUpdateElementManagerDescription`](../../../classes/events/errors/elementManagerErrors/elementManagerMetadataErrors/failedUpdateElementManagerDescription.py) | `ElementManagerMetadataError` | failed update element manager description | 500 | 2 |
| [`FailedUpdateElementManagerExtraData`](../../../classes/events/errors/elementManagerErrors/elementManagerMetadataErrors/failedUpdateElementManagerExtraData.py) | `ElementManagerMetadataError` | failed update element manager extra data | 500 | 2 |
| [`FailedUpdateElementManagerIdentity`](../../../classes/events/errors/elementManagerErrors/elementManagerMetadataErrors/failedUpdateElementManagerIdentity.py) | `ElementManagerMetadataError` | failed update element manager identity | 500 | 2 |
| [`FailedUpdateElementManagerSourceName`](../../../classes/events/errors/elementManagerErrors/elementManagerMetadataErrors/failedUpdateElementManagerSourceName.py) | `ElementManagerMetadataError` | failed update element manager source name | 500 | 2 |

### elementManagerOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerOperationError`](../../../classes/events/errors/elementManagerErrors/elementManagerOperationErrors/elementManagerOperationError.py) | `ElementManagerOperationEvent`, `ElementManagerError` | element manager operation error |  | 0 |
| [`FailedOpenElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerOperationErrors/failedOpenElementManager.py) | `ElementManagerOperationError` | failed open element manager | 500 | 2 |

### elementManagerSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerSerializationError`](../../../classes/events/errors/elementManagerErrors/elementManagerSerializationErrors/elementManagerSerializationError.py) | `ClassSerializationError`, `ElementManagerError` | element manager serialization error | 500 | 2 |
| [`FailedDeserializeElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerSerializationErrors/failedDeserializeElementManager.py) | `ElementManagerSerializationError` | failed deserialize element manager | 422 | 2 |
| [`FailedSerializeElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerSerializationErrors/failedSerializeElementManager.py) | `ElementManagerSerializationError` | failed serialize element manager | 500 | 2 |

### elementManagerStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerStateError`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/elementManagerStateError.py) | `ClassStateError`, `ElementManagerError` | element manager state error |  | 0 |
| [`ElementManagerActiveError`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/elementManagerActiveError.py) | `ElementManagerStateError` | element manager active error | 409 | 2 |
| [`ElementManagerInactiveError`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/elementManagerInactiveError.py) | `ElementManagerStateError` | element manager inactive error | 409 | 2 |
| [`ElementManagerLockedError`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/elementManagerLockedError.py) | `ElementManagerStateError` | element manager locked error | 423 | 2 |
| [`ElementManagerPriorityError`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/elementManagerPriorityError.py) | `ElementManagerStateError` | element manager priority error | 403 | 2 |
| [`ElementManagerReadOnlyError`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/elementManagerReadOnlyError.py) | `ElementManagerStateError` | element manager read only error | 403 | 2 |
| [`ElementManagerUnlockedError`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/elementManagerUnlockedError.py) | `ElementManagerStateError` | element manager unlocked error | 409 | 2 |
| [`FailedActivateElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/failedActivateElementManager.py) | `ElementManagerStateError` | failed activate element manager | 500 | 2 |
| [`FailedChangeElementManagerPriority`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/failedChangeElementManagerPriority.py) | `ElementManagerStateError` | failed change element manager priority | 500 | 2 |
| [`FailedChangeElementManagerState`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/failedChangeElementManagerState.py) | `ElementManagerStateError` | failed change element manager state | 500 | 2 |
| [`FailedCheckElementManagerConformity`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/failedCheckElementManagerConformity.py) | `ElementManagerStateError` | failed check element manager conformity | 500 | 2 |
| [`FailedDisableElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/failedDisableElementManager.py) | `ElementManagerStateError` | failed disable element manager | 500 | 2 |
| [`FailedLockElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/failedLockElementManager.py) | `ElementManagerStateError` | failed lock element manager | 500 | 2 |
| [`FailedUnlockElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStateErrors/failedUnlockElementManager.py) | `ElementManagerStateError` | failed unlock element manager | 500 | 2 |

### elementManagerStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerStorageError`](../../../classes/events/errors/elementManagerErrors/elementManagerStorageErrors/elementManagerStorageError.py) | `ClassStorageError`, `ElementManagerError` | element manager storage error | 500 | 2 |
| [`FailedLoadElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStorageErrors/failedLoadElementManager.py) | `ElementManagerStorageError` | failed load element manager | 500 | 2 |
| [`FailedRegisterElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStorageErrors/failedRegisterElementManager.py) | `ElementManagerStorageError` | failed register element manager | 500 | 2 |
| [`FailedSaveElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStorageErrors/failedSaveElementManager.py) | `ElementManagerStorageError` | failed save element manager | 500 | 2 |
| [`FailedUnregisterElementManager`](../../../classes/events/errors/elementManagerErrors/elementManagerStorageErrors/failedUnregisterElementManager.py) | `ElementManagerStorageError` | failed unregister element manager | 500 | 2 |

### elementManagerTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ElementManagerTagsError`](../../../classes/events/errors/elementManagerErrors/elementManagerTagsErrors/elementManagerTagsError.py) | `ClassTagsError`, `ElementManagerError` | element manager tags error | 500 | 2 |
| [`FailedAddElementManagerTag`](../../../classes/events/errors/elementManagerErrors/elementManagerTagsErrors/failedAddElementManagerTag.py) | `ElementManagerTagsError` | failed add element manager tag | 500 | 2 |
| [`FailedRemoveElementManagerTag`](../../../classes/events/errors/elementManagerErrors/elementManagerTagsErrors/failedRemoveElementManagerTag.py) | `ElementManagerTagsError` | failed remove element manager tag | 500 | 2 |
| [`FailedUpdateElementManagerTags`](../../../classes/events/errors/elementManagerErrors/elementManagerTagsErrors/failedUpdateElementManagerTags.py) | `ElementManagerTagsError` | failed update element manager tags | 500 | 2 |
