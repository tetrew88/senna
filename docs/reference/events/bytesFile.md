# Référence : events et erreurs, `bytesFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### bytesFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileEvent.py) | `FileEvent` | bytes file event |  | 0 |

Attributs ajoutés par `BytesFileEvent` :

- `targetBytesIsAnalyzed` : bytesIsAnalyzed of the target bytes file (bool)
- `targetBytesFormat` : bytesFormat of the target bytes file (str("": format not recognized))
- `targetBytesIsBinary` : bytesIsBinary of the target bytes file (bool)

### bytesFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileAccessEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileAccessEvents/bytesFileAccessEvent.py) | `FileAccessEvent`, `BytesFileEvent` | bytes file access event |  | 0 |
| [`BytesFileAnalyzed`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileAccessEvents/bytesFileAnalyzed.py) | `BytesFileAccessEvent` | bytes file analyzed |  | 0 |
| [`BytesFileChecksumComputed`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileAccessEvents/bytesFileChecksumComputed.py) | `FileChecksumComputed`, `BytesFileAccessEvent` | bytes file checksum computed |  | 0 |
| [`BytesFileChecksumVerified`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileAccessEvents/bytesFileChecksumVerified.py) | `FileChecksumVerified`, `BytesFileAccessEvent` | bytes file checksum verified |  | 0 |
| [`BytesFileInspected`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileAccessEvents/bytesFileInspected.py) | `FileInspected`, `BytesFileAccessEvent` | bytes file inspected |  | 0 |
| [`BytesFileRead`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileAccessEvents/bytesFileRead.py) | `FileRead`, `BytesFileAccessEvent` | bytes file read |  | 0 |

### bytesFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileComparisonEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileComparisonEvents/bytesFileComparisonEvent.py) | `FileComparisonEvent`, `BytesFileEvent` | bytes file comparison event |  | 0 |
| [`BytesFileDiffChecked`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileComparisonEvents/bytesFileDiffChecked.py) | `FileDiffChecked`, `BytesFileComparisonEvent` | bytes file diff checked |  | 0 |
| [`BytesFileEqualityChecked`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileComparisonEvents/bytesFileEqualityChecked.py) | `FileEqualityChecked`, `BytesFileComparisonEvent` | bytes file equality checked |  | 0 |

### bytesFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileLifeCycleEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileLifeCycleEvent.py) | `FileLifeCycleEvent`, `BytesFileEvent` | bytes file life cycle event |  | 0 |
| [`BytesFileCloned`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileCloned.py) | `FileCloned`, `BytesFileLifeCycleEvent` | bytes file cloned |  | 0 |
| [`BytesFileCreated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileCreated.py) | `FileCreated`, `BytesFileLifeCycleEvent` | bytes file created |  | 0 |
| [`BytesFileExpired`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileExpired.py) | `FileExpired`, `BytesFileLifeCycleEvent` | bytes file expired |  | 0 |
| [`BytesFileInitialized`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileInitialized.py) | `FileInitialized`, `BytesFileLifeCycleEvent` | bytes file initialized |  | 0 |
| [`BytesFileTimeToLiveUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileTimeToLiveUpdated.py) | `FileTimeToLiveUpdated`, `BytesFileLifeCycleEvent` | bytes file time to live updated |  | 0 |
| [`BytesFileUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileUpdated.py) | `FileUpdated`, `BytesFileLifeCycleEvent` | bytes file updated |  | 0 |
| [`BytesFileTimeToLiveResetted`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileLifeCycleEvents/bytesFileTimeToLiveResetted.py) | `FileTimeToLiveResetted`, `BytesFileTimeToLiveUpdated` | bytes file time to live resetted |  | 0 |

### bytesFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileMetadataEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileMetadataEvents/bytesFileMetadataEvent.py) | `FileMetadataEvent`, `BytesFileEvent` | bytes file metadata event |  | 0 |
| [`BytesFileDescriptionUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileMetadataEvents/bytesFileDescriptionUpdated.py) | `FileDescriptionUpdated`, `BytesFileMetadataEvent` | bytes file description updated |  | 0 |
| [`BytesFileExtraDataUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileMetadataEvents/bytesFileExtraDataUpdated.py) | `FileExtraDataUpdated`, `BytesFileMetadataEvent` | bytes file extra data updated |  | 0 |
| [`BytesFileIdentityUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileMetadataEvents/bytesFileIdentityUpdated.py) | `FileIdentityUpdated`, `BytesFileMetadataEvent` | bytes file identity updated |  | 0 |
| [`BytesFilePathUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileMetadataEvents/bytesFilePathUpdated.py) | `FilePathUpdated`, `BytesFileMetadataEvent` | bytes file path updated |  | 0 |
| [`BytesFileSourceNameUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileMetadataEvents/bytesFileSourceNameUpdated.py) | `FileSourceNameUpdated`, `BytesFileMetadataEvent` | bytes file source name updated |  | 0 |

### bytesFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileOperationEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileOperationEvent.py) | `FileOperationEvent`, `BytesFileEvent` | bytes file operation event |  | 0 |

### bytesFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileManipulationEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileManipulationEvents/bytesFileManipulationEvent.py) | `FileManipulationEvent`, `BytesFileOperationEvent` | bytes file manipulation event |  | 0 |
| [`BytesFileCopied`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileManipulationEvents/bytesFileCopied.py) | `FileCopied`, `BytesFileManipulationEvent` | bytes file copied |  | 0 |
| [`BytesFileDeleted`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileManipulationEvents/bytesFileDeleted.py) | `FileDeleted`, `BytesFileManipulationEvent` | bytes file deleted |  | 0 |
| [`BytesFileMoved`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileManipulationEvents/bytesFileMoved.py) | `FileMoved`, `BytesFileManipulationEvent` | bytes file moved |  | 0 |
| [`BytesFileRenamed`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileManipulationEvents/bytesFileRenamed.py) | `FileRenamed`, `BytesFileManipulationEvent` | bytes file renamed |  | 0 |

### bytesFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileWriteEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileWriteEvents/bytesFileWriteEvent.py) | `FileWriteEvent`, `BytesFileOperationEvent` | bytes file write event |  | 0 |
| [`BytesFileAppended`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileWriteEvents/bytesFileAppended.py) | `FileAppended`, `BytesFileWriteEvent` | bytes file appended |  | 0 |
| [`BytesFileWritten`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileOperationEvents/bytesFileWriteEvents/bytesFileWritten.py) | `FileWritten`, `BytesFileWriteEvent` | bytes file written |  | 0 |

### bytesFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileSerializationEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileSerializationEvents/bytesFileSerializationEvent.py) | `FileSerializationEvent`, `BytesFileEvent` | bytes file serialization event |  | 0 |
| [`BytesFileDeserialized`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileSerializationEvents/bytesFileDeserialized.py) | `FileDeserialized`, `BytesFileSerializationEvent` | bytes file deserialized |  | 0 |
| [`BytesFileSerialized`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileSerializationEvents/bytesFileSerialized.py) | `FileSerialized`, `BytesFileSerializationEvent` | bytes file serialized |  | 0 |

### bytesFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileStateEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileStateEvent.py) | `FileStateEvent`, `BytesFileEvent` | bytes file state event |  | 0 |
| [`BytesFileModificationDenied`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileModificationDenied.py) | `FileModificationDenied`, `BytesFileStateEvent` | bytes file modification denied |  | 2 |
| [`BytesFileStateChanged`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileStateChanged.py) | `FileStateChanged`, `BytesFileStateEvent` | bytes file state changed |  | 0 |
| [`BytesFileActivated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileActivated.py) | `FileActivated`, `BytesFileStateChanged` | bytes file activated |  | 0 |
| [`BytesFileConformityChecked`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileConformityChecked.py) | `FileConformityChecked`, `BytesFileStateChanged` | bytes file conformity checked |  | 0 |
| [`BytesFileDisabled`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileDisabled.py) | `FileDisabled`, `BytesFileStateChanged` | bytes file disabled |  | 0 |
| [`BytesFileLocked`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileLocked.py) | `FileLocked`, `BytesFileStateChanged` | bytes file locked |  | 0 |
| [`BytesFilePriorityChanged`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFilePriorityChanged.py) | `FilePriorityChanged`, `BytesFileStateChanged` | bytes file priority changed |  | 0 |
| [`BytesFileUnlocked`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStateEvents/bytesFileUnlocked.py) | `FileUnlocked`, `BytesFileStateChanged` | bytes file unlocked |  | 0 |

### bytesFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileStorageEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStorageEvents/bytesFileStorageEvent.py) | `FileStorageEvent`, `BytesFileEvent` | bytes file storage event |  | 0 |
| [`BytesFileLoaded`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStorageEvents/bytesFileLoaded.py) | `FileLoaded`, `BytesFileStorageEvent` | bytes file loaded |  | 0 |
| [`BytesFileRegistered`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStorageEvents/bytesFileRegistered.py) | `FileRegistered`, `BytesFileStorageEvent` | bytes file registered |  | 0 |
| [`BytesFileSaved`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStorageEvents/bytesFileSaved.py) | `FileSaved`, `BytesFileStorageEvent` | bytes file saved |  | 0 |
| [`BytesFileUnregistered`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileStorageEvents/bytesFileUnregistered.py) | `FileUnregistered`, `BytesFileStorageEvent` | bytes file unregistered |  | 0 |

### bytesFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileTagsEvent`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileTagsEvents/bytesFileTagsEvent.py) | `FileTagsEvent`, `BytesFileEvent` | bytes file tags event |  | 0 |
| [`BytesFileTagAdded`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileTagsEvents/bytesFileTagAdded.py) | `FileTagAdded`, `BytesFileTagsEvent` | bytes file tag added |  | 0 |
| [`BytesFileTagRemoved`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileTagsEvents/bytesFileTagRemoved.py) | `FileTagRemoved`, `BytesFileTagsEvent` | bytes file tag removed |  | 0 |
| [`BytesFileTagsUpdated`](../../../classes/events/fileEvents/bytesFileEvents/bytesFileTagsEvents/bytesFileTagsUpdated.py) | `FileTagsUpdated`, `BytesFileTagsEvent` | bytes file tags updated |  | 0 |

## Erreurs

### bytesFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileError.py) | `BytesFileEvent`, `FileError` | bytes file error |  | 0 |
| [`BytesFileAttributeNotConform`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAttributeNotConform.py) | `FileAttributeNotConform`, `BytesFileError` | bytes file attribute not conform | 422 | 2 |
| [`BytesFileNotConform`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileNotConform.py) | `FileNotConform`, `BytesFileError` | bytes file not conform | 422 | 3 |

### bytesFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileAccessError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileAccessError.py) | `FileAccessError`, `BytesFileError` | bytes file access error | 403 | 2 |
| [`InvalidBytesFileFormat`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/invalidBytesFileFormat.py) | `BytesFileAccessError` | invalid bytes file format | 422 | 2 |
| [`BytesFileAccessDenied`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileAccessDenied.py) | `FileAccessDenied`, `BytesFileAccessError` | bytes file access denied | 403 | 3 |
| [`FailedCheckBytesFileChecksum`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/failedCheckBytesFileChecksum.py) | `FailedCheckFileChecksum`, `BytesFileAccessError` | failed check bytes file checksum | 500 | 2 |
| [`FailedComputeBytesFileChecksum`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/failedComputeBytesFileChecksum.py) | `FailedComputeFileChecksum`, `BytesFileAccessError` | failed compute bytes file checksum | 500 | 2 |
| [`FailedInspectBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/failedInspectBytesFile.py) | `FailedInspectFile`, `BytesFileAccessError` | failed inspect bytes file | 500 | 2 |
| [`FailedReadBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/failedReadBytesFile.py) | `FailedReadFile`, `BytesFileAccessError` | failed read bytes file | 500 | 2 |
| [`InvalidBytesFileChecksum`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/invalidBytesFileChecksum.py) | `InvalidFileChecksum`, `BytesFileAccessError` | invalid bytes file checksum | 422 | 3 |

