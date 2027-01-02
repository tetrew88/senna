# Référence : events et erreurs, `backup`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### backupEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupEvent`](../../../classes/events/backupEvents/backupEvent.py) | `ClassEvent` | backup event |  | 0 |

Attributs ajoutés par `BackupEvent` :

- `targetBackupCategory` : backupCategory of the target backup (str: home...)
- `targetBackupDate` : backupDate of the target backup (str: iso text, in UTC)

### backupAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupAccessEvent`](../../../classes/events/backupEvents/backupAccessEvents/backupAccessEvent.py) | `ClassAccessEvent`, `BackupEvent` | backup access event |  | 0 |
| [`BackupChecksumVerified`](../../../classes/events/backupEvents/backupAccessEvents/backupChecksumVerified.py) | `BackupAccessEvent` | backup checksum verified |  | 0 |
| [`BackupInspected`](../../../classes/events/backupEvents/backupAccessEvents/backupInspected.py) | `BackupAccessEvent` | backup inspected |  | 0 |

Attributs ajoutés par `BackupChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### backupComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupComparisonEvent`](../../../classes/events/backupEvents/backupComparisonEvents/backupComparisonEvent.py) | `ClassComparisonEvent`, `BackupEvent` | backup comparison event |  | 0 |
| [`BackupDiffChecked`](../../../classes/events/backupEvents/backupComparisonEvents/backupDiffChecked.py) | `BackupComparisonEvent` | backup diff checked |  | 0 |
| [`BackupEqualityChecked`](../../../classes/events/backupEvents/backupComparisonEvents/backupEqualityChecked.py) | `BackupComparisonEvent` | backup equality checked |  | 0 |

Attributs ajoutés par `BackupDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `BackupEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### backupLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupLifeCycleEvent`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupLifeCycleEvent.py) | `ClassLifeCycleEvent`, `BackupEvent` | backup life cycle event |  | 0 |
| [`BackupCloned`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupCloned.py) | `BackupLifeCycleEvent` | backup cloned |  | 0 |
| [`BackupCreated`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupCreated.py) | `BackupLifeCycleEvent` | backup created |  | 0 |
| [`BackupExpired`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupExpired.py) | `BackupLifeCycleEvent` | backup expired |  | 0 |
| [`BackupInitialized`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupInitialized.py) | `BackupLifeCycleEvent` | backup initialized |  | 0 |
| [`BackupTimeToLiveUpdated`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupTimeToLiveUpdated.py) | `BackupLifeCycleEvent` | backup time to live updated |  | 0 |
| [`BackupUpdated`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupUpdated.py) | `BackupLifeCycleEvent` | backup updated |  | 0 |
| [`BackupTimeToLiveResetted`](../../../classes/events/backupEvents/backupLifeCycleEvents/backupTimeToLiveResetted.py) | `BackupTimeToLiveUpdated` | backup time to live resetted |  | 0 |

Attributs ajoutés par `BackupCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `BackupTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### backupMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupMetadataEvent`](../../../classes/events/backupEvents/backupMetadataEvents/backupMetadataEvent.py) | `ClassMetadataEvent`, `BackupEvent` | backup metadata event |  | 0 |
| [`BackupDescriptionUpdated`](../../../classes/events/backupEvents/backupMetadataEvents/backupDescriptionUpdated.py) | `BackupMetadataEvent` | backup description updated |  | 0 |
| [`BackupExtraDataUpdated`](../../../classes/events/backupEvents/backupMetadataEvents/backupExtraDataUpdated.py) | `BackupMetadataEvent` | backup extra data updated |  | 0 |
| [`BackupIdentityUpdated`](../../../classes/events/backupEvents/backupMetadataEvents/backupIdentityUpdated.py) | `BackupMetadataEvent` | backup identity updated |  | 0 |
| [`BackupSourceNameUpdated`](../../../classes/events/backupEvents/backupMetadataEvents/backupSourceNameUpdated.py) | `BackupMetadataEvent` | backup source name updated |  | 0 |

### backupOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupOperationEvent`](../../../classes/events/backupEvents/backupOperationEvents/backupOperationEvent.py) | `BackupEvent` | backup operation event |  | 0 |
| [`BackupExported`](../../../classes/events/backupEvents/backupOperationEvents/backupExported.py) | `BackupOperationEvent` | backup exported |  | 0 |
| [`BackupImported`](../../../classes/events/backupEvents/backupOperationEvents/backupImported.py) | `BackupOperationEvent` | backup imported |  | 0 |
| [`BackupRestored`](../../../classes/events/backupEvents/backupOperationEvents/backupRestored.py) | `BackupOperationEvent` | backup restored |  | 0 |

Attributs ajoutés par `BackupOperationEvent` :

- `backupAction` : backup operation performed (str: restore, export, import, search)

### backupSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupSerializationEvent`](../../../classes/events/backupEvents/backupSerializationEvents/backupSerializationEvent.py) | `ClassSerializationEvent`, `BackupEvent` | backup serialization event |  | 0 |
| [`BackupDeserialized`](../../../classes/events/backupEvents/backupSerializationEvents/backupDeserialized.py) | `BackupSerializationEvent` | backup deserialized |  | 0 |
| [`BackupSerialized`](../../../classes/events/backupEvents/backupSerializationEvents/backupSerialized.py) | `BackupSerializationEvent` | backup serialized |  | 0 |

### backupStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupStateEvent`](../../../classes/events/backupEvents/backupStateEvents/backupStateEvent.py) | `ClassStateEvent`, `BackupEvent` | backup state event |  | 0 |
| [`BackupModificationDenied`](../../../classes/events/backupEvents/backupStateEvents/backupModificationDenied.py) | `BackupStateEvent` | backup modification denied |  | 2 |
| [`BackupStateChanged`](../../../classes/events/backupEvents/backupStateEvents/backupStateChanged.py) | `BackupStateEvent` | backup state changed |  | 0 |
| [`BackupActivated`](../../../classes/events/backupEvents/backupStateEvents/backupActivated.py) | `BackupStateChanged` | backup activated |  | 0 |
| [`BackupConformityChecked`](../../../classes/events/backupEvents/backupStateEvents/backupConformityChecked.py) | `BackupStateChanged` | backup conformity checked |  | 0 |
| [`BackupDisabled`](../../../classes/events/backupEvents/backupStateEvents/backupDisabled.py) | `BackupStateChanged` | backup disabled |  | 0 |
| [`BackupLocked`](../../../classes/events/backupEvents/backupStateEvents/backupLocked.py) | `BackupStateChanged` | backup locked |  | 0 |
| [`BackupPriorityChanged`](../../../classes/events/backupEvents/backupStateEvents/backupPriorityChanged.py) | `BackupStateChanged` | backup priority changed |  | 0 |
| [`BackupUnlocked`](../../../classes/events/backupEvents/backupStateEvents/backupUnlocked.py) | `BackupStateChanged` | backup unlocked |  | 0 |

### backupStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupStorageEvent`](../../../classes/events/backupEvents/backupStorageEvents/backupStorageEvent.py) | `ClassStorageEvent`, `BackupEvent` | backup storage event |  | 0 |
| [`BackupLoaded`](../../../classes/events/backupEvents/backupStorageEvents/backupLoaded.py) | `BackupStorageEvent` | backup loaded |  | 0 |
| [`BackupRegistered`](../../../classes/events/backupEvents/backupStorageEvents/backupRegistered.py) | `BackupStorageEvent` | backup registered |  | 0 |
| [`BackupSaved`](../../../classes/events/backupEvents/backupStorageEvents/backupSaved.py) | `BackupStorageEvent` | backup saved |  | 0 |
| [`BackupUnregistered`](../../../classes/events/backupEvents/backupStorageEvents/backupUnregistered.py) | `BackupStorageEvent` | backup unregistered |  | 0 |

### backupTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupTagsEvent`](../../../classes/events/backupEvents/backupTagsEvents/backupTagsEvent.py) | `ClassTagsEvent`, `BackupEvent` | backup tags event |  | 0 |
| [`BackupTagAdded`](../../../classes/events/backupEvents/backupTagsEvents/backupTagAdded.py) | `BackupTagsEvent` | backup tag added |  | 0 |
| [`BackupTagRemoved`](../../../classes/events/backupEvents/backupTagsEvents/backupTagRemoved.py) | `BackupTagsEvent` | backup tag removed |  | 0 |
| [`BackupTagsUpdated`](../../../classes/events/backupEvents/backupTagsEvents/backupTagsUpdated.py) | `BackupTagsEvent` | backup tags updated |  | 0 |

## Erreurs

### backupErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupError`](../../../classes/events/errors/backupErrors/backupError.py) | `BackupEvent`, `ClassError` | backup error |  | 0 |
| [`BackupAttributeNotConform`](../../../classes/events/errors/backupErrors/backupAttributeNotConform.py) | `ClassAttributeNotConform`, `BackupError` | backup attribute not conform | 422 | 2 |
| [`BackupNotConform`](../../../classes/events/errors/backupErrors/backupNotConform.py) | `ClassNotConform`, `BackupError` | backup not conform | 422 | 3 |

### backupAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupAccessError`](../../../classes/events/errors/backupErrors/backupAccessErrors/backupAccessError.py) | `ClassAccessError`, `BackupError` | backup access error | 403 | 2 |
| [`BackupAccessDenied`](../../../classes/events/errors/backupErrors/backupAccessErrors/backupAccessDenied.py) | `BackupAccessError` | backup access denied | 403 | 3 |
| [`FailedCheckBackupChecksum`](../../../classes/events/errors/backupErrors/backupAccessErrors/failedCheckBackupChecksum.py) | `BackupAccessError` | failed check backup checksum | 500 | 2 |
| [`FailedInspectBackup`](../../../classes/events/errors/backupErrors/backupAccessErrors/failedInspectBackup.py) | `BackupAccessError` | failed inspect backup | 500 | 2 |
| [`InvalidBackupChecksum`](../../../classes/events/errors/backupErrors/backupAccessErrors/invalidBackupChecksum.py) | `BackupAccessError` | invalid backup checksum | 422 | 3 |

Attributs ajoutés par `InvalidBackupChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### backupComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupComparisonError`](../../../classes/events/errors/backupErrors/backupComparisonErrors/backupComparisonError.py) | `ClassComparisonError`, `BackupError` | backup comparison error | 500 | 2 |
| [`FailedCheckBackupDiff`](../../../classes/events/errors/backupErrors/backupComparisonErrors/failedCheckBackupDiff.py) | `BackupComparisonError` | failed check backup diff | 500 | 2 |
| [`FailedCheckBackupEquality`](../../../classes/events/errors/backupErrors/backupComparisonErrors/failedCheckBackupEquality.py) | `BackupComparisonError` | failed check backup equality | 500 | 2 |
| [`IncompatibleBackupComparison`](../../../classes/events/errors/backupErrors/backupComparisonErrors/incompatibleBackupComparison.py) | `BackupComparisonError` | incompatible backup comparison | 422 | 2 |

### backupLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupLifeCycleError`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/backupLifeCycleError.py) | `ClassLifeCycleError`, `BackupError` | backup life cycle error | 500 | 2 |
| [`BackupExpiredError`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/backupExpiredError.py) | `BackupLifeCycleError` | backup expired error | 410 | 2 |
| [`FailedCloneBackup`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/failedCloneBackup.py) | `BackupLifeCycleError` | failed clone backup | 500 | 2 |
| [`FailedCreateBackup`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/failedCreateBackup.py) | `BackupLifeCycleError` | failed create backup | 500 | 2 |
| [`FailedInitializeBackup`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/failedInitializeBackup.py) | `BackupLifeCycleError` | failed initialize backup | 500 | 2 |
| [`FailedResetBackupTimeToLive`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/failedResetBackupTimeToLive.py) | `BackupLifeCycleError` | failed reset backup time to live | 500 | 2 |
| [`FailedUpdateBackup`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/failedUpdateBackup.py) | `BackupLifeCycleError` | failed update backup | 500 | 2 |
| [`FailedUpdateBackupTimeToLive`](../../../classes/events/errors/backupErrors/backupLifeCycleErrors/failedUpdateBackupTimeToLive.py) | `BackupLifeCycleError` | failed update backup time to live | 500 | 2 |

### backupMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupMetadataError`](../../../classes/events/errors/backupErrors/backupMetadataErrors/backupMetadataError.py) | `ClassMetadataError`, `BackupError` | backup metadata error | 500 | 2 |
| [`FailedUpdateBackupDescription`](../../../classes/events/errors/backupErrors/backupMetadataErrors/failedUpdateBackupDescription.py) | `BackupMetadataError` | failed update backup description | 500 | 2 |
| [`FailedUpdateBackupExtraData`](../../../classes/events/errors/backupErrors/backupMetadataErrors/failedUpdateBackupExtraData.py) | `BackupMetadataError` | failed update backup extra data | 500 | 2 |
| [`FailedUpdateBackupIdentity`](../../../classes/events/errors/backupErrors/backupMetadataErrors/failedUpdateBackupIdentity.py) | `BackupMetadataError` | failed update backup identity | 500 | 2 |
| [`FailedUpdateBackupSourceName`](../../../classes/events/errors/backupErrors/backupMetadataErrors/failedUpdateBackupSourceName.py) | `BackupMetadataError` | failed update backup source name | 500 | 2 |

### backupOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupOperationError`](../../../classes/events/errors/backupErrors/backupOperationErrors/backupOperationError.py) | `BackupOperationEvent`, `BackupError` | backup operation error |  | 0 |
| [`BackupNotFound`](../../../classes/events/errors/backupErrors/backupOperationErrors/backupNotFound.py) | `BackupOperationError` | backup not found | 404 | 2 |
| [`FailedExportBackup`](../../../classes/events/errors/backupErrors/backupOperationErrors/failedExportBackup.py) | `BackupOperationError` | failed export backup | 500 | 2 |
| [`FailedImportBackup`](../../../classes/events/errors/backupErrors/backupOperationErrors/failedImportBackup.py) | `BackupOperationError` | failed import backup | 500 | 2 |
| [`FailedRestoreBackup`](../../../classes/events/errors/backupErrors/backupOperationErrors/failedRestoreBackup.py) | `BackupOperationError` | failed restore backup | 500 | 2 |

### backupSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupSerializationError`](../../../classes/events/errors/backupErrors/backupSerializationErrors/backupSerializationError.py) | `ClassSerializationError`, `BackupError` | backup serialization error | 500 | 2 |
| [`FailedDeserializeBackup`](../../../classes/events/errors/backupErrors/backupSerializationErrors/failedDeserializeBackup.py) | `BackupSerializationError` | failed deserialize backup | 422 | 2 |
| [`FailedSerializeBackup`](../../../classes/events/errors/backupErrors/backupSerializationErrors/failedSerializeBackup.py) | `BackupSerializationError` | failed serialize backup | 500 | 2 |

### backupStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupStateError`](../../../classes/events/errors/backupErrors/backupStateErrors/backupStateError.py) | `ClassStateError`, `BackupError` | backup state error |  | 0 |
| [`BackupActiveError`](../../../classes/events/errors/backupErrors/backupStateErrors/backupActiveError.py) | `BackupStateError` | backup active error | 409 | 2 |
| [`BackupInactiveError`](../../../classes/events/errors/backupErrors/backupStateErrors/backupInactiveError.py) | `BackupStateError` | backup inactive error | 409 | 2 |
| [`BackupLockedError`](../../../classes/events/errors/backupErrors/backupStateErrors/backupLockedError.py) | `BackupStateError` | backup locked error | 423 | 2 |
| [`BackupPriorityError`](../../../classes/events/errors/backupErrors/backupStateErrors/backupPriorityError.py) | `BackupStateError` | backup priority error | 403 | 2 |
| [`BackupReadOnlyError`](../../../classes/events/errors/backupErrors/backupStateErrors/backupReadOnlyError.py) | `BackupStateError` | backup read only error | 403 | 2 |
| [`BackupUnlockedError`](../../../classes/events/errors/backupErrors/backupStateErrors/backupUnlockedError.py) | `BackupStateError` | backup unlocked error | 409 | 2 |
| [`FailedActivateBackup`](../../../classes/events/errors/backupErrors/backupStateErrors/failedActivateBackup.py) | `BackupStateError` | failed activate backup | 500 | 2 |
| [`FailedChangeBackupPriority`](../../../classes/events/errors/backupErrors/backupStateErrors/failedChangeBackupPriority.py) | `BackupStateError` | failed change backup priority | 500 | 2 |
| [`FailedChangeBackupState`](../../../classes/events/errors/backupErrors/backupStateErrors/failedChangeBackupState.py) | `BackupStateError` | failed change backup state | 500 | 2 |
| [`FailedCheckBackupConformity`](../../../classes/events/errors/backupErrors/backupStateErrors/failedCheckBackupConformity.py) | `BackupStateError` | failed check backup conformity | 500 | 2 |
| [`FailedDisableBackup`](../../../classes/events/errors/backupErrors/backupStateErrors/failedDisableBackup.py) | `BackupStateError` | failed disable backup | 500 | 2 |
| [`FailedLockBackup`](../../../classes/events/errors/backupErrors/backupStateErrors/failedLockBackup.py) | `BackupStateError` | failed lock backup | 500 | 2 |
| [`FailedUnlockBackup`](../../../classes/events/errors/backupErrors/backupStateErrors/failedUnlockBackup.py) | `BackupStateError` | failed unlock backup | 500 | 2 |

### backupStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupStorageError`](../../../classes/events/errors/backupErrors/backupStorageErrors/backupStorageError.py) | `ClassStorageError`, `BackupError` | backup storage error | 500 | 2 |
| [`FailedLoadBackup`](../../../classes/events/errors/backupErrors/backupStorageErrors/failedLoadBackup.py) | `BackupStorageError` | failed load backup | 500 | 2 |
| [`FailedRegisterBackup`](../../../classes/events/errors/backupErrors/backupStorageErrors/failedRegisterBackup.py) | `BackupStorageError` | failed register backup | 500 | 2 |
| [`FailedSaveBackup`](../../../classes/events/errors/backupErrors/backupStorageErrors/failedSaveBackup.py) | `BackupStorageError` | failed save backup | 500 | 2 |
| [`FailedUnregisterBackup`](../../../classes/events/errors/backupErrors/backupStorageErrors/failedUnregisterBackup.py) | `BackupStorageError` | failed unregister backup | 500 | 2 |

### backupTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BackupTagsError`](../../../classes/events/errors/backupErrors/backupTagsErrors/backupTagsError.py) | `ClassTagsError`, `BackupError` | backup tags error | 500 | 2 |
| [`FailedAddBackupTag`](../../../classes/events/errors/backupErrors/backupTagsErrors/failedAddBackupTag.py) | `BackupTagsError` | failed add backup tag | 500 | 2 |
| [`FailedRemoveBackupTag`](../../../classes/events/errors/backupErrors/backupTagsErrors/failedRemoveBackupTag.py) | `BackupTagsError` | failed remove backup tag | 500 | 2 |
| [`FailedUpdateBackupTags`](../../../classes/events/errors/backupErrors/backupTagsErrors/failedUpdateBackupTags.py) | `BackupTagsError` | failed update backup tags | 500 | 2 |
