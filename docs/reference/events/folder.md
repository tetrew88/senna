# Référence : events et erreurs, `folder`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### folderEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderEvent`](../../../classes/events/folderEvents/folderEvent.py) | `ClassEvent` | folder event |  | 0 |

Attributs ajoutés par `FolderEvent` :

- `targetFolderSize` : folderSize of the target folder (int(-1: content of the folder not analyzed))
- `targetFolderPath` : folderPath of the target folder (str)
- `targetFolderName` : folderName of the target folder (str)
- `targetFolderFileCount` : folderFileCount of the target folder (int(-1: content of the folder not analyzed))

### folderAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderAccessEvent`](../../../classes/events/folderEvents/folderAccessEvents/folderAccessEvent.py) | `ClassAccessEvent`, `FolderEvent` | folder access event |  | 0 |
| [`FolderAnalyzed`](../../../classes/events/folderEvents/folderAccessEvents/folderAnalyzed.py) | `FolderAccessEvent` | folder analyzed |  | 0 |
| [`FolderChecksumVerified`](../../../classes/events/folderEvents/folderAccessEvents/folderChecksumVerified.py) | `FolderAccessEvent` | folder checksum verified |  | 0 |
| [`FolderInspected`](../../../classes/events/folderEvents/folderAccessEvents/folderInspected.py) | `FolderAccessEvent` | folder inspected |  | 0 |
| [`FolderListed`](../../../classes/events/folderEvents/folderAccessEvents/folderListed.py) | `FolderAccessEvent` | folder listed |  | 0 |

Attributs ajoutés par `FolderChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### folderComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderComparisonEvent`](../../../classes/events/folderEvents/folderComparisonEvents/folderComparisonEvent.py) | `ClassComparisonEvent`, `FolderEvent` | folder comparison event |  | 0 |
| [`FolderDiffChecked`](../../../classes/events/folderEvents/folderComparisonEvents/folderDiffChecked.py) | `FolderComparisonEvent` | folder diff checked |  | 0 |
| [`FolderEqualityChecked`](../../../classes/events/folderEvents/folderComparisonEvents/folderEqualityChecked.py) | `FolderComparisonEvent` | folder equality checked |  | 0 |

Attributs ajoutés par `FolderDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `FolderEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### folderLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderLifeCycleEvent`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderLifeCycleEvent.py) | `ClassLifeCycleEvent`, `FolderEvent` | folder life cycle event |  | 0 |
| [`FolderCloned`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderCloned.py) | `FolderLifeCycleEvent` | folder cloned |  | 0 |
| [`FolderCreated`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderCreated.py) | `FolderLifeCycleEvent` | folder created |  | 0 |
| [`FolderExpired`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderExpired.py) | `FolderLifeCycleEvent` | folder expired |  | 0 |
| [`FolderInitialized`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderInitialized.py) | `FolderLifeCycleEvent` | folder initialized |  | 0 |
| [`FolderTimeToLiveUpdated`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderTimeToLiveUpdated.py) | `FolderLifeCycleEvent` | folder time to live updated |  | 0 |
| [`FolderUpdated`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderUpdated.py) | `FolderLifeCycleEvent` | folder updated |  | 0 |
| [`FolderTimeToLiveResetted`](../../../classes/events/folderEvents/folderLifeCycleEvents/folderTimeToLiveResetted.py) | `FolderTimeToLiveUpdated` | folder time to live resetted |  | 0 |

Attributs ajoutés par `FolderCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `FolderTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### folderMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderMetadataEvent`](../../../classes/events/folderEvents/folderMetadataEvents/folderMetadataEvent.py) | `ClassMetadataEvent`, `FolderEvent` | folder metadata event |  | 0 |
| [`FolderDescriptionUpdated`](../../../classes/events/folderEvents/folderMetadataEvents/folderDescriptionUpdated.py) | `FolderMetadataEvent` | folder description updated |  | 0 |
| [`FolderExtraDataUpdated`](../../../classes/events/folderEvents/folderMetadataEvents/folderExtraDataUpdated.py) | `FolderMetadataEvent` | folder extra data updated |  | 0 |
| [`FolderIdentityUpdated`](../../../classes/events/folderEvents/folderMetadataEvents/folderIdentityUpdated.py) | `FolderMetadataEvent` | folder identity updated |  | 0 |
| [`FolderPathUpdated`](../../../classes/events/folderEvents/folderMetadataEvents/folderPathUpdated.py) | `FolderMetadataEvent` | folder path updated |  | 0 |
| [`FolderSourceNameUpdated`](../../../classes/events/folderEvents/folderMetadataEvents/folderSourceNameUpdated.py) | `FolderMetadataEvent` | folder source name updated |  | 0 |

### folderOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderOperationEvent`](../../../classes/events/folderEvents/folderOperationEvents/folderOperationEvent.py) | `FolderEvent` | folder operation event |  | 0 |

Attributs ajoutés par `FolderOperationEvent` :

- `folderAction` : folder operation performed (str: create, rename, copy, move, delete)

### folderManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderManipulationEvent`](../../../classes/events/folderEvents/folderOperationEvents/folderManipulationEvents/folderManipulationEvent.py) | `FolderOperationEvent` | folder manipulation event |  | 0 |
| [`FolderCopied`](../../../classes/events/folderEvents/folderOperationEvents/folderManipulationEvents/folderCopied.py) | `FolderManipulationEvent` | folder copied |  | 0 |
| [`FolderCreatedOnDisk`](../../../classes/events/folderEvents/folderOperationEvents/folderManipulationEvents/folderCreatedOnDisk.py) | `FolderManipulationEvent` | folder created on disk |  | 0 |
| [`FolderDeleted`](../../../classes/events/folderEvents/folderOperationEvents/folderManipulationEvents/folderDeleted.py) | `FolderManipulationEvent` | folder deleted |  | 0 |
| [`FolderMoved`](../../../classes/events/folderEvents/folderOperationEvents/folderManipulationEvents/folderMoved.py) | `FolderManipulationEvent` | folder moved |  | 0 |
| [`FolderRenamed`](../../../classes/events/folderEvents/folderOperationEvents/folderManipulationEvents/folderRenamed.py) | `FolderManipulationEvent` | folder renamed |  | 0 |

Attributs ajoutés par `FolderManipulationEvent` :

- `destinationPath` : new path of the folder, empty for a creation or a deletion (str)

### folderSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderSerializationEvent`](../../../classes/events/folderEvents/folderSerializationEvents/folderSerializationEvent.py) | `ClassSerializationEvent`, `FolderEvent` | folder serialization event |  | 0 |
| [`FolderDeserialized`](../../../classes/events/folderEvents/folderSerializationEvents/folderDeserialized.py) | `FolderSerializationEvent` | folder deserialized |  | 0 |
| [`FolderSerialized`](../../../classes/events/folderEvents/folderSerializationEvents/folderSerialized.py) | `FolderSerializationEvent` | folder serialized |  | 0 |

### folderStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderStateEvent`](../../../classes/events/folderEvents/folderStateEvents/folderStateEvent.py) | `ClassStateEvent`, `FolderEvent` | folder state event |  | 0 |
| [`FolderModificationDenied`](../../../classes/events/folderEvents/folderStateEvents/folderModificationDenied.py) | `FolderStateEvent` | folder modification denied |  | 2 |
| [`FolderStateChanged`](../../../classes/events/folderEvents/folderStateEvents/folderStateChanged.py) | `FolderStateEvent` | folder state changed |  | 0 |
| [`FolderActivated`](../../../classes/events/folderEvents/folderStateEvents/folderActivated.py) | `FolderStateChanged` | folder activated |  | 0 |
| [`FolderConformityChecked`](../../../classes/events/folderEvents/folderStateEvents/folderConformityChecked.py) | `FolderStateChanged` | folder conformity checked |  | 0 |
| [`FolderDisabled`](../../../classes/events/folderEvents/folderStateEvents/folderDisabled.py) | `FolderStateChanged` | folder disabled |  | 0 |
| [`FolderLocked`](../../../classes/events/folderEvents/folderStateEvents/folderLocked.py) | `FolderStateChanged` | folder locked |  | 0 |
| [`FolderPriorityChanged`](../../../classes/events/folderEvents/folderStateEvents/folderPriorityChanged.py) | `FolderStateChanged` | folder priority changed |  | 0 |
| [`FolderUnlocked`](../../../classes/events/folderEvents/folderStateEvents/folderUnlocked.py) | `FolderStateChanged` | folder unlocked |  | 0 |

### folderStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderStorageEvent`](../../../classes/events/folderEvents/folderStorageEvents/folderStorageEvent.py) | `ClassStorageEvent`, `FolderEvent` | folder storage event |  | 0 |
| [`FolderLoaded`](../../../classes/events/folderEvents/folderStorageEvents/folderLoaded.py) | `FolderStorageEvent` | folder loaded |  | 0 |
| [`FolderRegistered`](../../../classes/events/folderEvents/folderStorageEvents/folderRegistered.py) | `FolderStorageEvent` | folder registered |  | 0 |
| [`FolderSaved`](../../../classes/events/folderEvents/folderStorageEvents/folderSaved.py) | `FolderStorageEvent` | folder saved |  | 0 |
| [`FolderUnregistered`](../../../classes/events/folderEvents/folderStorageEvents/folderUnregistered.py) | `FolderStorageEvent` | folder unregistered |  | 0 |

### folderTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderTagsEvent`](../../../classes/events/folderEvents/folderTagsEvents/folderTagsEvent.py) | `ClassTagsEvent`, `FolderEvent` | folder tags event |  | 0 |
| [`FolderTagAdded`](../../../classes/events/folderEvents/folderTagsEvents/folderTagAdded.py) | `FolderTagsEvent` | folder tag added |  | 0 |
| [`FolderTagRemoved`](../../../classes/events/folderEvents/folderTagsEvents/folderTagRemoved.py) | `FolderTagsEvent` | folder tag removed |  | 0 |
| [`FolderTagsUpdated`](../../../classes/events/folderEvents/folderTagsEvents/folderTagsUpdated.py) | `FolderTagsEvent` | folder tags updated |  | 0 |

## Erreurs

### folderErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderError`](../../../classes/events/errors/folderErrors/folderError.py) | `FolderEvent`, `ClassError` | folder error |  | 0 |
| [`FolderAttributeNotConform`](../../../classes/events/errors/folderErrors/folderAttributeNotConform.py) | `ClassAttributeNotConform`, `FolderError` | folder attribute not conform | 422 | 2 |
| [`FolderNotConform`](../../../classes/events/errors/folderErrors/folderNotConform.py) | `ClassNotConform`, `FolderError` | folder not conform | 422 | 3 |

### folderAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderAccessError`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderAccessError.py) | `ClassAccessError`, `FolderError` | folder access error | 403 | 2 |
| [`FailedAnalyzeFolder`](../../../classes/events/errors/folderErrors/folderAccessErrors/failedAnalyzeFolder.py) | `FolderAccessError` | failed analyze folder | 500 | 2 |
| [`FailedCheckFolderChecksum`](../../../classes/events/errors/folderErrors/folderAccessErrors/failedCheckFolderChecksum.py) | `FolderAccessError` | failed check folder checksum | 500 | 2 |
| [`FailedInspectFolder`](../../../classes/events/errors/folderErrors/folderAccessErrors/failedInspectFolder.py) | `FolderAccessError` | failed inspect folder | 500 | 2 |
| [`FailedListFolder`](../../../classes/events/errors/folderErrors/folderAccessErrors/failedListFolder.py) | `FolderAccessError` | failed list folder | 500 | 2 |
| [`FolderAccessDenied`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderAccessDenied.py) | `FolderAccessError` | folder access denied | 403 | 3 |
| [`InvalidFolderChecksum`](../../../classes/events/errors/folderErrors/folderAccessErrors/invalidFolderChecksum.py) | `FolderAccessError` | invalid folder checksum | 422 | 3 |

