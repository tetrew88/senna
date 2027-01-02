# Référence : events et erreurs, `shortcut`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### shortcutEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutEvent`](../../../classes/events/shortcutEvents/shortcutEvent.py) | `ClassEvent` | shortcut event |  | 0 |

Attributs ajoutés par `ShortcutEvent` :

- `targetShortcutTitle` : shortcutTitle of the target shortcut (str)
- `targetShortcutPosition` : shortcutPosition of the target shortcut: its place in the bar, 0 for the first one (int)
- `targetShortcutKind` : shortcutKind of the target shortcut (str: page, application, scenario, action)
- `targetShortcutOwner` : shortcutOwner of the target shortcut: name of the user who chose it (str)

### shortcutAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutAccessEvent`](../../../classes/events/shortcutEvents/shortcutAccessEvents/shortcutAccessEvent.py) | `ClassAccessEvent`, `ShortcutEvent` | shortcut access event |  | 0 |
| [`ShortcutChecksumVerified`](../../../classes/events/shortcutEvents/shortcutAccessEvents/shortcutChecksumVerified.py) | `ShortcutAccessEvent` | shortcut checksum verified |  | 0 |
| [`ShortcutInspected`](../../../classes/events/shortcutEvents/shortcutAccessEvents/shortcutInspected.py) | `ShortcutAccessEvent` | shortcut inspected |  | 0 |

Attributs ajoutés par `ShortcutChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### shortcutComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutComparisonEvent`](../../../classes/events/shortcutEvents/shortcutComparisonEvents/shortcutComparisonEvent.py) | `ClassComparisonEvent`, `ShortcutEvent` | shortcut comparison event |  | 0 |
| [`ShortcutDiffChecked`](../../../classes/events/shortcutEvents/shortcutComparisonEvents/shortcutDiffChecked.py) | `ShortcutComparisonEvent` | shortcut diff checked |  | 0 |
| [`ShortcutEqualityChecked`](../../../classes/events/shortcutEvents/shortcutComparisonEvents/shortcutEqualityChecked.py) | `ShortcutComparisonEvent` | shortcut equality checked |  | 0 |

Attributs ajoutés par `ShortcutDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ShortcutEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### shortcutLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutLifeCycleEvent`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ShortcutEvent` | shortcut life cycle event |  | 0 |
| [`ShortcutCloned`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutCloned.py) | `ShortcutLifeCycleEvent` | shortcut cloned |  | 0 |
| [`ShortcutCreated`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutCreated.py) | `ShortcutLifeCycleEvent` | shortcut created |  | 0 |
| [`ShortcutExpired`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutExpired.py) | `ShortcutLifeCycleEvent` | shortcut expired |  | 0 |
| [`ShortcutInitialized`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutInitialized.py) | `ShortcutLifeCycleEvent` | shortcut initialized |  | 0 |
| [`ShortcutTimeToLiveUpdated`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutTimeToLiveUpdated.py) | `ShortcutLifeCycleEvent` | shortcut time to live updated |  | 0 |
| [`ShortcutUpdated`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutUpdated.py) | `ShortcutLifeCycleEvent` | shortcut updated |  | 0 |
| [`ShortcutTimeToLiveResetted`](../../../classes/events/shortcutEvents/shortcutLifeCycleEvents/shortcutTimeToLiveResetted.py) | `ShortcutTimeToLiveUpdated` | shortcut time to live resetted |  | 0 |

Attributs ajoutés par `ShortcutCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ShortcutTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### shortcutMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutMetadataEvent`](../../../classes/events/shortcutEvents/shortcutMetadataEvents/shortcutMetadataEvent.py) | `ClassMetadataEvent`, `ShortcutEvent` | shortcut metadata event |  | 0 |
| [`ShortcutDescriptionUpdated`](../../../classes/events/shortcutEvents/shortcutMetadataEvents/shortcutDescriptionUpdated.py) | `ShortcutMetadataEvent` | shortcut description updated |  | 0 |
| [`ShortcutExtraDataUpdated`](../../../classes/events/shortcutEvents/shortcutMetadataEvents/shortcutExtraDataUpdated.py) | `ShortcutMetadataEvent` | shortcut extra data updated |  | 0 |
| [`ShortcutIdentityUpdated`](../../../classes/events/shortcutEvents/shortcutMetadataEvents/shortcutIdentityUpdated.py) | `ShortcutMetadataEvent` | shortcut identity updated |  | 0 |
| [`ShortcutSourceNameUpdated`](../../../classes/events/shortcutEvents/shortcutMetadataEvents/shortcutSourceNameUpdated.py) | `ShortcutMetadataEvent` | shortcut source name updated |  | 0 |

### shortcutOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutOperationEvent`](../../../classes/events/shortcutEvents/shortcutOperationEvents/shortcutOperationEvent.py) | `ShortcutEvent` | shortcut operation event |  | 0 |
| [`ShortcutMoved`](../../../classes/events/shortcutEvents/shortcutOperationEvents/shortcutMoved.py) | `ShortcutOperationEvent` | shortcut moved |  | 0 |

Attributs ajoutés par `ShortcutOperationEvent` :

- `shortcutOperation` : operation performed on the shortcut (str: move)

### shortcutSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutSerializationEvent`](../../../classes/events/shortcutEvents/shortcutSerializationEvents/shortcutSerializationEvent.py) | `ClassSerializationEvent`, `ShortcutEvent` | shortcut serialization event |  | 0 |
| [`ShortcutDeserialized`](../../../classes/events/shortcutEvents/shortcutSerializationEvents/shortcutDeserialized.py) | `ShortcutSerializationEvent` | shortcut deserialized |  | 0 |
| [`ShortcutSerialized`](../../../classes/events/shortcutEvents/shortcutSerializationEvents/shortcutSerialized.py) | `ShortcutSerializationEvent` | shortcut serialized |  | 0 |

### shortcutStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutStateEvent`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutStateEvent.py) | `ClassStateEvent`, `ShortcutEvent` | shortcut state event |  | 0 |
| [`ShortcutModificationDenied`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutModificationDenied.py) | `ShortcutStateEvent` | shortcut modification denied |  | 2 |
| [`ShortcutStateChanged`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutStateChanged.py) | `ShortcutStateEvent` | shortcut state changed |  | 0 |
| [`ShortcutActivated`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutActivated.py) | `ShortcutStateChanged` | shortcut activated |  | 0 |
| [`ShortcutConformityChecked`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutConformityChecked.py) | `ShortcutStateChanged` | shortcut conformity checked |  | 0 |
| [`ShortcutDisabled`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutDisabled.py) | `ShortcutStateChanged` | shortcut disabled |  | 0 |
| [`ShortcutLocked`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutLocked.py) | `ShortcutStateChanged` | shortcut locked |  | 0 |
| [`ShortcutPriorityChanged`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutPriorityChanged.py) | `ShortcutStateChanged` | shortcut priority changed |  | 0 |
| [`ShortcutUnlocked`](../../../classes/events/shortcutEvents/shortcutStateEvents/shortcutUnlocked.py) | `ShortcutStateChanged` | shortcut unlocked |  | 0 |

### shortcutStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutStorageEvent`](../../../classes/events/shortcutEvents/shortcutStorageEvents/shortcutStorageEvent.py) | `ClassStorageEvent`, `ShortcutEvent` | shortcut storage event |  | 0 |
| [`ShortcutLoaded`](../../../classes/events/shortcutEvents/shortcutStorageEvents/shortcutLoaded.py) | `ShortcutStorageEvent` | shortcut loaded |  | 0 |
| [`ShortcutRegistered`](../../../classes/events/shortcutEvents/shortcutStorageEvents/shortcutRegistered.py) | `ShortcutStorageEvent` | shortcut registered |  | 0 |
| [`ShortcutSaved`](../../../classes/events/shortcutEvents/shortcutStorageEvents/shortcutSaved.py) | `ShortcutStorageEvent` | shortcut saved |  | 0 |
| [`ShortcutUnregistered`](../../../classes/events/shortcutEvents/shortcutStorageEvents/shortcutUnregistered.py) | `ShortcutStorageEvent` | shortcut unregistered |  | 0 |

### shortcutTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutTagsEvent`](../../../classes/events/shortcutEvents/shortcutTagsEvents/shortcutTagsEvent.py) | `ClassTagsEvent`, `ShortcutEvent` | shortcut tags event |  | 0 |
| [`ShortcutTagAdded`](../../../classes/events/shortcutEvents/shortcutTagsEvents/shortcutTagAdded.py) | `ShortcutTagsEvent` | shortcut tag added |  | 0 |
| [`ShortcutTagRemoved`](../../../classes/events/shortcutEvents/shortcutTagsEvents/shortcutTagRemoved.py) | `ShortcutTagsEvent` | shortcut tag removed |  | 0 |
| [`ShortcutTagsUpdated`](../../../classes/events/shortcutEvents/shortcutTagsEvents/shortcutTagsUpdated.py) | `ShortcutTagsEvent` | shortcut tags updated |  | 0 |

## Erreurs

### shortcutErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutError`](../../../classes/events/errors/shortcutErrors/shortcutError.py) | `ShortcutEvent`, `ClassError` | shortcut error |  | 0 |
| [`ShortcutAttributeNotConform`](../../../classes/events/errors/shortcutErrors/shortcutAttributeNotConform.py) | `ClassAttributeNotConform`, `ShortcutError` | shortcut attribute not conform | 422 | 2 |
| [`ShortcutNotConform`](../../../classes/events/errors/shortcutErrors/shortcutNotConform.py) | `ClassNotConform`, `ShortcutError` | shortcut not conform | 422 | 3 |

### shortcutAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutAccessError`](../../../classes/events/errors/shortcutErrors/shortcutAccessErrors/shortcutAccessError.py) | `ClassAccessError`, `ShortcutError` | shortcut access error | 403 | 2 |
| [`FailedCheckShortcutChecksum`](../../../classes/events/errors/shortcutErrors/shortcutAccessErrors/failedCheckShortcutChecksum.py) | `ShortcutAccessError` | failed check shortcut checksum | 500 | 2 |
| [`FailedInspectShortcut`](../../../classes/events/errors/shortcutErrors/shortcutAccessErrors/failedInspectShortcut.py) | `ShortcutAccessError` | failed inspect shortcut | 500 | 2 |
| [`InvalidShortcutChecksum`](../../../classes/events/errors/shortcutErrors/shortcutAccessErrors/invalidShortcutChecksum.py) | `ShortcutAccessError` | invalid shortcut checksum | 422 | 3 |
| [`ShortcutAccessDenied`](../../../classes/events/errors/shortcutErrors/shortcutAccessErrors/shortcutAccessDenied.py) | `ShortcutAccessError` | shortcut access denied | 403 | 3 |

Attributs ajoutés par `InvalidShortcutChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### shortcutComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutComparisonError`](../../../classes/events/errors/shortcutErrors/shortcutComparisonErrors/shortcutComparisonError.py) | `ClassComparisonError`, `ShortcutError` | shortcut comparison error | 500 | 2 |
| [`FailedCheckShortcutDiff`](../../../classes/events/errors/shortcutErrors/shortcutComparisonErrors/failedCheckShortcutDiff.py) | `ShortcutComparisonError` | failed check shortcut diff | 500 | 2 |
| [`FailedCheckShortcutEquality`](../../../classes/events/errors/shortcutErrors/shortcutComparisonErrors/failedCheckShortcutEquality.py) | `ShortcutComparisonError` | failed check shortcut equality | 500 | 2 |
| [`IncompatibleShortcutComparison`](../../../classes/events/errors/shortcutErrors/shortcutComparisonErrors/incompatibleShortcutComparison.py) | `ShortcutComparisonError` | incompatible shortcut comparison | 422 | 2 |

### shortcutLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutLifeCycleError`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/shortcutLifeCycleError.py) | `ClassLifeCycleError`, `ShortcutError` | shortcut life cycle error | 500 | 2 |
| [`FailedCloneShortcut`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/failedCloneShortcut.py) | `ShortcutLifeCycleError` | failed clone shortcut | 500 | 2 |
| [`FailedCreateShortcut`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/failedCreateShortcut.py) | `ShortcutLifeCycleError` | failed create shortcut | 500 | 2 |
| [`FailedInitializeShortcut`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/failedInitializeShortcut.py) | `ShortcutLifeCycleError` | failed initialize shortcut | 500 | 2 |
| [`FailedResetShortcutTimeToLive`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/failedResetShortcutTimeToLive.py) | `ShortcutLifeCycleError` | failed reset shortcut time to live | 500 | 2 |
| [`FailedUpdateShortcut`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/failedUpdateShortcut.py) | `ShortcutLifeCycleError` | failed update shortcut | 500 | 2 |
| [`FailedUpdateShortcutTimeToLive`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/failedUpdateShortcutTimeToLive.py) | `ShortcutLifeCycleError` | failed update shortcut time to live | 500 | 2 |
| [`ShortcutExpiredError`](../../../classes/events/errors/shortcutErrors/shortcutLifeCycleErrors/shortcutExpiredError.py) | `ShortcutLifeCycleError` | shortcut expired error | 410 | 2 |

### shortcutMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutMetadataError`](../../../classes/events/errors/shortcutErrors/shortcutMetadataErrors/shortcutMetadataError.py) | `ClassMetadataError`, `ShortcutError` | shortcut metadata error | 500 | 2 |
| [`FailedUpdateShortcutDescription`](../../../classes/events/errors/shortcutErrors/shortcutMetadataErrors/failedUpdateShortcutDescription.py) | `ShortcutMetadataError` | failed update shortcut description | 500 | 2 |
| [`FailedUpdateShortcutExtraData`](../../../classes/events/errors/shortcutErrors/shortcutMetadataErrors/failedUpdateShortcutExtraData.py) | `ShortcutMetadataError` | failed update shortcut extra data | 500 | 2 |
| [`FailedUpdateShortcutIdentity`](../../../classes/events/errors/shortcutErrors/shortcutMetadataErrors/failedUpdateShortcutIdentity.py) | `ShortcutMetadataError` | failed update shortcut identity | 500 | 2 |
| [`FailedUpdateShortcutSourceName`](../../../classes/events/errors/shortcutErrors/shortcutMetadataErrors/failedUpdateShortcutSourceName.py) | `ShortcutMetadataError` | failed update shortcut source name | 500 | 2 |

### shortcutOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutOperationError`](../../../classes/events/errors/shortcutErrors/shortcutOperationErrors/shortcutOperationError.py) | `ShortcutOperationEvent`, `ShortcutError` | shortcut operation error |  | 0 |
| [`FailedMoveShortcut`](../../../classes/events/errors/shortcutErrors/shortcutOperationErrors/failedMoveShortcut.py) | `ShortcutOperationError` | failed move shortcut | 500 | 2 |
| [`ShortcutAlreadyExists`](../../../classes/events/errors/shortcutErrors/shortcutOperationErrors/shortcutAlreadyExists.py) | `ShortcutOperationError` | shortcut already exists | 409 | 2 |
| [`ShortcutNotFound`](../../../classes/events/errors/shortcutErrors/shortcutOperationErrors/shortcutNotFound.py) | `ShortcutOperationError` | shortcut not found | 404 | 2 |

### shortcutSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutSerializationError`](../../../classes/events/errors/shortcutErrors/shortcutSerializationErrors/shortcutSerializationError.py) | `ClassSerializationError`, `ShortcutError` | shortcut serialization error | 500 | 2 |
| [`FailedDeserializeShortcut`](../../../classes/events/errors/shortcutErrors/shortcutSerializationErrors/failedDeserializeShortcut.py) | `ShortcutSerializationError` | failed deserialize shortcut | 422 | 2 |
| [`FailedSerializeShortcut`](../../../classes/events/errors/shortcutErrors/shortcutSerializationErrors/failedSerializeShortcut.py) | `ShortcutSerializationError` | failed serialize shortcut | 500 | 2 |

### shortcutStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutStateError`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/shortcutStateError.py) | `ClassStateError`, `ShortcutError` | shortcut state error |  | 0 |
| [`FailedActivateShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/failedActivateShortcut.py) | `ShortcutStateError` | failed activate shortcut | 500 | 2 |
| [`FailedChangeShortcutPriority`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/failedChangeShortcutPriority.py) | `ShortcutStateError` | failed change shortcut priority | 500 | 2 |
| [`FailedChangeShortcutState`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/failedChangeShortcutState.py) | `ShortcutStateError` | failed change shortcut state | 500 | 2 |
| [`FailedCheckShortcutConformity`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/failedCheckShortcutConformity.py) | `ShortcutStateError` | failed check shortcut conformity | 500 | 2 |
| [`FailedDisableShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/failedDisableShortcut.py) | `ShortcutStateError` | failed disable shortcut | 500 | 2 |
| [`FailedLockShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/failedLockShortcut.py) | `ShortcutStateError` | failed lock shortcut | 500 | 2 |
| [`FailedUnlockShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/failedUnlockShortcut.py) | `ShortcutStateError` | failed unlock shortcut | 500 | 2 |
| [`ShortcutActiveError`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/shortcutActiveError.py) | `ShortcutStateError` | shortcut active error | 409 | 2 |
| [`ShortcutInactiveError`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/shortcutInactiveError.py) | `ShortcutStateError` | shortcut inactive error | 409 | 2 |
| [`ShortcutLockedError`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/shortcutLockedError.py) | `ShortcutStateError` | shortcut locked error | 423 | 2 |
| [`ShortcutPriorityError`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/shortcutPriorityError.py) | `ShortcutStateError` | shortcut priority error | 403 | 2 |
| [`ShortcutReadOnlyError`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/shortcutReadOnlyError.py) | `ShortcutStateError` | shortcut read only error | 403 | 2 |
| [`ShortcutUnlockedError`](../../../classes/events/errors/shortcutErrors/shortcutStateErrors/shortcutUnlockedError.py) | `ShortcutStateError` | shortcut unlocked error | 409 | 2 |

### shortcutStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutStorageError`](../../../classes/events/errors/shortcutErrors/shortcutStorageErrors/shortcutStorageError.py) | `ClassStorageError`, `ShortcutError` | shortcut storage error | 500 | 2 |
| [`FailedLoadShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStorageErrors/failedLoadShortcut.py) | `ShortcutStorageError` | failed load shortcut | 500 | 2 |
| [`FailedRegisterShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStorageErrors/failedRegisterShortcut.py) | `ShortcutStorageError` | failed register shortcut | 500 | 2 |
| [`FailedSaveShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStorageErrors/failedSaveShortcut.py) | `ShortcutStorageError` | failed save shortcut | 500 | 2 |
| [`FailedUnregisterShortcut`](../../../classes/events/errors/shortcutErrors/shortcutStorageErrors/failedUnregisterShortcut.py) | `ShortcutStorageError` | failed unregister shortcut | 500 | 2 |

### shortcutTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ShortcutTagsError`](../../../classes/events/errors/shortcutErrors/shortcutTagsErrors/shortcutTagsError.py) | `ClassTagsError`, `ShortcutError` | shortcut tags error | 500 | 2 |
| [`FailedAddShortcutTag`](../../../classes/events/errors/shortcutErrors/shortcutTagsErrors/failedAddShortcutTag.py) | `ShortcutTagsError` | failed add shortcut tag | 500 | 2 |
| [`FailedRemoveShortcutTag`](../../../classes/events/errors/shortcutErrors/shortcutTagsErrors/failedRemoveShortcutTag.py) | `ShortcutTagsError` | failed remove shortcut tag | 500 | 2 |
| [`FailedUpdateShortcutTags`](../../../classes/events/errors/shortcutErrors/shortcutTagsErrors/failedUpdateShortcutTags.py) | `ShortcutTagsError` | failed update shortcut tags | 500 | 2 |
