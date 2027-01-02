# Référence : events et erreurs, `personPreference`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### personPreferenceEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceEvent`](../../../classes/events/personPreferenceEvents/personPreferenceEvent.py) | `ClassEvent` | person preference event |  | 0 |

Attributs ajoutés par `PersonPreferenceEvent` :

- `targetPersonPreferenceName` : personPreferenceName of the target person preference (str)
- `targetPersonPreferenceText` : personPreferenceText of the target person preference (str)

### personPreferenceAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceAccessEvent`](../../../classes/events/personPreferenceEvents/personPreferenceAccessEvents/personPreferenceAccessEvent.py) | `ClassAccessEvent`, `PersonPreferenceEvent` | person preference access event |  | 0 |
| [`PersonPreferenceChecksumVerified`](../../../classes/events/personPreferenceEvents/personPreferenceAccessEvents/personPreferenceChecksumVerified.py) | `PersonPreferenceAccessEvent` | person preference checksum verified |  | 0 |
| [`PersonPreferenceInspected`](../../../classes/events/personPreferenceEvents/personPreferenceAccessEvents/personPreferenceInspected.py) | `PersonPreferenceAccessEvent` | person preference inspected |  | 0 |

Attributs ajoutés par `PersonPreferenceChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### personPreferenceComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceComparisonEvent`](../../../classes/events/personPreferenceEvents/personPreferenceComparisonEvents/personPreferenceComparisonEvent.py) | `ClassComparisonEvent`, `PersonPreferenceEvent` | person preference comparison event |  | 0 |
| [`PersonPreferenceDiffChecked`](../../../classes/events/personPreferenceEvents/personPreferenceComparisonEvents/personPreferenceDiffChecked.py) | `PersonPreferenceComparisonEvent` | person preference diff checked |  | 0 |
| [`PersonPreferenceEqualityChecked`](../../../classes/events/personPreferenceEvents/personPreferenceComparisonEvents/personPreferenceEqualityChecked.py) | `PersonPreferenceComparisonEvent` | person preference equality checked |  | 0 |

Attributs ajoutés par `PersonPreferenceDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `PersonPreferenceEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### personPreferenceLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceLifeCycleEvent`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceLifeCycleEvent.py) | `ClassLifeCycleEvent`, `PersonPreferenceEvent` | person preference life cycle event |  | 0 |
| [`PersonPreferenceCloned`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceCloned.py) | `PersonPreferenceLifeCycleEvent` | person preference cloned |  | 0 |
| [`PersonPreferenceCreated`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceCreated.py) | `PersonPreferenceLifeCycleEvent` | person preference created |  | 0 |
| [`PersonPreferenceExpired`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceExpired.py) | `PersonPreferenceLifeCycleEvent` | person preference expired |  | 0 |
| [`PersonPreferenceInitialized`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceInitialized.py) | `PersonPreferenceLifeCycleEvent` | person preference initialized |  | 0 |
| [`PersonPreferenceTimeToLiveUpdated`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceTimeToLiveUpdated.py) | `PersonPreferenceLifeCycleEvent` | person preference time to live updated |  | 0 |
| [`PersonPreferenceUpdated`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceUpdated.py) | `PersonPreferenceLifeCycleEvent` | person preference updated |  | 0 |
| [`PersonPreferenceTimeToLiveResetted`](../../../classes/events/personPreferenceEvents/personPreferenceLifeCycleEvents/personPreferenceTimeToLiveResetted.py) | `PersonPreferenceTimeToLiveUpdated` | person preference time to live resetted |  | 0 |

