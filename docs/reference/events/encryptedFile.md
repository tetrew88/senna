# Référence : events et erreurs, `encryptedFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### encryptedFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileEvent.py) | `FileEvent` | encrypted file event |  | 0 |

Attributs ajoutés par `EncryptedFileEvent` :

- `targetEncryptedIsAnalyzed` : encryptedIsAnalyzed of the target encrypted file (bool)
- `targetEncryptedFormat` : encryptedFormat of the target encrypted file (str("": format not recognized))
- `targetEncryptedIsValid` : encryptedIsValid of the target encrypted file (bool)

### encryptedFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileAccessEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileAccessEvents/encryptedFileAccessEvent.py) | `FileAccessEvent`, `EncryptedFileEvent` | encrypted file access event |  | 0 |
| [`EncryptedFileAnalyzed`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileAccessEvents/encryptedFileAnalyzed.py) | `EncryptedFileAccessEvent` | encrypted file analyzed |  | 0 |
| [`EncryptedFileChecksumComputed`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileAccessEvents/encryptedFileChecksumComputed.py) | `FileChecksumComputed`, `EncryptedFileAccessEvent` | encrypted file checksum computed |  | 0 |
| [`EncryptedFileChecksumVerified`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileAccessEvents/encryptedFileChecksumVerified.py) | `FileChecksumVerified`, `EncryptedFileAccessEvent` | encrypted file checksum verified |  | 0 |
| [`EncryptedFileInspected`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileAccessEvents/encryptedFileInspected.py) | `FileInspected`, `EncryptedFileAccessEvent` | encrypted file inspected |  | 0 |
| [`EncryptedFileRead`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileAccessEvents/encryptedFileRead.py) | `FileRead`, `EncryptedFileAccessEvent` | encrypted file read |  | 0 |

### encryptedFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileComparisonEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileComparisonEvents/encryptedFileComparisonEvent.py) | `FileComparisonEvent`, `EncryptedFileEvent` | encrypted file comparison event |  | 0 |
| [`EncryptedFileDiffChecked`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileComparisonEvents/encryptedFileDiffChecked.py) | `FileDiffChecked`, `EncryptedFileComparisonEvent` | encrypted file diff checked |  | 0 |
| [`EncryptedFileEqualityChecked`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileComparisonEvents/encryptedFileEqualityChecked.py) | `FileEqualityChecked`, `EncryptedFileComparisonEvent` | encrypted file equality checked |  | 0 |

### encryptedFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileLifeCycleEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileLifeCycleEvent.py) | `FileLifeCycleEvent`, `EncryptedFileEvent` | encrypted file life cycle event |  | 0 |
| [`EncryptedFileCloned`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileCloned.py) | `FileCloned`, `EncryptedFileLifeCycleEvent` | encrypted file cloned |  | 0 |
| [`EncryptedFileCreated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileCreated.py) | `FileCreated`, `EncryptedFileLifeCycleEvent` | encrypted file created |  | 0 |
| [`EncryptedFileExpired`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileExpired.py) | `FileExpired`, `EncryptedFileLifeCycleEvent` | encrypted file expired |  | 0 |
| [`EncryptedFileInitialized`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileInitialized.py) | `FileInitialized`, `EncryptedFileLifeCycleEvent` | encrypted file initialized |  | 0 |
| [`EncryptedFileTimeToLiveUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileTimeToLiveUpdated.py) | `FileTimeToLiveUpdated`, `EncryptedFileLifeCycleEvent` | encrypted file time to live updated |  | 0 |
| [`EncryptedFileUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileUpdated.py) | `FileUpdated`, `EncryptedFileLifeCycleEvent` | encrypted file updated |  | 0 |
| [`EncryptedFileTimeToLiveResetted`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileLifeCycleEvents/encryptedFileTimeToLiveResetted.py) | `FileTimeToLiveResetted`, `EncryptedFileTimeToLiveUpdated` | encrypted file time to live resetted |  | 0 |

### encryptedFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileMetadataEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileMetadataEvents/encryptedFileMetadataEvent.py) | `FileMetadataEvent`, `EncryptedFileEvent` | encrypted file metadata event |  | 0 |
| [`EncryptedFileDescriptionUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileMetadataEvents/encryptedFileDescriptionUpdated.py) | `FileDescriptionUpdated`, `EncryptedFileMetadataEvent` | encrypted file description updated |  | 0 |
| [`EncryptedFileExtraDataUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileMetadataEvents/encryptedFileExtraDataUpdated.py) | `FileExtraDataUpdated`, `EncryptedFileMetadataEvent` | encrypted file extra data updated |  | 0 |
| [`EncryptedFileIdentityUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileMetadataEvents/encryptedFileIdentityUpdated.py) | `FileIdentityUpdated`, `EncryptedFileMetadataEvent` | encrypted file identity updated |  | 0 |
| [`EncryptedFilePathUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileMetadataEvents/encryptedFilePathUpdated.py) | `FilePathUpdated`, `EncryptedFileMetadataEvent` | encrypted file path updated |  | 0 |
| [`EncryptedFileSourceNameUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileMetadataEvents/encryptedFileSourceNameUpdated.py) | `FileSourceNameUpdated`, `EncryptedFileMetadataEvent` | encrypted file source name updated |  | 0 |

### encryptedFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileOperationEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileOperationEvent.py) | `FileOperationEvent`, `EncryptedFileEvent` | encrypted file operation event |  | 0 |

### encryptedFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileManipulationEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileManipulationEvents/encryptedFileManipulationEvent.py) | `FileManipulationEvent`, `EncryptedFileOperationEvent` | encrypted file manipulation event |  | 0 |
| [`EncryptedFileCopied`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileManipulationEvents/encryptedFileCopied.py) | `FileCopied`, `EncryptedFileManipulationEvent` | encrypted file copied |  | 0 |
| [`EncryptedFileDeleted`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileManipulationEvents/encryptedFileDeleted.py) | `FileDeleted`, `EncryptedFileManipulationEvent` | encrypted file deleted |  | 0 |
| [`EncryptedFileMoved`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileManipulationEvents/encryptedFileMoved.py) | `FileMoved`, `EncryptedFileManipulationEvent` | encrypted file moved |  | 0 |
| [`EncryptedFileRenamed`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileManipulationEvents/encryptedFileRenamed.py) | `FileRenamed`, `EncryptedFileManipulationEvent` | encrypted file renamed |  | 0 |

### encryptedFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileWriteEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileWriteEvents/encryptedFileWriteEvent.py) | `FileWriteEvent`, `EncryptedFileOperationEvent` | encrypted file write event |  | 0 |
| [`EncryptedFileAppended`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileWriteEvents/encryptedFileAppended.py) | `FileAppended`, `EncryptedFileWriteEvent` | encrypted file appended |  | 0 |
| [`EncryptedFileWritten`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileOperationEvents/encryptedFileWriteEvents/encryptedFileWritten.py) | `FileWritten`, `EncryptedFileWriteEvent` | encrypted file written |  | 0 |

### encryptedFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileSerializationEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileSerializationEvents/encryptedFileSerializationEvent.py) | `FileSerializationEvent`, `EncryptedFileEvent` | encrypted file serialization event |  | 0 |
| [`EncryptedFileDeserialized`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileSerializationEvents/encryptedFileDeserialized.py) | `FileDeserialized`, `EncryptedFileSerializationEvent` | encrypted file deserialized |  | 0 |
| [`EncryptedFileSerialized`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileSerializationEvents/encryptedFileSerialized.py) | `FileSerialized`, `EncryptedFileSerializationEvent` | encrypted file serialized |  | 0 |

### encryptedFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileStateEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileStateEvent.py) | `FileStateEvent`, `EncryptedFileEvent` | encrypted file state event |  | 0 |
| [`EncryptedFileModificationDenied`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileModificationDenied.py) | `FileModificationDenied`, `EncryptedFileStateEvent` | encrypted file modification denied |  | 2 |
| [`EncryptedFileStateChanged`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileStateChanged.py) | `FileStateChanged`, `EncryptedFileStateEvent` | encrypted file state changed |  | 0 |
| [`EncryptedFileActivated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileActivated.py) | `FileActivated`, `EncryptedFileStateChanged` | encrypted file activated |  | 0 |
| [`EncryptedFileConformityChecked`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileConformityChecked.py) | `FileConformityChecked`, `EncryptedFileStateChanged` | encrypted file conformity checked |  | 0 |
| [`EncryptedFileDisabled`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileDisabled.py) | `FileDisabled`, `EncryptedFileStateChanged` | encrypted file disabled |  | 0 |
| [`EncryptedFileLocked`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileLocked.py) | `FileLocked`, `EncryptedFileStateChanged` | encrypted file locked |  | 0 |
| [`EncryptedFilePriorityChanged`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFilePriorityChanged.py) | `FilePriorityChanged`, `EncryptedFileStateChanged` | encrypted file priority changed |  | 0 |
| [`EncryptedFileUnlocked`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStateEvents/encryptedFileUnlocked.py) | `FileUnlocked`, `EncryptedFileStateChanged` | encrypted file unlocked |  | 0 |

### encryptedFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileStorageEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStorageEvents/encryptedFileStorageEvent.py) | `FileStorageEvent`, `EncryptedFileEvent` | encrypted file storage event |  | 0 |
| [`EncryptedFileLoaded`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStorageEvents/encryptedFileLoaded.py) | `FileLoaded`, `EncryptedFileStorageEvent` | encrypted file loaded |  | 0 |
| [`EncryptedFileRegistered`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStorageEvents/encryptedFileRegistered.py) | `FileRegistered`, `EncryptedFileStorageEvent` | encrypted file registered |  | 0 |
| [`EncryptedFileSaved`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStorageEvents/encryptedFileSaved.py) | `FileSaved`, `EncryptedFileStorageEvent` | encrypted file saved |  | 0 |
| [`EncryptedFileUnregistered`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileStorageEvents/encryptedFileUnregistered.py) | `FileUnregistered`, `EncryptedFileStorageEvent` | encrypted file unregistered |  | 0 |

### encryptedFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileTagsEvent`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileTagsEvents/encryptedFileTagsEvent.py) | `FileTagsEvent`, `EncryptedFileEvent` | encrypted file tags event |  | 0 |
| [`EncryptedFileTagAdded`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileTagsEvents/encryptedFileTagAdded.py) | `FileTagAdded`, `EncryptedFileTagsEvent` | encrypted file tag added |  | 0 |
| [`EncryptedFileTagRemoved`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileTagsEvents/encryptedFileTagRemoved.py) | `FileTagRemoved`, `EncryptedFileTagsEvent` | encrypted file tag removed |  | 0 |
| [`EncryptedFileTagsUpdated`](../../../classes/events/fileEvents/encryptedFileEvents/encryptedFileTagsEvents/encryptedFileTagsUpdated.py) | `FileTagsUpdated`, `EncryptedFileTagsEvent` | encrypted file tags updated |  | 0 |

## Erreurs

### encryptedFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileError.py) | `EncryptedFileEvent`, `FileError` | encrypted file error |  | 0 |
| [`EncryptedFileAttributeNotConform`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAttributeNotConform.py) | `FileAttributeNotConform`, `EncryptedFileError` | encrypted file attribute not conform | 422 | 2 |
| [`EncryptedFileNotConform`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileNotConform.py) | `FileNotConform`, `EncryptedFileError` | encrypted file not conform | 422 | 3 |

### encryptedFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileAccessError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileAccessError.py) | `FileAccessError`, `EncryptedFileError` | encrypted file access error | 403 | 2 |
| [`InvalidEncryptedFileFormat`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/invalidEncryptedFileFormat.py) | `EncryptedFileAccessError` | invalid encrypted file format | 422 | 2 |
| [`EncryptedFileAccessDenied`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileAccessDenied.py) | `FileAccessDenied`, `EncryptedFileAccessError` | encrypted file access denied | 403 | 3 |
| [`FailedCheckEncryptedFileChecksum`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/failedCheckEncryptedFileChecksum.py) | `FailedCheckFileChecksum`, `EncryptedFileAccessError` | failed check encrypted file checksum | 500 | 2 |
| [`FailedComputeEncryptedFileChecksum`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/failedComputeEncryptedFileChecksum.py) | `FailedComputeFileChecksum`, `EncryptedFileAccessError` | failed compute encrypted file checksum | 500 | 2 |
| [`FailedInspectEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/failedInspectEncryptedFile.py) | `FailedInspectFile`, `EncryptedFileAccessError` | failed inspect encrypted file | 500 | 2 |
| [`FailedReadEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/failedReadEncryptedFile.py) | `FailedReadFile`, `EncryptedFileAccessError` | failed read encrypted file | 500 | 2 |
| [`InvalidEncryptedFileChecksum`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/invalidEncryptedFileChecksum.py) | `InvalidFileChecksum`, `EncryptedFileAccessError` | invalid encrypted file checksum | 422 | 3 |