Attributs ajoutés par `InvalidBytesFileFormat` :

- `expectedFormat` : format expected for the content (str: png, pdf, zip...: see BYTES\_FORMAT\_SIGNATURES), the format found is in targetBytesFormat

### bytesFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileInformationError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/bytesFileInformationError.py) | `FileInformationError`, `BytesFileAccessError` | bytes file information | 500 | 2 |
| [`FailedAnalyzeBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedAnalyzeBytesFile.py) | `BytesFileInformationError` | failed analyze bytes file | 500 | 2 |
| [`FailedCheckBytesFileBinary`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedCheckBytesFileBinary.py) | `BytesFileInformationError` | failed check bytes file binary | 500 | 2 |
| [`FailedGetBytesFileFormat`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileFormat.py) | `BytesFileInformationError` | failed get bytes file format | 500 | 2 |
| [`FailedCheckBytesFileExecutability`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedCheckBytesFileExecutability.py) | `FailedCheckFileExecutability`, `BytesFileInformationError` | failed check bytes file executability | 500 | 2 |
| [`FailedCheckBytesFileExistence`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedCheckBytesFileExistence.py) | `FailedCheckFileExistence`, `BytesFileInformationError` | failed check bytes file existence | 500 | 2 |
| [`FailedCheckBytesFileReadability`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedCheckBytesFileReadability.py) | `FailedCheckFileReadability`, `BytesFileInformationError` | failed check bytes file readability | 500 | 2 |
| [`FailedCheckBytesFileSymlink`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedCheckBytesFileSymlink.py) | `FailedCheckFileSymlink`, `BytesFileInformationError` | failed check bytes file symlink | 500 | 2 |
| [`FailedCheckBytesFileWritability`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedCheckBytesFileWritability.py) | `FailedCheckFileWritability`, `BytesFileInformationError` | failed check bytes file writability | 500 | 2 |
| [`FailedGetBytesFileAccessDatetime`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileAccessDatetime.py) | `FailedGetFileAccessDatetime`, `BytesFileInformationError` | failed get bytes file access datetime | 500 | 2 |
| [`FailedGetBytesFileBaseName`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileBaseName.py) | `FailedGetFileBaseName`, `BytesFileInformationError` | failed get bytes file base name | 500 | 2 |
| [`FailedGetBytesFileCreationDatetime`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileCreationDatetime.py) | `FailedGetFileCreationDatetime`, `BytesFileInformationError` | failed get bytes file creation datetime | 500 | 2 |
| [`FailedGetBytesFileDirectory`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileDirectory.py) | `FailedGetFileDirectory`, `BytesFileInformationError` | failed get bytes file directory | 500 | 2 |
| [`FailedGetBytesFileExtension`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileExtension.py) | `FailedGetFileExtension`, `BytesFileInformationError` | failed get bytes file extension | 500 | 2 |
| [`FailedGetBytesFileModificationDatetime`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileModificationDatetime.py) | `FailedGetFileModificationDatetime`, `BytesFileInformationError` | failed get bytes file modification datetime | 500 | 2 |
| [`FailedGetBytesFileName`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileName.py) | `FailedGetFileName`, `BytesFileInformationError` | failed get bytes file name | 500 | 2 |
| [`FailedGetBytesFilePath`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFilePath.py) | `FailedGetFilePath`, `BytesFileInformationError` | failed get bytes file path | 500 | 2 |
| [`FailedGetBytesFilePermissions`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFilePermissions.py) | `FailedGetFilePermissions`, `BytesFileInformationError` | failed get bytes file permissions | 500 | 2 |
| [`FailedGetBytesFileRealPath`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileRealPath.py) | `FailedGetFileRealPath`, `BytesFileInformationError` | failed get bytes file real path | 500 | 2 |
| [`FailedGetBytesFileSize`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileAccessErrors/bytesFileInformationErrors/failedGetBytesFileSize.py) | `FailedGetFileSize`, `BytesFileInformationError` | failed get bytes file size | 500 | 2 |

### bytesFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileComparisonError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileComparisonErrors/bytesFileComparisonError.py) | `FileComparisonError`, `BytesFileError` | bytes file comparison error | 500 | 2 |
| [`FailedCheckBytesFileDiff`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileComparisonErrors/failedCheckBytesFileDiff.py) | `FailedCheckFileDiff`, `BytesFileComparisonError` | failed check bytes file diff | 500 | 2 |
| [`FailedCheckBytesFileEquality`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileComparisonErrors/failedCheckBytesFileEquality.py) | `FailedCheckFileEquality`, `BytesFileComparisonError` | failed check bytes file equality | 500 | 2 |
| [`IncompatibleBytesFileComparison`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileComparisonErrors/incompatibleBytesFileComparison.py) | `IncompatibleFileComparison`, `BytesFileComparisonError` | incompatible bytes file comparison | 422 | 2 |

### bytesFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileLifeCycleError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/bytesFileLifeCycleError.py) | `FileLifeCycleError`, `BytesFileError` | bytes file life cycle error | 500 | 2 |
| [`BytesFileExpiredError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/bytesFileExpiredError.py) | `FileExpiredError`, `BytesFileLifeCycleError` | bytes file expired error | 410 | 2 |
| [`FailedCloneBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/failedCloneBytesFile.py) | `FailedCloneFile`, `BytesFileLifeCycleError` | failed clone bytes file | 500 | 2 |
| [`FailedCreateBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/failedCreateBytesFile.py) | `FailedCreateFile`, `BytesFileLifeCycleError` | failed create bytes file | 500 | 2 |
| [`FailedInitializeBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/failedInitializeBytesFile.py) | `FailedInitializeFile`, `BytesFileLifeCycleError` | failed initialize bytes file | 500 | 2 |
| [`FailedResetBytesFileTimeToLive`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/failedResetBytesFileTimeToLive.py) | `FailedResetFileTimeToLive`, `BytesFileLifeCycleError` | failed reset bytes file time to live | 500 | 2 |
| [`FailedUpdateBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/failedUpdateBytesFile.py) | `FailedUpdateFile`, `BytesFileLifeCycleError` | failed update bytes file | 500 | 2 |
| [`FailedUpdateBytesFileTimeToLive`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileLifeCycleErrors/failedUpdateBytesFileTimeToLive.py) | `FailedUpdateFileTimeToLive`, `BytesFileLifeCycleError` | failed update bytes file time to live | 500 | 2 |

### bytesFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileMetadataError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileMetadataErrors/bytesFileMetadataError.py) | `FileMetadataError`, `BytesFileError` | bytes file metadata error | 500 | 2 |
| [`FailedUpdateBytesFileDescription`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileMetadataErrors/failedUpdateBytesFileDescription.py) | `FailedUpdateFileDescription`, `BytesFileMetadataError` | failed update bytes file description | 500 | 2 |
| [`FailedUpdateBytesFileExtraData`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileMetadataErrors/failedUpdateBytesFileExtraData.py) | `FailedUpdateFileExtraData`, `BytesFileMetadataError` | failed update bytes file extra data | 500 | 2 |
| [`FailedUpdateBytesFileIdentity`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileMetadataErrors/failedUpdateBytesFileIdentity.py) | `FailedUpdateFileIdentity`, `BytesFileMetadataError` | failed update bytes file identity | 500 | 2 |
| [`FailedUpdateBytesFilePath`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileMetadataErrors/failedUpdateBytesFilePath.py) | `FailedUpdateFilePath`, `BytesFileMetadataError` | failed update bytes file path | 500 | 2 |
| [`FailedUpdateBytesFileSourceName`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileMetadataErrors/failedUpdateBytesFileSourceName.py) | `FailedUpdateFileSourceName`, `BytesFileMetadataError` | failed update bytes file source name | 500 | 2 |

### bytesFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileOperationError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileOperationError.py) | `FileOperationError`, `BytesFileError` | bytes file operation error |  | 0 |
| [`BytesFileAlreadyExists`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileAlreadyExists.py) | `FileAlreadyExists`, `BytesFileOperationError` | bytes file already exists | 409 | 2 |
| [`BytesFileNotFound`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileNotFound.py) | `FileNotFound`, `BytesFileOperationError` | bytes file not found | 404 | 2 |

### bytesFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileManipulationError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileManipulationErrors/bytesFileManipulationError.py) | `FileManipulationError`, `BytesFileOperationError` | bytes file manipulation error | 500 | 2 |
| [`FailedCopyBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileManipulationErrors/failedCopyBytesFile.py) | `FailedCopyFile`, `BytesFileManipulationError` | failed copy bytes file | 500 | 2 |
| [`FailedDeleteBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileManipulationErrors/failedDeleteBytesFile.py) | `FailedDeleteFile`, `BytesFileManipulationError` | failed delete bytes file | 500 | 2 |
| [`FailedMoveBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileManipulationErrors/failedMoveBytesFile.py) | `FailedMoveFile`, `BytesFileManipulationError` | failed move bytes file | 500 | 2 |
| [`FailedRenameBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileManipulationErrors/failedRenameBytesFile.py) | `FailedRenameFile`, `BytesFileManipulationError` | failed rename bytes file | 500 | 2 |

### bytesFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileWriteError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileWriteErrors/bytesFileWriteError.py) | `FileWriteError`, `BytesFileOperationError` | bytes file write error | 500 | 2 |
| [`InvalidBytesFileData`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileWriteErrors/invalidBytesFileData.py) | `BytesFileWriteError` | invalid bytes file data | 422 | 2 |
| [`FailedAppendBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileWriteErrors/failedAppendBytesFile.py) | `FailedAppendFile`, `BytesFileWriteError` | failed append bytes file | 500 | 2 |
| [`FailedWriteBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileOperationErrors/bytesFileWriteErrors/failedWriteBytesFile.py) | `FailedWriteFile`, `BytesFileWriteError` | failed write bytes file | 500 | 2 |

### bytesFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileSerializationError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileSerializationErrors/bytesFileSerializationError.py) | `FileSerializationError`, `BytesFileError` | bytes file serialization error | 500 | 2 |
| [`FailedDeserializeBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileSerializationErrors/failedDeserializeBytesFile.py) | `FailedDeserializeFile`, `BytesFileSerializationError` | failed deserialize bytes file | 422 | 2 |
| [`FailedSerializeBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileSerializationErrors/failedSerializeBytesFile.py) | `FailedSerializeFile`, `BytesFileSerializationError` | failed serialize bytes file | 500 | 2 |

### bytesFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileStateError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/bytesFileStateError.py) | `FileStateError`, `BytesFileError` | bytes file state error |  | 0 |
| [`BytesFileActiveError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/bytesFileActiveError.py) | `FileActiveError`, `BytesFileStateError` | bytes file active error | 409 | 2 |
| [`BytesFileInactiveError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/bytesFileInactiveError.py) | `FileInactiveError`, `BytesFileStateError` | bytes file inactive error | 409 | 2 |
| [`BytesFileLockedError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/bytesFileLockedError.py) | `FileLockedError`, `BytesFileStateError` | bytes file locked error | 423 | 2 |
| [`BytesFilePriorityError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/bytesFilePriorityError.py) | `FilePriorityError`, `BytesFileStateError` | bytes file priority error | 403 | 2 |
| [`BytesFileReadOnlyError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/bytesFileReadOnlyError.py) | `FileReadOnlyError`, `BytesFileStateError` | bytes file read only error | 403 | 2 |
| [`BytesFileUnlockedError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/bytesFileUnlockedError.py) | `FileUnlockedError`, `BytesFileStateError` | bytes file unlocked error | 409 | 2 |
| [`FailedActivateBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/failedActivateBytesFile.py) | `FailedActivateFile`, `BytesFileStateError` | failed activate bytes file | 500 | 2 |
| [`FailedChangeBytesFilePriority`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/failedChangeBytesFilePriority.py) | `FailedChangeFilePriority`, `BytesFileStateError` | failed change bytes file priority | 500 | 2 |
| [`FailedChangeBytesFileState`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/failedChangeBytesFileState.py) | `FailedChangeFileState`, `BytesFileStateError` | failed change bytes file state | 500 | 2 |
| [`FailedCheckBytesFileConformity`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/failedCheckBytesFileConformity.py) | `FailedCheckFileConformity`, `BytesFileStateError` | failed check bytes file conformity | 500 | 2 |
| [`FailedDisableBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/failedDisableBytesFile.py) | `FailedDisableFile`, `BytesFileStateError` | failed disable bytes file | 500 | 2 |
| [`FailedLockBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/failedLockBytesFile.py) | `FailedLockFile`, `BytesFileStateError` | failed lock bytes file | 500 | 2 |
| [`FailedUnlockBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStateErrors/failedUnlockBytesFile.py) | `FailedUnlockFile`, `BytesFileStateError` | failed unlock bytes file | 500 | 2 |

### bytesFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileStorageError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStorageErrors/bytesFileStorageError.py) | `FileStorageError`, `BytesFileError` | bytes file storage error | 500 | 2 |
| [`FailedLoadBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStorageErrors/failedLoadBytesFile.py) | `FailedLoadFile`, `BytesFileStorageError` | failed load bytes file | 500 | 2 |
| [`FailedRegisterBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStorageErrors/failedRegisterBytesFile.py) | `FailedRegisterFile`, `BytesFileStorageError` | failed register bytes file | 500 | 2 |
| [`FailedSaveBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStorageErrors/failedSaveBytesFile.py) | `FailedSaveFile`, `BytesFileStorageError` | failed save bytes file | 500 | 2 |
| [`FailedUnregisterBytesFile`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileStorageErrors/failedUnregisterBytesFile.py) | `FailedUnregisterFile`, `BytesFileStorageError` | failed unregister bytes file | 500 | 2 |

### bytesFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesFileTagsError`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileTagsErrors/bytesFileTagsError.py) | `FileTagsError`, `BytesFileError` | bytes file tags error | 500 | 2 |
| [`FailedAddBytesFileTag`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileTagsErrors/failedAddBytesFileTag.py) | `FailedAddFileTag`, `BytesFileTagsError` | failed add bytes file tag | 500 | 2 |
| [`FailedRemoveBytesFileTag`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileTagsErrors/failedRemoveBytesFileTag.py) | `FailedRemoveFileTag`, `BytesFileTagsError` | failed remove bytes file tag | 500 | 2 |
| [`FailedUpdateBytesFileTags`](../../../classes/events/errors/fileErrors/bytesFileErrors/bytesFileTagsErrors/failedUpdateBytesFileTags.py) | `FailedUpdateFileTags`, `BytesFileTagsError` | failed update bytes file tags | 500 | 2 |