Attributs ajoutés par `InvalidFolderChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### folderInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderInformationError`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/folderInformationError.py) | `FolderAccessError` | folder information | 500 | 2 |
| [`FailedCheckFolderEmptiness`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedCheckFolderEmptiness.py) | `FolderInformationError` | failed check folder emptiness | 500 | 2 |
| [`FailedCheckFolderExistence`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedCheckFolderExistence.py) | `FolderInformationError` | failed check folder existence | 500 | 2 |
| [`FailedCheckFolderLink`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedCheckFolderLink.py) | `FolderInformationError` | failed check folder link | 500 | 2 |
| [`FailedCheckFolderReadability`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedCheckFolderReadability.py) | `FolderInformationError` | failed check folder readability | 500 | 2 |
| [`FailedCheckFolderTraversability`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedCheckFolderTraversability.py) | `FolderInformationError` | failed check folder traversability | 500 | 2 |
| [`FailedCheckFolderWritability`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedCheckFolderWritability.py) | `FolderInformationError` | failed check folder writability | 500 | 2 |
| [`FailedGetFolderAccessDatetime`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderAccessDatetime.py) | `FolderInformationError` | failed get folder access datetime | 500 | 2 |
| [`FailedGetFolderCreationDatetime`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderCreationDatetime.py) | `FolderInformationError` | failed get folder creation datetime | 500 | 2 |
| [`FailedGetFolderFileCount`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderFileCount.py) | `FolderInformationError` | failed get folder file count | 500 | 2 |
| [`FailedGetFolderModificationDatetime`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderModificationDatetime.py) | `FolderInformationError` | failed get folder modification datetime | 500 | 2 |
| [`FailedGetFolderName`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderName.py) | `FolderInformationError` | failed get folder name | 500 | 2 |
| [`FailedGetFolderParentDirectory`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderParentDirectory.py) | `FolderInformationError` | failed get folder parent directory | 500 | 2 |
| [`FailedGetFolderPath`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderPath.py) | `FolderInformationError` | failed get folder path | 500 | 2 |
| [`FailedGetFolderPermissions`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderPermissions.py) | `FolderInformationError` | failed get folder permissions | 500 | 2 |
| [`FailedGetFolderRealPath`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderRealPath.py) | `FolderInformationError` | failed get folder real path | 500 | 2 |
| [`FailedGetFolderSize`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderSize.py) | `FolderInformationError` | failed get folder size | 500 | 2 |
| [`FailedGetFolderSubfolderCount`](../../../classes/events/errors/folderErrors/folderAccessErrors/folderInformationErrors/failedGetFolderSubfolderCount.py) | `FolderInformationError` | failed get folder subfolder count | 500 | 2 |

### folderComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderComparisonError`](../../../classes/events/errors/folderErrors/folderComparisonErrors/folderComparisonError.py) | `ClassComparisonError`, `FolderError` | folder comparison error | 500 | 2 |
| [`FailedCheckFolderDiff`](../../../classes/events/errors/folderErrors/folderComparisonErrors/failedCheckFolderDiff.py) | `FolderComparisonError` | failed check folder diff | 500 | 2 |
| [`FailedCheckFolderEquality`](../../../classes/events/errors/folderErrors/folderComparisonErrors/failedCheckFolderEquality.py) | `FolderComparisonError` | failed check folder equality | 500 | 2 |
| [`IncompatibleFolderComparison`](../../../classes/events/errors/folderErrors/folderComparisonErrors/incompatibleFolderComparison.py) | `FolderComparisonError` | incompatible folder comparison | 422 | 2 |

### folderLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderLifeCycleError`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/folderLifeCycleError.py) | `ClassLifeCycleError`, `FolderError` | folder life cycle error | 500 | 2 |
| [`FailedCloneFolder`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/failedCloneFolder.py) | `FolderLifeCycleError` | failed clone folder | 500 | 2 |
| [`FailedCreateFolder`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/failedCreateFolder.py) | `FolderLifeCycleError` | failed create folder | 500 | 2 |
| [`FailedInitializeFolder`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/failedInitializeFolder.py) | `FolderLifeCycleError` | failed initialize folder | 500 | 2 |
| [`FailedResetFolderTimeToLive`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/failedResetFolderTimeToLive.py) | `FolderLifeCycleError` | failed reset folder time to live | 500 | 2 |
| [`FailedUpdateFolder`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/failedUpdateFolder.py) | `FolderLifeCycleError` | failed update folder | 500 | 2 |
| [`FailedUpdateFolderTimeToLive`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/failedUpdateFolderTimeToLive.py) | `FolderLifeCycleError` | failed update folder time to live | 500 | 2 |
| [`FolderExpiredError`](../../../classes/events/errors/folderErrors/folderLifeCycleErrors/folderExpiredError.py) | `FolderLifeCycleError` | folder expired error | 410 | 2 |

### folderMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderMetadataError`](../../../classes/events/errors/folderErrors/folderMetadataErrors/folderMetadataError.py) | `ClassMetadataError`, `FolderError` | folder metadata error | 500 | 2 |
| [`FailedUpdateFolderDescription`](../../../classes/events/errors/folderErrors/folderMetadataErrors/failedUpdateFolderDescription.py) | `FolderMetadataError` | failed update folder description | 500 | 2 |
| [`FailedUpdateFolderExtraData`](../../../classes/events/errors/folderErrors/folderMetadataErrors/failedUpdateFolderExtraData.py) | `FolderMetadataError` | failed update folder extra data | 500 | 2 |
| [`FailedUpdateFolderIdentity`](../../../classes/events/errors/folderErrors/folderMetadataErrors/failedUpdateFolderIdentity.py) | `FolderMetadataError` | failed update folder identity | 500 | 2 |
| [`FailedUpdateFolderPath`](../../../classes/events/errors/folderErrors/folderMetadataErrors/failedUpdateFolderPath.py) | `FolderMetadataError` | failed update folder path | 500 | 2 |
| [`FailedUpdateFolderSourceName`](../../../classes/events/errors/folderErrors/folderMetadataErrors/failedUpdateFolderSourceName.py) | `FolderMetadataError` | failed update folder source name | 500 | 2 |

### folderOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderOperationError`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderOperationError.py) | `FolderOperationEvent`, `FolderError` | folder operation error |  | 0 |
| [`FolderAlreadyExists`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderAlreadyExists.py) | `FolderOperationError` | folder already exists | 409 | 2 |
| [`FolderNotEmpty`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderNotEmpty.py) | `FolderOperationError` | folder not empty | 409 | 2 |
| [`FolderNotFound`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderNotFound.py) | `FolderOperationError` | folder not found | 404 | 2 |
| [`FolderProtected`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderProtected.py) | `FolderOperationError` | folder protected | 403 | 2 |
| [`InvalidFolderDestination`](../../../classes/events/errors/folderErrors/folderOperationErrors/invalidFolderDestination.py) | `FolderOperationError` | invalid folder destination | 400 | 2 |

### folderManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderManipulationError`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderManipulationErrors/folderManipulationError.py) | `FolderManipulationEvent`, `FolderOperationError` | folder manipulation error | 500 | 2 |
| [`FailedCopyFolder`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderManipulationErrors/failedCopyFolder.py) | `FolderManipulationError` | failed copy folder | 500 | 2 |
| [`FailedCreateFolderOnDisk`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderManipulationErrors/failedCreateFolderOnDisk.py) | `FolderManipulationError` | failed create folder on disk | 500 | 2 |
| [`FailedDeleteFolder`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderManipulationErrors/failedDeleteFolder.py) | `FolderManipulationError` | failed delete folder | 500 | 2 |
| [`FailedMoveFolder`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderManipulationErrors/failedMoveFolder.py) | `FolderManipulationError` | failed move folder | 500 | 2 |
| [`FailedRenameFolder`](../../../classes/events/errors/folderErrors/folderOperationErrors/folderManipulationErrors/failedRenameFolder.py) | `FolderManipulationError` | failed rename folder | 500 | 2 |

### folderSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderSerializationError`](../../../classes/events/errors/folderErrors/folderSerializationErrors/folderSerializationError.py) | `ClassSerializationError`, `FolderError` | folder serialization error | 500 | 2 |
| [`FailedDeserializeFolder`](../../../classes/events/errors/folderErrors/folderSerializationErrors/failedDeserializeFolder.py) | `FolderSerializationError` | failed deserialize folder | 422 | 2 |
| [`FailedSerializeFolder`](../../../classes/events/errors/folderErrors/folderSerializationErrors/failedSerializeFolder.py) | `FolderSerializationError` | failed serialize folder | 500 | 2 |

### folderStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderStateError`](../../../classes/events/errors/folderErrors/folderStateErrors/folderStateError.py) | `ClassStateError`, `FolderError` | folder state error |  | 0 |
| [`FailedActivateFolder`](../../../classes/events/errors/folderErrors/folderStateErrors/failedActivateFolder.py) | `FolderStateError` | failed activate folder | 500 | 2 |
| [`FailedChangeFolderPriority`](../../../classes/events/errors/folderErrors/folderStateErrors/failedChangeFolderPriority.py) | `FolderStateError` | failed change folder priority | 500 | 2 |
| [`FailedChangeFolderState`](../../../classes/events/errors/folderErrors/folderStateErrors/failedChangeFolderState.py) | `FolderStateError` | failed change folder state | 500 | 2 |
| [`FailedCheckFolderConformity`](../../../classes/events/errors/folderErrors/folderStateErrors/failedCheckFolderConformity.py) | `FolderStateError` | failed check folder conformity | 500 | 2 |
| [`FailedDisableFolder`](../../../classes/events/errors/folderErrors/folderStateErrors/failedDisableFolder.py) | `FolderStateError` | failed disable folder | 500 | 2 |
| [`FailedLockFolder`](../../../classes/events/errors/folderErrors/folderStateErrors/failedLockFolder.py) | `FolderStateError` | failed lock folder | 500 | 2 |
| [`FailedUnlockFolder`](../../../classes/events/errors/folderErrors/folderStateErrors/failedUnlockFolder.py) | `FolderStateError` | failed unlock folder | 500 | 2 |
| [`FolderActiveError`](../../../classes/events/errors/folderErrors/folderStateErrors/folderActiveError.py) | `FolderStateError` | folder active error | 409 | 2 |
| [`FolderInactiveError`](../../../classes/events/errors/folderErrors/folderStateErrors/folderInactiveError.py) | `FolderStateError` | folder inactive error | 409 | 2 |
| [`FolderLockedError`](../../../classes/events/errors/folderErrors/folderStateErrors/folderLockedError.py) | `FolderStateError` | folder locked error | 423 | 2 |
| [`FolderPriorityError`](../../../classes/events/errors/folderErrors/folderStateErrors/folderPriorityError.py) | `FolderStateError` | folder priority error | 403 | 2 |
| [`FolderReadOnlyError`](../../../classes/events/errors/folderErrors/folderStateErrors/folderReadOnlyError.py) | `FolderStateError` | folder read only error | 403 | 2 |
| [`FolderUnlockedError`](../../../classes/events/errors/folderErrors/folderStateErrors/folderUnlockedError.py) | `FolderStateError` | folder unlocked error | 409 | 2 |

### folderStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderStorageError`](../../../classes/events/errors/folderErrors/folderStorageErrors/folderStorageError.py) | `ClassStorageError`, `FolderError` | folder storage error | 500 | 2 |
| [`FailedLoadFolder`](../../../classes/events/errors/folderErrors/folderStorageErrors/failedLoadFolder.py) | `FolderStorageError` | failed load folder | 500 | 2 |
| [`FailedRegisterFolder`](../../../classes/events/errors/folderErrors/folderStorageErrors/failedRegisterFolder.py) | `FolderStorageError` | failed register folder | 500 | 2 |
| [`FailedSaveFolder`](../../../classes/events/errors/folderErrors/folderStorageErrors/failedSaveFolder.py) | `FolderStorageError` | failed save folder | 500 | 2 |
| [`FailedUnregisterFolder`](../../../classes/events/errors/folderErrors/folderStorageErrors/failedUnregisterFolder.py) | `FolderStorageError` | failed unregister folder | 500 | 2 |

### folderTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FolderTagsError`](../../../classes/events/errors/folderErrors/folderTagsErrors/folderTagsError.py) | `ClassTagsError`, `FolderError` | folder tags error | 500 | 2 |
| [`FailedAddFolderTag`](../../../classes/events/errors/folderErrors/folderTagsErrors/failedAddFolderTag.py) | `FolderTagsError` | failed add folder tag | 500 | 2 |
| [`FailedRemoveFolderTag`](../../../classes/events/errors/folderErrors/folderTagsErrors/failedRemoveFolderTag.py) | `FolderTagsError` | failed remove folder tag | 500 | 2 |
| [`FailedUpdateFolderTags`](../../../classes/events/errors/folderErrors/folderTagsErrors/failedUpdateFolderTags.py) | `FolderTagsError` | failed update folder tags | 500 | 2 |
