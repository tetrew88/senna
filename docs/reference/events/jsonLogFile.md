# Référence : events et erreurs, `jsonLogFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### jsonLogFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileEvent.py) | `JsonFileEvent`, `LogFileEvent` | json log file event |  | 0 |

### jsonLogFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileAccessEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileAccessEvents/jsonLogFileAccessEvent.py) | `JsonFileAccessEvent`, `LogFileAccessEvent`, `JsonLogFileEvent` | json log file access event |  | 0 |
| [`JsonLogFileAnalyzed`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileAccessEvents/jsonLogFileAnalyzed.py) | `LogFileAnalyzed`, `JsonLogFileAccessEvent` | json log file analyzed |  | 0 |
| [`JsonLogFileValidityChecked`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileAccessEvents/jsonLogFileValidityChecked.py) | `JsonFileValidityChecked`, `LogFileValidityChecked`, `JsonLogFileAccessEvent` | json log file validity checked |  | 0 |
| [`JsonLogFileChecksumComputed`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileAccessEvents/jsonLogFileChecksumComputed.py) | `JsonFileChecksumComputed`, `LogFileChecksumComputed`, `JsonLogFileAccessEvent` | json log file checksum computed |  | 0 |
| [`JsonLogFileChecksumVerified`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileAccessEvents/jsonLogFileChecksumVerified.py) | `JsonFileChecksumVerified`, `LogFileChecksumVerified`, `JsonLogFileAccessEvent` | json log file checksum verified |  | 0 |
| [`JsonLogFileInspected`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileAccessEvents/jsonLogFileInspected.py) | `JsonFileInspected`, `LogFileInspected`, `JsonLogFileAccessEvent` | json log file inspected |  | 0 |
| [`JsonLogFileRead`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileAccessEvents/jsonLogFileRead.py) | `JsonFileRead`, `LogFileRead`, `JsonLogFileAccessEvent` | json log file read |  | 0 |

### jsonLogFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileComparisonEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileComparisonEvents/jsonLogFileComparisonEvent.py) | `JsonFileComparisonEvent`, `LogFileComparisonEvent`, `JsonLogFileEvent` | json log file comparison event |  | 0 |
| [`JsonLogFileDiffChecked`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileComparisonEvents/jsonLogFileDiffChecked.py) | `JsonFileDiffChecked`, `LogFileDiffChecked`, `JsonLogFileComparisonEvent` | json log file diff checked |  | 0 |
| [`JsonLogFileEqualityChecked`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileComparisonEvents/jsonLogFileEqualityChecked.py) | `JsonFileEqualityChecked`, `LogFileEqualityChecked`, `JsonLogFileComparisonEvent` | json log file equality checked |  | 0 |

### jsonLogFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileLifeCycleEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileLifeCycleEvent.py) | `JsonFileLifeCycleEvent`, `LogFileLifeCycleEvent`, `JsonLogFileEvent` | json log file life cycle event |  | 0 |
| [`JsonLogFileCloned`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileCloned.py) | `JsonFileCloned`, `LogFileCloned`, `JsonLogFileLifeCycleEvent` | json log file cloned |  | 0 |
| [`JsonLogFileCreated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileCreated.py) | `JsonFileCreated`, `LogFileCreated`, `JsonLogFileLifeCycleEvent` | json log file created |  | 0 |
| [`JsonLogFileExpired`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileExpired.py) | `JsonFileExpired`, `LogFileExpired`, `JsonLogFileLifeCycleEvent` | json log file expired |  | 0 |
| [`JsonLogFileInitialized`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileInitialized.py) | `JsonFileInitialized`, `LogFileInitialized`, `JsonLogFileLifeCycleEvent` | json log file initialized |  | 0 |
| [`JsonLogFileTimeToLiveUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileTimeToLiveUpdated.py) | `JsonFileTimeToLiveUpdated`, `LogFileTimeToLiveUpdated`, `JsonLogFileLifeCycleEvent` | json log file time to live updated |  | 0 |
| [`JsonLogFileUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileUpdated.py) | `JsonFileUpdated`, `LogFileUpdated`, `JsonLogFileLifeCycleEvent` | json log file updated |  | 0 |
| [`JsonLogFileTimeToLiveResetted`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileLifeCycleEvents/jsonLogFileTimeToLiveResetted.py) | `JsonFileTimeToLiveResetted`, `LogFileTimeToLiveResetted`, `JsonLogFileTimeToLiveUpdated` | json log file time to live resetted |  | 0 |

### jsonLogFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileMetadataEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileMetadataEvents/jsonLogFileMetadataEvent.py) | `JsonFileMetadataEvent`, `LogFileMetadataEvent`, `JsonLogFileEvent` | json log file metadata event |  | 0 |
| [`JsonLogFileDescriptionUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileMetadataEvents/jsonLogFileDescriptionUpdated.py) | `JsonFileDescriptionUpdated`, `LogFileDescriptionUpdated`, `JsonLogFileMetadataEvent` | json log file description updated |  | 0 |
| [`JsonLogFileExtraDataUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileMetadataEvents/jsonLogFileExtraDataUpdated.py) | `JsonFileExtraDataUpdated`, `LogFileExtraDataUpdated`, `JsonLogFileMetadataEvent` | json log file extra data updated |  | 0 |
| [`JsonLogFileIdentityUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileMetadataEvents/jsonLogFileIdentityUpdated.py) | `JsonFileIdentityUpdated`, `LogFileIdentityUpdated`, `JsonLogFileMetadataEvent` | json log file identity updated |  | 0 |
| [`JsonLogFilePathUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileMetadataEvents/jsonLogFilePathUpdated.py) | `JsonFilePathUpdated`, `LogFilePathUpdated`, `JsonLogFileMetadataEvent` | json log file path updated |  | 0 |
| [`JsonLogFileSourceNameUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileMetadataEvents/jsonLogFileSourceNameUpdated.py) | `JsonFileSourceNameUpdated`, `LogFileSourceNameUpdated`, `JsonLogFileMetadataEvent` | json log file source name updated |  | 0 |

### jsonLogFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileOperationEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileOperationEvent.py) | `JsonFileOperationEvent`, `LogFileOperationEvent`, `JsonLogFileEvent` | json log file operation event |  | 0 |

### jsonLogFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileManipulationEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileManipulationEvents/jsonLogFileManipulationEvent.py) | `JsonFileManipulationEvent`, `LogFileManipulationEvent`, `JsonLogFileOperationEvent` | json log file manipulation event |  | 0 |
| [`JsonLogFileRotated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileManipulationEvents/jsonLogFileRotated.py) | `LogFileRotated`, `JsonLogFileManipulationEvent` | json log file rotated |  | 0 |
| [`JsonLogFileCopied`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileManipulationEvents/jsonLogFileCopied.py) | `JsonFileCopied`, `LogFileCopied`, `JsonLogFileManipulationEvent` | json log file copied |  | 0 |
| [`JsonLogFileDeleted`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileManipulationEvents/jsonLogFileDeleted.py) | `JsonFileDeleted`, `LogFileDeleted`, `JsonLogFileManipulationEvent` | json log file deleted |  | 0 |
| [`JsonLogFileMoved`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileManipulationEvents/jsonLogFileMoved.py) | `JsonFileMoved`, `LogFileMoved`, `JsonLogFileManipulationEvent` | json log file moved |  | 0 |
| [`JsonLogFileRenamed`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileManipulationEvents/jsonLogFileRenamed.py) | `JsonFileRenamed`, `LogFileRenamed`, `JsonLogFileManipulationEvent` | json log file renamed |  | 0 |

### jsonLogFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileWriteEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileWriteEvents/jsonLogFileWriteEvent.py) | `JsonFileWriteEvent`, `LogFileWriteEvent`, `JsonLogFileOperationEvent` | json log file write event |  | 0 |
| [`JsonLogFileAppended`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileWriteEvents/jsonLogFileAppended.py) | `JsonFileAppended`, `LogFileAppended`, `JsonLogFileWriteEvent` | json log file appended |  | 0 |
| [`JsonLogFileWritten`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileOperationEvents/jsonLogFileWriteEvents/jsonLogFileWritten.py) | `JsonFileWritten`, `LogFileWritten`, `JsonLogFileWriteEvent` | json log file written |  | 0 |

### jsonLogFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileSerializationEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileSerializationEvents/jsonLogFileSerializationEvent.py) | `JsonFileSerializationEvent`, `LogFileSerializationEvent`, `JsonLogFileEvent` | json log file serialization event |  | 0 |
| [`JsonLogFileDeserialized`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileSerializationEvents/jsonLogFileDeserialized.py) | `JsonFileDeserialized`, `LogFileDeserialized`, `JsonLogFileSerializationEvent` | json log file deserialized |  | 0 |
| [`JsonLogFileSerialized`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileSerializationEvents/jsonLogFileSerialized.py) | `JsonFileSerialized`, `LogFileSerialized`, `JsonLogFileSerializationEvent` | json log file serialized |  | 0 |

### jsonLogFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileStateEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileStateEvent.py) | `JsonFileStateEvent`, `LogFileStateEvent`, `JsonLogFileEvent` | json log file state event |  | 0 |
| [`JsonLogFileModificationDenied`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileModificationDenied.py) | `JsonFileModificationDenied`, `LogFileModificationDenied`, `JsonLogFileStateEvent` | json log file modification denied |  | 2 |
| [`JsonLogFileStateChanged`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileStateChanged.py) | `JsonFileStateChanged`, `LogFileStateChanged`, `JsonLogFileStateEvent` | json log file state changed |  | 0 |
| [`JsonLogFileActivated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileActivated.py) | `JsonFileActivated`, `LogFileActivated`, `JsonLogFileStateChanged` | json log file activated |  | 0 |
| [`JsonLogFileConformityChecked`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileConformityChecked.py) | `JsonFileConformityChecked`, `LogFileConformityChecked`, `JsonLogFileStateChanged` | json log file conformity checked |  | 0 |
| [`JsonLogFileDisabled`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileDisabled.py) | `JsonFileDisabled`, `LogFileDisabled`, `JsonLogFileStateChanged` | json log file disabled |  | 0 |
| [`JsonLogFileLocked`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileLocked.py) | `JsonFileLocked`, `LogFileLocked`, `JsonLogFileStateChanged` | json log file locked |  | 0 |
| [`JsonLogFilePriorityChanged`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFilePriorityChanged.py) | `JsonFilePriorityChanged`, `LogFilePriorityChanged`, `JsonLogFileStateChanged` | json log file priority changed |  | 0 |
| [`JsonLogFileUnlocked`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStateEvents/jsonLogFileUnlocked.py) | `JsonFileUnlocked`, `LogFileUnlocked`, `JsonLogFileStateChanged` | json log file unlocked |  | 0 |

### jsonLogFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileStorageEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStorageEvents/jsonLogFileStorageEvent.py) | `JsonFileStorageEvent`, `LogFileStorageEvent`, `JsonLogFileEvent` | json log file storage event |  | 0 |
| [`JsonLogFileLoaded`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStorageEvents/jsonLogFileLoaded.py) | `JsonFileLoaded`, `LogFileLoaded`, `JsonLogFileStorageEvent` | json log file loaded |  | 0 |
| [`JsonLogFileRegistered`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStorageEvents/jsonLogFileRegistered.py) | `JsonFileRegistered`, `LogFileRegistered`, `JsonLogFileStorageEvent` | json log file registered |  | 0 |
| [`JsonLogFileSaved`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStorageEvents/jsonLogFileSaved.py) | `JsonFileSaved`, `LogFileSaved`, `JsonLogFileStorageEvent` | json log file saved |  | 0 |
| [`JsonLogFileUnregistered`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileStorageEvents/jsonLogFileUnregistered.py) | `JsonFileUnregistered`, `LogFileUnregistered`, `JsonLogFileStorageEvent` | json log file unregistered |  | 0 |

### jsonLogFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileTagsEvent`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileTagsEvents/jsonLogFileTagsEvent.py) | `JsonFileTagsEvent`, `LogFileTagsEvent`, `JsonLogFileEvent` | json log file tags event |  | 0 |
| [`JsonLogFileTagAdded`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileTagsEvents/jsonLogFileTagAdded.py) | `JsonFileTagAdded`, `LogFileTagAdded`, `JsonLogFileTagsEvent` | json log file tag added |  | 0 |
| [`JsonLogFileTagRemoved`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileTagsEvents/jsonLogFileTagRemoved.py) | `JsonFileTagRemoved`, `LogFileTagRemoved`, `JsonLogFileTagsEvent` | json log file tag removed |  | 0 |
| [`JsonLogFileTagsUpdated`](../../../classes/events/fileEvents/logFileEvents/jsonLogFileEvents/jsonLogFileTagsEvents/jsonLogFileTagsUpdated.py) | `JsonFileTagsUpdated`, `LogFileTagsUpdated`, `JsonLogFileTagsEvent` | json log file tags updated |  | 0 |

