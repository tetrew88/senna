# Référence : events et erreurs, `secretKey`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### secretKeyEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyEvent`](../../../classes/events/secretKeyEvents/secretKeyEvent.py) | `ClassEvent` | secret key event |  | 0 |

Attributs ajoutés par `SecretKeyEvent` :

- `targetSecretKeyFingerprint` : secretKeyFingerprint of the target secret key (str("": secret key not conform))
- `targetSecretKeyIsValid` : secretKeyIsValid of the target secret key (bool)

### secretKeyAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyAccessEvent`](../../../classes/events/secretKeyEvents/secretKeyAccessEvents/secretKeyAccessEvent.py) | `ClassAccessEvent`, `SecretKeyEvent` | secret key access event |  | 0 |
| [`SecretKeyChecksumVerified`](../../../classes/events/secretKeyEvents/secretKeyAccessEvents/secretKeyChecksumVerified.py) | `SecretKeyAccessEvent` | secret key checksum verified |  | 0 |
| [`SecretKeyInspected`](../../../classes/events/secretKeyEvents/secretKeyAccessEvents/secretKeyInspected.py) | `SecretKeyAccessEvent` | secret key inspected |  | 0 |

Attributs ajoutés par `SecretKeyChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### secretKeyComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyComparisonEvent`](../../../classes/events/secretKeyEvents/secretKeyComparisonEvents/secretKeyComparisonEvent.py) | `ClassComparisonEvent`, `SecretKeyEvent` | secret key comparison event |  | 0 |
| [`SecretKeyDiffChecked`](../../../classes/events/secretKeyEvents/secretKeyComparisonEvents/secretKeyDiffChecked.py) | `SecretKeyComparisonEvent` | secret key diff checked |  | 0 |
| [`SecretKeyEqualityChecked`](../../../classes/events/secretKeyEvents/secretKeyComparisonEvents/secretKeyEqualityChecked.py) | `SecretKeyComparisonEvent` | secret key equality checked |  | 0 |

Attributs ajoutés par `SecretKeyDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `SecretKeyEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### secretKeyLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyLifeCycleEvent`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyLifeCycleEvent.py) | `ClassLifeCycleEvent`, `SecretKeyEvent` | secret key life cycle event |  | 0 |
| [`SecretKeyCloned`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyCloned.py) | `SecretKeyLifeCycleEvent` | secret key cloned |  | 0 |
| [`SecretKeyCreated`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyCreated.py) | `SecretKeyLifeCycleEvent` | secret key created |  | 0 |
| [`SecretKeyExpired`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyExpired.py) | `SecretKeyLifeCycleEvent` | secret key expired |  | 0 |
| [`SecretKeyInitialized`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyInitialized.py) | `SecretKeyLifeCycleEvent` | secret key initialized |  | 0 |
| [`SecretKeyTimeToLiveUpdated`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyTimeToLiveUpdated.py) | `SecretKeyLifeCycleEvent` | secret key time to live updated |  | 0 |
| [`SecretKeyUpdated`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyUpdated.py) | `SecretKeyLifeCycleEvent` | secret key updated |  | 0 |
| [`SecretKeyTimeToLiveResetted`](../../../classes/events/secretKeyEvents/secretKeyLifeCycleEvents/secretKeyTimeToLiveResetted.py) | `SecretKeyTimeToLiveUpdated` | secret key time to live resetted |  | 0 |

Attributs ajoutés par `SecretKeyCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `SecretKeyTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### secretKeyMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyMetadataEvent`](../../../classes/events/secretKeyEvents/secretKeyMetadataEvents/secretKeyMetadataEvent.py) | `ClassMetadataEvent`, `SecretKeyEvent` | secret key metadata event |  | 0 |
| [`SecretKeyDescriptionUpdated`](../../../classes/events/secretKeyEvents/secretKeyMetadataEvents/secretKeyDescriptionUpdated.py) | `SecretKeyMetadataEvent` | secret key description updated |  | 0 |
| [`SecretKeyExtraDataUpdated`](../../../classes/events/secretKeyEvents/secretKeyMetadataEvents/secretKeyExtraDataUpdated.py) | `SecretKeyMetadataEvent` | secret key extra data updated |  | 0 |
| [`SecretKeyIdentityUpdated`](../../../classes/events/secretKeyEvents/secretKeyMetadataEvents/secretKeyIdentityUpdated.py) | `SecretKeyMetadataEvent` | secret key identity updated |  | 0 |
| [`SecretKeySourceNameUpdated`](../../../classes/events/secretKeyEvents/secretKeyMetadataEvents/secretKeySourceNameUpdated.py) | `SecretKeyMetadataEvent` | secret key source name updated |  | 0 |

### secretKeyOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyOperationEvent`](../../../classes/events/secretKeyEvents/secretKeyOperationEvents/secretKeyOperationEvent.py) | `SecretKeyEvent` | secret key operation event |  | 0 |
| [`SecretKeyCompared`](../../../classes/events/secretKeyEvents/secretKeyOperationEvents/secretKeyCompared.py) | `SecretKeyOperationEvent` | secret key compared |  | 0 |
| [`SecretKeyReplaced`](../../../classes/events/secretKeyEvents/secretKeyOperationEvents/secretKeyReplaced.py) | `SecretKeyOperationEvent` | secret key replaced |  | 0 |

Attributs ajoutés par `SecretKeyOperationEvent` :

- `secretKeyAction` : secret key operation performed (str: replace, compare)

### secretKeySerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeySerializationEvent`](../../../classes/events/secretKeyEvents/secretKeySerializationEvents/secretKeySerializationEvent.py) | `ClassSerializationEvent`, `SecretKeyEvent` | secret key serialization event |  | 0 |
| [`SecretKeyDeserialized`](../../../classes/events/secretKeyEvents/secretKeySerializationEvents/secretKeyDeserialized.py) | `SecretKeySerializationEvent` | secret key deserialized |  | 0 |
| [`SecretKeySerialized`](../../../classes/events/secretKeyEvents/secretKeySerializationEvents/secretKeySerialized.py) | `SecretKeySerializationEvent` | secret key serialized |  | 0 |

### secretKeyStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyStateEvent`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyStateEvent.py) | `ClassStateEvent`, `SecretKeyEvent` | secret key state event |  | 0 |
| [`SecretKeyModificationDenied`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyModificationDenied.py) | `SecretKeyStateEvent` | secret key modification denied |  | 2 |
| [`SecretKeyStateChanged`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyStateChanged.py) | `SecretKeyStateEvent` | secret key state changed |  | 0 |
| [`SecretKeyActivated`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyActivated.py) | `SecretKeyStateChanged` | secret key activated |  | 0 |
| [`SecretKeyConformityChecked`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyConformityChecked.py) | `SecretKeyStateChanged` | secret key conformity checked |  | 0 |
| [`SecretKeyDisabled`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyDisabled.py) | `SecretKeyStateChanged` | secret key disabled |  | 0 |
| [`SecretKeyLocked`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyLocked.py) | `SecretKeyStateChanged` | secret key locked |  | 0 |
| [`SecretKeyPriorityChanged`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyPriorityChanged.py) | `SecretKeyStateChanged` | secret key priority changed |  | 0 |
| [`SecretKeyUnlocked`](../../../classes/events/secretKeyEvents/secretKeyStateEvents/secretKeyUnlocked.py) | `SecretKeyStateChanged` | secret key unlocked |  | 0 |

### secretKeyStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyStorageEvent`](../../../classes/events/secretKeyEvents/secretKeyStorageEvents/secretKeyStorageEvent.py) | `ClassStorageEvent`, `SecretKeyEvent` | secret key storage event |  | 0 |
| [`SecretKeyLoaded`](../../../classes/events/secretKeyEvents/secretKeyStorageEvents/secretKeyLoaded.py) | `SecretKeyStorageEvent` | secret key loaded |  | 0 |
| [`SecretKeyRegistered`](../../../classes/events/secretKeyEvents/secretKeyStorageEvents/secretKeyRegistered.py) | `SecretKeyStorageEvent` | secret key registered |  | 0 |
| [`SecretKeySaved`](../../../classes/events/secretKeyEvents/secretKeyStorageEvents/secretKeySaved.py) | `SecretKeyStorageEvent` | secret key saved |  | 0 |
| [`SecretKeyUnregistered`](../../../classes/events/secretKeyEvents/secretKeyStorageEvents/secretKeyUnregistered.py) | `SecretKeyStorageEvent` | secret key unregistered |  | 0 |

### secretKeyTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyTagsEvent`](../../../classes/events/secretKeyEvents/secretKeyTagsEvents/secretKeyTagsEvent.py) | `ClassTagsEvent`, `SecretKeyEvent` | secret key tags event |  | 0 |
| [`SecretKeyTagAdded`](../../../classes/events/secretKeyEvents/secretKeyTagsEvents/secretKeyTagAdded.py) | `SecretKeyTagsEvent` | secret key tag added |  | 0 |
| [`SecretKeyTagRemoved`](../../../classes/events/secretKeyEvents/secretKeyTagsEvents/secretKeyTagRemoved.py) | `SecretKeyTagsEvent` | secret key tag removed |  | 0 |
| [`SecretKeyTagsUpdated`](../../../classes/events/secretKeyEvents/secretKeyTagsEvents/secretKeyTagsUpdated.py) | `SecretKeyTagsEvent` | secret key tags updated |  | 0 |

## Erreurs

### secretKeyErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyError`](../../../classes/events/errors/secretKeyErrors/secretKeyError.py) | `SecretKeyEvent`, `ClassError` | secret key error |  | 0 |
| [`SecretKeyAttributeNotConform`](../../../classes/events/errors/secretKeyErrors/secretKeyAttributeNotConform.py) | `ClassAttributeNotConform`, `SecretKeyError` | secret key attribute not conform | 422 | 2 |
| [`SecretKeyNotConform`](../../../classes/events/errors/secretKeyErrors/secretKeyNotConform.py) | `ClassNotConform`, `SecretKeyError` | secret key not conform | 422 | 3 |

### secretKeyAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyAccessError`](../../../classes/events/errors/secretKeyErrors/secretKeyAccessErrors/secretKeyAccessError.py) | `ClassAccessError`, `SecretKeyError` | secret key access error | 403 | 2 |
| [`FailedCheckSecretKeyChecksum`](../../../classes/events/errors/secretKeyErrors/secretKeyAccessErrors/failedCheckSecretKeyChecksum.py) | `SecretKeyAccessError` | failed check secret key checksum | 500 | 2 |
| [`FailedInspectSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyAccessErrors/failedInspectSecretKey.py) | `SecretKeyAccessError` | failed inspect secret key | 500 | 2 |
| [`InvalidSecretKeyChecksum`](../../../classes/events/errors/secretKeyErrors/secretKeyAccessErrors/invalidSecretKeyChecksum.py) | `SecretKeyAccessError` | invalid secret key checksum | 422 | 3 |
| [`SecretKeyAccessDenied`](../../../classes/events/errors/secretKeyErrors/secretKeyAccessErrors/secretKeyAccessDenied.py) | `SecretKeyAccessError` | secret key access denied | 403 | 3 |

Attributs ajoutés par `InvalidSecretKeyChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### secretKeyComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyComparisonError`](../../../classes/events/errors/secretKeyErrors/secretKeyComparisonErrors/secretKeyComparisonError.py) | `ClassComparisonError`, `SecretKeyError` | secret key comparison error | 500 | 2 |
| [`FailedCheckSecretKeyDiff`](../../../classes/events/errors/secretKeyErrors/secretKeyComparisonErrors/failedCheckSecretKeyDiff.py) | `SecretKeyComparisonError` | failed check secret key diff | 500 | 2 |
| [`FailedCheckSecretKeyEquality`](../../../classes/events/errors/secretKeyErrors/secretKeyComparisonErrors/failedCheckSecretKeyEquality.py) | `SecretKeyComparisonError` | failed check secret key equality | 500 | 2 |
| [`IncompatibleSecretKeyComparison`](../../../classes/events/errors/secretKeyErrors/secretKeyComparisonErrors/incompatibleSecretKeyComparison.py) | `SecretKeyComparisonError` | incompatible secret key comparison | 422 | 2 |

### secretKeyLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyLifeCycleError`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/secretKeyLifeCycleError.py) | `ClassLifeCycleError`, `SecretKeyError` | secret key life cycle error | 500 | 2 |
| [`FailedCloneSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/failedCloneSecretKey.py) | `SecretKeyLifeCycleError` | failed clone secret key | 500 | 2 |
| [`FailedCreateSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/failedCreateSecretKey.py) | `SecretKeyLifeCycleError` | failed create secret key | 500 | 2 |
| [`FailedInitializeSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/failedInitializeSecretKey.py) | `SecretKeyLifeCycleError` | failed initialize secret key | 500 | 2 |
| [`FailedResetSecretKeyTimeToLive`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/failedResetSecretKeyTimeToLive.py) | `SecretKeyLifeCycleError` | failed reset secret key time to live | 500 | 2 |
| [`FailedUpdateSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/failedUpdateSecretKey.py) | `SecretKeyLifeCycleError` | failed update secret key | 500 | 2 |
| [`FailedUpdateSecretKeyTimeToLive`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/failedUpdateSecretKeyTimeToLive.py) | `SecretKeyLifeCycleError` | failed update secret key time to live | 500 | 2 |
| [`SecretKeyExpiredError`](../../../classes/events/errors/secretKeyErrors/secretKeyLifeCycleErrors/secretKeyExpiredError.py) | `SecretKeyLifeCycleError` | secret key expired error | 410 | 2 |

### secretKeyMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyMetadataError`](../../../classes/events/errors/secretKeyErrors/secretKeyMetadataErrors/secretKeyMetadataError.py) | `ClassMetadataError`, `SecretKeyError` | secret key metadata error | 500 | 2 |
| [`FailedUpdateSecretKeyDescription`](../../../classes/events/errors/secretKeyErrors/secretKeyMetadataErrors/failedUpdateSecretKeyDescription.py) | `SecretKeyMetadataError` | failed update secret key description | 500 | 2 |
| [`FailedUpdateSecretKeyExtraData`](../../../classes/events/errors/secretKeyErrors/secretKeyMetadataErrors/failedUpdateSecretKeyExtraData.py) | `SecretKeyMetadataError` | failed update secret key extra data | 500 | 2 |
| [`FailedUpdateSecretKeyIdentity`](../../../classes/events/errors/secretKeyErrors/secretKeyMetadataErrors/failedUpdateSecretKeyIdentity.py) | `SecretKeyMetadataError` | failed update secret key identity | 500 | 2 |
| [`FailedUpdateSecretKeySourceName`](../../../classes/events/errors/secretKeyErrors/secretKeyMetadataErrors/failedUpdateSecretKeySourceName.py) | `SecretKeyMetadataError` | failed update secret key source name | 500 | 2 |

### secretKeyOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyOperationError`](../../../classes/events/errors/secretKeyErrors/secretKeyOperationErrors/secretKeyOperationError.py) | `SecretKeyOperationEvent`, `SecretKeyError` | secret key operation error |  | 0 |
| [`DifferentSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyOperationErrors/differentSecretKey.py) | `SecretKeyOperationError` | different secret key | 409 | 2 |
| [`InvalidSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyOperationErrors/invalidSecretKey.py) | `SecretKeyOperationError` | invalid secret key | 422 | 2 |
| [`SecretKeyNotFound`](../../../classes/events/errors/secretKeyErrors/secretKeyOperationErrors/secretKeyNotFound.py) | `SecretKeyOperationError` | secret key not found | 404 | 2 |

### secretKeySerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeySerializationError`](../../../classes/events/errors/secretKeyErrors/secretKeySerializationErrors/secretKeySerializationError.py) | `ClassSerializationError`, `SecretKeyError` | secret key serialization error | 500 | 2 |
| [`FailedDeserializeSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeySerializationErrors/failedDeserializeSecretKey.py) | `SecretKeySerializationError` | failed deserialize secret key | 422 | 2 |
| [`FailedSerializeSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeySerializationErrors/failedSerializeSecretKey.py) | `SecretKeySerializationError` | failed serialize secret key | 500 | 2 |

### secretKeyStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyStateError`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/secretKeyStateError.py) | `ClassStateError`, `SecretKeyError` | secret key state error |  | 0 |
| [`FailedActivateSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/failedActivateSecretKey.py) | `SecretKeyStateError` | failed activate secret key | 500 | 2 |
| [`FailedChangeSecretKeyPriority`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/failedChangeSecretKeyPriority.py) | `SecretKeyStateError` | failed change secret key priority | 500 | 2 |
| [`FailedChangeSecretKeyState`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/failedChangeSecretKeyState.py) | `SecretKeyStateError` | failed change secret key state | 500 | 2 |
| [`FailedCheckSecretKeyConformity`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/failedCheckSecretKeyConformity.py) | `SecretKeyStateError` | failed check secret key conformity | 500 | 2 |
| [`FailedDisableSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/failedDisableSecretKey.py) | `SecretKeyStateError` | failed disable secret key | 500 | 2 |
| [`FailedLockSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/failedLockSecretKey.py) | `SecretKeyStateError` | failed lock secret key | 500 | 2 |
| [`FailedUnlockSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/failedUnlockSecretKey.py) | `SecretKeyStateError` | failed unlock secret key | 500 | 2 |
| [`SecretKeyActiveError`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/secretKeyActiveError.py) | `SecretKeyStateError` | secret key active error | 409 | 2 |
| [`SecretKeyInactiveError`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/secretKeyInactiveError.py) | `SecretKeyStateError` | secret key inactive error | 409 | 2 |
| [`SecretKeyLockedError`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/secretKeyLockedError.py) | `SecretKeyStateError` | secret key locked error | 423 | 2 |
| [`SecretKeyPriorityError`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/secretKeyPriorityError.py) | `SecretKeyStateError` | secret key priority error | 403 | 2 |
| [`SecretKeyReadOnlyError`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/secretKeyReadOnlyError.py) | `SecretKeyStateError` | secret key read only error | 403 | 2 |
| [`SecretKeyUnlockedError`](../../../classes/events/errors/secretKeyErrors/secretKeyStateErrors/secretKeyUnlockedError.py) | `SecretKeyStateError` | secret key unlocked error | 409 | 2 |

### secretKeyStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyStorageError`](../../../classes/events/errors/secretKeyErrors/secretKeyStorageErrors/secretKeyStorageError.py) | `ClassStorageError`, `SecretKeyError` | secret key storage error | 500 | 2 |
| [`FailedLoadSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStorageErrors/failedLoadSecretKey.py) | `SecretKeyStorageError` | failed load secret key | 500 | 2 |
| [`FailedRegisterSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStorageErrors/failedRegisterSecretKey.py) | `SecretKeyStorageError` | failed register secret key | 500 | 2 |
| [`FailedSaveSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStorageErrors/failedSaveSecretKey.py) | `SecretKeyStorageError` | failed save secret key | 500 | 2 |
| [`FailedUnregisterSecretKey`](../../../classes/events/errors/secretKeyErrors/secretKeyStorageErrors/failedUnregisterSecretKey.py) | `SecretKeyStorageError` | failed unregister secret key | 500 | 2 |

### secretKeyTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyTagsError`](../../../classes/events/errors/secretKeyErrors/secretKeyTagsErrors/secretKeyTagsError.py) | `ClassTagsError`, `SecretKeyError` | secret key tags error | 500 | 2 |
| [`FailedAddSecretKeyTag`](../../../classes/events/errors/secretKeyErrors/secretKeyTagsErrors/failedAddSecretKeyTag.py) | `SecretKeyTagsError` | failed add secret key tag | 500 | 2 |
| [`FailedRemoveSecretKeyTag`](../../../classes/events/errors/secretKeyErrors/secretKeyTagsErrors/failedRemoveSecretKeyTag.py) | `SecretKeyTagsError` | failed remove secret key tag | 500 | 2 |
| [`FailedUpdateSecretKeyTags`](../../../classes/events/errors/secretKeyErrors/secretKeyTagsErrors/failedUpdateSecretKeyTags.py) | `SecretKeyTagsError` | failed update secret key tags | 500 | 2 |
