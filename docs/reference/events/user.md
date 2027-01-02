# Référence : events et erreurs, `user`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### userEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserEvent`](../../../classes/events/userEvents/userEvent.py) | `ClassEvent` | user event |  | 0 |

Attributs ajoutés par `UserEvent` :

- `targetUserName` : userName of the target user (str)
- `targetUserCategory` : userCategory of the target user (str)

### userAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserAccessEvent`](../../../classes/events/userEvents/userAccessEvents/userAccessEvent.py) | `ClassAccessEvent`, `UserEvent` | user access event |  | 0 |
| [`UserChecksumVerified`](../../../classes/events/userEvents/userAccessEvents/userChecksumVerified.py) | `UserAccessEvent` | user checksum verified |  | 0 |
| [`UserInspected`](../../../classes/events/userEvents/userAccessEvents/userInspected.py) | `UserAccessEvent` | user inspected |  | 0 |

Attributs ajoutés par `UserChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### userComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserComparisonEvent`](../../../classes/events/userEvents/userComparisonEvents/userComparisonEvent.py) | `ClassComparisonEvent`, `UserEvent` | user comparison event |  | 0 |
| [`UserDiffChecked`](../../../classes/events/userEvents/userComparisonEvents/userDiffChecked.py) | `UserComparisonEvent` | user diff checked |  | 0 |
| [`UserEqualityChecked`](../../../classes/events/userEvents/userComparisonEvents/userEqualityChecked.py) | `UserComparisonEvent` | user equality checked |  | 0 |

Attributs ajoutés par `UserDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `UserEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### userLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserLifeCycleEvent`](../../../classes/events/userEvents/userLifeCycleEvents/userLifeCycleEvent.py) | `ClassLifeCycleEvent`, `UserEvent` | user life cycle event |  | 0 |
| [`UserCloned`](../../../classes/events/userEvents/userLifeCycleEvents/userCloned.py) | `UserLifeCycleEvent` | user cloned |  | 0 |
| [`UserCreated`](../../../classes/events/userEvents/userLifeCycleEvents/userCreated.py) | `UserLifeCycleEvent` | user created |  | 0 |
| [`UserExpired`](../../../classes/events/userEvents/userLifeCycleEvents/userExpired.py) | `UserLifeCycleEvent` | user expired |  | 0 |
| [`UserInitialized`](../../../classes/events/userEvents/userLifeCycleEvents/userInitialized.py) | `UserLifeCycleEvent` | user initialized |  | 0 |
| [`UserTimeToLiveUpdated`](../../../classes/events/userEvents/userLifeCycleEvents/userTimeToLiveUpdated.py) | `UserLifeCycleEvent` | user time to live updated |  | 0 |
| [`UserUpdated`](../../../classes/events/userEvents/userLifeCycleEvents/userUpdated.py) | `UserLifeCycleEvent` | user updated |  | 0 |
| [`UserTimeToLiveResetted`](../../../classes/events/userEvents/userLifeCycleEvents/userTimeToLiveResetted.py) | `UserTimeToLiveUpdated` | user time to live resetted |  | 0 |

Attributs ajoutés par `UserCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `UserTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### userMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMetadataEvent`](../../../classes/events/userEvents/userMetadataEvents/userMetadataEvent.py) | `ClassMetadataEvent`, `UserEvent` | user metadata event |  | 0 |
| [`UserDescriptionUpdated`](../../../classes/events/userEvents/userMetadataEvents/userDescriptionUpdated.py) | `UserMetadataEvent` | user description updated |  | 0 |
| [`UserExtraDataUpdated`](../../../classes/events/userEvents/userMetadataEvents/userExtraDataUpdated.py) | `UserMetadataEvent` | user extra data updated |  | 0 |
| [`UserIdentityUpdated`](../../../classes/events/userEvents/userMetadataEvents/userIdentityUpdated.py) | `UserMetadataEvent` | user identity updated |  | 0 |
| [`UserSourceNameUpdated`](../../../classes/events/userEvents/userMetadataEvents/userSourceNameUpdated.py) | `UserMetadataEvent` | user source name updated |  | 0 |

### userOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserOperationEvent`](../../../classes/events/userEvents/userOperationEvents/userOperationEvent.py) | `UserEvent` | user operation event |  | 0 |
| [`UserCategoryChanged`](../../../classes/events/userEvents/userOperationEvents/userCategoryChanged.py) | `UserOperationEvent` | user category changed |  | 0 |
| [`UserLoggedIn`](../../../classes/events/userEvents/userOperationEvents/userLoggedIn.py) | `UserOperationEvent` | user logged in |  | 0 |
| [`UserLoggedOut`](../../../classes/events/userEvents/userOperationEvents/userLoggedOut.py) | `UserOperationEvent` | user logged out |  | 0 |
| [`UserPasswordChanged`](../../../classes/events/userEvents/userOperationEvents/userPasswordChanged.py) | `UserOperationEvent` | user password changed |  | 0 |
| [`UserPersonChanged`](../../../classes/events/userEvents/userOperationEvents/userPersonChanged.py) | `UserOperationEvent` | user person changed |  | 0 |
| [`UserPinBlocked`](../../../classes/events/userEvents/userOperationEvents/userPinBlocked.py) | `UserOperationEvent` | user pin blocked |  | 0 |
| [`UserPinChanged`](../../../classes/events/userEvents/userOperationEvents/userPinChanged.py) | `UserOperationEvent` | user pin changed |  | 0 |
| [`UserPinRemoved`](../../../classes/events/userEvents/userOperationEvents/userPinRemoved.py) | `UserOperationEvent` | user pin removed |  | 0 |
| [`UserRightsChanged`](../../../classes/events/userEvents/userOperationEvents/userRightsChanged.py) | `UserOperationEvent` | user rights changed |  | 0 |
| [`UserSessionExpired`](../../../classes/events/userEvents/userOperationEvents/userSessionExpired.py) | `UserOperationEvent` | user session expired |  | 0 |
| [`UserSessionLocked`](../../../classes/events/userEvents/userOperationEvents/userSessionLocked.py) | `UserOperationEvent` | user session locked |  | 0 |
| [`UserSessionUnlocked`](../../../classes/events/userEvents/userOperationEvents/userSessionUnlocked.py) | `UserOperationEvent` | user session unlocked |  | 0 |

Attributs ajoutés par `UserOperationEvent` :

- `userAction` : user operation performed (str: replace, compare)

Attributs ajoutés par `UserPersonChanged` :

- `changedUserPersonName` : name of the person linked to the account, or which was linked to it (str)
- `changedUserPersonState` : what was done: linked, or unlinked (str)

Attributs ajoutés par `UserRightsChanged` :

- `changedUserRightName` : name of the right which was changed for this user (str)
- `changedUserRightState` : what the user can do now: allowed, refused, or default (the one of its category) (str)

### userSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserSerializationEvent`](../../../classes/events/userEvents/userSerializationEvents/userSerializationEvent.py) | `ClassSerializationEvent`, `UserEvent` | user serialization event |  | 0 |
| [`UserDeserialized`](../../../classes/events/userEvents/userSerializationEvents/userDeserialized.py) | `UserSerializationEvent` | user deserialized |  | 0 |
| [`UserSerialized`](../../../classes/events/userEvents/userSerializationEvents/userSerialized.py) | `UserSerializationEvent` | user serialized |  | 0 |

### userStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserStateEvent`](../../../classes/events/userEvents/userStateEvents/userStateEvent.py) | `ClassStateEvent`, `UserEvent` | user state event |  | 0 |
| [`UserModificationDenied`](../../../classes/events/userEvents/userStateEvents/userModificationDenied.py) | `UserStateEvent` | user modification denied |  | 2 |
| [`UserStateChanged`](../../../classes/events/userEvents/userStateEvents/userStateChanged.py) | `UserStateEvent` | user state changed |  | 0 |
| [`UserActivated`](../../../classes/events/userEvents/userStateEvents/userActivated.py) | `UserStateChanged` | user activated |  | 0 |
| [`UserConformityChecked`](../../../classes/events/userEvents/userStateEvents/userConformityChecked.py) | `UserStateChanged` | user conformity checked |  | 0 |
| [`UserDisabled`](../../../classes/events/userEvents/userStateEvents/userDisabled.py) | `UserStateChanged` | user disabled |  | 0 |
| [`UserLocked`](../../../classes/events/userEvents/userStateEvents/userLocked.py) | `UserStateChanged` | user locked |  | 0 |
| [`UserPriorityChanged`](../../../classes/events/userEvents/userStateEvents/userPriorityChanged.py) | `UserStateChanged` | user priority changed |  | 0 |
| [`UserUnlocked`](../../../classes/events/userEvents/userStateEvents/userUnlocked.py) | `UserStateChanged` | user unlocked |  | 0 |

### userTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserTagsEvent`](../../../classes/events/userEvents/userTagsEvents/userTagsEvent.py) | `ClassTagsEvent`, `UserEvent` | user tags event |  | 0 |
| [`UserTagAdded`](../../../classes/events/userEvents/userTagsEvents/userTagAdded.py) | `UserTagsEvent` | user tag added |  | 0 |
| [`UserTagRemoved`](../../../classes/events/userEvents/userTagsEvents/userTagRemoved.py) | `UserTagsEvent` | user tag removed |  | 0 |
| [`UserTagsUpdated`](../../../classes/events/userEvents/userTagsEvents/userTagsUpdated.py) | `UserTagsEvent` | user tags updated |  | 0 |

## Erreurs

### userErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserError`](../../../classes/events/errors/userErrors/userError.py) | `UserEvent`, `ClassError` | user error |  | 0 |
| [`UserAttributeNotConform`](../../../classes/events/errors/userErrors/userAttributeNotConform.py) | `ClassAttributeNotConform`, `UserError` | user attribute not conform | 422 | 2 |
| [`UserNotConform`](../../../classes/events/errors/userErrors/userNotConform.py) | `ClassNotConform`, `UserError` | user not conform | 422 | 3 |

### userAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserAccessError`](../../../classes/events/errors/userErrors/userAccessErrors/userAccessError.py) | `ClassAccessError`, `UserError` | user access error | 403 | 2 |
| [`FailedCheckUserChecksum`](../../../classes/events/errors/userErrors/userAccessErrors/failedCheckUserChecksum.py) | `UserAccessError` | failed check user checksum | 500 | 2 |
| [`FailedInspectUser`](../../../classes/events/errors/userErrors/userAccessErrors/failedInspectUser.py) | `UserAccessError` | failed inspect user | 500 | 2 |
| [`InvalidUserChecksum`](../../../classes/events/errors/userErrors/userAccessErrors/invalidUserChecksum.py) | `UserAccessError` | invalid user checksum | 422 | 3 |
| [`UserAccessDenied`](../../../classes/events/errors/userErrors/userAccessErrors/userAccessDenied.py) | `UserAccessError` | user access denied | 403 | 3 |

Attributs ajoutés par `InvalidUserChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### userComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserComparisonError`](../../../classes/events/errors/userErrors/userComparisonErrors/userComparisonError.py) | `ClassComparisonError`, `UserError` | user comparison error | 500 | 2 |
| [`FailedCheckUserDiff`](../../../classes/events/errors/userErrors/userComparisonErrors/failedCheckUserDiff.py) | `UserComparisonError` | failed check user diff | 500 | 2 |
| [`FailedCheckUserEquality`](../../../classes/events/errors/userErrors/userComparisonErrors/failedCheckUserEquality.py) | `UserComparisonError` | failed check user equality | 500 | 2 |
| [`IncompatibleUserComparison`](../../../classes/events/errors/userErrors/userComparisonErrors/incompatibleUserComparison.py) | `UserComparisonError` | incompatible user comparison | 422 | 2 |

### userLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserLifeCycleError`](../../../classes/events/errors/userErrors/userLifeCycleErrors/userLifeCycleError.py) | `ClassLifeCycleError`, `UserError` | user life cycle error | 500 | 2 |
| [`FailedCloneUser`](../../../classes/events/errors/userErrors/userLifeCycleErrors/failedCloneUser.py) | `UserLifeCycleError` | failed clone user | 500 | 2 |
| [`FailedCreateUser`](../../../classes/events/errors/userErrors/userLifeCycleErrors/failedCreateUser.py) | `UserLifeCycleError` | failed create user | 500 | 2 |
| [`FailedInitializeUser`](../../../classes/events/errors/userErrors/userLifeCycleErrors/failedInitializeUser.py) | `UserLifeCycleError` | failed initialize user | 500 | 2 |
| [`FailedResetUserTimeToLive`](../../../classes/events/errors/userErrors/userLifeCycleErrors/failedResetUserTimeToLive.py) | `UserLifeCycleError` | failed reset user time to live | 500 | 2 |
| [`FailedUpdateUser`](../../../classes/events/errors/userErrors/userLifeCycleErrors/failedUpdateUser.py) | `UserLifeCycleError` | failed update user | 500 | 2 |
| [`FailedUpdateUserTimeToLive`](../../../classes/events/errors/userErrors/userLifeCycleErrors/failedUpdateUserTimeToLive.py) | `UserLifeCycleError` | failed update user time to live | 500 | 2 |
| [`UserExpiredError`](../../../classes/events/errors/userErrors/userLifeCycleErrors/userExpiredError.py) | `UserLifeCycleError` | user expired error | 410 | 2 |

### userMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMetadataError`](../../../classes/events/errors/userErrors/userMetadataErrors/userMetadataError.py) | `ClassMetadataError`, `UserError` | user metadata error | 500 | 2 |
| [`FailedUpdateUserDescription`](../../../classes/events/errors/userErrors/userMetadataErrors/failedUpdateUserDescription.py) | `UserMetadataError` | failed update user description | 500 | 2 |
| [`FailedUpdateUserExtraData`](../../../classes/events/errors/userErrors/userMetadataErrors/failedUpdateUserExtraData.py) | `UserMetadataError` | failed update user extra data | 500 | 2 |
| [`FailedUpdateUserIdentity`](../../../classes/events/errors/userErrors/userMetadataErrors/failedUpdateUserIdentity.py) | `UserMetadataError` | failed update user identity | 500 | 2 |
| [`FailedUpdateUserSourceName`](../../../classes/events/errors/userErrors/userMetadataErrors/failedUpdateUserSourceName.py) | `UserMetadataError` | failed update user source name | 500 | 2 |

### userOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserOperationError`](../../../classes/events/errors/userErrors/userOperationErrors/userOperationError.py) | `UserOperationEvent`, `UserError` | user operation error |  | 0 |
| [`FailedChangeUserCategory`](../../../classes/events/errors/userErrors/userOperationErrors/failedChangeUserCategory.py) | `UserOperationError` | failed change user category | 500 | 2 |
| [`FailedChangeUserPassword`](../../../classes/events/errors/userErrors/userOperationErrors/failedChangeUserPassword.py) | `UserOperationError` | failed change user password | 500 | 2 |
| [`FailedChangeUserPerson`](../../../classes/events/errors/userErrors/userOperationErrors/failedChangeUserPerson.py) | `UserOperationError` | failed change user person | 500 | 2 |
| [`FailedChangeUserPin`](../../../classes/events/errors/userErrors/userOperationErrors/failedChangeUserPin.py) | `UserOperationError` | failed change user pin | 500 | 2 |
| [`FailedChangeUserRights`](../../../classes/events/errors/userErrors/userOperationErrors/failedChangeUserRights.py) | `UserOperationError` | failed change user rights | 500 | 2 |
| [`FailedLoginUser`](../../../classes/events/errors/userErrors/userOperationErrors/failedLoginUser.py) | `UserOperationError` | failed login user | 403 | 2 |
| [`FailedUnlockUserSession`](../../../classes/events/errors/userErrors/userOperationErrors/failedUnlockUserSession.py) | `UserOperationError` | failed unlock user session | 403 | 2 |
| [`UserAlreadyExists`](../../../classes/events/errors/userErrors/userOperationErrors/userAlreadyExists.py) | `UserOperationError` | user already exists | 409 | 2 |
| [`UserLoginPaused`](../../../classes/events/errors/userErrors/userOperationErrors/userLoginPaused.py) | `UserOperationError` | user login paused | 423 | 2 |
| [`UserNotFound`](../../../classes/events/errors/userErrors/userOperationErrors/userNotFound.py) | `UserOperationError` | user not found | 404 | 2 |

Attributs ajoutés par `FailedChangeUserPerson` :

