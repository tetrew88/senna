# Référence : events et erreurs, `userRight`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### userRightEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightEvent`](../../../classes/events/userRightEvents/userRightEvent.py) | `ClassEvent` | user right event |  | 0 |

Attributs ajoutés par `UserRightEvent` :

- `targetUserRightName` : userRightName of the target user right (str)
- `targetUserRightText` : userRightText of the target user right (str)

### userRightAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightAccessEvent`](../../../classes/events/userRightEvents/userRightAccessEvents/userRightAccessEvent.py) | `ClassAccessEvent`, `UserRightEvent` | user right access event |  | 0 |
| [`UserRightChecksumVerified`](../../../classes/events/userRightEvents/userRightAccessEvents/userRightChecksumVerified.py) | `UserRightAccessEvent` | user right checksum verified |  | 0 |
| [`UserRightInspected`](../../../classes/events/userRightEvents/userRightAccessEvents/userRightInspected.py) | `UserRightAccessEvent` | user right inspected |  | 0 |

Attributs ajoutés par `UserRightChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### userRightComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightComparisonEvent`](../../../classes/events/userRightEvents/userRightComparisonEvents/userRightComparisonEvent.py) | `ClassComparisonEvent`, `UserRightEvent` | user right comparison event |  | 0 |
| [`UserRightDiffChecked`](../../../classes/events/userRightEvents/userRightComparisonEvents/userRightDiffChecked.py) | `UserRightComparisonEvent` | user right diff checked |  | 0 |
| [`UserRightEqualityChecked`](../../../classes/events/userRightEvents/userRightComparisonEvents/userRightEqualityChecked.py) | `UserRightComparisonEvent` | user right equality checked |  | 0 |

Attributs ajoutés par `UserRightDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `UserRightEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### userRightLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightLifeCycleEvent`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightLifeCycleEvent.py) | `ClassLifeCycleEvent`, `UserRightEvent` | user right life cycle event |  | 0 |
| [`UserRightCloned`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightCloned.py) | `UserRightLifeCycleEvent` | user right cloned |  | 0 |
| [`UserRightCreated`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightCreated.py) | `UserRightLifeCycleEvent` | user right created |  | 0 |
| [`UserRightExpired`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightExpired.py) | `UserRightLifeCycleEvent` | user right expired |  | 0 |
| [`UserRightInitialized`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightInitialized.py) | `UserRightLifeCycleEvent` | user right initialized |  | 0 |
| [`UserRightTimeToLiveUpdated`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightTimeToLiveUpdated.py) | `UserRightLifeCycleEvent` | user right time to live updated |  | 0 |
| [`UserRightUpdated`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightUpdated.py) | `UserRightLifeCycleEvent` | user right updated |  | 0 |
| [`UserRightTimeToLiveResetted`](../../../classes/events/userRightEvents/userRightLifeCycleEvents/userRightTimeToLiveResetted.py) | `UserRightTimeToLiveUpdated` | user right time to live resetted |  | 0 |

Attributs ajoutés par `UserRightCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `UserRightTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### userRightMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightMetadataEvent`](../../../classes/events/userRightEvents/userRightMetadataEvents/userRightMetadataEvent.py) | `ClassMetadataEvent`, `UserRightEvent` | user right metadata event |  | 0 |
| [`UserRightDescriptionUpdated`](../../../classes/events/userRightEvents/userRightMetadataEvents/userRightDescriptionUpdated.py) | `UserRightMetadataEvent` | user right description updated |  | 0 |
| [`UserRightExtraDataUpdated`](../../../classes/events/userRightEvents/userRightMetadataEvents/userRightExtraDataUpdated.py) | `UserRightMetadataEvent` | user right extra data updated |  | 0 |
| [`UserRightIdentityUpdated`](../../../classes/events/userRightEvents/userRightMetadataEvents/userRightIdentityUpdated.py) | `UserRightMetadataEvent` | user right identity updated |  | 0 |
| [`UserRightSourceNameUpdated`](../../../classes/events/userRightEvents/userRightMetadataEvents/userRightSourceNameUpdated.py) | `UserRightMetadataEvent` | user right source name updated |  | 0 |

### userRightOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightOperationEvent`](../../../classes/events/userRightEvents/userRightOperationEvents/userRightOperationEvent.py) | `UserRightEvent` | user right operation event |  | 0 |
| [`UserRightMinimumAgeChanged`](../../../classes/events/userRightEvents/userRightOperationEvents/userRightMinimumAgeChanged.py) | `UserRightOperationEvent` | user right minimum age changed |  | 0 |

Attributs ajoutés par `UserRightOperationEvent` :

- `userRightAction` : user right operation performed (str: replace, compare)

### userRightSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightSerializationEvent`](../../../classes/events/userRightEvents/userRightSerializationEvents/userRightSerializationEvent.py) | `ClassSerializationEvent`, `UserRightEvent` | user right serialization event |  | 0 |
| [`UserRightDeserialized`](../../../classes/events/userRightEvents/userRightSerializationEvents/userRightDeserialized.py) | `UserRightSerializationEvent` | user right deserialized |  | 0 |
| [`UserRightSerialized`](../../../classes/events/userRightEvents/userRightSerializationEvents/userRightSerialized.py) | `UserRightSerializationEvent` | user right serialized |  | 0 |

### userRightStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightStateEvent`](../../../classes/events/userRightEvents/userRightStateEvents/userRightStateEvent.py) | `ClassStateEvent`, `UserRightEvent` | user right state event |  | 0 |
| [`UserRightModificationDenied`](../../../classes/events/userRightEvents/userRightStateEvents/userRightModificationDenied.py) | `UserRightStateEvent` | user right modification denied |  | 2 |
| [`UserRightStateChanged`](../../../classes/events/userRightEvents/userRightStateEvents/userRightStateChanged.py) | `UserRightStateEvent` | user right state changed |  | 0 |
| [`UserRightActivated`](../../../classes/events/userRightEvents/userRightStateEvents/userRightActivated.py) | `UserRightStateChanged` | user right activated |  | 0 |
| [`UserRightConformityChecked`](../../../classes/events/userRightEvents/userRightStateEvents/userRightConformityChecked.py) | `UserRightStateChanged` | user right conformity checked |  | 0 |
| [`UserRightDisabled`](../../../classes/events/userRightEvents/userRightStateEvents/userRightDisabled.py) | `UserRightStateChanged` | user right disabled |  | 0 |
| [`UserRightLocked`](../../../classes/events/userRightEvents/userRightStateEvents/userRightLocked.py) | `UserRightStateChanged` | user right locked |  | 0 |
| [`UserRightPriorityChanged`](../../../classes/events/userRightEvents/userRightStateEvents/userRightPriorityChanged.py) | `UserRightStateChanged` | user right priority changed |  | 0 |
| [`UserRightUnlocked`](../../../classes/events/userRightEvents/userRightStateEvents/userRightUnlocked.py) | `UserRightStateChanged` | user right unlocked |  | 0 |

### userRightStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightStorageEvent`](../../../classes/events/userRightEvents/userRightStorageEvents/userRightStorageEvent.py) | `ClassStorageEvent`, `UserRightEvent` | user right storage event |  | 0 |
| [`UserRightLoaded`](../../../classes/events/userRightEvents/userRightStorageEvents/userRightLoaded.py) | `UserRightStorageEvent` | user right loaded |  | 0 |
| [`UserRightRegistered`](../../../classes/events/userRightEvents/userRightStorageEvents/userRightRegistered.py) | `UserRightStorageEvent` | user right registered |  | 0 |
| [`UserRightSaved`](../../../classes/events/userRightEvents/userRightStorageEvents/userRightSaved.py) | `UserRightStorageEvent` | user right saved |  | 0 |
| [`UserRightUnregistered`](../../../classes/events/userRightEvents/userRightStorageEvents/userRightUnregistered.py) | `UserRightStorageEvent` | user right unregistered |  | 0 |

### userRightTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightTagsEvent`](../../../classes/events/userRightEvents/userRightTagsEvents/userRightTagsEvent.py) | `ClassTagsEvent`, `UserRightEvent` | user right tags event |  | 0 |
| [`UserRightTagAdded`](../../../classes/events/userRightEvents/userRightTagsEvents/userRightTagAdded.py) | `UserRightTagsEvent` | user right tag added |  | 0 |
| [`UserRightTagRemoved`](../../../classes/events/userRightEvents/userRightTagsEvents/userRightTagRemoved.py) | `UserRightTagsEvent` | user right tag removed |  | 0 |
| [`UserRightTagsUpdated`](../../../classes/events/userRightEvents/userRightTagsEvents/userRightTagsUpdated.py) | `UserRightTagsEvent` | user right tags updated |  | 0 |

## Erreurs

### userRightErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightError`](../../../classes/events/errors/userRightErrors/userRightError.py) | `UserRightEvent`, `ClassError` | user right error |  | 0 |
| [`UserRightAttributeNotConform`](../../../classes/events/errors/userRightErrors/userRightAttributeNotConform.py) | `ClassAttributeNotConform`, `UserRightError` | user right attribute not conform | 422 | 2 |
| [`UserRightNotConform`](../../../classes/events/errors/userRightErrors/userRightNotConform.py) | `ClassNotConform`, `UserRightError` | user right not conform | 422 | 3 |

### userRightAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightAccessError`](../../../classes/events/errors/userRightErrors/userRightAccessErrors/userRightAccessError.py) | `ClassAccessError`, `UserRightError` | user right access error | 403 | 2 |
| [`FailedCheckUserRightChecksum`](../../../classes/events/errors/userRightErrors/userRightAccessErrors/failedCheckUserRightChecksum.py) | `UserRightAccessError` | failed check user right checksum | 500 | 2 |
| [`FailedInspectUserRight`](../../../classes/events/errors/userRightErrors/userRightAccessErrors/failedInspectUserRight.py) | `UserRightAccessError` | failed inspect user right | 500 | 2 |
| [`InvalidUserRightChecksum`](../../../classes/events/errors/userRightErrors/userRightAccessErrors/invalidUserRightChecksum.py) | `UserRightAccessError` | invalid user right checksum | 422 | 3 |
| [`UserRightAccessDenied`](../../../classes/events/errors/userRightErrors/userRightAccessErrors/userRightAccessDenied.py) | `UserRightAccessError` | user right access denied | 403 | 3 |

Attributs ajoutés par `InvalidUserRightChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### userRightComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightComparisonError`](../../../classes/events/errors/userRightErrors/userRightComparisonErrors/userRightComparisonError.py) | `ClassComparisonError`, `UserRightError` | user right comparison error | 500 | 2 |
| [`FailedCheckUserRightDiff`](../../../classes/events/errors/userRightErrors/userRightComparisonErrors/failedCheckUserRightDiff.py) | `UserRightComparisonError` | failed check user right diff | 500 | 2 |
| [`FailedCheckUserRightEquality`](../../../classes/events/errors/userRightErrors/userRightComparisonErrors/failedCheckUserRightEquality.py) | `UserRightComparisonError` | failed check user right equality | 500 | 2 |
| [`IncompatibleUserRightComparison`](../../../classes/events/errors/userRightErrors/userRightComparisonErrors/incompatibleUserRightComparison.py) | `UserRightComparisonError` | incompatible user right comparison | 422 | 2 |

### userRightLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightLifeCycleError`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/userRightLifeCycleError.py) | `ClassLifeCycleError`, `UserRightError` | user right life cycle error | 500 | 2 |
| [`FailedCloneUserRight`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/failedCloneUserRight.py) | `UserRightLifeCycleError` | failed clone user right | 500 | 2 |
| [`FailedCreateUserRight`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/failedCreateUserRight.py) | `UserRightLifeCycleError` | failed create user right | 500 | 2 |
| [`FailedInitializeUserRight`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/failedInitializeUserRight.py) | `UserRightLifeCycleError` | failed initialize user right | 500 | 2 |
| [`FailedResetUserRightTimeToLive`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/failedResetUserRightTimeToLive.py) | `UserRightLifeCycleError` | failed reset user right time to live | 500 | 2 |
| [`FailedUpdateUserRight`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/failedUpdateUserRight.py) | `UserRightLifeCycleError` | failed update user right | 500 | 2 |
| [`FailedUpdateUserRightTimeToLive`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/failedUpdateUserRightTimeToLive.py) | `UserRightLifeCycleError` | failed update user right time to live | 500 | 2 |
| [`UserRightExpiredError`](../../../classes/events/errors/userRightErrors/userRightLifeCycleErrors/userRightExpiredError.py) | `UserRightLifeCycleError` | user right expired error | 410 | 2 |

### userRightMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightMetadataError`](../../../classes/events/errors/userRightErrors/userRightMetadataErrors/userRightMetadataError.py) | `ClassMetadataError`, `UserRightError` | user right metadata error | 500 | 2 |
| [`FailedUpdateUserRightDescription`](../../../classes/events/errors/userRightErrors/userRightMetadataErrors/failedUpdateUserRightDescription.py) | `UserRightMetadataError` | failed update user right description | 500 | 2 |
| [`FailedUpdateUserRightExtraData`](../../../classes/events/errors/userRightErrors/userRightMetadataErrors/failedUpdateUserRightExtraData.py) | `UserRightMetadataError` | failed update user right extra data | 500 | 2 |
| [`FailedUpdateUserRightIdentity`](../../../classes/events/errors/userRightErrors/userRightMetadataErrors/failedUpdateUserRightIdentity.py) | `UserRightMetadataError` | failed update user right identity | 500 | 2 |
| [`FailedUpdateUserRightSourceName`](../../../classes/events/errors/userRightErrors/userRightMetadataErrors/failedUpdateUserRightSourceName.py) | `UserRightMetadataError` | failed update user right source name | 500 | 2 |

### userRightOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightOperationError`](../../../classes/events/errors/userRightErrors/userRightOperationErrors/userRightOperationError.py) | `UserRightOperationEvent`, `UserRightError` | user right operation error |  | 0 |
| [`FailedChangeUserRightMinimumAge`](../../../classes/events/errors/userRightErrors/userRightOperationErrors/failedChangeUserRightMinimumAge.py) | `UserRightOperationError` | failed change user right minimum age | 500 | 2 |
| [`UserRightAlreadyExists`](../../../classes/events/errors/userRightErrors/userRightOperationErrors/userRightAlreadyExists.py) | `UserRightOperationError` | user right already exists | 409 | 2 |
| [`UserRightNotFound`](../../../classes/events/errors/userRightErrors/userRightOperationErrors/userRightNotFound.py) | `UserRightOperationError` | user right not found | 404 | 2 |
| [`UserRightRefused`](../../../classes/events/errors/userRightErrors/userRightOperationErrors/userRightRefused.py) | `UserRightOperationError` | user right refused | 403 | 2 |

Attributs ajoutés par `UserRightRefused` :

- `refusedUserName` : name of the user who does not have the right, "" if nobody is connected (str)
- `refusedUserCategory` : category of this user, "" if nobody is connected (str)

### userRightSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightSerializationError`](../../../classes/events/errors/userRightErrors/userRightSerializationErrors/userRightSerializationError.py) | `ClassSerializationError`, `UserRightError` | user right serialization error | 500 | 2 |
| [`FailedDeserializeUserRight`](../../../classes/events/errors/userRightErrors/userRightSerializationErrors/failedDeserializeUserRight.py) | `UserRightSerializationError` | failed deserialize user right | 422 | 2 |
| [`FailedSerializeUserRight`](../../../classes/events/errors/userRightErrors/userRightSerializationErrors/failedSerializeUserRight.py) | `UserRightSerializationError` | failed serialize user right | 500 | 2 |

### userRightStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightStateError`](../../../classes/events/errors/userRightErrors/userRightStateErrors/userRightStateError.py) | `ClassStateError`, `UserRightError` | user right state error |  | 0 |
| [`FailedActivateUserRight`](../../../classes/events/errors/userRightErrors/userRightStateErrors/failedActivateUserRight.py) | `UserRightStateError` | failed activate user right | 500 | 2 |
| [`FailedChangeUserRightPriority`](../../../classes/events/errors/userRightErrors/userRightStateErrors/failedChangeUserRightPriority.py) | `UserRightStateError` | failed change user right priority | 500 | 2 |
| [`FailedChangeUserRightState`](../../../classes/events/errors/userRightErrors/userRightStateErrors/failedChangeUserRightState.py) | `UserRightStateError` | failed change user right state | 500 | 2 |
| [`FailedCheckUserRightConformity`](../../../classes/events/errors/userRightErrors/userRightStateErrors/failedCheckUserRightConformity.py) | `UserRightStateError` | failed check user right conformity | 500 | 2 |
| [`FailedDisableUserRight`](../../../classes/events/errors/userRightErrors/userRightStateErrors/failedDisableUserRight.py) | `UserRightStateError` | failed disable user right | 500 | 2 |
| [`FailedLockUserRight`](../../../classes/events/errors/userRightErrors/userRightStateErrors/failedLockUserRight.py) | `UserRightStateError` | failed lock user right | 500 | 2 |
| [`FailedUnlockUserRight`](../../../classes/events/errors/userRightErrors/userRightStateErrors/failedUnlockUserRight.py) | `UserRightStateError` | failed unlock user right | 500 | 2 |
| [`UserRightActiveError`](../../../classes/events/errors/userRightErrors/userRightStateErrors/userRightActiveError.py) | `UserRightStateError` | user right active error | 409 | 2 |
| [`UserRightInactiveError`](../../../classes/events/errors/userRightErrors/userRightStateErrors/userRightInactiveError.py) | `UserRightStateError` | user right inactive error | 409 | 2 |
| [`UserRightLockedError`](../../../classes/events/errors/userRightErrors/userRightStateErrors/userRightLockedError.py) | `UserRightStateError` | user right locked error | 423 | 2 |
| [`UserRightPriorityError`](../../../classes/events/errors/userRightErrors/userRightStateErrors/userRightPriorityError.py) | `UserRightStateError` | user right priority error | 403 | 2 |
| [`UserRightReadOnlyError`](../../../classes/events/errors/userRightErrors/userRightStateErrors/userRightReadOnlyError.py) | `UserRightStateError` | user right read only error | 403 | 2 |
| [`UserRightUnlockedError`](../../../classes/events/errors/userRightErrors/userRightStateErrors/userRightUnlockedError.py) | `UserRightStateError` | user right unlocked error | 409 | 2 |

### userRightStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightStorageError`](../../../classes/events/errors/userRightErrors/userRightStorageErrors/userRightStorageError.py) | `ClassStorageError`, `UserRightError` | user right storage error | 500 | 2 |
| [`FailedLoadUserRight`](../../../classes/events/errors/userRightErrors/userRightStorageErrors/failedLoadUserRight.py) | `UserRightStorageError` | failed load user right | 500 | 2 |
| [`FailedRegisterUserRight`](../../../classes/events/errors/userRightErrors/userRightStorageErrors/failedRegisterUserRight.py) | `UserRightStorageError` | failed register user right | 500 | 2 |
| [`FailedSaveUserRight`](../../../classes/events/errors/userRightErrors/userRightStorageErrors/failedSaveUserRight.py) | `UserRightStorageError` | failed save user right | 500 | 2 |
| [`FailedUnregisterUserRight`](../../../classes/events/errors/userRightErrors/userRightStorageErrors/failedUnregisterUserRight.py) | `UserRightStorageError` | failed unregister user right | 500 | 2 |

### userRightTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserRightTagsError`](../../../classes/events/errors/userRightErrors/userRightTagsErrors/userRightTagsError.py) | `ClassTagsError`, `UserRightError` | user right tags error | 500 | 2 |
| [`FailedAddUserRightTag`](../../../classes/events/errors/userRightErrors/userRightTagsErrors/failedAddUserRightTag.py) | `UserRightTagsError` | failed add user right tag | 500 | 2 |
| [`FailedRemoveUserRightTag`](../../../classes/events/errors/userRightErrors/userRightTagsErrors/failedRemoveUserRightTag.py) | `UserRightTagsError` | failed remove user right tag | 500 | 2 |
| [`FailedUpdateUserRightTags`](../../../classes/events/errors/userRightErrors/userRightTagsErrors/failedUpdateUserRightTags.py) | `UserRightTagsError` | failed update user right tags | 500 | 2 |
