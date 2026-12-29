# Référence : events et erreurs, `mod`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### modEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModEvent`](../../../classes/events/modEvents/modEvent.py) | `ClassEvent` | mod event |  | 0 |

Attributs ajoutés par `ModEvent` :

- `targetModName` : modName of the target mod (str)
- `targetModState` : modState of the target mod (str: disabled, enabled, crashed)

### modAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModAccessEvent`](../../../classes/events/modEvents/modAccessEvents/modAccessEvent.py) | `ClassAccessEvent`, `ModEvent` | mod access event |  | 0 |
| [`ModChecksumVerified`](../../../classes/events/modEvents/modAccessEvents/modChecksumVerified.py) | `ModAccessEvent` | mod checksum verified |  | 0 |
| [`ModInspected`](../../../classes/events/modEvents/modAccessEvents/modInspected.py) | `ModAccessEvent` | mod inspected |  | 0 |

Attributs ajoutés par `ModChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### modComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModComparisonEvent`](../../../classes/events/modEvents/modComparisonEvents/modComparisonEvent.py) | `ClassComparisonEvent`, `ModEvent` | mod comparison event |  | 0 |
| [`ModDiffChecked`](../../../classes/events/modEvents/modComparisonEvents/modDiffChecked.py) | `ModComparisonEvent` | mod diff checked |  | 0 |
| [`ModEqualityChecked`](../../../classes/events/modEvents/modComparisonEvents/modEqualityChecked.py) | `ModComparisonEvent` | mod equality checked |  | 0 |