Attributs ajoutés par `InvalidEncryptedFileFormat` :

- `expectedFormat` : format expected for the content (str: png, pdf, zip...: see BYTES\_FORMAT\_SIGNATURES), the format found is in targetEncryptedFormat

### encryptedFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileInformationError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/encryptedFileInformationError.py) | `FileInformationError`, `EncryptedFileAccessError` | encrypted file information | 500 | 2 |
| [`FailedAnalyzeEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedAnalyzeEncryptedFile.py) | `EncryptedFileInformationError` | failed analyze encrypted file | 500 | 2 |
| [`FailedCheckEncryptedFileEncryption`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedCheckEncryptedFileEncryption.py) | `EncryptedFileInformationError` | failed check encrypted file encryption | 500 | 2 |
| [`FailedGetEncryptedFileFormat`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileFormat.py) | `EncryptedFileInformationError` | failed get encrypted file format | 500 | 2 |
| [`FailedCheckEncryptedFileExecutability`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedCheckEncryptedFileExecutability.py) | `FailedCheckFileExecutability`, `EncryptedFileInformationError` | failed check encrypted file executability | 500 | 2 |
| [`FailedCheckEncryptedFileExistence`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedCheckEncryptedFileExistence.py) | `FailedCheckFileExistence`, `EncryptedFileInformationError` | failed check encrypted file existence | 500 | 2 |
| [`FailedCheckEncryptedFileReadability`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedCheckEncryptedFileReadability.py) | `FailedCheckFileReadability`, `EncryptedFileInformationError` | failed check encrypted file readability | 500 | 2 |
| [`FailedCheckEncryptedFileSymlink`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedCheckEncryptedFileSymlink.py) | `FailedCheckFileSymlink`, `EncryptedFileInformationError` | failed check encrypted file symlink | 500 | 2 |
| [`FailedCheckEncryptedFileWritability`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedCheckEncryptedFileWritability.py) | `FailedCheckFileWritability`, `EncryptedFileInformationError` | failed check encrypted file writability | 500 | 2 |
| [`FailedGetEncryptedFileAccessDatetime`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileAccessDatetime.py) | `FailedGetFileAccessDatetime`, `EncryptedFileInformationError` | failed get encrypted file access datetime | 500 | 2 |
| [`FailedGetEncryptedFileBaseName`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileBaseName.py) | `FailedGetFileBaseName`, `EncryptedFileInformationError` | failed get encrypted file base name | 500 | 2 |
| [`FailedGetEncryptedFileCreationDatetime`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileCreationDatetime.py) | `FailedGetFileCreationDatetime`, `EncryptedFileInformationError` | failed get encrypted file creation datetime | 500 | 2 |
| [`FailedGetEncryptedFileDirectory`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileDirectory.py) | `FailedGetFileDirectory`, `EncryptedFileInformationError` | failed get encrypted file directory | 500 | 2 |
| [`FailedGetEncryptedFileExtension`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileExtension.py) | `FailedGetFileExtension`, `EncryptedFileInformationError` | failed get encrypted file extension | 500 | 2 |
| [`FailedGetEncryptedFileModificationDatetime`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileModificationDatetime.py) | `FailedGetFileModificationDatetime`, `EncryptedFileInformationError` | failed get encrypted file modification datetime | 500 | 2 |
| [`FailedGetEncryptedFileName`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileName.py) | `FailedGetFileName`, `EncryptedFileInformationError` | failed get encrypted file name | 500 | 2 |
| [`FailedGetEncryptedFilePath`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFilePath.py) | `FailedGetFilePath`, `EncryptedFileInformationError` | failed get encrypted file path | 500 | 2 |
| [`FailedGetEncryptedFilePermissions`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFilePermissions.py) | `FailedGetFilePermissions`, `EncryptedFileInformationError` | failed get encrypted file permissions | 500 | 2 |
| [`FailedGetEncryptedFileRealPath`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileRealPath.py) | `FailedGetFileRealPath`, `EncryptedFileInformationError` | failed get encrypted file real path | 500 | 2 |
| [`FailedGetEncryptedFileSize`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileAccessErrors/encryptedFileInformationErrors/failedGetEncryptedFileSize.py) | `FailedGetFileSize`, `EncryptedFileInformationError` | failed get encrypted file size | 500 | 2 |

### encryptedFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileComparisonError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileComparisonErrors/encryptedFileComparisonError.py) | `FileComparisonError`, `EncryptedFileError` | encrypted file comparison error | 500 | 2 |
| [`FailedCheckEncryptedFileDiff`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileComparisonErrors/failedCheckEncryptedFileDiff.py) | `FailedCheckFileDiff`, `EncryptedFileComparisonError` | failed check encrypted file diff | 500 | 2 |
| [`FailedCheckEncryptedFileEquality`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileComparisonErrors/failedCheckEncryptedFileEquality.py) | `FailedCheckFileEquality`, `EncryptedFileComparisonError` | failed check encrypted file equality | 500 | 2 |
| [`IncompatibleEncryptedFileComparison`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileComparisonErrors/incompatibleEncryptedFileComparison.py) | `IncompatibleFileComparison`, `EncryptedFileComparisonError` | incompatible encrypted file comparison | 422 | 2 |

### encryptedFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileLifeCycleError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/encryptedFileLifeCycleError.py) | `FileLifeCycleError`, `EncryptedFileError` | encrypted file life cycle error | 500 | 2 |
| [`EncryptedFileExpiredError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/encryptedFileExpiredError.py) | `FileExpiredError`, `EncryptedFileLifeCycleError` | encrypted file expired error | 410 | 2 |
| [`FailedCloneEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/failedCloneEncryptedFile.py) | `FailedCloneFile`, `EncryptedFileLifeCycleError` | failed clone encrypted file | 500 | 2 |
| [`FailedCreateEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/failedCreateEncryptedFile.py) | `FailedCreateFile`, `EncryptedFileLifeCycleError` | failed create encrypted file | 500 | 2 |
| [`FailedInitializeEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/failedInitializeEncryptedFile.py) | `FailedInitializeFile`, `EncryptedFileLifeCycleError` | failed initialize encrypted file | 500 | 2 |
| [`FailedResetEncryptedFileTimeToLive`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/failedResetEncryptedFileTimeToLive.py) | `FailedResetFileTimeToLive`, `EncryptedFileLifeCycleError` | failed reset encrypted file time to live | 500 | 2 |
| [`FailedUpdateEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/failedUpdateEncryptedFile.py) | `FailedUpdateFile`, `EncryptedFileLifeCycleError` | failed update encrypted file | 500 | 2 |
| [`FailedUpdateEncryptedFileTimeToLive`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileLifeCycleErrors/failedUpdateEncryptedFileTimeToLive.py) | `FailedUpdateFileTimeToLive`, `EncryptedFileLifeCycleError` | failed update encrypted file time to live | 500 | 2 |

### encryptedFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileMetadataError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileMetadataErrors/encryptedFileMetadataError.py) | `FileMetadataError`, `EncryptedFileError` | encrypted file metadata error | 500 | 2 |
| [`FailedUpdateEncryptedFileDescription`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileMetadataErrors/failedUpdateEncryptedFileDescription.py) | `FailedUpdateFileDescription`, `EncryptedFileMetadataError` | failed update encrypted file description | 500 | 2 |
| [`FailedUpdateEncryptedFileExtraData`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileMetadataErrors/failedUpdateEncryptedFileExtraData.py) | `FailedUpdateFileExtraData`, `EncryptedFileMetadataError` | failed update encrypted file extra data | 500 | 2 |
| [`FailedUpdateEncryptedFileIdentity`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileMetadataErrors/failedUpdateEncryptedFileIdentity.py) | `FailedUpdateFileIdentity`, `EncryptedFileMetadataError` | failed update encrypted file identity | 500 | 2 |
| [`FailedUpdateEncryptedFilePath`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileMetadataErrors/failedUpdateEncryptedFilePath.py) | `FailedUpdateFilePath`, `EncryptedFileMetadataError` | failed update encrypted file path | 500 | 2 |
| [`FailedUpdateEncryptedFileSourceName`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileMetadataErrors/failedUpdateEncryptedFileSourceName.py) | `FailedUpdateFileSourceName`, `EncryptedFileMetadataError` | failed update encrypted file source name | 500 | 2 |

### encryptedFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileOperationError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileOperationError.py) | `FileOperationError`, `EncryptedFileError` | encrypted file operation error |  | 0 |
| [`EncryptedFileAlreadyExists`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileAlreadyExists.py) | `FileAlreadyExists`, `EncryptedFileOperationError` | encrypted file already exists | 409 | 2 |
| [`EncryptedFileNotFound`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileNotFound.py) | `FileNotFound`, `EncryptedFileOperationError` | encrypted file not found | 404 | 2 |

### encryptedFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileManipulationError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileManipulationErrors/encryptedFileManipulationError.py) | `FileManipulationError`, `EncryptedFileOperationError` | encrypted file manipulation error | 500 | 2 |
| [`FailedCopyEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileManipulationErrors/failedCopyEncryptedFile.py) | `FailedCopyFile`, `EncryptedFileManipulationError` | failed copy encrypted file | 500 | 2 |
| [`FailedDeleteEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileManipulationErrors/failedDeleteEncryptedFile.py) | `FailedDeleteFile`, `EncryptedFileManipulationError` | failed delete encrypted file | 500 | 2 |
| [`FailedMoveEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileManipulationErrors/failedMoveEncryptedFile.py) | `FailedMoveFile`, `EncryptedFileManipulationError` | failed move encrypted file | 500 | 2 |
| [`FailedRenameEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileManipulationErrors/failedRenameEncryptedFile.py) | `FailedRenameFile`, `EncryptedFileManipulationError` | failed rename encrypted file | 500 | 2 |

### encryptedFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileWriteError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileWriteErrors/encryptedFileWriteError.py) | `FileWriteError`, `EncryptedFileOperationError` | encrypted file write error | 500 | 2 |
| [`InvalidEncryptedFileData`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileWriteErrors/invalidEncryptedFileData.py) | `EncryptedFileWriteError` | invalid encrypted file data | 422 | 2 |
| [`FailedAppendEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileWriteErrors/failedAppendEncryptedFile.py) | `FailedAppendFile`, `EncryptedFileWriteError` | failed append encrypted file | 500 | 2 |
| [`FailedWriteEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileOperationErrors/encryptedFileWriteErrors/failedWriteEncryptedFile.py) | `FailedWriteFile`, `EncryptedFileWriteError` | failed write encrypted file | 500 | 2 |

### encryptedFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileSerializationError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileSerializationErrors/encryptedFileSerializationError.py) | `FileSerializationError`, `EncryptedFileError` | encrypted file serialization error | 500 | 2 |
| [`FailedDeserializeEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileSerializationErrors/failedDeserializeEncryptedFile.py) | `FailedDeserializeFile`, `EncryptedFileSerializationError` | failed deserialize encrypted file | 422 | 2 |
| [`FailedSerializeEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileSerializationErrors/failedSerializeEncryptedFile.py) | `FailedSerializeFile`, `EncryptedFileSerializationError` | failed serialize encrypted file | 500 | 2 |

### encryptedFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileStateError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/encryptedFileStateError.py) | `FileStateError`, `EncryptedFileError` | encrypted file state error |  | 0 |
| [`EncryptedFileActiveError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/encryptedFileActiveError.py) | `FileActiveError`, `EncryptedFileStateError` | encrypted file active error | 409 | 2 |
| [`EncryptedFileInactiveError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/encryptedFileInactiveError.py) | `FileInactiveError`, `EncryptedFileStateError` | encrypted file inactive error | 409 | 2 |
| [`EncryptedFileLockedError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/encryptedFileLockedError.py) | `FileLockedError`, `EncryptedFileStateError` | encrypted file locked error | 423 | 2 |
| [`EncryptedFilePriorityError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/encryptedFilePriorityError.py) | `FilePriorityError`, `EncryptedFileStateError` | encrypted file priority error | 403 | 2 |
| [`EncryptedFileReadOnlyError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/encryptedFileReadOnlyError.py) | `FileReadOnlyError`, `EncryptedFileStateError` | encrypted file read only error | 403 | 2 |
| [`EncryptedFileUnlockedError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/encryptedFileUnlockedError.py) | `FileUnlockedError`, `EncryptedFileStateError` | encrypted file unlocked error | 409 | 2 |
| [`FailedActivateEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/failedActivateEncryptedFile.py) | `FailedActivateFile`, `EncryptedFileStateError` | failed activate encrypted file | 500 | 2 |
| [`FailedChangeEncryptedFilePriority`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/failedChangeEncryptedFilePriority.py) | `FailedChangeFilePriority`, `EncryptedFileStateError` | failed change encrypted file priority | 500 | 2 |
| [`FailedChangeEncryptedFileState`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/failedChangeEncryptedFileState.py) | `FailedChangeFileState`, `EncryptedFileStateError` | failed change encrypted file state | 500 | 2 |
| [`FailedCheckEncryptedFileConformity`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/failedCheckEncryptedFileConformity.py) | `FailedCheckFileConformity`, `EncryptedFileStateError` | failed check encrypted file conformity | 500 | 2 |
| [`FailedDisableEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/failedDisableEncryptedFile.py) | `FailedDisableFile`, `EncryptedFileStateError` | failed disable encrypted file | 500 | 2 |
| [`FailedLockEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/failedLockEncryptedFile.py) | `FailedLockFile`, `EncryptedFileStateError` | failed lock encrypted file | 500 | 2 |
| [`FailedUnlockEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStateErrors/failedUnlockEncryptedFile.py) | `FailedUnlockFile`, `EncryptedFileStateError` | failed unlock encrypted file | 500 | 2 |

### encryptedFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileStorageError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStorageErrors/encryptedFileStorageError.py) | `FileStorageError`, `EncryptedFileError` | encrypted file storage error | 500 | 2 |
| [`FailedLoadEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStorageErrors/failedLoadEncryptedFile.py) | `FailedLoadFile`, `EncryptedFileStorageError` | failed load encrypted file | 500 | 2 |
| [`FailedRegisterEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStorageErrors/failedRegisterEncryptedFile.py) | `FailedRegisterFile`, `EncryptedFileStorageError` | failed register encrypted file | 500 | 2 |
| [`FailedSaveEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStorageErrors/failedSaveEncryptedFile.py) | `FailedSaveFile`, `EncryptedFileStorageError` | failed save encrypted file | 500 | 2 |
| [`FailedUnregisterEncryptedFile`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileStorageErrors/failedUnregisterEncryptedFile.py) | `FailedUnregisterFile`, `EncryptedFileStorageError` | failed unregister encrypted file | 500 | 2 |

### encryptedFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedFileTagsError`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileTagsErrors/encryptedFileTagsError.py) | `FileTagsError`, `EncryptedFileError` | encrypted file tags error | 500 | 2 |
| [`FailedAddEncryptedFileTag`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileTagsErrors/failedAddEncryptedFileTag.py) | `FailedAddFileTag`, `EncryptedFileTagsError` | failed add encrypted file tag | 500 | 2 |
| [`FailedRemoveEncryptedFileTag`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileTagsErrors/failedRemoveEncryptedFileTag.py) | `FailedRemoveFileTag`, `EncryptedFileTagsError` | failed remove encrypted file tag | 500 | 2 |
| [`FailedUpdateEncryptedFileTags`](../../../classes/events/errors/fileErrors/encryptedFileErrors/encryptedFileTagsErrors/failedUpdateEncryptedFileTags.py) | `FailedUpdateFileTags`, `EncryptedFileTagsError` | failed update encrypted file tags | 500 | 2 |
