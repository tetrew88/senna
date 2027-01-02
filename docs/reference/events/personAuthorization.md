# Référence : events et erreurs, `personAuthorization`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### personAuthorizationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationEvent.py) | `ClassEvent` | person authorization event |  | 0 |

Attributs ajoutés par `PersonAuthorizationEvent` :

- `targetPersonAuthorizationReader` : personAuthorizationReader of the target person authorization (str)
- `targetPersonAuthorizationKind` : personAuthorizationKind of the target person authorization (str)

### personAuthorizationAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationAccessEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationAccessEvents/personAuthorizationAccessEvent.py) | `ClassAccessEvent`, `PersonAuthorizationEvent` | person authorization access event |  | 0 |
| [`PersonAuthorizationChecksumVerified`](../../../classes/events/personAuthorizationEvents/personAuthorizationAccessEvents/personAuthorizationChecksumVerified.py) | `PersonAuthorizationAccessEvent` | person authorization checksum verified |  | 0 |
| [`PersonAuthorizationInspected`](../../../classes/events/personAuthorizationEvents/personAuthorizationAccessEvents/personAuthorizationInspected.py) | `PersonAuthorizationAccessEvent` | person authorization inspected |  | 0 |

Attributs ajoutés par `PersonAuthorizationChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### personAuthorizationComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationComparisonEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationComparisonEvents/personAuthorizationComparisonEvent.py) | `ClassComparisonEvent`, `PersonAuthorizationEvent` | person authorization comparison event |  | 0 |
| [`PersonAuthorizationDiffChecked`](../../../classes/events/personAuthorizationEvents/personAuthorizationComparisonEvents/personAuthorizationDiffChecked.py) | `PersonAuthorizationComparisonEvent` | person authorization diff checked |  | 0 |
| [`PersonAuthorizationEqualityChecked`](../../../classes/events/personAuthorizationEvents/personAuthorizationComparisonEvents/personAuthorizationEqualityChecked.py) | `PersonAuthorizationComparisonEvent` | person authorization equality checked |  | 0 |

Attributs ajoutés par `PersonAuthorizationDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `PersonAuthorizationEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### personAuthorizationLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationLifeCycleEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationLifeCycleEvent.py) | `ClassLifeCycleEvent`, `PersonAuthorizationEvent` | person authorization life cycle event |  | 0 |
| [`PersonAuthorizationCloned`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationCloned.py) | `PersonAuthorizationLifeCycleEvent` | person authorization cloned |  | 0 |
| [`PersonAuthorizationCreated`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationCreated.py) | `PersonAuthorizationLifeCycleEvent` | person authorization created |  | 0 |
| [`PersonAuthorizationExpired`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationExpired.py) | `PersonAuthorizationLifeCycleEvent` | person authorization expired |  | 0 |
| [`PersonAuthorizationInitialized`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationInitialized.py) | `PersonAuthorizationLifeCycleEvent` | person authorization initialized |  | 0 |
| [`PersonAuthorizationTimeToLiveUpdated`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationTimeToLiveUpdated.py) | `PersonAuthorizationLifeCycleEvent` | person authorization time to live updated |  | 0 |
| [`PersonAuthorizationUpdated`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationUpdated.py) | `PersonAuthorizationLifeCycleEvent` | person authorization updated |  | 0 |
| [`PersonAuthorizationTimeToLiveResetted`](../../../classes/events/personAuthorizationEvents/personAuthorizationLifeCycleEvents/personAuthorizationTimeToLiveResetted.py) | `PersonAuthorizationTimeToLiveUpdated` | person authorization time to live resetted |  | 0 |

Attributs ajoutés par `PersonAuthorizationCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `PersonAuthorizationTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### personAuthorizationMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationMetadataEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationMetadataEvents/personAuthorizationMetadataEvent.py) | `ClassMetadataEvent`, `PersonAuthorizationEvent` | person authorization metadata event |  | 0 |
| [`PersonAuthorizationDescriptionUpdated`](../../../classes/events/personAuthorizationEvents/personAuthorizationMetadataEvents/personAuthorizationDescriptionUpdated.py) | `PersonAuthorizationMetadataEvent` | person authorization description updated |  | 0 |
| [`PersonAuthorizationExtraDataUpdated`](../../../classes/events/personAuthorizationEvents/personAuthorizationMetadataEvents/personAuthorizationExtraDataUpdated.py) | `PersonAuthorizationMetadataEvent` | person authorization extra data updated |  | 0 |
| [`PersonAuthorizationIdentityUpdated`](../../../classes/events/personAuthorizationEvents/personAuthorizationMetadataEvents/personAuthorizationIdentityUpdated.py) | `PersonAuthorizationMetadataEvent` | person authorization identity updated |  | 0 |
| [`PersonAuthorizationSourceNameUpdated`](../../../classes/events/personAuthorizationEvents/personAuthorizationMetadataEvents/personAuthorizationSourceNameUpdated.py) | `PersonAuthorizationMetadataEvent` | person authorization source name updated |  | 0 |

### personAuthorizationOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationOperationEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationOperationEvents/personAuthorizationOperationEvent.py) | `PersonAuthorizationEvent` | person authorization operation event |  | 0 |
| [`PersonAuthorizationChanged`](../../../classes/events/personAuthorizationEvents/personAuthorizationOperationEvents/personAuthorizationChanged.py) | `PersonAuthorizationOperationEvent` | person authorization changed |  | 0 |

Attributs ajoutés par `PersonAuthorizationOperationEvent` :

- `personAuthorizationAction` : person authorization operation performed (str: replace, compare)

Attributs ajoutés par `PersonAuthorizationChanged` :

- `changedPersonAuthorizationInformation` : name of the information that the program wants to read (str)
- `changedPersonAuthorizationState` : state of the access: asked, allowed or refused (str)

### personAuthorizationSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationSerializationEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationSerializationEvents/personAuthorizationSerializationEvent.py) | `ClassSerializationEvent`, `PersonAuthorizationEvent` | person authorization serialization event |  | 0 |
| [`PersonAuthorizationDeserialized`](../../../classes/events/personAuthorizationEvents/personAuthorizationSerializationEvents/personAuthorizationDeserialized.py) | `PersonAuthorizationSerializationEvent` | person authorization deserialized |  | 0 |
| [`PersonAuthorizationSerialized`](../../../classes/events/personAuthorizationEvents/personAuthorizationSerializationEvents/personAuthorizationSerialized.py) | `PersonAuthorizationSerializationEvent` | person authorization serialized |  | 0 |

### personAuthorizationStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationStateEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationStateEvent.py) | `ClassStateEvent`, `PersonAuthorizationEvent` | person authorization state event |  | 0 |
| [`PersonAuthorizationModificationDenied`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationModificationDenied.py) | `PersonAuthorizationStateEvent` | person authorization modification denied |  | 2 |
| [`PersonAuthorizationStateChanged`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationStateChanged.py) | `PersonAuthorizationStateEvent` | person authorization state changed |  | 0 |
| [`PersonAuthorizationActivated`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationActivated.py) | `PersonAuthorizationStateChanged` | person authorization activated |  | 0 |
| [`PersonAuthorizationConformityChecked`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationConformityChecked.py) | `PersonAuthorizationStateChanged` | person authorization conformity checked |  | 0 |
| [`PersonAuthorizationDisabled`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationDisabled.py) | `PersonAuthorizationStateChanged` | person authorization disabled |  | 0 |
| [`PersonAuthorizationLocked`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationLocked.py) | `PersonAuthorizationStateChanged` | person authorization locked |  | 0 |
| [`PersonAuthorizationPriorityChanged`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationPriorityChanged.py) | `PersonAuthorizationStateChanged` | person authorization priority changed |  | 0 |
| [`PersonAuthorizationUnlocked`](../../../classes/events/personAuthorizationEvents/personAuthorizationStateEvents/personAuthorizationUnlocked.py) | `PersonAuthorizationStateChanged` | person authorization unlocked |  | 0 |

### personAuthorizationStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationStorageEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationStorageEvents/personAuthorizationStorageEvent.py) | `ClassStorageEvent`, `PersonAuthorizationEvent` | person authorization storage event |  | 0 |
| [`PersonAuthorizationLoaded`](../../../classes/events/personAuthorizationEvents/personAuthorizationStorageEvents/personAuthorizationLoaded.py) | `PersonAuthorizationStorageEvent` | person authorization loaded |  | 0 |
| [`PersonAuthorizationRegistered`](../../../classes/events/personAuthorizationEvents/personAuthorizationStorageEvents/personAuthorizationRegistered.py) | `PersonAuthorizationStorageEvent` | person authorization registered |  | 0 |
| [`PersonAuthorizationSaved`](../../../classes/events/personAuthorizationEvents/personAuthorizationStorageEvents/personAuthorizationSaved.py) | `PersonAuthorizationStorageEvent` | person authorization saved |  | 0 |
| [`PersonAuthorizationUnregistered`](../../../classes/events/personAuthorizationEvents/personAuthorizationStorageEvents/personAuthorizationUnregistered.py) | `PersonAuthorizationStorageEvent` | person authorization unregistered |  | 0 |

### personAuthorizationTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationTagsEvent`](../../../classes/events/personAuthorizationEvents/personAuthorizationTagsEvents/personAuthorizationTagsEvent.py) | `ClassTagsEvent`, `PersonAuthorizationEvent` | person authorization tags event |  | 0 |
| [`PersonAuthorizationTagAdded`](../../../classes/events/personAuthorizationEvents/personAuthorizationTagsEvents/personAuthorizationTagAdded.py) | `PersonAuthorizationTagsEvent` | person authorization tag added |  | 0 |
| [`PersonAuthorizationTagRemoved`](../../../classes/events/personAuthorizationEvents/personAuthorizationTagsEvents/personAuthorizationTagRemoved.py) | `PersonAuthorizationTagsEvent` | person authorization tag removed |  | 0 |
| [`PersonAuthorizationTagsUpdated`](../../../classes/events/personAuthorizationEvents/personAuthorizationTagsEvents/personAuthorizationTagsUpdated.py) | `PersonAuthorizationTagsEvent` | person authorization tags updated |  | 0 |

