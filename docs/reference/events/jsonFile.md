# Référence : events et erreurs, `jsonFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### jsonFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileEvent.py) | `FileEvent` | json file event |  | 0 |

Attributs ajoutés par `JsonFileEvent` :

- `targetJsonIsValid` : jsonIsValid of the target json file (bool)
- `targetJsonRootType` : jsonRootType of the target json file (str("": json not valid))
- `targetJsonLength` : jsonLength of the target json file (int(-1: root is not an object or an array))

### jsonFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileAccessEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileAccessEvents/jsonFileAccessEvent.py) | `FileAccessEvent`, `JsonFileEvent` | json file access event |  | 0 |
| [`JsonFileValidityChecked`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileAccessEvents/jsonFileValidityChecked.py) | `JsonFileAccessEvent` | json file validity checked |  | 0 |
| [`JsonFileChecksumComputed`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileAccessEvents/jsonFileChecksumComputed.py) | `FileChecksumComputed`, `JsonFileAccessEvent` | json file checksum computed |  | 0 |
| [`JsonFileChecksumVerified`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileAccessEvents/jsonFileChecksumVerified.py) | `FileChecksumVerified`, `JsonFileAccessEvent` | json file checksum verified |  | 0 |
| [`JsonFileInspected`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileAccessEvents/jsonFileInspected.py) | `FileInspected`, `JsonFileAccessEvent` | json file inspected |  | 0 |
| [`JsonFileRead`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileAccessEvents/jsonFileRead.py) | `FileRead`, `JsonFileAccessEvent` | json file read |  | 0 |

### jsonFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileComparisonEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileComparisonEvents/jsonFileComparisonEvent.py) | `FileComparisonEvent`, `JsonFileEvent` | json file comparison event |  | 0 |
| [`JsonFileDiffChecked`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileComparisonEvents/jsonFileDiffChecked.py) | `FileDiffChecked`, `JsonFileComparisonEvent` | json file diff checked |  | 0 |
| [`JsonFileEqualityChecked`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileComparisonEvents/jsonFileEqualityChecked.py) | `FileEqualityChecked`, `JsonFileComparisonEvent` | json file equality checked |  | 0 |

### jsonFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileLifeCycleEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileLifeCycleEvent.py) | `FileLifeCycleEvent`, `JsonFileEvent` | json file life cycle event |  | 0 |
| [`JsonFileCloned`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileCloned.py) | `FileCloned`, `JsonFileLifeCycleEvent` | json file cloned |  | 0 |
| [`JsonFileCreated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileCreated.py) | `FileCreated`, `JsonFileLifeCycleEvent` | json file created |  | 0 |
| [`JsonFileExpired`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileExpired.py) | `FileExpired`, `JsonFileLifeCycleEvent` | json file expired |  | 0 |
| [`JsonFileInitialized`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileInitialized.py) | `FileInitialized`, `JsonFileLifeCycleEvent` | json file initialized |  | 0 |
| [`JsonFileTimeToLiveUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileTimeToLiveUpdated.py) | `FileTimeToLiveUpdated`, `JsonFileLifeCycleEvent` | json file time to live updated |  | 0 |
| [`JsonFileUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileUpdated.py) | `FileUpdated`, `JsonFileLifeCycleEvent` | json file updated |  | 0 |
| [`JsonFileTimeToLiveResetted`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileLifeCycleEvents/jsonFileTimeToLiveResetted.py) | `FileTimeToLiveResetted`, `JsonFileTimeToLiveUpdated` | json file time to live resetted |  | 0 |

### jsonFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileMetadataEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileMetadataEvents/jsonFileMetadataEvent.py) | `FileMetadataEvent`, `JsonFileEvent` | json file metadata event |  | 0 |
| [`JsonFileDescriptionUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileMetadataEvents/jsonFileDescriptionUpdated.py) | `FileDescriptionUpdated`, `JsonFileMetadataEvent` | json file description updated |  | 0 |
| [`JsonFileExtraDataUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileMetadataEvents/jsonFileExtraDataUpdated.py) | `FileExtraDataUpdated`, `JsonFileMetadataEvent` | json file extra data updated |  | 0 |
| [`JsonFileIdentityUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileMetadataEvents/jsonFileIdentityUpdated.py) | `FileIdentityUpdated`, `JsonFileMetadataEvent` | json file identity updated |  | 0 |
| [`JsonFilePathUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileMetadataEvents/jsonFilePathUpdated.py) | `FilePathUpdated`, `JsonFileMetadataEvent` | json file path updated |  | 0 |
| [`JsonFileSourceNameUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileMetadataEvents/jsonFileSourceNameUpdated.py) | `FileSourceNameUpdated`, `JsonFileMetadataEvent` | json file source name updated |  | 0 |

### jsonFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileOperationEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileOperationEvent.py) | `FileOperationEvent`, `JsonFileEvent` | json file operation event |  | 0 |

### jsonFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileManipulationEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileManipulationEvents/jsonFileManipulationEvent.py) | `FileManipulationEvent`, `JsonFileOperationEvent` | json file manipulation event |  | 0 |
| [`JsonFileCopied`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileManipulationEvents/jsonFileCopied.py) | `FileCopied`, `JsonFileManipulationEvent` | json file copied |  | 0 |
| [`JsonFileDeleted`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileManipulationEvents/jsonFileDeleted.py) | `FileDeleted`, `JsonFileManipulationEvent` | json file deleted |  | 0 |
| [`JsonFileMoved`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileManipulationEvents/jsonFileMoved.py) | `FileMoved`, `JsonFileManipulationEvent` | json file moved |  | 0 |
| [`JsonFileRenamed`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileManipulationEvents/jsonFileRenamed.py) | `FileRenamed`, `JsonFileManipulationEvent` | json file renamed |  | 0 |

### jsonFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileWriteEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileWriteEvents/jsonFileWriteEvent.py) | `FileWriteEvent`, `JsonFileOperationEvent` | json file write event |  | 0 |
| [`JsonFileContentUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileWriteEvents/jsonFileContentUpdated.py) | `JsonFileWriteEvent` | json file content updated |  | 0 |
| [`JsonFileAppended`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileWriteEvents/jsonFileAppended.py) | `FileAppended`, `JsonFileWriteEvent` | json file appended |  | 0 |
| [`JsonFileWritten`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileOperationEvents/jsonFileWriteEvents/jsonFileWritten.py) | `FileWritten`, `JsonFileWriteEvent` | json file written |  | 0 |

Attributs ajoutés par `JsonFileContentUpdated` :

- `modifiedKeys` : name of the keys of the root modified in the json, never their values (list(str))

### jsonFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileSerializationEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileSerializationEvents/jsonFileSerializationEvent.py) | `FileSerializationEvent`, `JsonFileEvent` | json file serialization event |  | 0 |
| [`JsonFileDeserialized`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileSerializationEvents/jsonFileDeserialized.py) | `FileDeserialized`, `JsonFileSerializationEvent` | json file deserialized |  | 0 |
| [`JsonFileSerialized`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileSerializationEvents/jsonFileSerialized.py) | `FileSerialized`, `JsonFileSerializationEvent` | json file serialized |  | 0 |

### jsonFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileStateEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileStateEvent.py) | `FileStateEvent`, `JsonFileEvent` | json file state event |  | 0 |
| [`JsonFileModificationDenied`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileModificationDenied.py) | `FileModificationDenied`, `JsonFileStateEvent` | json file modification denied |  | 2 |
| [`JsonFileStateChanged`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileStateChanged.py) | `FileStateChanged`, `JsonFileStateEvent` | json file state changed |  | 0 |
| [`JsonFileActivated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileActivated.py) | `FileActivated`, `JsonFileStateChanged` | json file activated |  | 0 |
| [`JsonFileConformityChecked`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileConformityChecked.py) | `FileConformityChecked`, `JsonFileStateChanged` | json file conformity checked |  | 0 |
| [`JsonFileDisabled`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileDisabled.py) | `FileDisabled`, `JsonFileStateChanged` | json file disabled |  | 0 |
| [`JsonFileLocked`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileLocked.py) | `FileLocked`, `JsonFileStateChanged` | json file locked |  | 0 |
| [`JsonFilePriorityChanged`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFilePriorityChanged.py) | `FilePriorityChanged`, `JsonFileStateChanged` | json file priority changed |  | 0 |
| [`JsonFileUnlocked`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStateEvents/jsonFileUnlocked.py) | `FileUnlocked`, `JsonFileStateChanged` | json file unlocked |  | 0 |

### jsonFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileStorageEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStorageEvents/jsonFileStorageEvent.py) | `FileStorageEvent`, `JsonFileEvent` | json file storage event |  | 0 |
| [`JsonFileLoaded`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStorageEvents/jsonFileLoaded.py) | `FileLoaded`, `JsonFileStorageEvent` | json file loaded |  | 0 |
| [`JsonFileRegistered`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStorageEvents/jsonFileRegistered.py) | `FileRegistered`, `JsonFileStorageEvent` | json file registered |  | 0 |
| [`JsonFileSaved`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStorageEvents/jsonFileSaved.py) | `FileSaved`, `JsonFileStorageEvent` | json file saved |  | 0 |
| [`JsonFileUnregistered`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileStorageEvents/jsonFileUnregistered.py) | `FileUnregistered`, `JsonFileStorageEvent` | json file unregistered |  | 0 |

### jsonFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileTagsEvent`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileTagsEvents/jsonFileTagsEvent.py) | `FileTagsEvent`, `JsonFileEvent` | json file tags event |  | 0 |
| [`JsonFileTagAdded`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileTagsEvents/jsonFileTagAdded.py) | `FileTagAdded`, `JsonFileTagsEvent` | json file tag added |  | 0 |
| [`JsonFileTagRemoved`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileTagsEvents/jsonFileTagRemoved.py) | `FileTagRemoved`, `JsonFileTagsEvent` | json file tag removed |  | 0 |
| [`JsonFileTagsUpdated`](../../../classes/events/fileEvents/jsonFileEvents/jsonFileTagsEvents/jsonFileTagsUpdated.py) | `FileTagsUpdated`, `JsonFileTagsEvent` | json file tags updated |  | 0 |

## Erreurs

### jsonFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileError.py) | `JsonFileEvent`, `FileError` | json file error |  | 0 |
| [`JsonFileAttributeNotConform`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAttributeNotConform.py) | `FileAttributeNotConform`, `JsonFileError` | json file attribute not conform | 422 | 2 |
| [`JsonFileNotConform`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileNotConform.py) | `FileNotConform`, `JsonFileError` | json file not conform | 422 | 3 |

### jsonFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileAccessError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileAccessError.py) | `FileAccessError`, `JsonFileError` | json file access error | 403 | 2 |
| [`InvalidJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/invalidJsonFile.py) | `JsonFileAccessError` | invalid json file | 422 | 2 |
| [`InvalidJsonFileRootType`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/invalidJsonFileRootType.py) | `JsonFileAccessError` | invalid json file root type | 422 | 2 |
| [`FailedCheckJsonFileChecksum`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/failedCheckJsonFileChecksum.py) | `FailedCheckFileChecksum`, `JsonFileAccessError` | failed check json file checksum | 500 | 2 |
| [`FailedComputeJsonFileChecksum`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/failedComputeJsonFileChecksum.py) | `FailedComputeFileChecksum`, `JsonFileAccessError` | failed compute json file checksum | 500 | 2 |
| [`FailedInspectJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/failedInspectJsonFile.py) | `FailedInspectFile`, `JsonFileAccessError` | failed inspect json file | 500 | 2 |
| [`FailedReadJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/failedReadJsonFile.py) | `FailedReadFile`, `JsonFileAccessError` | failed read json file | 500 | 2 |
| [`InvalidJsonFileChecksum`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/invalidJsonFileChecksum.py) | `InvalidFileChecksum`, `JsonFileAccessError` | invalid json file checksum | 422 | 3 |
| [`JsonFileAccessDenied`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileAccessDenied.py) | `FileAccessDenied`, `JsonFileAccessError` | json file access denied | 403 | 3 |

Attributs ajoutés par `InvalidJsonFileRootType` :

- `expectedRootType` : json type expected for the root (str: object, array, string, number, boolean, null), the type found is in targetJsonRootType

### jsonFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileInformationError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/jsonFileInformationError.py) | `FileInformationError`, `JsonFileAccessError` | json file information | 500 | 2 |
| [`FailedCheckJsonFileValidity`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedCheckJsonFileValidity.py) | `JsonFileInformationError` | failed check json file validity | 500 | 2 |
| [`FailedGetJsonFileKeys`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileKeys.py) | `JsonFileInformationError` | failed get json file keys | 500 | 2 |
| [`FailedGetJsonFileLength`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileLength.py) | `JsonFileInformationError` | failed get json file length | 500 | 2 |
| [`FailedGetJsonFileRootType`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileRootType.py) | `JsonFileInformationError` | failed get json file root type | 500 | 2 |
| [`FailedCheckJsonFileExecutability`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedCheckJsonFileExecutability.py) | `FailedCheckFileExecutability`, `JsonFileInformationError` | failed check json file executability | 500 | 2 |
| [`FailedCheckJsonFileExistence`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedCheckJsonFileExistence.py) | `FailedCheckFileExistence`, `JsonFileInformationError` | failed check json file existence | 500 | 2 |
| [`FailedCheckJsonFileReadability`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedCheckJsonFileReadability.py) | `FailedCheckFileReadability`, `JsonFileInformationError` | failed check json file readability | 500 | 2 |
| [`FailedCheckJsonFileSymlink`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedCheckJsonFileSymlink.py) | `FailedCheckFileSymlink`, `JsonFileInformationError` | failed check json file symlink | 500 | 2 |
| [`FailedCheckJsonFileWritability`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedCheckJsonFileWritability.py) | `FailedCheckFileWritability`, `JsonFileInformationError` | failed check json file writability | 500 | 2 |
| [`FailedGetJsonFileAccessDatetime`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileAccessDatetime.py) | `FailedGetFileAccessDatetime`, `JsonFileInformationError` | failed get json file access datetime | 500 | 2 |
| [`FailedGetJsonFileBaseName`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileBaseName.py) | `FailedGetFileBaseName`, `JsonFileInformationError` | failed get json file base name | 500 | 2 |
| [`FailedGetJsonFileCreationDatetime`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileCreationDatetime.py) | `FailedGetFileCreationDatetime`, `JsonFileInformationError` | failed get json file creation datetime | 500 | 2 |
| [`FailedGetJsonFileDirectory`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileDirectory.py) | `FailedGetFileDirectory`, `JsonFileInformationError` | failed get json file directory | 500 | 2 |
| [`FailedGetJsonFileExtension`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileExtension.py) | `FailedGetFileExtension`, `JsonFileInformationError` | failed get json file extension | 500 | 2 |
| [`FailedGetJsonFileModificationDatetime`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileModificationDatetime.py) | `FailedGetFileModificationDatetime`, `JsonFileInformationError` | failed get json file modification datetime | 500 | 2 |
| [`FailedGetJsonFileName`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileName.py) | `FailedGetFileName`, `JsonFileInformationError` | failed get json file name | 500 | 2 |
| [`FailedGetJsonFilePath`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFilePath.py) | `FailedGetFilePath`, `JsonFileInformationError` | failed get json file path | 500 | 2 |
| [`FailedGetJsonFilePermissions`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFilePermissions.py) | `FailedGetFilePermissions`, `JsonFileInformationError` | failed get json file permissions | 500 | 2 |
| [`FailedGetJsonFileRealPath`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileRealPath.py) | `FailedGetFileRealPath`, `JsonFileInformationError` | failed get json file real path | 500 | 2 |
| [`FailedGetJsonFileSize`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileAccessErrors/jsonFileInformationErrors/failedGetJsonFileSize.py) | `FailedGetFileSize`, `JsonFileInformationError` | failed get json file size | 500 | 2 |

### jsonFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileComparisonError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileComparisonErrors/jsonFileComparisonError.py) | `FileComparisonError`, `JsonFileError` | json file comparison error | 500 | 2 |
| [`FailedCheckJsonFileDiff`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileComparisonErrors/failedCheckJsonFileDiff.py) | `FailedCheckFileDiff`, `JsonFileComparisonError` | failed check json file diff | 500 | 2 |
| [`FailedCheckJsonFileEquality`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileComparisonErrors/failedCheckJsonFileEquality.py) | `FailedCheckFileEquality`, `JsonFileComparisonError` | failed check json file equality | 500 | 2 |
| [`IncompatibleJsonFileComparison`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileComparisonErrors/incompatibleJsonFileComparison.py) | `IncompatibleFileComparison`, `JsonFileComparisonError` | incompatible json file comparison | 422 | 2 |

### jsonFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileLifeCycleError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/jsonFileLifeCycleError.py) | `FileLifeCycleError`, `JsonFileError` | json file life cycle error | 500 | 2 |
| [`FailedCloneJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/failedCloneJsonFile.py) | `FailedCloneFile`, `JsonFileLifeCycleError` | failed clone json file | 500 | 2 |
| [`FailedCreateJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/failedCreateJsonFile.py) | `FailedCreateFile`, `JsonFileLifeCycleError` | failed create json file | 500 | 2 |
| [`FailedInitializeJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/failedInitializeJsonFile.py) | `FailedInitializeFile`, `JsonFileLifeCycleError` | failed initialize json file | 500 | 2 |
| [`FailedResetJsonFileTimeToLive`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/failedResetJsonFileTimeToLive.py) | `FailedResetFileTimeToLive`, `JsonFileLifeCycleError` | failed reset json file time to live | 500 | 2 |
| [`FailedUpdateJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/failedUpdateJsonFile.py) | `FailedUpdateFile`, `JsonFileLifeCycleError` | failed update json file | 500 | 2 |
| [`FailedUpdateJsonFileTimeToLive`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/failedUpdateJsonFileTimeToLive.py) | `FailedUpdateFileTimeToLive`, `JsonFileLifeCycleError` | failed update json file time to live | 500 | 2 |
| [`JsonFileExpiredError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileLifeCycleErrors/jsonFileExpiredError.py) | `FileExpiredError`, `JsonFileLifeCycleError` | json file expired error | 410 | 2 |

### jsonFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileMetadataError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileMetadataErrors/jsonFileMetadataError.py) | `FileMetadataError`, `JsonFileError` | json file metadata error | 500 | 2 |
| [`FailedUpdateJsonFileDescription`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileMetadataErrors/failedUpdateJsonFileDescription.py) | `FailedUpdateFileDescription`, `JsonFileMetadataError` | failed update json file description | 500 | 2 |
| [`FailedUpdateJsonFileExtraData`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileMetadataErrors/failedUpdateJsonFileExtraData.py) | `FailedUpdateFileExtraData`, `JsonFileMetadataError` | failed update json file extra data | 500 | 2 |
| [`FailedUpdateJsonFileIdentity`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileMetadataErrors/failedUpdateJsonFileIdentity.py) | `FailedUpdateFileIdentity`, `JsonFileMetadataError` | failed update json file identity | 500 | 2 |
| [`FailedUpdateJsonFilePath`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileMetadataErrors/failedUpdateJsonFilePath.py) | `FailedUpdateFilePath`, `JsonFileMetadataError` | failed update json file path | 500 | 2 |
| [`FailedUpdateJsonFileSourceName`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileMetadataErrors/failedUpdateJsonFileSourceName.py) | `FailedUpdateFileSourceName`, `JsonFileMetadataError` | failed update json file source name | 500 | 2 |

### jsonFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileOperationError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileOperationError.py) | `FileOperationError`, `JsonFileError` | json file operation error |  | 0 |
| [`JsonFileAlreadyExists`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileAlreadyExists.py) | `FileAlreadyExists`, `JsonFileOperationError` | json file already exists | 409 | 2 |
| [`JsonFileNotFound`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileNotFound.py) | `FileNotFound`, `JsonFileOperationError` | json file not found | 404 | 2 |

### jsonFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileManipulationError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileManipulationErrors/jsonFileManipulationError.py) | `FileManipulationError`, `JsonFileOperationError` | json file manipulation error | 500 | 2 |
| [`FailedCopyJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileManipulationErrors/failedCopyJsonFile.py) | `FailedCopyFile`, `JsonFileManipulationError` | failed copy json file | 500 | 2 |
| [`FailedDeleteJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileManipulationErrors/failedDeleteJsonFile.py) | `FailedDeleteFile`, `JsonFileManipulationError` | failed delete json file | 500 | 2 |
| [`FailedMoveJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileManipulationErrors/failedMoveJsonFile.py) | `FailedMoveFile`, `JsonFileManipulationError` | failed move json file | 500 | 2 |
| [`FailedRenameJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileManipulationErrors/failedRenameJsonFile.py) | `FailedRenameFile`, `JsonFileManipulationError` | failed rename json file | 500 | 2 |

### jsonFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileWriteError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileWriteErrors/jsonFileWriteError.py) | `FileWriteError`, `JsonFileOperationError` | json file write error | 500 | 2 |
| [`FailedUpdateJsonFileContent`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileWriteErrors/failedUpdateJsonFileContent.py) | `JsonFileWriteError` | failed update json file content | 500 | 2 |
| [`InvalidJsonFileData`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileWriteErrors/invalidJsonFileData.py) | `JsonFileWriteError` | invalid json file data | 422 | 2 |
| [`FailedAppendJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileWriteErrors/failedAppendJsonFile.py) | `FailedAppendFile`, `JsonFileWriteError` | failed append json file | 500 | 2 |
| [`FailedWriteJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileOperationErrors/jsonFileWriteErrors/failedWriteJsonFile.py) | `FailedWriteFile`, `JsonFileWriteError` | failed write json file | 500 | 2 |

Attributs ajoutés par `FailedUpdateJsonFileContent` :

- `modifiedKeys` : name of the keys of the root whose modification failed, never their values (list(str))

### jsonFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileSerializationError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileSerializationErrors/jsonFileSerializationError.py) | `FileSerializationError`, `JsonFileError` | json file serialization error | 500 | 2 |
| [`FailedDeserializeJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileSerializationErrors/failedDeserializeJsonFile.py) | `FailedDeserializeFile`, `JsonFileSerializationError` | failed deserialize json file | 422 | 2 |
| [`FailedSerializeJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileSerializationErrors/failedSerializeJsonFile.py) | `FailedSerializeFile`, `JsonFileSerializationError` | failed serialize json file | 500 | 2 |

### jsonFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileStateError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/jsonFileStateError.py) | `FileStateError`, `JsonFileError` | json file state error |  | 0 |
| [`FailedActivateJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/failedActivateJsonFile.py) | `FailedActivateFile`, `JsonFileStateError` | failed activate json file | 500 | 2 |
| [`FailedChangeJsonFilePriority`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/failedChangeJsonFilePriority.py) | `FailedChangeFilePriority`, `JsonFileStateError` | failed change json file priority | 500 | 2 |
| [`FailedChangeJsonFileState`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/failedChangeJsonFileState.py) | `FailedChangeFileState`, `JsonFileStateError` | failed change json file state | 500 | 2 |
| [`FailedCheckJsonFileConformity`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/failedCheckJsonFileConformity.py) | `FailedCheckFileConformity`, `JsonFileStateError` | failed check json file conformity | 500 | 2 |
| [`FailedDisableJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/failedDisableJsonFile.py) | `FailedDisableFile`, `JsonFileStateError` | failed disable json file | 500 | 2 |
| [`FailedLockJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/failedLockJsonFile.py) | `FailedLockFile`, `JsonFileStateError` | failed lock json file | 500 | 2 |
| [`FailedUnlockJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/failedUnlockJsonFile.py) | `FailedUnlockFile`, `JsonFileStateError` | failed unlock json file | 500 | 2 |
| [`JsonFileActiveError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/jsonFileActiveError.py) | `FileActiveError`, `JsonFileStateError` | json file active error | 409 | 2 |
| [`JsonFileInactiveError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/jsonFileInactiveError.py) | `FileInactiveError`, `JsonFileStateError` | json file inactive error | 409 | 2 |
| [`JsonFileLockedError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/jsonFileLockedError.py) | `FileLockedError`, `JsonFileStateError` | json file locked error | 423 | 2 |
| [`JsonFilePriorityError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/jsonFilePriorityError.py) | `FilePriorityError`, `JsonFileStateError` | json file priority error | 403 | 2 |
| [`JsonFileReadOnlyError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/jsonFileReadOnlyError.py) | `FileReadOnlyError`, `JsonFileStateError` | json file read only error | 403 | 2 |
| [`JsonFileUnlockedError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStateErrors/jsonFileUnlockedError.py) | `FileUnlockedError`, `JsonFileStateError` | json file unlocked error | 409 | 2 |

### jsonFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileStorageError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStorageErrors/jsonFileStorageError.py) | `FileStorageError`, `JsonFileError` | json file storage error | 500 | 2 |
| [`FailedLoadJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStorageErrors/failedLoadJsonFile.py) | `FailedLoadFile`, `JsonFileStorageError` | failed load json file | 500 | 2 |
| [`FailedRegisterJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStorageErrors/failedRegisterJsonFile.py) | `FailedRegisterFile`, `JsonFileStorageError` | failed register json file | 500 | 2 |
| [`FailedSaveJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStorageErrors/failedSaveJsonFile.py) | `FailedSaveFile`, `JsonFileStorageError` | failed save json file | 500 | 2 |
| [`FailedUnregisterJsonFile`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileStorageErrors/failedUnregisterJsonFile.py) | `FailedUnregisterFile`, `JsonFileStorageError` | failed unregister json file | 500 | 2 |

### jsonFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonFileTagsError`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileTagsErrors/jsonFileTagsError.py) | `FileTagsError`, `JsonFileError` | json file tags error | 500 | 2 |
| [`FailedAddJsonFileTag`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileTagsErrors/failedAddJsonFileTag.py) | `FailedAddFileTag`, `JsonFileTagsError` | failed add json file tag | 500 | 2 |
| [`FailedRemoveJsonFileTag`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileTagsErrors/failedRemoveJsonFileTag.py) | `FailedRemoveFileTag`, `JsonFileTagsError` | failed remove json file tag | 500 | 2 |
| [`FailedUpdateJsonFileTags`](../../../classes/events/errors/fileErrors/jsonFileErrors/jsonFileTagsErrors/failedUpdateJsonFileTags.py) | `FailedUpdateFileTags`, `JsonFileTagsError` | failed update json file tags | 500 | 2 |