- `changedUserPersonName` : name of the right which could not be changed (str)
- `changedUserPersonState` : state asked: allowed, refused, or default (the one of its category) (str)

Attributs ajoutés par `FailedChangeUserRights` :

- `changedUserRightName` : name of the right which could not be changed (str)
- `changedUserRightState` : state asked: allowed, refused, or default (the one of its category) (str)

### userSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserSerializationError`](../../../classes/events/errors/userErrors/userSerializationErrors/userSerializationError.py) | `ClassSerializationError`, `UserError` | user serialization error | 500 | 2 |
| [`FailedDeserializeUser`](../../../classes/events/errors/userErrors/userSerializationErrors/failedDeserializeUser.py) | `UserSerializationError` | failed deserialize user | 422 | 2 |
| [`FailedSerializeUser`](../../../classes/events/errors/userErrors/userSerializationErrors/failedSerializeUser.py) | `UserSerializationError` | failed serialize user | 500 | 2 |

### userStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserStateError`](../../../classes/events/errors/userErrors/userStateErrors/userStateError.py) | `ClassStateError`, `UserError` | user state error |  | 0 |
| [`FailedActivateUser`](../../../classes/events/errors/userErrors/userStateErrors/failedActivateUser.py) | `UserStateError` | failed activate user | 500 | 2 |
| [`FailedChangeUserPriority`](../../../classes/events/errors/userErrors/userStateErrors/failedChangeUserPriority.py) | `UserStateError` | failed change user priority | 500 | 2 |
| [`FailedChangeUserState`](../../../classes/events/errors/userErrors/userStateErrors/failedChangeUserState.py) | `UserStateError` | failed change user state | 500 | 2 |
| [`FailedCheckUserConformity`](../../../classes/events/errors/userErrors/userStateErrors/failedCheckUserConformity.py) | `UserStateError` | failed check user conformity | 500 | 2 |
| [`FailedDisableUser`](../../../classes/events/errors/userErrors/userStateErrors/failedDisableUser.py) | `UserStateError` | failed disable user | 500 | 2 |
| [`FailedLockUser`](../../../classes/events/errors/userErrors/userStateErrors/failedLockUser.py) | `UserStateError` | failed lock user | 500 | 2 |
| [`FailedUnlockUser`](../../../classes/events/errors/userErrors/userStateErrors/failedUnlockUser.py) | `UserStateError` | failed unlock user | 500 | 2 |
| [`UserActiveError`](../../../classes/events/errors/userErrors/userStateErrors/userActiveError.py) | `UserStateError` | user active error | 409 | 2 |
| [`UserInactiveError`](../../../classes/events/errors/userErrors/userStateErrors/userInactiveError.py) | `UserStateError` | user inactive error | 409 | 2 |
| [`UserLockedError`](../../../classes/events/errors/userErrors/userStateErrors/userLockedError.py) | `UserStateError` | user locked error | 423 | 2 |
| [`UserPriorityError`](../../../classes/events/errors/userErrors/userStateErrors/userPriorityError.py) | `UserStateError` | user priority error | 403 | 2 |
| [`UserReadOnlyError`](../../../classes/events/errors/userErrors/userStateErrors/userReadOnlyError.py) | `UserStateError` | user read only error | 403 | 2 |
| [`UserUnlockedError`](../../../classes/events/errors/userErrors/userStateErrors/userUnlockedError.py) | `UserStateError` | user unlocked error | 409 | 2 |

### userTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserTagsError`](../../../classes/events/errors/userErrors/userTagsErrors/userTagsError.py) | `ClassTagsError`, `UserError` | user tags error | 500 | 2 |
| [`FailedAddUserTag`](../../../classes/events/errors/userErrors/userTagsErrors/failedAddUserTag.py) | `UserTagsError` | failed add user tag | 500 | 2 |
| [`FailedRemoveUserTag`](../../../classes/events/errors/userErrors/userTagsErrors/failedRemoveUserTag.py) | `UserTagsError` | failed remove user tag | 500 | 2 |
| [`FailedUpdateUserTags`](../../../classes/events/errors/userErrors/userTagsErrors/failedUpdateUserTags.py) | `UserTagsError` | failed update user tags | 500 | 2 |