## Erreurs

### personAuthorizationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationError.py) | `PersonAuthorizationEvent`, `ClassError` | person authorization error |  | 0 |
| [`PersonAuthorizationAttributeNotConform`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationAttributeNotConform.py) | `ClassAttributeNotConform`, `PersonAuthorizationError` | person authorization attribute not conform | 422 | 2 |
| [`PersonAuthorizationNotConform`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationNotConform.py) | `ClassNotConform`, `PersonAuthorizationError` | person authorization not conform | 422 | 3 |

### personAuthorizationAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationAccessError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationAccessErrors/personAuthorizationAccessError.py) | `ClassAccessError`, `PersonAuthorizationError` | person authorization access error | 403 | 2 |
| [`FailedCheckPersonAuthorizationChecksum`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationAccessErrors/failedCheckPersonAuthorizationChecksum.py) | `PersonAuthorizationAccessError` | failed check person authorization checksum | 500 | 2 |
| [`FailedInspectPersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationAccessErrors/failedInspectPersonAuthorization.py) | `PersonAuthorizationAccessError` | failed inspect person authorization | 500 | 2 |
| [`InvalidPersonAuthorizationChecksum`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationAccessErrors/invalidPersonAuthorizationChecksum.py) | `PersonAuthorizationAccessError` | invalid person authorization checksum | 422 | 3 |
| [`PersonAuthorizationAccessDenied`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationAccessErrors/personAuthorizationAccessDenied.py) | `PersonAuthorizationAccessError` | person authorization access denied | 403 | 3 |

Attributs ajoutés par `InvalidPersonAuthorizationChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### personAuthorizationComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationComparisonError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationComparisonErrors/personAuthorizationComparisonError.py) | `ClassComparisonError`, `PersonAuthorizationError` | person authorization comparison error | 500 | 2 |
| [`FailedCheckPersonAuthorizationDiff`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationComparisonErrors/failedCheckPersonAuthorizationDiff.py) | `PersonAuthorizationComparisonError` | failed check person authorization diff | 500 | 2 |
| [`FailedCheckPersonAuthorizationEquality`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationComparisonErrors/failedCheckPersonAuthorizationEquality.py) | `PersonAuthorizationComparisonError` | failed check person authorization equality | 500 | 2 |
| [`IncompatiblePersonAuthorizationComparison`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationComparisonErrors/incompatiblePersonAuthorizationComparison.py) | `PersonAuthorizationComparisonError` | incompatible person authorization comparison | 422 | 2 |

### personAuthorizationLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationLifeCycleError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/personAuthorizationLifeCycleError.py) | `ClassLifeCycleError`, `PersonAuthorizationError` | person authorization life cycle error | 500 | 2 |
| [`FailedClonePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/failedClonePersonAuthorization.py) | `PersonAuthorizationLifeCycleError` | failed clone person authorization | 500 | 2 |
| [`FailedCreatePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/failedCreatePersonAuthorization.py) | `PersonAuthorizationLifeCycleError` | failed create person authorization | 500 | 2 |
| [`FailedInitializePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/failedInitializePersonAuthorization.py) | `PersonAuthorizationLifeCycleError` | failed initialize person authorization | 500 | 2 |
| [`FailedResetPersonAuthorizationTimeToLive`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/failedResetPersonAuthorizationTimeToLive.py) | `PersonAuthorizationLifeCycleError` | failed reset person authorization time to live | 500 | 2 |
| [`FailedUpdatePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/failedUpdatePersonAuthorization.py) | `PersonAuthorizationLifeCycleError` | failed update person authorization | 500 | 2 |
| [`FailedUpdatePersonAuthorizationTimeToLive`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/failedUpdatePersonAuthorizationTimeToLive.py) | `PersonAuthorizationLifeCycleError` | failed update person authorization time to live | 500 | 2 |
| [`PersonAuthorizationExpiredError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationLifeCycleErrors/personAuthorizationExpiredError.py) | `PersonAuthorizationLifeCycleError` | person authorization expired error | 410 | 2 |

### personAuthorizationMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationMetadataError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationMetadataErrors/personAuthorizationMetadataError.py) | `ClassMetadataError`, `PersonAuthorizationError` | person authorization metadata error | 500 | 2 |
| [`FailedUpdatePersonAuthorizationDescription`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationMetadataErrors/failedUpdatePersonAuthorizationDescription.py) | `PersonAuthorizationMetadataError` | failed update person authorization description | 500 | 2 |
| [`FailedUpdatePersonAuthorizationExtraData`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationMetadataErrors/failedUpdatePersonAuthorizationExtraData.py) | `PersonAuthorizationMetadataError` | failed update person authorization extra data | 500 | 2 |
| [`FailedUpdatePersonAuthorizationIdentity`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationMetadataErrors/failedUpdatePersonAuthorizationIdentity.py) | `PersonAuthorizationMetadataError` | failed update person authorization identity | 500 | 2 |
| [`FailedUpdatePersonAuthorizationSourceName`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationMetadataErrors/failedUpdatePersonAuthorizationSourceName.py) | `PersonAuthorizationMetadataError` | failed update person authorization source name | 500 | 2 |

### personAuthorizationOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationOperationError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationOperationErrors/personAuthorizationOperationError.py) | `PersonAuthorizationOperationEvent`, `PersonAuthorizationError` | person authorization operation error |  | 0 |
| [`FailedChangePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationOperationErrors/failedChangePersonAuthorization.py) | `PersonAuthorizationOperationError` | failed change person authorization | 500 | 2 |
| [`PersonAuthorizationAlreadyExists`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationOperationErrors/personAuthorizationAlreadyExists.py) | `PersonAuthorizationOperationError` | person authorization already exists | 409 | 2 |
| [`PersonAuthorizationNotFound`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationOperationErrors/personAuthorizationNotFound.py) | `PersonAuthorizationOperationError` | person authorization not found | 404 | 2 |
| [`PersonAuthorizationRefused`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationOperationErrors/personAuthorizationRefused.py) | `PersonAuthorizationOperationError` | person authorization refused | 403 | 2 |

Attributs ajoutés par `FailedChangePersonAuthorization` :

- `changedPersonAuthorizationInformation` : name of the right which could not be changed (str)
- `changedPersonAuthorizationState` : state asked: allowed, refused, or default (the one of its category) (str)

Attributs ajoutés par `PersonAuthorizationRefused` :

- `refusedPersonAuthorizationInformation` : name of the information that the program can not read (str)
- `refusedPersonName` : name of the person, "" if it is not known (str)

### personAuthorizationSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationSerializationError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationSerializationErrors/personAuthorizationSerializationError.py) | `ClassSerializationError`, `PersonAuthorizationError` | person authorization serialization error | 500 | 2 |
| [`FailedDeserializePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationSerializationErrors/failedDeserializePersonAuthorization.py) | `PersonAuthorizationSerializationError` | failed deserialize person authorization | 422 | 2 |
| [`FailedSerializePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationSerializationErrors/failedSerializePersonAuthorization.py) | `PersonAuthorizationSerializationError` | failed serialize person authorization | 500 | 2 |

### personAuthorizationStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationStateError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/personAuthorizationStateError.py) | `ClassStateError`, `PersonAuthorizationError` | person authorization state error |  | 0 |
| [`FailedActivatePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/failedActivatePersonAuthorization.py) | `PersonAuthorizationStateError` | failed activate person authorization | 500 | 2 |
| [`FailedChangePersonAuthorizationPriority`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/failedChangePersonAuthorizationPriority.py) | `PersonAuthorizationStateError` | failed change person authorization priority | 500 | 2 |
| [`FailedChangePersonAuthorizationState`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/failedChangePersonAuthorizationState.py) | `PersonAuthorizationStateError` | failed change person authorization state | 500 | 2 |
| [`FailedCheckPersonAuthorizationConformity`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/failedCheckPersonAuthorizationConformity.py) | `PersonAuthorizationStateError` | failed check person authorization conformity | 500 | 2 |
| [`FailedDisablePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/failedDisablePersonAuthorization.py) | `PersonAuthorizationStateError` | failed disable person authorization | 500 | 2 |
| [`FailedLockPersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/failedLockPersonAuthorization.py) | `PersonAuthorizationStateError` | failed lock person authorization | 500 | 2 |
| [`FailedUnlockPersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/failedUnlockPersonAuthorization.py) | `PersonAuthorizationStateError` | failed unlock person authorization | 500 | 2 |
| [`PersonAuthorizationActiveError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/personAuthorizationActiveError.py) | `PersonAuthorizationStateError` | person authorization active error | 409 | 2 |
| [`PersonAuthorizationInactiveError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/personAuthorizationInactiveError.py) | `PersonAuthorizationStateError` | person authorization inactive error | 409 | 2 |
| [`PersonAuthorizationLockedError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/personAuthorizationLockedError.py) | `PersonAuthorizationStateError` | person authorization locked error | 423 | 2 |
| [`PersonAuthorizationPriorityError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/personAuthorizationPriorityError.py) | `PersonAuthorizationStateError` | person authorization priority error | 403 | 2 |
| [`PersonAuthorizationReadOnlyError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/personAuthorizationReadOnlyError.py) | `PersonAuthorizationStateError` | person authorization read only error | 403 | 2 |
| [`PersonAuthorizationUnlockedError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStateErrors/personAuthorizationUnlockedError.py) | `PersonAuthorizationStateError` | person authorization unlocked error | 409 | 2 |

### personAuthorizationStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationStorageError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStorageErrors/personAuthorizationStorageError.py) | `ClassStorageError`, `PersonAuthorizationError` | person authorization storage error | 500 | 2 |
| [`FailedLoadPersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStorageErrors/failedLoadPersonAuthorization.py) | `PersonAuthorizationStorageError` | failed load person authorization | 500 | 2 |
| [`FailedRegisterPersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStorageErrors/failedRegisterPersonAuthorization.py) | `PersonAuthorizationStorageError` | failed register person authorization | 500 | 2 |
| [`FailedSavePersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStorageErrors/failedSavePersonAuthorization.py) | `PersonAuthorizationStorageError` | failed save person authorization | 500 | 2 |
| [`FailedUnregisterPersonAuthorization`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationStorageErrors/failedUnregisterPersonAuthorization.py) | `PersonAuthorizationStorageError` | failed unregister person authorization | 500 | 2 |

### personAuthorizationTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAuthorizationTagsError`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationTagsErrors/personAuthorizationTagsError.py) | `ClassTagsError`, `PersonAuthorizationError` | person authorization tags error | 500 | 2 |
| [`FailedAddPersonAuthorizationTag`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationTagsErrors/failedAddPersonAuthorizationTag.py) | `PersonAuthorizationTagsError` | failed add person authorization tag | 500 | 2 |
| [`FailedRemovePersonAuthorizationTag`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationTagsErrors/failedRemovePersonAuthorizationTag.py) | `PersonAuthorizationTagsError` | failed remove person authorization tag | 500 | 2 |
| [`FailedUpdatePersonAuthorizationTags`](../../../classes/events/errors/personAuthorizationErrors/personAuthorizationTagsErrors/failedUpdatePersonAuthorizationTags.py) | `PersonAuthorizationTagsError` | failed update person authorization tags | 500 | 2 |