## Erreurs

### jsonLogFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileError.py) | `JsonLogFileEvent`, `JsonFileError`, `LogFileError` | json log file error |  | 0 |
| [`JsonLogFileAttributeNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAttributeNotConform.py) | `JsonFileAttributeNotConform`, `LogFileAttributeNotConform`, `JsonLogFileError` | json log file attribute not conform | 422 | 2 |
| [`JsonLogFileNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileNotConform.py) | `JsonFileNotConform`, `LogFileNotConform`, `JsonLogFileError` | json log file not conform | 422 | 3 |

### jsonLogFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileAccessError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileAccessError.py) | `JsonFileAccessError`, `LogFileAccessError`, `JsonLogFileError` | json log file access error | 403 | 2 |
| [`InvalidJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/invalidJsonLogFile.py) | `InvalidJsonFile`, `InvalidLogFile`, `JsonLogFileAccessError` | invalid json log file | 422 | 2 |
| [`FailedCheckJsonLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/failedCheckJsonLogFileChecksum.py) | `FailedCheckJsonFileChecksum`, `FailedCheckLogFileChecksum`, `JsonLogFileAccessError` | failed check json log file checksum | 500 | 2 |
| [`FailedComputeJsonLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/failedComputeJsonLogFileChecksum.py) | `FailedComputeJsonFileChecksum`, `FailedComputeLogFileChecksum`, `JsonLogFileAccessError` | failed compute json log file checksum | 500 | 2 |
| [`FailedInspectJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/failedInspectJsonLogFile.py) | `FailedInspectJsonFile`, `FailedInspectLogFile`, `JsonLogFileAccessError` | failed inspect json log file | 500 | 2 |
| [`FailedReadJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/failedReadJsonLogFile.py) | `FailedReadJsonFile`, `FailedReadLogFile`, `JsonLogFileAccessError` | failed read json log file | 500 | 2 |
| [`InvalidJsonLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/invalidJsonLogFileChecksum.py) | `InvalidJsonFileChecksum`, `InvalidLogFileChecksum`, `JsonLogFileAccessError` | invalid json log file checksum | 422 | 3 |
| [`JsonLogFileAccessDenied`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileAccessDenied.py) | `JsonFileAccessDenied`, `LogFileAccessDenied`, `JsonLogFileAccessError` | json log file access denied | 403 | 3 |

### jsonLogFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileInformationError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/jsonLogFileInformationError.py) | `JsonFileInformationError`, `LogFileInformationError`, `JsonLogFileAccessError` | json log file information | 500 | 2 |
| [`FailedAnalyzeJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedAnalyzeJsonLogFile.py) | `FailedAnalyzeLogFile`, `JsonLogFileInformationError` | failed analyze json log file | 500 | 2 |
| [`FailedCheckJsonLogFileValidity`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedCheckJsonLogFileValidity.py) | `FailedCheckJsonFileValidity`, `FailedCheckLogFileValidity`, `JsonLogFileInformationError` | failed check json log file validity | 500 | 2 |
| [`FailedCheckJsonLogFileExecutability`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedCheckJsonLogFileExecutability.py) | `FailedCheckJsonFileExecutability`, `FailedCheckLogFileExecutability`, `JsonLogFileInformationError` | failed check json log file executability | 500 | 2 |
| [`FailedCheckJsonLogFileExistence`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedCheckJsonLogFileExistence.py) | `FailedCheckJsonFileExistence`, `FailedCheckLogFileExistence`, `JsonLogFileInformationError` | failed check json log file existence | 500 | 2 |
| [`FailedCheckJsonLogFileReadability`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedCheckJsonLogFileReadability.py) | `FailedCheckJsonFileReadability`, `FailedCheckLogFileReadability`, `JsonLogFileInformationError` | failed check json log file readability | 500 | 2 |
| [`FailedCheckJsonLogFileSymlink`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedCheckJsonLogFileSymlink.py) | `FailedCheckJsonFileSymlink`, `FailedCheckLogFileSymlink`, `JsonLogFileInformationError` | failed check json log file symlink | 500 | 2 |
| [`FailedCheckJsonLogFileWritability`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedCheckJsonLogFileWritability.py) | `FailedCheckJsonFileWritability`, `FailedCheckLogFileWritability`, `JsonLogFileInformationError` | failed check json log file writability | 500 | 2 |
| [`FailedGetJsonLogFileAccessDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileAccessDatetime.py) | `FailedGetJsonFileAccessDatetime`, `FailedGetLogFileAccessDatetime`, `JsonLogFileInformationError` | failed get json log file access datetime | 500 | 2 |
| [`FailedGetJsonLogFileBaseName`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileBaseName.py) | `FailedGetJsonFileBaseName`, `FailedGetLogFileBaseName`, `JsonLogFileInformationError` | failed get json log file base name | 500 | 2 |
| [`FailedGetJsonLogFileCreationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileCreationDatetime.py) | `FailedGetJsonFileCreationDatetime`, `FailedGetLogFileCreationDatetime`, `JsonLogFileInformationError` | failed get json log file creation datetime | 500 | 2 |
| [`FailedGetJsonLogFileDirectory`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileDirectory.py) | `FailedGetJsonFileDirectory`, `FailedGetLogFileDirectory`, `JsonLogFileInformationError` | failed get json log file directory | 500 | 2 |
| [`FailedGetJsonLogFileExtension`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileExtension.py) | `FailedGetJsonFileExtension`, `FailedGetLogFileExtension`, `JsonLogFileInformationError` | failed get json log file extension | 500 | 2 |
| [`FailedGetJsonLogFileModificationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileModificationDatetime.py) | `FailedGetJsonFileModificationDatetime`, `FailedGetLogFileModificationDatetime`, `JsonLogFileInformationError` | failed get json log file modification datetime | 500 | 2 |
| [`FailedGetJsonLogFileName`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileName.py) | `FailedGetJsonFileName`, `FailedGetLogFileName`, `JsonLogFileInformationError` | failed get json log file name | 500 | 2 |
| [`FailedGetJsonLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFilePath.py) | `FailedGetJsonFilePath`, `FailedGetLogFilePath`, `JsonLogFileInformationError` | failed get json log file path | 500 | 2 |
| [`FailedGetJsonLogFilePermissions`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFilePermissions.py) | `FailedGetJsonFilePermissions`, `FailedGetLogFilePermissions`, `JsonLogFileInformationError` | failed get json log file permissions | 500 | 2 |
| [`FailedGetJsonLogFileRealPath`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileRealPath.py) | `FailedGetJsonFileRealPath`, `FailedGetLogFileRealPath`, `JsonLogFileInformationError` | failed get json log file real path | 500 | 2 |
| [`FailedGetJsonLogFileSize`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileAccessErrors/jsonLogFileInformationErrors/failedGetJsonLogFileSize.py) | `FailedGetJsonFileSize`, `FailedGetLogFileSize`, `JsonLogFileInformationError` | failed get json log file size | 500 | 2 |

### jsonLogFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileComparisonError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileComparisonErrors/jsonLogFileComparisonError.py) | `JsonFileComparisonError`, `LogFileComparisonError`, `JsonLogFileError` | json log file comparison error | 500 | 2 |
| [`FailedCheckJsonLogFileDiff`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileComparisonErrors/failedCheckJsonLogFileDiff.py) | `FailedCheckJsonFileDiff`, `FailedCheckLogFileDiff`, `JsonLogFileComparisonError` | failed check json log file diff | 500 | 2 |
| [`FailedCheckJsonLogFileEquality`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileComparisonErrors/failedCheckJsonLogFileEquality.py) | `FailedCheckJsonFileEquality`, `FailedCheckLogFileEquality`, `JsonLogFileComparisonError` | failed check json log file equality | 500 | 2 |
| [`IncompatibleJsonLogFileComparison`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileComparisonErrors/incompatibleJsonLogFileComparison.py) | `IncompatibleJsonFileComparison`, `IncompatibleLogFileComparison`, `JsonLogFileComparisonError` | incompatible json log file comparison | 422 | 2 |

### jsonLogFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileLifeCycleError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/jsonLogFileLifeCycleError.py) | `JsonFileLifeCycleError`, `LogFileLifeCycleError`, `JsonLogFileError` | json log file life cycle error | 500 | 2 |
| [`FailedCloneJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/failedCloneJsonLogFile.py) | `FailedCloneJsonFile`, `FailedCloneLogFile`, `JsonLogFileLifeCycleError` | failed clone json log file | 500 | 2 |
| [`FailedCreateJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/failedCreateJsonLogFile.py) | `FailedCreateJsonFile`, `FailedCreateLogFile`, `JsonLogFileLifeCycleError` | failed create json log file | 500 | 2 |
| [`FailedInitializeJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/failedInitializeJsonLogFile.py) | `FailedInitializeJsonFile`, `FailedInitializeLogFile`, `JsonLogFileLifeCycleError` | failed initialize json log file | 500 | 2 |
| [`FailedResetJsonLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/failedResetJsonLogFileTimeToLive.py) | `FailedResetJsonFileTimeToLive`, `FailedResetLogFileTimeToLive`, `JsonLogFileLifeCycleError` | failed reset json log file time to live | 500 | 2 |
| [`FailedUpdateJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/failedUpdateJsonLogFile.py) | `FailedUpdateJsonFile`, `FailedUpdateLogFile`, `JsonLogFileLifeCycleError` | failed update json log file | 500 | 2 |
| [`FailedUpdateJsonLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/failedUpdateJsonLogFileTimeToLive.py) | `FailedUpdateJsonFileTimeToLive`, `FailedUpdateLogFileTimeToLive`, `JsonLogFileLifeCycleError` | failed update json log file time to live | 500 | 2 |
| [`JsonLogFileExpiredError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileLifeCycleErrors/jsonLogFileExpiredError.py) | `JsonFileExpiredError`, `LogFileExpiredError`, `JsonLogFileLifeCycleError` | json log file expired error | 410 | 2 |

### jsonLogFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileMetadataError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileMetadataErrors/jsonLogFileMetadataError.py) | `JsonFileMetadataError`, `LogFileMetadataError`, `JsonLogFileError` | json log file metadata error | 500 | 2 |
| [`FailedUpdateJsonLogFileDescription`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileMetadataErrors/failedUpdateJsonLogFileDescription.py) | `FailedUpdateJsonFileDescription`, `FailedUpdateLogFileDescription`, `JsonLogFileMetadataError` | failed update json log file description | 500 | 2 |
| [`FailedUpdateJsonLogFileExtraData`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileMetadataErrors/failedUpdateJsonLogFileExtraData.py) | `FailedUpdateJsonFileExtraData`, `FailedUpdateLogFileExtraData`, `JsonLogFileMetadataError` | failed update json log file extra data | 500 | 2 |
| [`FailedUpdateJsonLogFileIdentity`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileMetadataErrors/failedUpdateJsonLogFileIdentity.py) | `FailedUpdateJsonFileIdentity`, `FailedUpdateLogFileIdentity`, `JsonLogFileMetadataError` | failed update json log file identity | 500 | 2 |
| [`FailedUpdateJsonLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileMetadataErrors/failedUpdateJsonLogFilePath.py) | `FailedUpdateJsonFilePath`, `FailedUpdateLogFilePath`, `JsonLogFileMetadataError` | failed update json log file path | 500 | 2 |
| [`FailedUpdateJsonLogFileSourceName`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileMetadataErrors/failedUpdateJsonLogFileSourceName.py) | `FailedUpdateJsonFileSourceName`, `FailedUpdateLogFileSourceName`, `JsonLogFileMetadataError` | failed update json log file source name | 500 | 2 |

### jsonLogFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileOperationError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileOperationError.py) | `JsonFileOperationError`, `LogFileOperationError`, `JsonLogFileError` | json log file operation error |  | 0 |
| [`JsonLogFileAlreadyExists`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileAlreadyExists.py) | `JsonFileAlreadyExists`, `LogFileAlreadyExists`, `JsonLogFileOperationError` | json log file already exists | 409 | 2 |
| [`JsonLogFileNotFound`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileNotFound.py) | `JsonFileNotFound`, `LogFileNotFound`, `JsonLogFileOperationError` | json log file not found | 404 | 2 |

### jsonLogFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileManipulationError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileManipulationErrors/jsonLogFileManipulationError.py) | `JsonFileManipulationError`, `LogFileManipulationError`, `JsonLogFileOperationError` | json log file manipulation error | 500 | 2 |
| [`FailedRotateJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileManipulationErrors/failedRotateJsonLogFile.py) | `FailedRotateLogFile`, `JsonLogFileManipulationError` | failed rotate json log file | 500 | 2 |
| [`FailedCopyJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileManipulationErrors/failedCopyJsonLogFile.py) | `FailedCopyJsonFile`, `FailedCopyLogFile`, `JsonLogFileManipulationError` | failed copy json log file | 500 | 2 |
| [`FailedDeleteJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileManipulationErrors/failedDeleteJsonLogFile.py) | `FailedDeleteJsonFile`, `FailedDeleteLogFile`, `JsonLogFileManipulationError` | failed delete json log file | 500 | 2 |
| [`FailedMoveJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileManipulationErrors/failedMoveJsonLogFile.py) | `FailedMoveJsonFile`, `FailedMoveLogFile`, `JsonLogFileManipulationError` | failed move json log file | 500 | 2 |
| [`FailedRenameJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileManipulationErrors/failedRenameJsonLogFile.py) | `FailedRenameJsonFile`, `FailedRenameLogFile`, `JsonLogFileManipulationError` | failed rename json log file | 500 | 2 |

### jsonLogFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileWriteError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileWriteErrors/jsonLogFileWriteError.py) | `JsonFileWriteError`, `LogFileWriteError`, `JsonLogFileOperationError` | json log file write error | 500 | 2 |
| [`InvalidJsonLogFileEntry`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileWriteErrors/invalidJsonLogFileEntry.py) | `InvalidJsonFileData`, `InvalidLogFileEntry`, `JsonLogFileWriteError` | invalid json log file entry | 422 | 2 |
| [`FailedAppendJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileWriteErrors/failedAppendJsonLogFile.py) | `FailedAppendJsonFile`, `FailedAppendLogFile`, `JsonLogFileWriteError` | failed append json log file | 500 | 2 |
| [`FailedWriteJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileOperationErrors/jsonLogFileWriteErrors/failedWriteJsonLogFile.py) | `FailedWriteJsonFile`, `FailedWriteLogFile`, `JsonLogFileWriteError` | failed write json log file | 500 | 2 |

### jsonLogFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileSerializationError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileSerializationErrors/jsonLogFileSerializationError.py) | `JsonFileSerializationError`, `LogFileSerializationError`, `JsonLogFileError` | json log file serialization error | 500 | 2 |
| [`FailedDeserializeJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileSerializationErrors/failedDeserializeJsonLogFile.py) | `FailedDeserializeJsonFile`, `FailedDeserializeLogFile`, `JsonLogFileSerializationError` | failed deserialize json log file | 422 | 2 |
| [`FailedSerializeJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileSerializationErrors/failedSerializeJsonLogFile.py) | `FailedSerializeJsonFile`, `FailedSerializeLogFile`, `JsonLogFileSerializationError` | failed serialize json log file | 500 | 2 |

### jsonLogFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileStateError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/jsonLogFileStateError.py) | `JsonFileStateError`, `LogFileStateError`, `JsonLogFileError` | json log file state error |  | 0 |
| [`FailedActivateJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/failedActivateJsonLogFile.py) | `FailedActivateJsonFile`, `FailedActivateLogFile`, `JsonLogFileStateError` | failed activate json log file | 500 | 2 |
| [`FailedChangeJsonLogFilePriority`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/failedChangeJsonLogFilePriority.py) | `FailedChangeJsonFilePriority`, `FailedChangeLogFilePriority`, `JsonLogFileStateError` | failed change json log file priority | 500 | 2 |
| [`FailedChangeJsonLogFileState`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/failedChangeJsonLogFileState.py) | `FailedChangeJsonFileState`, `FailedChangeLogFileState`, `JsonLogFileStateError` | failed change json log file state | 500 | 2 |
| [`FailedCheckJsonLogFileConformity`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/failedCheckJsonLogFileConformity.py) | `FailedCheckJsonFileConformity`, `FailedCheckLogFileConformity`, `JsonLogFileStateError` | failed check json log file conformity | 500 | 2 |
| [`FailedDisableJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/failedDisableJsonLogFile.py) | `FailedDisableJsonFile`, `FailedDisableLogFile`, `JsonLogFileStateError` | failed disable json log file | 500 | 2 |
| [`FailedLockJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/failedLockJsonLogFile.py) | `FailedLockJsonFile`, `FailedLockLogFile`, `JsonLogFileStateError` | failed lock json log file | 500 | 2 |
| [`FailedUnlockJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/failedUnlockJsonLogFile.py) | `FailedUnlockJsonFile`, `FailedUnlockLogFile`, `JsonLogFileStateError` | failed unlock json log file | 500 | 2 |
| [`JsonLogFileActiveError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/jsonLogFileActiveError.py) | `JsonFileActiveError`, `LogFileActiveError`, `JsonLogFileStateError` | json log file active error | 409 | 2 |
| [`JsonLogFileInactiveError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/jsonLogFileInactiveError.py) | `JsonFileInactiveError`, `LogFileInactiveError`, `JsonLogFileStateError` | json log file inactive error | 409 | 2 |
| [`JsonLogFileLockedError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/jsonLogFileLockedError.py) | `JsonFileLockedError`, `LogFileLockedError`, `JsonLogFileStateError` | json log file locked error | 423 | 2 |
| [`JsonLogFilePriorityError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/jsonLogFilePriorityError.py) | `JsonFilePriorityError`, `LogFilePriorityError`, `JsonLogFileStateError` | json log file priority error | 403 | 2 |
| [`JsonLogFileReadOnlyError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/jsonLogFileReadOnlyError.py) | `JsonFileReadOnlyError`, `LogFileReadOnlyError`, `JsonLogFileStateError` | json log file read only error | 403 | 2 |
| [`JsonLogFileUnlockedError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStateErrors/jsonLogFileUnlockedError.py) | `JsonFileUnlockedError`, `LogFileUnlockedError`, `JsonLogFileStateError` | json log file unlocked error | 409 | 2 |

### jsonLogFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileStorageError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStorageErrors/jsonLogFileStorageError.py) | `JsonFileStorageError`, `LogFileStorageError`, `JsonLogFileError` | json log file storage error | 500 | 2 |
| [`FailedLoadJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStorageErrors/failedLoadJsonLogFile.py) | `FailedLoadJsonFile`, `FailedLoadLogFile`, `JsonLogFileStorageError` | failed load json log file | 500 | 2 |
| [`FailedRegisterJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStorageErrors/failedRegisterJsonLogFile.py) | `FailedRegisterJsonFile`, `FailedRegisterLogFile`, `JsonLogFileStorageError` | failed register json log file | 500 | 2 |
| [`FailedSaveJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStorageErrors/failedSaveJsonLogFile.py) | `FailedSaveJsonFile`, `FailedSaveLogFile`, `JsonLogFileStorageError` | failed save json log file | 500 | 2 |
| [`FailedUnregisterJsonLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileStorageErrors/failedUnregisterJsonLogFile.py) | `FailedUnregisterJsonFile`, `FailedUnregisterLogFile`, `JsonLogFileStorageError` | failed unregister json log file | 500 | 2 |

### jsonLogFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonLogFileTagsError`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileTagsErrors/jsonLogFileTagsError.py) | `JsonFileTagsError`, `LogFileTagsError`, `JsonLogFileError` | json log file tags error | 500 | 2 |
| [`FailedAddJsonLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileTagsErrors/failedAddJsonLogFileTag.py) | `FailedAddJsonFileTag`, `FailedAddLogFileTag`, `JsonLogFileTagsError` | failed add json log file tag | 500 | 2 |
| [`FailedRemoveJsonLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileTagsErrors/failedRemoveJsonLogFileTag.py) | `FailedRemoveJsonFileTag`, `FailedRemoveLogFileTag`, `JsonLogFileTagsError` | failed remove json log file tag | 500 | 2 |
| [`FailedUpdateJsonLogFileTags`](../../../classes/events/errors/fileErrors/logFileErrors/jsonLogFileErrors/jsonLogFileTagsErrors/failedUpdateJsonLogFileTags.py) | `FailedUpdateJsonFileTags`, `FailedUpdateLogFileTags`, `JsonLogFileTagsError` | failed update json log file tags | 500 | 2 |