Attributs ajoutés par `PersonPreferenceCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `PersonPreferenceTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### personPreferenceMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceMetadataEvent`](../../../classes/events/personPreferenceEvents/personPreferenceMetadataEvents/personPreferenceMetadataEvent.py) | `ClassMetadataEvent`, `PersonPreferenceEvent` | person preference metadata event |  | 0 |
| [`PersonPreferenceDescriptionUpdated`](../../../classes/events/personPreferenceEvents/personPreferenceMetadataEvents/personPreferenceDescriptionUpdated.py) | `PersonPreferenceMetadataEvent` | person preference description updated |  | 0 |
| [`PersonPreferenceExtraDataUpdated`](../../../classes/events/personPreferenceEvents/personPreferenceMetadataEvents/personPreferenceExtraDataUpdated.py) | `PersonPreferenceMetadataEvent` | person preference extra data updated |  | 0 |
| [`PersonPreferenceIdentityUpdated`](../../../classes/events/personPreferenceEvents/personPreferenceMetadataEvents/personPreferenceIdentityUpdated.py) | `PersonPreferenceMetadataEvent` | person preference identity updated |  | 0 |
| [`PersonPreferenceSourceNameUpdated`](../../../classes/events/personPreferenceEvents/personPreferenceMetadataEvents/personPreferenceSourceNameUpdated.py) | `PersonPreferenceMetadataEvent` | person preference source name updated |  | 0 |

### personPreferenceOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceOperationEvent`](../../../classes/events/personPreferenceEvents/personPreferenceOperationEvents/personPreferenceOperationEvent.py) | `PersonPreferenceEvent` | person preference operation event |  | 0 |

Attributs ajoutés par `PersonPreferenceOperationEvent` :

- `personPreferenceAction` : person preference operation performed (str: replace, compare)

### personPreferenceSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceSerializationEvent`](../../../classes/events/personPreferenceEvents/personPreferenceSerializationEvents/personPreferenceSerializationEvent.py) | `ClassSerializationEvent`, `PersonPreferenceEvent` | person preference serialization event |  | 0 |
| [`PersonPreferenceDeserialized`](../../../classes/events/personPreferenceEvents/personPreferenceSerializationEvents/personPreferenceDeserialized.py) | `PersonPreferenceSerializationEvent` | person preference deserialized |  | 0 |
| [`PersonPreferenceSerialized`](../../../classes/events/personPreferenceEvents/personPreferenceSerializationEvents/personPreferenceSerialized.py) | `PersonPreferenceSerializationEvent` | person preference serialized |  | 0 |

### personPreferenceStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceStateEvent`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceStateEvent.py) | `ClassStateEvent`, `PersonPreferenceEvent` | person preference state event |  | 0 |
| [`PersonPreferenceModificationDenied`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceModificationDenied.py) | `PersonPreferenceStateEvent` | person preference modification denied |  | 2 |
| [`PersonPreferenceStateChanged`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceStateChanged.py) | `PersonPreferenceStateEvent` | person preference state changed |  | 0 |
| [`PersonPreferenceActivated`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceActivated.py) | `PersonPreferenceStateChanged` | person preference activated |  | 0 |
| [`PersonPreferenceConformityChecked`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceConformityChecked.py) | `PersonPreferenceStateChanged` | person preference conformity checked |  | 0 |
| [`PersonPreferenceDisabled`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceDisabled.py) | `PersonPreferenceStateChanged` | person preference disabled |  | 0 |
| [`PersonPreferenceLocked`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceLocked.py) | `PersonPreferenceStateChanged` | person preference locked |  | 0 |
| [`PersonPreferencePriorityChanged`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferencePriorityChanged.py) | `PersonPreferenceStateChanged` | person preference priority changed |  | 0 |
| [`PersonPreferenceUnlocked`](../../../classes/events/personPreferenceEvents/personPreferenceStateEvents/personPreferenceUnlocked.py) | `PersonPreferenceStateChanged` | person preference unlocked |  | 0 |

### personPreferenceStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceStorageEvent`](../../../classes/events/personPreferenceEvents/personPreferenceStorageEvents/personPreferenceStorageEvent.py) | `ClassStorageEvent`, `PersonPreferenceEvent` | person preference storage event |  | 0 |
| [`PersonPreferenceLoaded`](../../../classes/events/personPreferenceEvents/personPreferenceStorageEvents/personPreferenceLoaded.py) | `PersonPreferenceStorageEvent` | person preference loaded |  | 0 |
| [`PersonPreferenceRegistered`](../../../classes/events/personPreferenceEvents/personPreferenceStorageEvents/personPreferenceRegistered.py) | `PersonPreferenceStorageEvent` | person preference registered |  | 0 |
| [`PersonPreferenceSaved`](../../../classes/events/personPreferenceEvents/personPreferenceStorageEvents/personPreferenceSaved.py) | `PersonPreferenceStorageEvent` | person preference saved |  | 0 |
| [`PersonPreferenceUnregistered`](../../../classes/events/personPreferenceEvents/personPreferenceStorageEvents/personPreferenceUnregistered.py) | `PersonPreferenceStorageEvent` | person preference unregistered |  | 0 |

### personPreferenceTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceTagsEvent`](../../../classes/events/personPreferenceEvents/personPreferenceTagsEvents/personPreferenceTagsEvent.py) | `ClassTagsEvent`, `PersonPreferenceEvent` | person preference tags event |  | 0 |
| [`PersonPreferenceTagAdded`](../../../classes/events/personPreferenceEvents/personPreferenceTagsEvents/personPreferenceTagAdded.py) | `PersonPreferenceTagsEvent` | person preference tag added |  | 0 |
| [`PersonPreferenceTagRemoved`](../../../classes/events/personPreferenceEvents/personPreferenceTagsEvents/personPreferenceTagRemoved.py) | `PersonPreferenceTagsEvent` | person preference tag removed |  | 0 |
| [`PersonPreferenceTagsUpdated`](../../../classes/events/personPreferenceEvents/personPreferenceTagsEvents/personPreferenceTagsUpdated.py) | `PersonPreferenceTagsEvent` | person preference tags updated |  | 0 |

## Erreurs

### personPreferenceErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceError.py) | `PersonPreferenceEvent`, `ClassError` | person preference error |  | 0 |
| [`PersonPreferenceAttributeNotConform`](../../../classes/events/errors/personPreferenceErrors/personPreferenceAttributeNotConform.py) | `ClassAttributeNotConform`, `PersonPreferenceError` | person preference attribute not conform | 422 | 2 |
| [`PersonPreferenceNotConform`](../../../classes/events/errors/personPreferenceErrors/personPreferenceNotConform.py) | `ClassNotConform`, `PersonPreferenceError` | person preference not conform | 422 | 3 |

### personPreferenceAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceAccessError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceAccessErrors/personPreferenceAccessError.py) | `ClassAccessError`, `PersonPreferenceError` | person preference access error | 403 | 2 |
| [`FailedCheckPersonPreferenceChecksum`](../../../classes/events/errors/personPreferenceErrors/personPreferenceAccessErrors/failedCheckPersonPreferenceChecksum.py) | `PersonPreferenceAccessError` | failed check person preference checksum | 500 | 2 |
| [`FailedInspectPersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceAccessErrors/failedInspectPersonPreference.py) | `PersonPreferenceAccessError` | failed inspect person preference | 500 | 2 |
| [`InvalidPersonPreferenceChecksum`](../../../classes/events/errors/personPreferenceErrors/personPreferenceAccessErrors/invalidPersonPreferenceChecksum.py) | `PersonPreferenceAccessError` | invalid person preference checksum | 422 | 3 |
| [`PersonPreferenceAccessDenied`](../../../classes/events/errors/personPreferenceErrors/personPreferenceAccessErrors/personPreferenceAccessDenied.py) | `PersonPreferenceAccessError` | person preference access denied | 403 | 3 |

Attributs ajoutés par `InvalidPersonPreferenceChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### personPreferenceComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceComparisonError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceComparisonErrors/personPreferenceComparisonError.py) | `ClassComparisonError`, `PersonPreferenceError` | person preference comparison error | 500 | 2 |
| [`FailedCheckPersonPreferenceDiff`](../../../classes/events/errors/personPreferenceErrors/personPreferenceComparisonErrors/failedCheckPersonPreferenceDiff.py) | `PersonPreferenceComparisonError` | failed check person preference diff | 500 | 2 |
| [`FailedCheckPersonPreferenceEquality`](../../../classes/events/errors/personPreferenceErrors/personPreferenceComparisonErrors/failedCheckPersonPreferenceEquality.py) | `PersonPreferenceComparisonError` | failed check person preference equality | 500 | 2 |
| [`IncompatiblePersonPreferenceComparison`](../../../classes/events/errors/personPreferenceErrors/personPreferenceComparisonErrors/incompatiblePersonPreferenceComparison.py) | `PersonPreferenceComparisonError` | incompatible person preference comparison | 422 | 2 |

### personPreferenceLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceLifeCycleError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/personPreferenceLifeCycleError.py) | `ClassLifeCycleError`, `PersonPreferenceError` | person preference life cycle error | 500 | 2 |
| [`FailedClonePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/failedClonePersonPreference.py) | `PersonPreferenceLifeCycleError` | failed clone person preference | 500 | 2 |
| [`FailedCreatePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/failedCreatePersonPreference.py) | `PersonPreferenceLifeCycleError` | failed create person preference | 500 | 2 |
| [`FailedInitializePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/failedInitializePersonPreference.py) | `PersonPreferenceLifeCycleError` | failed initialize person preference | 500 | 2 |
| [`FailedResetPersonPreferenceTimeToLive`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/failedResetPersonPreferenceTimeToLive.py) | `PersonPreferenceLifeCycleError` | failed reset person preference time to live | 500 | 2 |
| [`FailedUpdatePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/failedUpdatePersonPreference.py) | `PersonPreferenceLifeCycleError` | failed update person preference | 500 | 2 |
| [`FailedUpdatePersonPreferenceTimeToLive`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/failedUpdatePersonPreferenceTimeToLive.py) | `PersonPreferenceLifeCycleError` | failed update person preference time to live | 500 | 2 |
| [`PersonPreferenceExpiredError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceLifeCycleErrors/personPreferenceExpiredError.py) | `PersonPreferenceLifeCycleError` | person preference expired error | 410 | 2 |

### personPreferenceMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceMetadataError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceMetadataErrors/personPreferenceMetadataError.py) | `ClassMetadataError`, `PersonPreferenceError` | person preference metadata error | 500 | 2 |
| [`FailedUpdatePersonPreferenceDescription`](../../../classes/events/errors/personPreferenceErrors/personPreferenceMetadataErrors/failedUpdatePersonPreferenceDescription.py) | `PersonPreferenceMetadataError` | failed update person preference description | 500 | 2 |
| [`FailedUpdatePersonPreferenceExtraData`](../../../classes/events/errors/personPreferenceErrors/personPreferenceMetadataErrors/failedUpdatePersonPreferenceExtraData.py) | `PersonPreferenceMetadataError` | failed update person preference extra data | 500 | 2 |
| [`FailedUpdatePersonPreferenceIdentity`](../../../classes/events/errors/personPreferenceErrors/personPreferenceMetadataErrors/failedUpdatePersonPreferenceIdentity.py) | `PersonPreferenceMetadataError` | failed update person preference identity | 500 | 2 |
| [`FailedUpdatePersonPreferenceSourceName`](../../../classes/events/errors/personPreferenceErrors/personPreferenceMetadataErrors/failedUpdatePersonPreferenceSourceName.py) | `PersonPreferenceMetadataError` | failed update person preference source name | 500 | 2 |

### personPreferenceOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceOperationError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceOperationErrors/personPreferenceOperationError.py) | `PersonPreferenceOperationEvent`, `PersonPreferenceError` | person preference operation error |  | 0 |
| [`PersonPreferenceAlreadyExists`](../../../classes/events/errors/personPreferenceErrors/personPreferenceOperationErrors/personPreferenceAlreadyExists.py) | `PersonPreferenceOperationError` | person preference already exists | 409 | 2 |
| [`PersonPreferenceNotFound`](../../../classes/events/errors/personPreferenceErrors/personPreferenceOperationErrors/personPreferenceNotFound.py) | `PersonPreferenceOperationError` | person preference not found | 404 | 2 |

### personPreferenceSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceSerializationError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceSerializationErrors/personPreferenceSerializationError.py) | `ClassSerializationError`, `PersonPreferenceError` | person preference serialization error | 500 | 2 |
| [`FailedDeserializePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceSerializationErrors/failedDeserializePersonPreference.py) | `PersonPreferenceSerializationError` | failed deserialize person preference | 422 | 2 |
| [`FailedSerializePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceSerializationErrors/failedSerializePersonPreference.py) | `PersonPreferenceSerializationError` | failed serialize person preference | 500 | 2 |

### personPreferenceStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceStateError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/personPreferenceStateError.py) | `ClassStateError`, `PersonPreferenceError` | person preference state error |  | 0 |
| [`FailedActivatePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/failedActivatePersonPreference.py) | `PersonPreferenceStateError` | failed activate person preference | 500 | 2 |
| [`FailedChangePersonPreferencePriority`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/failedChangePersonPreferencePriority.py) | `PersonPreferenceStateError` | failed change person preference priority | 500 | 2 |
| [`FailedChangePersonPreferenceState`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/failedChangePersonPreferenceState.py) | `PersonPreferenceStateError` | failed change person preference state | 500 | 2 |
| [`FailedCheckPersonPreferenceConformity`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/failedCheckPersonPreferenceConformity.py) | `PersonPreferenceStateError` | failed check person preference conformity | 500 | 2 |
| [`FailedDisablePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/failedDisablePersonPreference.py) | `PersonPreferenceStateError` | failed disable person preference | 500 | 2 |
| [`FailedLockPersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/failedLockPersonPreference.py) | `PersonPreferenceStateError` | failed lock person preference | 500 | 2 |
| [`FailedUnlockPersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/failedUnlockPersonPreference.py) | `PersonPreferenceStateError` | failed unlock person preference | 500 | 2 |
| [`PersonPreferenceActiveError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/personPreferenceActiveError.py) | `PersonPreferenceStateError` | person preference active error | 409 | 2 |
| [`PersonPreferenceInactiveError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/personPreferenceInactiveError.py) | `PersonPreferenceStateError` | person preference inactive error | 409 | 2 |
| [`PersonPreferenceLockedError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/personPreferenceLockedError.py) | `PersonPreferenceStateError` | person preference locked error | 423 | 2 |
| [`PersonPreferencePriorityError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/personPreferencePriorityError.py) | `PersonPreferenceStateError` | person preference priority error | 403 | 2 |
| [`PersonPreferenceReadOnlyError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/personPreferenceReadOnlyError.py) | `PersonPreferenceStateError` | person preference read only error | 403 | 2 |
| [`PersonPreferenceUnlockedError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStateErrors/personPreferenceUnlockedError.py) | `PersonPreferenceStateError` | person preference unlocked error | 409 | 2 |

### personPreferenceStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceStorageError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStorageErrors/personPreferenceStorageError.py) | `ClassStorageError`, `PersonPreferenceError` | person preference storage error | 500 | 2 |
| [`FailedLoadPersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStorageErrors/failedLoadPersonPreference.py) | `PersonPreferenceStorageError` | failed load person preference | 500 | 2 |
| [`FailedRegisterPersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStorageErrors/failedRegisterPersonPreference.py) | `PersonPreferenceStorageError` | failed register person preference | 500 | 2 |
| [`FailedSavePersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStorageErrors/failedSavePersonPreference.py) | `PersonPreferenceStorageError` | failed save person preference | 500 | 2 |
| [`FailedUnregisterPersonPreference`](../../../classes/events/errors/personPreferenceErrors/personPreferenceStorageErrors/failedUnregisterPersonPreference.py) | `PersonPreferenceStorageError` | failed unregister person preference | 500 | 2 |

### personPreferenceTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonPreferenceTagsError`](../../../classes/events/errors/personPreferenceErrors/personPreferenceTagsErrors/personPreferenceTagsError.py) | `ClassTagsError`, `PersonPreferenceError` | person preference tags error | 500 | 2 |
| [`FailedAddPersonPreferenceTag`](../../../classes/events/errors/personPreferenceErrors/personPreferenceTagsErrors/failedAddPersonPreferenceTag.py) | `PersonPreferenceTagsError` | failed add person preference tag | 500 | 2 |
| [`FailedRemovePersonPreferenceTag`](../../../classes/events/errors/personPreferenceErrors/personPreferenceTagsErrors/failedRemovePersonPreferenceTag.py) | `PersonPreferenceTagsError` | failed remove person preference tag | 500 | 2 |
| [`FailedUpdatePersonPreferenceTags`](../../../classes/events/errors/personPreferenceErrors/personPreferenceTagsErrors/failedUpdatePersonPreferenceTags.py) | `PersonPreferenceTagsError` | failed update person preference tags | 500 | 2 |
