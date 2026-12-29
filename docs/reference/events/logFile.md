# Référence : events et erreurs, `logFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### logFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileEvent`](../../../classes/events/fileEvents/logFileEvents/logFileEvent.py) | `FileEvent` | log file event |  | 0 |

Attributs ajoutés par `LogFileEvent` :

- `targetLogIsValid` : logIsValid of the target log file (bool)
- `targetLogEntryCount` : logEntryCount of the target log file (int(-1: log not analyzed))
- `targetLogDamagedLineCount` : logDamagedLineCount of the target log file (int(-1: log not analyzed))

### logFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileAccessEvent`](../../../classes/events/fileEvents/logFileEvents/logFileAccessEvents/logFileAccessEvent.py) | `FileAccessEvent`, `LogFileEvent` | log file access event |  | 0 |
| [`LogFileAnalyzed`](../../../classes/events/fileEvents/logFileEvents/logFileAccessEvents/logFileAnalyzed.py) | `LogFileAccessEvent` | log file analyzed |  | 0 |
| [`LogFileValidityChecked`](../../../classes/events/fileEvents/logFileEvents/logFileAccessEvents/logFileValidityChecked.py) | `LogFileAccessEvent` | log file validity checked |  | 0 |
| [`LogFileChecksumComputed`](../../../classes/events/fileEvents/logFileEvents/logFileAccessEvents/logFileChecksumComputed.py) | `FileChecksumComputed`, `LogFileAccessEvent` | log file checksum computed |  | 0 |
| [`LogFileChecksumVerified`](../../../classes/events/fileEvents/logFileEvents/logFileAccessEvents/logFileChecksumVerified.py) | `FileChecksumVerified`, `LogFileAccessEvent` | log file checksum verified |  | 0 |
| [`LogFileInspected`](../../../classes/events/fileEvents/logFileEvents/logFileAccessEvents/logFileInspected.py) | `FileInspected`, `LogFileAccessEvent` | log file inspected |  | 0 |
| [`LogFileRead`](../../../classes/events/fileEvents/logFileEvents/logFileAccessEvents/logFileRead.py) | `FileRead`, `LogFileAccessEvent` | log file read |  | 0 |

### logFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileComparisonEvent`](../../../classes/events/fileEvents/logFileEvents/logFileComparisonEvents/logFileComparisonEvent.py) | `FileComparisonEvent`, `LogFileEvent` | log file comparison event |  | 0 |
| [`LogFileDiffChecked`](../../../classes/events/fileEvents/logFileEvents/logFileComparisonEvents/logFileDiffChecked.py) | `FileDiffChecked`, `LogFileComparisonEvent` | log file diff checked |  | 0 |
| [`LogFileEqualityChecked`](../../../classes/events/fileEvents/logFileEvents/logFileComparisonEvents/logFileEqualityChecked.py) | `FileEqualityChecked`, `LogFileComparisonEvent` | log file equality checked |  | 0 |

### logFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileLifeCycleEvent`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileLifeCycleEvent.py) | `FileLifeCycleEvent`, `LogFileEvent` | log file life cycle event |  | 0 |
| [`LogFileCloned`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileCloned.py) | `FileCloned`, `LogFileLifeCycleEvent` | log file cloned |  | 0 |
| [`LogFileCreated`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileCreated.py) | `FileCreated`, `LogFileLifeCycleEvent` | log file created |  | 0 |
| [`LogFileExpired`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileExpired.py) | `FileExpired`, `LogFileLifeCycleEvent` | log file expired |  | 0 |
| [`LogFileInitialized`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileInitialized.py) | `FileInitialized`, `LogFileLifeCycleEvent` | log file initialized |  | 0 |
| [`LogFileTimeToLiveUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileTimeToLiveUpdated.py) | `FileTimeToLiveUpdated`, `LogFileLifeCycleEvent` | log file time to live updated |  | 0 |
| [`LogFileUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileUpdated.py) | `FileUpdated`, `LogFileLifeCycleEvent` | log file updated |  | 0 |
| [`LogFileTimeToLiveResetted`](../../../classes/events/fileEvents/logFileEvents/logFileLifeCycleEvents/logFileTimeToLiveResetted.py) | `FileTimeToLiveResetted`, `LogFileTimeToLiveUpdated` | log file time to live resetted |  | 0 |

### logFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileMetadataEvent`](../../../classes/events/fileEvents/logFileEvents/logFileMetadataEvents/logFileMetadataEvent.py) | `FileMetadataEvent`, `LogFileEvent` | log file metadata event |  | 0 |
| [`LogFileDescriptionUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileMetadataEvents/logFileDescriptionUpdated.py) | `FileDescriptionUpdated`, `LogFileMetadataEvent` | log file description updated |  | 0 |
| [`LogFileExtraDataUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileMetadataEvents/logFileExtraDataUpdated.py) | `FileExtraDataUpdated`, `LogFileMetadataEvent` | log file extra data updated |  | 0 |
| [`LogFileIdentityUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileMetadataEvents/logFileIdentityUpdated.py) | `FileIdentityUpdated`, `LogFileMetadataEvent` | log file identity updated |  | 0 |
| [`LogFilePathUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileMetadataEvents/logFilePathUpdated.py) | `FilePathUpdated`, `LogFileMetadataEvent` | log file path updated |  | 0 |
| [`LogFileSourceNameUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileMetadataEvents/logFileSourceNameUpdated.py) | `FileSourceNameUpdated`, `LogFileMetadataEvent` | log file source name updated |  | 0 |

### logFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileOperationEvent`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileOperationEvent.py) | `FileOperationEvent`, `LogFileEvent` | log file operation event |  | 0 |

### logFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileManipulationEvent`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileManipulationEvents/logFileManipulationEvent.py) | `FileManipulationEvent`, `LogFileOperationEvent` | log file manipulation event |  | 0 |
| [`LogFileRotated`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileManipulationEvents/logFileRotated.py) | `LogFileManipulationEvent` | log file rotated |  | 0 |
| [`LogFileCopied`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileManipulationEvents/logFileCopied.py) | `FileCopied`, `LogFileManipulationEvent` | log file copied |  | 0 |
| [`LogFileDeleted`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileManipulationEvents/logFileDeleted.py) | `FileDeleted`, `LogFileManipulationEvent` | log file deleted |  | 0 |
| [`LogFileMoved`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileManipulationEvents/logFileMoved.py) | `FileMoved`, `LogFileManipulationEvent` | log file moved |  | 0 |
| [`LogFileRenamed`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileManipulationEvents/logFileRenamed.py) | `FileRenamed`, `LogFileManipulationEvent` | log file renamed |  | 0 |

### logFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileWriteEvent`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileWriteEvents/logFileWriteEvent.py) | `FileWriteEvent`, `LogFileOperationEvent` | log file write event |  | 0 |
| [`LogFileAppended`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileWriteEvents/logFileAppended.py) | `FileAppended`, `LogFileWriteEvent` | log file appended |  | 0 |
| [`LogFileWritten`](../../../classes/events/fileEvents/logFileEvents/logFileOperationEvents/logFileWriteEvents/logFileWritten.py) | `FileWritten`, `LogFileWriteEvent` | log file written |  | 0 |

### logFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileSerializationEvent`](../../../classes/events/fileEvents/logFileEvents/logFileSerializationEvents/logFileSerializationEvent.py) | `FileSerializationEvent`, `LogFileEvent` | log file serialization event |  | 0 |
| [`LogFileDeserialized`](../../../classes/events/fileEvents/logFileEvents/logFileSerializationEvents/logFileDeserialized.py) | `FileDeserialized`, `LogFileSerializationEvent` | log file deserialized |  | 0 |
| [`LogFileSerialized`](../../../classes/events/fileEvents/logFileEvents/logFileSerializationEvents/logFileSerialized.py) | `FileSerialized`, `LogFileSerializationEvent` | log file serialized |  | 0 |

### logFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileStateEvent`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileStateEvent.py) | `FileStateEvent`, `LogFileEvent` | log file state event |  | 0 |
| [`LogFileModificationDenied`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileModificationDenied.py) | `FileModificationDenied`, `LogFileStateEvent` | log file modification denied |  | 2 |
| [`LogFileStateChanged`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileStateChanged.py) | `FileStateChanged`, `LogFileStateEvent` | log file state changed |  | 0 |
| [`LogFileActivated`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileActivated.py) | `FileActivated`, `LogFileStateChanged` | log file activated |  | 0 |
| [`LogFileConformityChecked`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileConformityChecked.py) | `FileConformityChecked`, `LogFileStateChanged` | log file conformity checked |  | 0 |
| [`LogFileDisabled`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileDisabled.py) | `FileDisabled`, `LogFileStateChanged` | log file disabled |  | 0 |
| [`LogFileLocked`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileLocked.py) | `FileLocked`, `LogFileStateChanged` | log file locked |  | 0 |
| [`LogFilePriorityChanged`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFilePriorityChanged.py) | `FilePriorityChanged`, `LogFileStateChanged` | log file priority changed |  | 0 |
| [`LogFileUnlocked`](../../../classes/events/fileEvents/logFileEvents/logFileStateEvents/logFileUnlocked.py) | `FileUnlocked`, `LogFileStateChanged` | log file unlocked |  | 0 |

### logFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileStorageEvent`](../../../classes/events/fileEvents/logFileEvents/logFileStorageEvents/logFileStorageEvent.py) | `FileStorageEvent`, `LogFileEvent` | log file storage event |  | 0 |
| [`LogFileLoaded`](../../../classes/events/fileEvents/logFileEvents/logFileStorageEvents/logFileLoaded.py) | `FileLoaded`, `LogFileStorageEvent` | log file loaded |  | 0 |
| [`LogFileRegistered`](../../../classes/events/fileEvents/logFileEvents/logFileStorageEvents/logFileRegistered.py) | `FileRegistered`, `LogFileStorageEvent` | log file registered |  | 0 |
| [`LogFileSaved`](../../../classes/events/fileEvents/logFileEvents/logFileStorageEvents/logFileSaved.py) | `FileSaved`, `LogFileStorageEvent` | log file saved |  | 0 |
| [`LogFileUnregistered`](../../../classes/events/fileEvents/logFileEvents/logFileStorageEvents/logFileUnregistered.py) | `FileUnregistered`, `LogFileStorageEvent` | log file unregistered |  | 0 |

### logFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileTagsEvent`](../../../classes/events/fileEvents/logFileEvents/logFileTagsEvents/logFileTagsEvent.py) | `FileTagsEvent`, `LogFileEvent` | log file tags event |  | 0 |
| [`LogFileTagAdded`](../../../classes/events/fileEvents/logFileEvents/logFileTagsEvents/logFileTagAdded.py) | `FileTagAdded`, `LogFileTagsEvent` | log file tag added |  | 0 |
| [`LogFileTagRemoved`](../../../classes/events/fileEvents/logFileEvents/logFileTagsEvents/logFileTagRemoved.py) | `FileTagRemoved`, `LogFileTagsEvent` | log file tag removed |  | 0 |
| [`LogFileTagsUpdated`](../../../classes/events/fileEvents/logFileEvents/logFileTagsEvents/logFileTagsUpdated.py) | `FileTagsUpdated`, `LogFileTagsEvent` | log file tags updated |  | 0 |

## Erreurs

### logFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileError.py) | `LogFileEvent`, `FileError` | log file error |  | 0 |
| [`LogFileAttributeNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAttributeNotConform.py) | `FileAttributeNotConform`, `LogFileError` | log file attribute not conform | 422 | 2 |
| [`LogFileNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/logFileNotConform.py) | `FileNotConform`, `LogFileError` | log file not conform | 422 | 3 |

### logFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileAccessError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileAccessError.py) | `FileAccessError`, `LogFileError` | log file access error | 403 | 2 |
| [`InvalidLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/invalidLogFile.py) | `LogFileAccessError` | invalid log file | 422 | 2 |
| [`FailedCheckLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/failedCheckLogFileChecksum.py) | `FailedCheckFileChecksum`, `LogFileAccessError` | failed check log file checksum | 500 | 2 |
| [`FailedComputeLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/failedComputeLogFileChecksum.py) | `FailedComputeFileChecksum`, `LogFileAccessError` | failed compute log file checksum | 500 | 2 |
| [`FailedInspectLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/failedInspectLogFile.py) | `FailedInspectFile`, `LogFileAccessError` | failed inspect log file | 500 | 2 |
| [`FailedReadLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/failedReadLogFile.py) | `FailedReadFile`, `LogFileAccessError` | failed read log file | 500 | 2 |
| [`InvalidLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/invalidLogFileChecksum.py) | `InvalidFileChecksum`, `LogFileAccessError` | invalid log file checksum | 422 | 3 |
| [`LogFileAccessDenied`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileAccessDenied.py) | `FileAccessDenied`, `LogFileAccessError` | log file access denied | 403 | 3 |

### logFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileInformationError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/logFileInformationError.py) | `FileInformationError`, `LogFileAccessError` | log file information | 500 | 2 |
| [`FailedAnalyzeLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedAnalyzeLogFile.py) | `LogFileInformationError` | failed analyze log file | 500 | 2 |
| [`FailedCheckLogFileValidity`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedCheckLogFileValidity.py) | `LogFileInformationError` | failed check log file validity | 500 | 2 |
| [`FailedCheckLogFileExecutability`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedCheckLogFileExecutability.py) | `FailedCheckFileExecutability`, `LogFileInformationError` | failed check log file executability | 500 | 2 |
| [`FailedCheckLogFileExistence`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedCheckLogFileExistence.py) | `FailedCheckFileExistence`, `LogFileInformationError` | failed check log file existence | 500 | 2 |
| [`FailedCheckLogFileReadability`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedCheckLogFileReadability.py) | `FailedCheckFileReadability`, `LogFileInformationError` | failed check log file readability | 500 | 2 |
| [`FailedCheckLogFileSymlink`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedCheckLogFileSymlink.py) | `FailedCheckFileSymlink`, `LogFileInformationError` | failed check log file symlink | 500 | 2 |
| [`FailedCheckLogFileWritability`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedCheckLogFileWritability.py) | `FailedCheckFileWritability`, `LogFileInformationError` | failed check log file writability | 500 | 2 |
| [`FailedGetLogFileAccessDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileAccessDatetime.py) | `FailedGetFileAccessDatetime`, `LogFileInformationError` | failed get log file access datetime | 500 | 2 |
| [`FailedGetLogFileBaseName`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileBaseName.py) | `FailedGetFileBaseName`, `LogFileInformationError` | failed get log file base name | 500 | 2 |
| [`FailedGetLogFileCreationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileCreationDatetime.py) | `FailedGetFileCreationDatetime`, `LogFileInformationError` | failed get log file creation datetime | 500 | 2 |
| [`FailedGetLogFileDirectory`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileDirectory.py) | `FailedGetFileDirectory`, `LogFileInformationError` | failed get log file directory | 500 | 2 |
| [`FailedGetLogFileExtension`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileExtension.py) | `FailedGetFileExtension`, `LogFileInformationError` | failed get log file extension | 500 | 2 |
| [`FailedGetLogFileModificationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileModificationDatetime.py) | `FailedGetFileModificationDatetime`, `LogFileInformationError` | failed get log file modification datetime | 500 | 2 |
| [`FailedGetLogFileName`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileName.py) | `FailedGetFileName`, `LogFileInformationError` | failed get log file name | 500 | 2 |
| [`FailedGetLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFilePath.py) | `FailedGetFilePath`, `LogFileInformationError` | failed get log file path | 500 | 2 |
| [`FailedGetLogFilePermissions`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFilePermissions.py) | `FailedGetFilePermissions`, `LogFileInformationError` | failed get log file permissions | 500 | 2 |
| [`FailedGetLogFileRealPath`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileRealPath.py) | `FailedGetFileRealPath`, `LogFileInformationError` | failed get log file real path | 500 | 2 |
| [`FailedGetLogFileSize`](../../../classes/events/errors/fileErrors/logFileErrors/logFileAccessErrors/logFileInformationErrors/failedGetLogFileSize.py) | `FailedGetFileSize`, `LogFileInformationError` | failed get log file size | 500 | 2 |

### logFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileComparisonError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileComparisonErrors/logFileComparisonError.py) | `FileComparisonError`, `LogFileError` | log file comparison error | 500 | 2 |
| [`FailedCheckLogFileDiff`](../../../classes/events/errors/fileErrors/logFileErrors/logFileComparisonErrors/failedCheckLogFileDiff.py) | `FailedCheckFileDiff`, `LogFileComparisonError` | failed check log file diff | 500 | 2 |
| [`FailedCheckLogFileEquality`](../../../classes/events/errors/fileErrors/logFileErrors/logFileComparisonErrors/failedCheckLogFileEquality.py) | `FailedCheckFileEquality`, `LogFileComparisonError` | failed check log file equality | 500 | 2 |
| [`IncompatibleLogFileComparison`](../../../classes/events/errors/fileErrors/logFileErrors/logFileComparisonErrors/incompatibleLogFileComparison.py) | `IncompatibleFileComparison`, `LogFileComparisonError` | incompatible log file comparison | 422 | 2 |

### logFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileLifeCycleError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/logFileLifeCycleError.py) | `FileLifeCycleError`, `LogFileError` | log file life cycle error | 500 | 2 |
| [`FailedCloneLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/failedCloneLogFile.py) | `FailedCloneFile`, `LogFileLifeCycleError` | failed clone log file | 500 | 2 |
| [`FailedCreateLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/failedCreateLogFile.py) | `FailedCreateFile`, `LogFileLifeCycleError` | failed create log file | 500 | 2 |
| [`FailedInitializeLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/failedInitializeLogFile.py) | `FailedInitializeFile`, `LogFileLifeCycleError` | failed initialize log file | 500 | 2 |
| [`FailedResetLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/failedResetLogFileTimeToLive.py) | `FailedResetFileTimeToLive`, `LogFileLifeCycleError` | failed reset log file time to live | 500 | 2 |
| [`FailedUpdateLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/failedUpdateLogFile.py) | `FailedUpdateFile`, `LogFileLifeCycleError` | failed update log file | 500 | 2 |
| [`FailedUpdateLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/failedUpdateLogFileTimeToLive.py) | `FailedUpdateFileTimeToLive`, `LogFileLifeCycleError` | failed update log file time to live | 500 | 2 |
| [`LogFileExpiredError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileLifeCycleErrors/logFileExpiredError.py) | `FileExpiredError`, `LogFileLifeCycleError` | log file expired error | 410 | 2 |

### logFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileMetadataError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileMetadataErrors/logFileMetadataError.py) | `FileMetadataError`, `LogFileError` | log file metadata error | 500 | 2 |
| [`FailedUpdateLogFileDescription`](../../../classes/events/errors/fileErrors/logFileErrors/logFileMetadataErrors/failedUpdateLogFileDescription.py) | `FailedUpdateFileDescription`, `LogFileMetadataError` | failed update log file description | 500 | 2 |
| [`FailedUpdateLogFileExtraData`](../../../classes/events/errors/fileErrors/logFileErrors/logFileMetadataErrors/failedUpdateLogFileExtraData.py) | `FailedUpdateFileExtraData`, `LogFileMetadataError` | failed update log file extra data | 500 | 2 |
| [`FailedUpdateLogFileIdentity`](../../../classes/events/errors/fileErrors/logFileErrors/logFileMetadataErrors/failedUpdateLogFileIdentity.py) | `FailedUpdateFileIdentity`, `LogFileMetadataError` | failed update log file identity | 500 | 2 |
| [`FailedUpdateLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/logFileMetadataErrors/failedUpdateLogFilePath.py) | `FailedUpdateFilePath`, `LogFileMetadataError` | failed update log file path | 500 | 2 |
| [`FailedUpdateLogFileSourceName`](../../../classes/events/errors/fileErrors/logFileErrors/logFileMetadataErrors/failedUpdateLogFileSourceName.py) | `FailedUpdateFileSourceName`, `LogFileMetadataError` | failed update log file source name | 500 | 2 |

### logFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileOperationError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileOperationError.py) | `FileOperationError`, `LogFileError` | log file operation error |  | 0 |
| [`LogFileAlreadyExists`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileAlreadyExists.py) | `FileAlreadyExists`, `LogFileOperationError` | log file already exists | 409 | 2 |
| [`LogFileNotFound`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileNotFound.py) | `FileNotFound`, `LogFileOperationError` | log file not found | 404 | 2 |

### logFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileManipulationError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileManipulationErrors/logFileManipulationError.py) | `FileManipulationError`, `LogFileOperationError` | log file manipulation error | 500 | 2 |
| [`FailedRotateLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileManipulationErrors/failedRotateLogFile.py) | `LogFileManipulationError` | failed rotate log file | 500 | 2 |
| [`FailedCopyLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileManipulationErrors/failedCopyLogFile.py) | `FailedCopyFile`, `LogFileManipulationError` | failed copy log file | 500 | 2 |
| [`FailedDeleteLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileManipulationErrors/failedDeleteLogFile.py) | `FailedDeleteFile`, `LogFileManipulationError` | failed delete log file | 500 | 2 |
| [`FailedMoveLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileManipulationErrors/failedMoveLogFile.py) | `FailedMoveFile`, `LogFileManipulationError` | failed move log file | 500 | 2 |
| [`FailedRenameLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileManipulationErrors/failedRenameLogFile.py) | `FailedRenameFile`, `LogFileManipulationError` | failed rename log file | 500 | 2 |

### logFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileWriteError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileWriteErrors/logFileWriteError.py) | `FileWriteError`, `LogFileOperationError` | log file write error | 500 | 2 |
| [`InvalidLogFileEntry`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileWriteErrors/invalidLogFileEntry.py) | `LogFileWriteError` | invalid log file entry | 422 | 2 |
| [`FailedAppendLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileWriteErrors/failedAppendLogFile.py) | `FailedAppendFile`, `LogFileWriteError` | failed append log file | 500 | 2 |
| [`FailedWriteLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileOperationErrors/logFileWriteErrors/failedWriteLogFile.py) | `FailedWriteFile`, `LogFileWriteError` | failed write log file | 500 | 2 |

### logFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileSerializationError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileSerializationErrors/logFileSerializationError.py) | `FileSerializationError`, `LogFileError` | log file serialization error | 500 | 2 |
| [`FailedDeserializeLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileSerializationErrors/failedDeserializeLogFile.py) | `FailedDeserializeFile`, `LogFileSerializationError` | failed deserialize log file | 422 | 2 |
| [`FailedSerializeLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileSerializationErrors/failedSerializeLogFile.py) | `FailedSerializeFile`, `LogFileSerializationError` | failed serialize log file | 500 | 2 |

### logFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileStateError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/logFileStateError.py) | `FileStateError`, `LogFileError` | log file state error |  | 0 |
| [`FailedActivateLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/failedActivateLogFile.py) | `FailedActivateFile`, `LogFileStateError` | failed activate log file | 500 | 2 |
| [`FailedChangeLogFilePriority`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/failedChangeLogFilePriority.py) | `FailedChangeFilePriority`, `LogFileStateError` | failed change log file priority | 500 | 2 |
| [`FailedChangeLogFileState`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/failedChangeLogFileState.py) | `FailedChangeFileState`, `LogFileStateError` | failed change log file state | 500 | 2 |
| [`FailedCheckLogFileConformity`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/failedCheckLogFileConformity.py) | `FailedCheckFileConformity`, `LogFileStateError` | failed check log file conformity | 500 | 2 |
| [`FailedDisableLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/failedDisableLogFile.py) | `FailedDisableFile`, `LogFileStateError` | failed disable log file | 500 | 2 |
| [`FailedLockLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/failedLockLogFile.py) | `FailedLockFile`, `LogFileStateError` | failed lock log file | 500 | 2 |
| [`FailedUnlockLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/failedUnlockLogFile.py) | `FailedUnlockFile`, `LogFileStateError` | failed unlock log file | 500 | 2 |
| [`LogFileActiveError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/logFileActiveError.py) | `FileActiveError`, `LogFileStateError` | log file active error | 409 | 2 |
| [`LogFileInactiveError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/logFileInactiveError.py) | `FileInactiveError`, `LogFileStateError` | log file inactive error | 409 | 2 |
| [`LogFileLockedError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/logFileLockedError.py) | `FileLockedError`, `LogFileStateError` | log file locked error | 423 | 2 |
| [`LogFilePriorityError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/logFilePriorityError.py) | `FilePriorityError`, `LogFileStateError` | log file priority error | 403 | 2 |
| [`LogFileReadOnlyError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/logFileReadOnlyError.py) | `FileReadOnlyError`, `LogFileStateError` | log file read only error | 403 | 2 |
| [`LogFileUnlockedError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStateErrors/logFileUnlockedError.py) | `FileUnlockedError`, `LogFileStateError` | log file unlocked error | 409 | 2 |

### logFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileStorageError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStorageErrors/logFileStorageError.py) | `FileStorageError`, `LogFileError` | log file storage error | 500 | 2 |
| [`FailedLoadLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStorageErrors/failedLoadLogFile.py) | `FailedLoadFile`, `LogFileStorageError` | failed load log file | 500 | 2 |
| [`FailedRegisterLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStorageErrors/failedRegisterLogFile.py) | `FailedRegisterFile`, `LogFileStorageError` | failed register log file | 500 | 2 |
| [`FailedSaveLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStorageErrors/failedSaveLogFile.py) | `FailedSaveFile`, `LogFileStorageError` | failed save log file | 500 | 2 |
| [`FailedUnregisterLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/logFileStorageErrors/failedUnregisterLogFile.py) | `FailedUnregisterFile`, `LogFileStorageError` | failed unregister log file | 500 | 2 |

### logFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`LogFileTagsError`](../../../classes/events/errors/fileErrors/logFileErrors/logFileTagsErrors/logFileTagsError.py) | `FileTagsError`, `LogFileError` | log file tags error | 500 | 2 |
| [`FailedAddLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/logFileTagsErrors/failedAddLogFileTag.py) | `FailedAddFileTag`, `LogFileTagsError` | failed add log file tag | 500 | 2 |
| [`FailedRemoveLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/logFileTagsErrors/failedRemoveLogFileTag.py) | `FailedRemoveFileTag`, `LogFileTagsError` | failed remove log file tag | 500 | 2 |
| [`FailedUpdateLogFileTags`](../../../classes/events/errors/fileErrors/logFileErrors/logFileTagsErrors/failedUpdateLogFileTags.py) | `FailedUpdateFileTags`, `LogFileTagsError` | failed update log file tags | 500 | 2 |