Attributs ajoutés par `ModDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ModEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### modLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModLifeCycleEvent`](../../../classes/events/modEvents/modLifeCycleEvents/modLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ModEvent` | mod life cycle event |  | 0 |
| [`ModCloned`](../../../classes/events/modEvents/modLifeCycleEvents/modCloned.py) | `ModLifeCycleEvent` | mod cloned |  | 0 |
| [`ModCreated`](../../../classes/events/modEvents/modLifeCycleEvents/modCreated.py) | `ModLifeCycleEvent` | mod created |  | 0 |
| [`ModExpired`](../../../classes/events/modEvents/modLifeCycleEvents/modExpired.py) | `ModLifeCycleEvent` | mod expired |  | 0 |
| [`ModInitialized`](../../../classes/events/modEvents/modLifeCycleEvents/modInitialized.py) | `ModLifeCycleEvent` | mod initialized |  | 0 |
| [`ModTimeToLiveUpdated`](../../../classes/events/modEvents/modLifeCycleEvents/modTimeToLiveUpdated.py) | `ModLifeCycleEvent` | mod time to live updated |  | 0 |
| [`ModUpdated`](../../../classes/events/modEvents/modLifeCycleEvents/modUpdated.py) | `ModLifeCycleEvent` | mod updated |  | 0 |
| [`ModTimeToLiveResetted`](../../../classes/events/modEvents/modLifeCycleEvents/modTimeToLiveResetted.py) | `ModTimeToLiveUpdated` | mod time to live resetted |  | 0 |

Attributs ajoutés par `ModCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ModTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### modMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMetadataEvent`](../../../classes/events/modEvents/modMetadataEvents/modMetadataEvent.py) | `ClassMetadataEvent`, `ModEvent` | mod metadata event |  | 0 |
| [`ModDescriptionUpdated`](../../../classes/events/modEvents/modMetadataEvents/modDescriptionUpdated.py) | `ModMetadataEvent` | mod description updated |  | 0 |
| [`ModExtraDataUpdated`](../../../classes/events/modEvents/modMetadataEvents/modExtraDataUpdated.py) | `ModMetadataEvent` | mod extra data updated |  | 0 |
| [`ModIdentityUpdated`](../../../classes/events/modEvents/modMetadataEvents/modIdentityUpdated.py) | `ModMetadataEvent` | mod identity updated |  | 0 |
| [`ModSourceNameUpdated`](../../../classes/events/modEvents/modMetadataEvents/modSourceNameUpdated.py) | `ModMetadataEvent` | mod source name updated |  | 0 |

### modOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModOperationEvent`](../../../classes/events/modEvents/modOperationEvents/modOperationEvent.py) | `ModEvent` | mod operation event |  | 0 |
| [`ModAuthorizationRevoked`](../../../classes/events/modEvents/modOperationEvents/modAuthorizationRevoked.py) | `ModOperationEvent` | mod authorization revoked |  | 0 |
| [`ModAuthorized`](../../../classes/events/modEvents/modOperationEvents/modAuthorized.py) | `ModOperationEvent` | mod authorized |  | 0 |
| [`ModCrashed`](../../../classes/events/modEvents/modOperationEvents/modCrashed.py) | `ModOperationEvent` | mod crashed |  | 0 |
| [`ModDisabled`](../../../classes/events/modEvents/modOperationEvents/modDisabled.py) | `ModOperationEvent` | mod disabled |  | 0 |
| [`ModDiscovered`](../../../classes/events/modEvents/modOperationEvents/modDiscovered.py) | `ModOperationEvent` | mod discovered |  | 0 |
| [`ModEnabled`](../../../classes/events/modEvents/modOperationEvents/modEnabled.py) | `ModOperationEvent` | mod enabled |  | 0 |
| [`ModFilesChanged`](../../../classes/events/modEvents/modOperationEvents/modFilesChanged.py) | `ModOperationEvent` | mod files changed |  | 0 |
| [`ModRemoved`](../../../classes/events/modEvents/modOperationEvents/modRemoved.py) | `ModOperationEvent` | mod removed |  | 0 |

Attributs ajoutés par `ModOperationEvent` :

- `modAction` : mod operation performed (str: enable, disable, authorize, revokeAuthorization)

Attributs ajoutés par `ModCrashed` :

- `modErrorName` : name of the class of the error, its message is only in the log of the mod (str, example: "ZeroDivisionError")

### modSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModSerializationEvent`](../../../classes/events/modEvents/modSerializationEvents/modSerializationEvent.py) | `ClassSerializationEvent`, `ModEvent` | mod serialization event |  | 0 |
| [`ModDeserialized`](../../../classes/events/modEvents/modSerializationEvents/modDeserialized.py) | `ModSerializationEvent` | mod deserialized |  | 0 |
| [`ModSerialized`](../../../classes/events/modEvents/modSerializationEvents/modSerialized.py) | `ModSerializationEvent` | mod serialized |  | 0 |

### modStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModStateEvent`](../../../classes/events/modEvents/modStateEvents/modStateEvent.py) | `ClassStateEvent`, `ModEvent` | mod state event |  | 0 |
| [`ModModificationDenied`](../../../classes/events/modEvents/modStateEvents/modModificationDenied.py) | `ModStateEvent` | mod modification denied |  | 2 |
| [`ModStateChanged`](../../../classes/events/modEvents/modStateEvents/modStateChanged.py) | `ModStateEvent` | mod state changed |  | 0 |
| [`ModActivated`](../../../classes/events/modEvents/modStateEvents/modActivated.py) | `ModStateChanged` | mod activated |  | 0 |
| [`ModConformityChecked`](../../../classes/events/modEvents/modStateEvents/modConformityChecked.py) | `ModStateChanged` | mod conformity checked |  | 0 |
| [`ModDeactivated`](../../../classes/events/modEvents/modStateEvents/modDeactivated.py) | `ModStateChanged` | mod deactivated |  | 0 |
| [`ModLocked`](../../../classes/events/modEvents/modStateEvents/modLocked.py) | `ModStateChanged` | mod locked |  | 0 |
| [`ModPriorityChanged`](../../../classes/events/modEvents/modStateEvents/modPriorityChanged.py) | `ModStateChanged` | mod priority changed |  | 0 |
| [`ModUnlocked`](../../../classes/events/modEvents/modStateEvents/modUnlocked.py) | `ModStateChanged` | mod unlocked |  | 0 |

### modStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModStorageEvent`](../../../classes/events/modEvents/modStorageEvents/modStorageEvent.py) | `ClassStorageEvent`, `ModEvent` | mod storage event |  | 0 |
| [`ModLoaded`](../../../classes/events/modEvents/modStorageEvents/modLoaded.py) | `ModStorageEvent` | mod loaded |  | 0 |
| [`ModRegistered`](../../../classes/events/modEvents/modStorageEvents/modRegistered.py) | `ModStorageEvent` | mod registered |  | 0 |
| [`ModSaved`](../../../classes/events/modEvents/modStorageEvents/modSaved.py) | `ModStorageEvent` | mod saved |  | 0 |
| [`ModUnregistered`](../../../classes/events/modEvents/modStorageEvents/modUnregistered.py) | `ModStorageEvent` | mod unregistered |  | 0 |

### modTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModTagsEvent`](../../../classes/events/modEvents/modTagsEvents/modTagsEvent.py) | `ClassTagsEvent`, `ModEvent` | mod tags event |  | 0 |
| [`ModTagAdded`](../../../classes/events/modEvents/modTagsEvents/modTagAdded.py) | `ModTagsEvent` | mod tag added |  | 0 |
| [`ModTagRemoved`](../../../classes/events/modEvents/modTagsEvents/modTagRemoved.py) | `ModTagsEvent` | mod tag removed |  | 0 |
| [`ModTagsUpdated`](../../../classes/events/modEvents/modTagsEvents/modTagsUpdated.py) | `ModTagsEvent` | mod tags updated |  | 0 |

## Erreurs

### modErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModError`](../../../classes/events/errors/modErrors/modError.py) | `ModEvent`, `ClassError` | mod error |  | 0 |
| [`ModAttributeNotConform`](../../../classes/events/errors/modErrors/modAttributeNotConform.py) | `ClassAttributeNotConform`, `ModError` | mod attribute not conform | 422 | 2 |
| [`ModNotConform`](../../../classes/events/errors/modErrors/modNotConform.py) | `ClassNotConform`, `ModError` | mod not conform | 422 | 3 |

### modAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModAccessError`](../../../classes/events/errors/modErrors/modAccessErrors/modAccessError.py) | `ClassAccessError`, `ModError` | mod access error | 403 | 2 |
| [`FailedCheckModChecksum`](../../../classes/events/errors/modErrors/modAccessErrors/failedCheckModChecksum.py) | `ModAccessError` | failed check mod checksum | 500 | 2 |
| [`FailedInspectMod`](../../../classes/events/errors/modErrors/modAccessErrors/failedInspectMod.py) | `ModAccessError` | failed inspect mod | 500 | 2 |
| [`InvalidModChecksum`](../../../classes/events/errors/modErrors/modAccessErrors/invalidModChecksum.py) | `ModAccessError` | invalid mod checksum | 422 | 3 |
| [`ModAccessDenied`](../../../classes/events/errors/modErrors/modAccessErrors/modAccessDenied.py) | `ModAccessError` | mod access denied | 403 | 3 |

Attributs ajoutés par `InvalidModChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### modComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModComparisonError`](../../../classes/events/errors/modErrors/modComparisonErrors/modComparisonError.py) | `ClassComparisonError`, `ModError` | mod comparison error | 500 | 2 |
| [`FailedCheckModDiff`](../../../classes/events/errors/modErrors/modComparisonErrors/failedCheckModDiff.py) | `ModComparisonError` | failed check mod diff | 500 | 2 |
| [`FailedCheckModEquality`](../../../classes/events/errors/modErrors/modComparisonErrors/failedCheckModEquality.py) | `ModComparisonError` | failed check mod equality | 500 | 2 |
| [`IncompatibleModComparison`](../../../classes/events/errors/modErrors/modComparisonErrors/incompatibleModComparison.py) | `ModComparisonError` | incompatible mod comparison | 422 | 2 |

### modLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModLifeCycleError`](../../../classes/events/errors/modErrors/modLifeCycleErrors/modLifeCycleError.py) | `ClassLifeCycleError`, `ModError` | mod life cycle error | 500 | 2 |
| [`FailedCloneMod`](../../../classes/events/errors/modErrors/modLifeCycleErrors/failedCloneMod.py) | `ModLifeCycleError` | failed clone mod | 500 | 2 |
| [`FailedCreateMod`](../../../classes/events/errors/modErrors/modLifeCycleErrors/failedCreateMod.py) | `ModLifeCycleError` | failed create mod | 500 | 2 |
| [`FailedInitializeMod`](../../../classes/events/errors/modErrors/modLifeCycleErrors/failedInitializeMod.py) | `ModLifeCycleError` | failed initialize mod | 500 | 2 |
| [`FailedResetModTimeToLive`](../../../classes/events/errors/modErrors/modLifeCycleErrors/failedResetModTimeToLive.py) | `ModLifeCycleError` | failed reset mod time to live | 500 | 2 |
| [`FailedUpdateMod`](../../../classes/events/errors/modErrors/modLifeCycleErrors/failedUpdateMod.py) | `ModLifeCycleError` | failed update mod | 500 | 2 |
| [`FailedUpdateModTimeToLive`](../../../classes/events/errors/modErrors/modLifeCycleErrors/failedUpdateModTimeToLive.py) | `ModLifeCycleError` | failed update mod time to live | 500 | 2 |
| [`ModExpiredError`](../../../classes/events/errors/modErrors/modLifeCycleErrors/modExpiredError.py) | `ModLifeCycleError` | mod expired error | 410 | 2 |

### modMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModMetadataError`](../../../classes/events/errors/modErrors/modMetadataErrors/modMetadataError.py) | `ClassMetadataError`, `ModError` | mod metadata error | 500 | 2 |
| [`FailedUpdateModDescription`](../../../classes/events/errors/modErrors/modMetadataErrors/failedUpdateModDescription.py) | `ModMetadataError` | failed update mod description | 500 | 2 |
| [`FailedUpdateModExtraData`](../../../classes/events/errors/modErrors/modMetadataErrors/failedUpdateModExtraData.py) | `ModMetadataError` | failed update mod extra data | 500 | 2 |
| [`FailedUpdateModIdentity`](../../../classes/events/errors/modErrors/modMetadataErrors/failedUpdateModIdentity.py) | `ModMetadataError` | failed update mod identity | 500 | 2 |
| [`FailedUpdateModSourceName`](../../../classes/events/errors/modErrors/modMetadataErrors/failedUpdateModSourceName.py) | `ModMetadataError` | failed update mod source name | 500 | 2 |

### modOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModOperationError`](../../../classes/events/errors/modErrors/modOperationErrors/modOperationError.py) | `ModOperationEvent`, `ModError` | mod operation error |  | 0 |
| [`FailedAuthorizeMod`](../../../classes/events/errors/modErrors/modOperationErrors/failedAuthorizeMod.py) | `ModOperationError` | failed authorize mod | 500 | 2 |
| [`FailedDisableMod`](../../../classes/events/errors/modErrors/modOperationErrors/failedDisableMod.py) | `ModOperationError` | failed disable mod | 500 | 2 |
| [`FailedEnableMod`](../../../classes/events/errors/modErrors/modOperationErrors/failedEnableMod.py) | `ModOperationError` | failed enable mod | 500 | 2 |
| [`ModNotAuthorized`](../../../classes/events/errors/modErrors/modOperationErrors/modNotAuthorized.py) | `ModOperationError` | mod not authorized | 403 | 2 |
| [`ModNotFound`](../../../classes/events/errors/modErrors/modOperationErrors/modNotFound.py) | `ModOperationError` | mod not found | 404 | 2 |

### modSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModSerializationError`](../../../classes/events/errors/modErrors/modSerializationErrors/modSerializationError.py) | `ClassSerializationError`, `ModError` | mod serialization error | 500 | 2 |
| [`FailedDeserializeMod`](../../../classes/events/errors/modErrors/modSerializationErrors/failedDeserializeMod.py) | `ModSerializationError` | failed deserialize mod | 422 | 2 |
| [`FailedSerializeMod`](../../../classes/events/errors/modErrors/modSerializationErrors/failedSerializeMod.py) | `ModSerializationError` | failed serialize mod | 500 | 2 |

### modStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModStateError`](../../../classes/events/errors/modErrors/modStateErrors/modStateError.py) | `ClassStateError`, `ModError` | mod state error |  | 0 |
| [`FailedActivateMod`](../../../classes/events/errors/modErrors/modStateErrors/failedActivateMod.py) | `ModStateError` | failed activate mod | 500 | 2 |
| [`FailedChangeModPriority`](../../../classes/events/errors/modErrors/modStateErrors/failedChangeModPriority.py) | `ModStateError` | failed change mod priority | 500 | 2 |
| [`FailedChangeModState`](../../../classes/events/errors/modErrors/modStateErrors/failedChangeModState.py) | `ModStateError` | failed change mod state | 500 | 2 |
| [`FailedCheckModConformity`](../../../classes/events/errors/modErrors/modStateErrors/failedCheckModConformity.py) | `ModStateError` | failed check mod conformity | 500 | 2 |
| [`FailedDeactivateMod`](../../../classes/events/errors/modErrors/modStateErrors/failedDeactivateMod.py) | `ModStateError` | failed deactivate mod | 500 | 2 |
| [`FailedLockMod`](../../../classes/events/errors/modErrors/modStateErrors/failedLockMod.py) | `ModStateError` | failed lock mod | 500 | 2 |
| [`FailedUnlockMod`](../../../classes/events/errors/modErrors/modStateErrors/failedUnlockMod.py) | `ModStateError` | failed unlock mod | 500 | 2 |
| [`ModActiveError`](../../../classes/events/errors/modErrors/modStateErrors/modActiveError.py) | `ModStateError` | mod active error | 409 | 2 |
| [`ModInactiveError`](../../../classes/events/errors/modErrors/modStateErrors/modInactiveError.py) | `ModStateError` | mod inactive error | 409 | 2 |
| [`ModLockedError`](../../../classes/events/errors/modErrors/modStateErrors/modLockedError.py) | `ModStateError` | mod locked error | 423 | 2 |
| [`ModPriorityError`](../../../classes/events/errors/modErrors/modStateErrors/modPriorityError.py) | `ModStateError` | mod priority error | 403 | 2 |
| [`ModReadOnlyError`](../../../classes/events/errors/modErrors/modStateErrors/modReadOnlyError.py) | `ModStateError` | mod read only error | 403 | 2 |
| [`ModUnlockedError`](../../../classes/events/errors/modErrors/modStateErrors/modUnlockedError.py) | `ModStateError` | mod unlocked error | 409 | 2 |

### modStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModStorageError`](../../../classes/events/errors/modErrors/modStorageErrors/modStorageError.py) | `ClassStorageError`, `ModError` | mod storage error | 500 | 2 |
| [`FailedLoadMod`](../../../classes/events/errors/modErrors/modStorageErrors/failedLoadMod.py) | `ModStorageError` | failed load mod | 500 | 2 |
| [`FailedRegisterMod`](../../../classes/events/errors/modErrors/modStorageErrors/failedRegisterMod.py) | `ModStorageError` | failed register mod | 500 | 2 |
| [`FailedSaveMod`](../../../classes/events/errors/modErrors/modStorageErrors/failedSaveMod.py) | `ModStorageError` | failed save mod | 500 | 2 |
| [`FailedUnregisterMod`](../../../classes/events/errors/modErrors/modStorageErrors/failedUnregisterMod.py) | `ModStorageError` | failed unregister mod | 500 | 2 |

### modTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ModTagsError`](../../../classes/events/errors/modErrors/modTagsErrors/modTagsError.py) | `ClassTagsError`, `ModError` | mod tags error | 500 | 2 |
| [`FailedAddModTag`](../../../classes/events/errors/modErrors/modTagsErrors/failedAddModTag.py) | `ModTagsError` | failed add mod tag | 500 | 2 |
| [`FailedRemoveModTag`](../../../classes/events/errors/modErrors/modTagsErrors/failedRemoveModTag.py) | `ModTagsError` | failed remove mod tag | 500 | 2 |
| [`FailedUpdateModTags`](../../../classes/events/errors/modErrors/modTagsErrors/failedUpdateModTags.py) | `ModTagsError` | failed update mod tags | 500 | 2 |
