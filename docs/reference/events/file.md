# Référence : events et erreurs, `file`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### fileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileEvent`](../../../classes/events/fileEvents/fileEvent.py) | `ClassEvent` | file event |  | 0 |

Attributs ajoutés par `FileEvent` :

- `targetFileSize` : fileSize of the target file (int(-1: file not found))
- `targetFilePath` : filePath of the target file (str)
- `targetFileName` : fileName of the target file (str)
- `targetFileChecksum` : fileChecksum of the target file (str)

### fileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileAccessEvent`](../../../classes/events/fileEvents/fileAccessEvents/fileAccessEvent.py) | `ClassAccessEvent`, `FileEvent` | file access event |  | 0 |
| [`FileChecksumComputed`](../../../classes/events/fileEvents/fileAccessEvents/fileChecksumComputed.py) | `FileAccessEvent` | file checksum computed |  | 0 |
| [`FileChecksumVerified`](../../../classes/events/fileEvents/fileAccessEvents/fileChecksumVerified.py) | `FileAccessEvent` | file checksum verified |  | 0 |
| [`FileInspected`](../../../classes/events/fileEvents/fileAccessEvents/fileInspected.py) | `FileAccessEvent` | file inspected |  | 0 |
| [`FileRead`](../../../classes/events/fileEvents/fileAccessEvents/fileRead.py) | `FileAccessEvent` | file read |  | 0 |

Attributs ajoutés par `FileChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### fileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileComparisonEvent`](../../../classes/events/fileEvents/fileComparisonEvents/fileComparisonEvent.py) | `ClassComparisonEvent`, `FileEvent` | file comparison event |  | 0 |
| [`FileDiffChecked`](../../../classes/events/fileEvents/fileComparisonEvents/fileDiffChecked.py) | `FileComparisonEvent` | file diff checked |  | 0 |
| [`FileEqualityChecked`](../../../classes/events/fileEvents/fileComparisonEvents/fileEqualityChecked.py) | `FileComparisonEvent` | file equality checked |  | 0 |

Attributs ajoutés par `FileDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `FileEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### fileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileLifeCycleEvent`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileLifeCycleEvent.py) | `ClassLifeCycleEvent`, `FileEvent` | file life cycle event |  | 0 |
| [`FileCloned`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileCloned.py) | `FileLifeCycleEvent` | file cloned |  | 0 |
| [`FileCreated`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileCreated.py) | `FileLifeCycleEvent` | file created |  | 0 |
| [`FileExpired`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileExpired.py) | `FileLifeCycleEvent` | file expired |  | 0 |
| [`FileInitialized`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileInitialized.py) | `FileLifeCycleEvent` | file initialized |  | 0 |
| [`FileTimeToLiveUpdated`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileTimeToLiveUpdated.py) | `FileLifeCycleEvent` | file time to live updated |  | 0 |
| [`FileUpdated`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileUpdated.py) | `FileLifeCycleEvent` | file updated |  | 0 |
| [`FileTimeToLiveResetted`](../../../classes/events/fileEvents/fileLifeCycleEvents/fileTimeToLiveResetted.py) | `FileTimeToLiveUpdated` | file time to live resetted |  | 0 |

Attributs ajoutés par `FileCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `FileTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### fileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileMetadataEvent`](../../../classes/events/fileEvents/fileMetadataEvents/fileMetadataEvent.py) | `ClassMetadataEvent`, `FileEvent` | file metadata event |  | 0 |
| [`FileDescriptionUpdated`](../../../classes/events/fileEvents/fileMetadataEvents/fileDescriptionUpdated.py) | `FileMetadataEvent` | file description updated |  | 0 |
| [`FileExtraDataUpdated`](../../../classes/events/fileEvents/fileMetadataEvents/fileExtraDataUpdated.py) | `FileMetadataEvent` | file extra data updated |  | 0 |
| [`FileIdentityUpdated`](../../../classes/events/fileEvents/fileMetadataEvents/fileIdentityUpdated.py) | `FileMetadataEvent` | file identity updated |  | 0 |
| [`FilePathUpdated`](../../../classes/events/fileEvents/fileMetadataEvents/filePathUpdated.py) | `FileMetadataEvent` | file path updated |  | 0 |
| [`FileSourceNameUpdated`](../../../classes/events/fileEvents/fileMetadataEvents/fileSourceNameUpdated.py) | `FileMetadataEvent` | file source name updated |  | 0 |

### fileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileOperationEvent`](../../../classes/events/fileEvents/fileOperationEvents/fileOperationEvent.py) | `FileEvent` | file operation event |  | 0 |

Attributs ajoutés par `FileOperationEvent` :

- `fileAction` : file operation performed (str: read, inspect, checksum, write, append, rename, copy, move, delete)

### fileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileManipulationEvent`](../../../classes/events/fileEvents/fileOperationEvents/fileManipulationEvents/fileManipulationEvent.py) | `FileOperationEvent` | file manipulation event |  | 0 |
| [`FileCopied`](../../../classes/events/fileEvents/fileOperationEvents/fileManipulationEvents/fileCopied.py) | `FileManipulationEvent` | file copied |  | 0 |
| [`FileDeleted`](../../../classes/events/fileEvents/fileOperationEvents/fileManipulationEvents/fileDeleted.py) | `FileManipulationEvent` | file deleted |  | 0 |
| [`FileMoved`](../../../classes/events/fileEvents/fileOperationEvents/fileManipulationEvents/fileMoved.py) | `FileManipulationEvent` | file moved |  | 0 |
| [`FileRenamed`](../../../classes/events/fileEvents/fileOperationEvents/fileManipulationEvents/fileRenamed.py) | `FileManipulationEvent` | file renamed |  | 0 |

Attributs ajoutés par `FileManipulationEvent` :

- `destinationPath` : new path of the file, empty for a deletion (str)

### fileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileWriteEvent`](../../../classes/events/fileEvents/fileOperationEvents/fileWriteEvents/fileWriteEvent.py) | `FileOperationEvent` | file write event |  | 0 |
| [`FileAppended`](../../../classes/events/fileEvents/fileOperationEvents/fileWriteEvents/fileAppended.py) | `FileWriteEvent` | file appended |  | 0 |
| [`FileWritten`](../../../classes/events/fileEvents/fileOperationEvents/fileWriteEvents/fileWritten.py) | `FileWriteEvent` | file written |  | 0 |

### fileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileSerializationEvent`](../../../classes/events/fileEvents/fileSerializationEvents/fileSerializationEvent.py) | `ClassSerializationEvent`, `FileEvent` | file serialization event |  | 0 |
| [`FileDeserialized`](../../../classes/events/fileEvents/fileSerializationEvents/fileDeserialized.py) | `FileSerializationEvent` | file deserialized |  | 0 |
| [`FileSerialized`](../../../classes/events/fileEvents/fileSerializationEvents/fileSerialized.py) | `FileSerializationEvent` | file serialized |  | 0 |

### fileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileStateEvent`](../../../classes/events/fileEvents/fileStateEvents/fileStateEvent.py) | `ClassStateEvent`, `FileEvent` | file state event |  | 0 |
| [`FileModificationDenied`](../../../classes/events/fileEvents/fileStateEvents/fileModificationDenied.py) | `FileStateEvent` | file modification denied |  | 2 |
| [`FileStateChanged`](../../../classes/events/fileEvents/fileStateEvents/fileStateChanged.py) | `FileStateEvent` | file state changed |  | 0 |
| [`FileActivated`](../../../classes/events/fileEvents/fileStateEvents/fileActivated.py) | `FileStateChanged` | file activated |  | 0 |
| [`FileConformityChecked`](../../../classes/events/fileEvents/fileStateEvents/fileConformityChecked.py) | `FileStateChanged` | file conformity checked |  | 0 |
| [`FileDisabled`](../../../classes/events/fileEvents/fileStateEvents/fileDisabled.py) | `FileStateChanged` | file disabled |  | 0 |
| [`FileLocked`](../../../classes/events/fileEvents/fileStateEvents/fileLocked.py) | `FileStateChanged` | file locked |  | 0 |
| [`FilePriorityChanged`](../../../classes/events/fileEvents/fileStateEvents/filePriorityChanged.py) | `FileStateChanged` | file priority changed |  | 0 |
| [`FileUnlocked`](../../../classes/events/fileEvents/fileStateEvents/fileUnlocked.py) | `FileStateChanged` | file unlocked |  | 0 |

### fileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileStorageEvent`](../../../classes/events/fileEvents/fileStorageEvents/fileStorageEvent.py) | `ClassStorageEvent`, `FileEvent` | file storage event |  | 0 |
| [`FileLoaded`](../../../classes/events/fileEvents/fileStorageEvents/fileLoaded.py) | `FileStorageEvent` | file loaded |  | 0 |
| [`FileRegistered`](../../../classes/events/fileEvents/fileStorageEvents/fileRegistered.py) | `FileStorageEvent` | file registered |  | 0 |
| [`FileSaved`](../../../classes/events/fileEvents/fileStorageEvents/fileSaved.py) | `FileStorageEvent` | file saved |  | 0 |
| [`FileUnregistered`](../../../classes/events/fileEvents/fileStorageEvents/fileUnregistered.py) | `FileStorageEvent` | file unregistered |  | 0 |

### fileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileTagsEvent`](../../../classes/events/fileEvents/fileTagsEvents/fileTagsEvent.py) | `ClassTagsEvent`, `FileEvent` | file tags event |  | 0 |
| [`FileTagAdded`](../../../classes/events/fileEvents/fileTagsEvents/fileTagAdded.py) | `FileTagsEvent` | file tag added |  | 0 |
| [`FileTagRemoved`](../../../classes/events/fileEvents/fileTagsEvents/fileTagRemoved.py) | `FileTagsEvent` | file tag removed |  | 0 |
| [`FileTagsUpdated`](../../../classes/events/fileEvents/fileTagsEvents/fileTagsUpdated.py) | `FileTagsEvent` | file tags updated |  | 0 |

## Erreurs

### fileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileError`](../../../classes/events/errors/fileErrors/fileError.py) | `FileEvent`, `ClassError` | file error |  | 0 |
| [`FileAttributeNotConform`](../../../classes/events/errors/fileErrors/fileAttributeNotConform.py) | `ClassAttributeNotConform`, `FileError` | file attribute not conform | 422 | 2 |
| [`FileNotConform`](../../../classes/events/errors/fileErrors/fileNotConform.py) | `ClassNotConform`, `FileError` | file not conform | 422 | 3 |

### fileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileAccessError`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileAccessError.py) | `ClassAccessError`, `FileError` | file access error | 403 | 2 |
| [`FailedCheckFileChecksum`](../../../classes/events/errors/fileErrors/fileAccessErrors/failedCheckFileChecksum.py) | `FileAccessError` | failed check file checksum | 500 | 2 |
| [`FailedComputeFileChecksum`](../../../classes/events/errors/fileErrors/fileAccessErrors/failedComputeFileChecksum.py) | `FileAccessError` | failed compute file checksum | 500 | 2 |
| [`FailedInspectFile`](../../../classes/events/errors/fileErrors/fileAccessErrors/failedInspectFile.py) | `FileAccessError` | failed inspect file | 500 | 2 |
| [`FailedReadFile`](../../../classes/events/errors/fileErrors/fileAccessErrors/failedReadFile.py) | `FileAccessError` | failed read file | 500 | 2 |
| [`FileAccessDenied`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileAccessDenied.py) | `FileAccessError` | file access denied | 403 | 3 |
| [`InvalidFileChecksum`](../../../classes/events/errors/fileErrors/fileAccessErrors/invalidFileChecksum.py) | `FileAccessError` | invalid file checksum | 422 | 3 |

Attributs ajoutés par `InvalidFileChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### fileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileInformationError`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/fileInformationError.py) | `FileAccessError` | file information | 500 | 2 |
| [`FailedCheckFileExecutability`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedCheckFileExecutability.py) | `FileInformationError` | failed check file executability | 500 | 2 |
| [`FailedCheckFileExistence`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedCheckFileExistence.py) | `FileInformationError` | failed check file existence | 500 | 2 |
| [`FailedCheckFileReadability`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedCheckFileReadability.py) | `FileInformationError` | failed check file readability | 500 | 2 |
| [`FailedCheckFileSymlink`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedCheckFileSymlink.py) | `FileInformationError` | failed check file symlink | 500 | 2 |
| [`FailedCheckFileWritability`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedCheckFileWritability.py) | `FileInformationError` | failed check file writability | 500 | 2 |
| [`FailedGetFileAccessDatetime`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileAccessDatetime.py) | `FileInformationError` | failed get file access datetime | 500 | 2 |
| [`FailedGetFileBaseName`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileBaseName.py) | `FileInformationError` | failed get file base name | 500 | 2 |
| [`FailedGetFileCreationDatetime`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileCreationDatetime.py) | `FileInformationError` | failed get file creation datetime | 500 | 2 |
| [`FailedGetFileDirectory`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileDirectory.py) | `FileInformationError` | failed get file directory | 500 | 2 |
| [`FailedGetFileExtension`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileExtension.py) | `FileInformationError` | failed get file extension | 500 | 2 |
| [`FailedGetFileModificationDatetime`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileModificationDatetime.py) | `FileInformationError` | failed get file modification datetime | 500 | 2 |
| [`FailedGetFileName`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileName.py) | `FileInformationError` | failed get file name | 500 | 2 |
| [`FailedGetFilePath`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFilePath.py) | `FileInformationError` | failed get file path | 500 | 2 |
| [`FailedGetFilePermissions`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFilePermissions.py) | `FileInformationError` | failed get file permissions | 500 | 2 |
| [`FailedGetFileRealPath`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileRealPath.py) | `FileInformationError` | failed get file real path | 500 | 2 |
| [`FailedGetFileSize`](../../../classes/events/errors/fileErrors/fileAccessErrors/fileInformationErrors/failedGetFileSize.py) | `FileInformationError` | failed get file size | 500 | 2 |

### fileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileComparisonError`](../../../classes/events/errors/fileErrors/fileComparisonErrors/fileComparisonError.py) | `ClassComparisonError`, `FileError` | file comparison error | 500 | 2 |
| [`FailedCheckFileDiff`](../../../classes/events/errors/fileErrors/fileComparisonErrors/failedCheckFileDiff.py) | `FileComparisonError` | failed check file diff | 500 | 2 |
| [`FailedCheckFileEquality`](../../../classes/events/errors/fileErrors/fileComparisonErrors/failedCheckFileEquality.py) | `FileComparisonError` | failed check file equality | 500 | 2 |
| [`IncompatibleFileComparison`](../../../classes/events/errors/fileErrors/fileComparisonErrors/incompatibleFileComparison.py) | `FileComparisonError` | incompatible file comparison | 422 | 2 |

### fileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileLifeCycleError`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/fileLifeCycleError.py) | `ClassLifeCycleError`, `FileError` | file life cycle error | 500 | 2 |
| [`FailedCloneFile`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/failedCloneFile.py) | `FileLifeCycleError` | failed clone file | 500 | 2 |
| [`FailedCreateFile`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/failedCreateFile.py) | `FileLifeCycleError` | failed create file | 500 | 2 |
| [`FailedInitializeFile`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/failedInitializeFile.py) | `FileLifeCycleError` | failed initialize file | 500 | 2 |
| [`FailedResetFileTimeToLive`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/failedResetFileTimeToLive.py) | `FileLifeCycleError` | failed reset file time to live | 500 | 2 |
| [`FailedUpdateFile`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/failedUpdateFile.py) | `FileLifeCycleError` | failed update file | 500 | 2 |
| [`FailedUpdateFileTimeToLive`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/failedUpdateFileTimeToLive.py) | `FileLifeCycleError` | failed update file time to live | 500 | 2 |
| [`FileExpiredError`](../../../classes/events/errors/fileErrors/fileLifeCycleErrors/fileExpiredError.py) | `FileLifeCycleError` | file expired error | 410 | 2 |

### fileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileMetadataError`](../../../classes/events/errors/fileErrors/fileMetadataErrors/fileMetadataError.py) | `ClassMetadataError`, `FileError` | file metadata error | 500 | 2 |
| [`FailedUpdateFileDescription`](../../../classes/events/errors/fileErrors/fileMetadataErrors/failedUpdateFileDescription.py) | `FileMetadataError` | failed update file description | 500 | 2 |
| [`FailedUpdateFileExtraData`](../../../classes/events/errors/fileErrors/fileMetadataErrors/failedUpdateFileExtraData.py) | `FileMetadataError` | failed update file extra data | 500 | 2 |
| [`FailedUpdateFileIdentity`](../../../classes/events/errors/fileErrors/fileMetadataErrors/failedUpdateFileIdentity.py) | `FileMetadataError` | failed update file identity | 500 | 2 |
| [`FailedUpdateFilePath`](../../../classes/events/errors/fileErrors/fileMetadataErrors/failedUpdateFilePath.py) | `FileMetadataError` | failed update file path | 500 | 2 |
| [`FailedUpdateFileSourceName`](../../../classes/events/errors/fileErrors/fileMetadataErrors/failedUpdateFileSourceName.py) | `FileMetadataError` | failed update file source name | 500 | 2 |

### fileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileOperationError`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileOperationError.py) | `FileOperationEvent`, `FileError` | file operation error |  | 0 |
| [`FileAlreadyExists`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileAlreadyExists.py) | `FileOperationError` | file already exists | 409 | 2 |
| [`FileNotFound`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileNotFound.py) | `FileOperationError` | file not found | 404 | 2 |

### fileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileManipulationError`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileManipulationErrors/fileManipulationError.py) | `FileManipulationEvent`, `FileOperationError` | file manipulation error | 500 | 2 |
| [`FailedCopyFile`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileManipulationErrors/failedCopyFile.py) | `FileManipulationError` | failed copy file | 500 | 2 |
| [`FailedDeleteFile`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileManipulationErrors/failedDeleteFile.py) | `FileManipulationError` | failed delete file | 500 | 2 |
| [`FailedMoveFile`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileManipulationErrors/failedMoveFile.py) | `FileManipulationError` | failed move file | 500 | 2 |
| [`FailedRenameFile`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileManipulationErrors/failedRenameFile.py) | `FileManipulationError` | failed rename file | 500 | 2 |

### fileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileWriteError`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileWriteErrors/fileWriteError.py) | `FileWriteEvent`, `FileOperationError` | file write error | 500 | 2 |
| [`FailedAppendFile`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileWriteErrors/failedAppendFile.py) | `FileWriteError` | failed append file | 500 | 2 |
| [`FailedWriteFile`](../../../classes/events/errors/fileErrors/fileOperationErrors/fileWriteErrors/failedWriteFile.py) | `FileWriteError` | failed write file | 500 | 2 |

### fileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileSerializationError`](../../../classes/events/errors/fileErrors/fileSerializationErrors/fileSerializationError.py) | `ClassSerializationError`, `FileError` | file serialization error | 500 | 2 |
| [`FailedDeserializeFile`](../../../classes/events/errors/fileErrors/fileSerializationErrors/failedDeserializeFile.py) | `FileSerializationError` | failed deserialize file | 422 | 2 |
| [`FailedSerializeFile`](../../../classes/events/errors/fileErrors/fileSerializationErrors/failedSerializeFile.py) | `FileSerializationError` | failed serialize file | 500 | 2 |

### fileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileStateError`](../../../classes/events/errors/fileErrors/fileStateErrors/fileStateError.py) | `ClassStateError`, `FileError` | file state error |  | 0 |
| [`FailedActivateFile`](../../../classes/events/errors/fileErrors/fileStateErrors/failedActivateFile.py) | `FileStateError` | failed activate file | 500 | 2 |
| [`FailedChangeFilePriority`](../../../classes/events/errors/fileErrors/fileStateErrors/failedChangeFilePriority.py) | `FileStateError` | failed change file priority | 500 | 2 |
| [`FailedChangeFileState`](../../../classes/events/errors/fileErrors/fileStateErrors/failedChangeFileState.py) | `FileStateError` | failed change file state | 500 | 2 |
| [`FailedCheckFileConformity`](../../../classes/events/errors/fileErrors/fileStateErrors/failedCheckFileConformity.py) | `FileStateError` | failed check file conformity | 500 | 2 |
| [`FailedDisableFile`](../../../classes/events/errors/fileErrors/fileStateErrors/failedDisableFile.py) | `FileStateError` | failed disable file | 500 | 2 |
| [`FailedLockFile`](../../../classes/events/errors/fileErrors/fileStateErrors/failedLockFile.py) | `FileStateError` | failed lock file | 500 | 2 |
| [`FailedUnlockFile`](../../../classes/events/errors/fileErrors/fileStateErrors/failedUnlockFile.py) | `FileStateError` | failed unlock file | 500 | 2 |
| [`FileActiveError`](../../../classes/events/errors/fileErrors/fileStateErrors/fileActiveError.py) | `FileStateError` | file active error | 409 | 2 |
| [`FileInactiveError`](../../../classes/events/errors/fileErrors/fileStateErrors/fileInactiveError.py) | `FileStateError` | file inactive error | 409 | 2 |
| [`FileLockedError`](../../../classes/events/errors/fileErrors/fileStateErrors/fileLockedError.py) | `FileStateError` | file locked error | 423 | 2 |
| [`FilePriorityError`](../../../classes/events/errors/fileErrors/fileStateErrors/filePriorityError.py) | `FileStateError` | file priority error | 403 | 2 |
| [`FileReadOnlyError`](../../../classes/events/errors/fileErrors/fileStateErrors/fileReadOnlyError.py) | `FileStateError` | file read only error | 403 | 2 |
| [`FileUnlockedError`](../../../classes/events/errors/fileErrors/fileStateErrors/fileUnlockedError.py) | `FileStateError` | file unlocked error | 409 | 2 |

### fileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileStorageError`](../../../classes/events/errors/fileErrors/fileStorageErrors/fileStorageError.py) | `ClassStorageError`, `FileError` | file storage error | 500 | 2 |
| [`FailedLoadFile`](../../../classes/events/errors/fileErrors/fileStorageErrors/failedLoadFile.py) | `FileStorageError` | failed load file | 500 | 2 |
| [`FailedRegisterFile`](../../../classes/events/errors/fileErrors/fileStorageErrors/failedRegisterFile.py) | `FileStorageError` | failed register file | 500 | 2 |
| [`FailedSaveFile`](../../../classes/events/errors/fileErrors/fileStorageErrors/failedSaveFile.py) | `FileStorageError` | failed save file | 500 | 2 |
| [`FailedUnregisterFile`](../../../classes/events/errors/fileErrors/fileStorageErrors/failedUnregisterFile.py) | `FileStorageError` | failed unregister file | 500 | 2 |

### fileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`FileTagsError`](../../../classes/events/errors/fileErrors/fileTagsErrors/fileTagsError.py) | `ClassTagsError`, `FileError` | file tags error | 500 | 2 |
| [`FailedAddFileTag`](../../../classes/events/errors/fileErrors/fileTagsErrors/failedAddFileTag.py) | `FileTagsError` | failed add file tag | 500 | 2 |
| [`FailedRemoveFileTag`](../../../classes/events/errors/fileErrors/fileTagsErrors/failedRemoveFileTag.py) | `FileTagsError` | failed remove file tag | 500 | 2 |
| [`FailedUpdateFileTags`](../../../classes/events/errors/fileErrors/fileTagsErrors/failedUpdateFileTags.py) | `FileTagsError` | failed update file tags | 500 | 2 |
