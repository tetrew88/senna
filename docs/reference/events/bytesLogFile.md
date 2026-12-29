# Référence : events et erreurs, `bytesLogFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### bytesLogFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileEvent.py) | `BytesFileEvent`, `LogFileEvent` | bytes log file event |  | 0 |

### bytesLogFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileAccessEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileAccessEvents/bytesLogFileAccessEvent.py) | `BytesFileAccessEvent`, `LogFileAccessEvent`, `BytesLogFileEvent` | bytes log file access event |  | 0 |
| [`BytesLogFileValidityChecked`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileAccessEvents/bytesLogFileValidityChecked.py) | `LogFileValidityChecked`, `BytesLogFileAccessEvent` | bytes log file validity checked |  | 0 |
| [`BytesLogFileAnalyzed`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileAccessEvents/bytesLogFileAnalyzed.py) | `BytesFileAnalyzed`, `LogFileAnalyzed`, `BytesLogFileAccessEvent` | bytes log file analyzed |  | 0 |
| [`BytesLogFileChecksumComputed`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileAccessEvents/bytesLogFileChecksumComputed.py) | `BytesFileChecksumComputed`, `LogFileChecksumComputed`, `BytesLogFileAccessEvent` | bytes log file checksum computed |  | 0 |
| [`BytesLogFileChecksumVerified`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileAccessEvents/bytesLogFileChecksumVerified.py) | `BytesFileChecksumVerified`, `LogFileChecksumVerified`, `BytesLogFileAccessEvent` | bytes log file checksum verified |  | 0 |
| [`BytesLogFileInspected`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileAccessEvents/bytesLogFileInspected.py) | `BytesFileInspected`, `LogFileInspected`, `BytesLogFileAccessEvent` | bytes log file inspected |  | 0 |
| [`BytesLogFileRead`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileAccessEvents/bytesLogFileRead.py) | `BytesFileRead`, `LogFileRead`, `BytesLogFileAccessEvent` | bytes log file read |  | 0 |

### bytesLogFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileComparisonEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileComparisonEvents/bytesLogFileComparisonEvent.py) | `BytesFileComparisonEvent`, `LogFileComparisonEvent`, `BytesLogFileEvent` | bytes log file comparison event |  | 0 |
| [`BytesLogFileDiffChecked`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileComparisonEvents/bytesLogFileDiffChecked.py) | `BytesFileDiffChecked`, `LogFileDiffChecked`, `BytesLogFileComparisonEvent` | bytes log file diff checked |  | 0 |
| [`BytesLogFileEqualityChecked`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileComparisonEvents/bytesLogFileEqualityChecked.py) | `BytesFileEqualityChecked`, `LogFileEqualityChecked`, `BytesLogFileComparisonEvent` | bytes log file equality checked |  | 0 |

### bytesLogFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileLifeCycleEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileLifeCycleEvent.py) | `BytesFileLifeCycleEvent`, `LogFileLifeCycleEvent`, `BytesLogFileEvent` | bytes log file life cycle event |  | 0 |
| [`BytesLogFileCloned`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileCloned.py) | `BytesFileCloned`, `LogFileCloned`, `BytesLogFileLifeCycleEvent` | bytes log file cloned |  | 0 |
| [`BytesLogFileCreated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileCreated.py) | `BytesFileCreated`, `LogFileCreated`, `BytesLogFileLifeCycleEvent` | bytes log file created |  | 0 |
| [`BytesLogFileExpired`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileExpired.py) | `BytesFileExpired`, `LogFileExpired`, `BytesLogFileLifeCycleEvent` | bytes log file expired |  | 0 |
| [`BytesLogFileInitialized`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileInitialized.py) | `BytesFileInitialized`, `LogFileInitialized`, `BytesLogFileLifeCycleEvent` | bytes log file initialized |  | 0 |
| [`BytesLogFileTimeToLiveUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileTimeToLiveUpdated.py) | `BytesFileTimeToLiveUpdated`, `LogFileTimeToLiveUpdated`, `BytesLogFileLifeCycleEvent` | bytes log file time to live updated |  | 0 |
| [`BytesLogFileUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileUpdated.py) | `BytesFileUpdated`, `LogFileUpdated`, `BytesLogFileLifeCycleEvent` | bytes log file updated |  | 0 |
| [`BytesLogFileTimeToLiveResetted`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileLifeCycleEvents/bytesLogFileTimeToLiveResetted.py) | `BytesFileTimeToLiveResetted`, `LogFileTimeToLiveResetted`, `BytesLogFileTimeToLiveUpdated` | bytes log file time to live resetted |  | 0 |

### bytesLogFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileMetadataEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileMetadataEvents/bytesLogFileMetadataEvent.py) | `BytesFileMetadataEvent`, `LogFileMetadataEvent`, `BytesLogFileEvent` | bytes log file metadata event |  | 0 |
| [`BytesLogFileDescriptionUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileMetadataEvents/bytesLogFileDescriptionUpdated.py) | `BytesFileDescriptionUpdated`, `LogFileDescriptionUpdated`, `BytesLogFileMetadataEvent` | bytes log file description updated |  | 0 |
| [`BytesLogFileExtraDataUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileMetadataEvents/bytesLogFileExtraDataUpdated.py) | `BytesFileExtraDataUpdated`, `LogFileExtraDataUpdated`, `BytesLogFileMetadataEvent` | bytes log file extra data updated |  | 0 |
| [`BytesLogFileIdentityUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileMetadataEvents/bytesLogFileIdentityUpdated.py) | `BytesFileIdentityUpdated`, `LogFileIdentityUpdated`, `BytesLogFileMetadataEvent` | bytes log file identity updated |  | 0 |
| [`BytesLogFilePathUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileMetadataEvents/bytesLogFilePathUpdated.py) | `BytesFilePathUpdated`, `LogFilePathUpdated`, `BytesLogFileMetadataEvent` | bytes log file path updated |  | 0 |
| [`BytesLogFileSourceNameUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileMetadataEvents/bytesLogFileSourceNameUpdated.py) | `BytesFileSourceNameUpdated`, `LogFileSourceNameUpdated`, `BytesLogFileMetadataEvent` | bytes log file source name updated |  | 0 |

### bytesLogFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileOperationEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileOperationEvent.py) | `BytesFileOperationEvent`, `LogFileOperationEvent`, `BytesLogFileEvent` | bytes log file operation event |  | 0 |

### bytesLogFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileManipulationEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileManipulationEvents/bytesLogFileManipulationEvent.py) | `BytesFileManipulationEvent`, `LogFileManipulationEvent`, `BytesLogFileOperationEvent` | bytes log file manipulation event |  | 0 |
| [`BytesLogFileRotated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileManipulationEvents/bytesLogFileRotated.py) | `LogFileRotated`, `BytesLogFileManipulationEvent` | bytes log file rotated |  | 0 |
| [`BytesLogFileCopied`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileManipulationEvents/bytesLogFileCopied.py) | `BytesFileCopied`, `LogFileCopied`, `BytesLogFileManipulationEvent` | bytes log file copied |  | 0 |
| [`BytesLogFileDeleted`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileManipulationEvents/bytesLogFileDeleted.py) | `BytesFileDeleted`, `LogFileDeleted`, `BytesLogFileManipulationEvent` | bytes log file deleted |  | 0 |
| [`BytesLogFileMoved`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileManipulationEvents/bytesLogFileMoved.py) | `BytesFileMoved`, `LogFileMoved`, `BytesLogFileManipulationEvent` | bytes log file moved |  | 0 |
| [`BytesLogFileRenamed`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileManipulationEvents/bytesLogFileRenamed.py) | `BytesFileRenamed`, `LogFileRenamed`, `BytesLogFileManipulationEvent` | bytes log file renamed |  | 0 |

### bytesLogFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileWriteEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileWriteEvents/bytesLogFileWriteEvent.py) | `BytesFileWriteEvent`, `LogFileWriteEvent`, `BytesLogFileOperationEvent` | bytes log file write event |  | 0 |
| [`BytesLogFileAppended`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileWriteEvents/bytesLogFileAppended.py) | `BytesFileAppended`, `LogFileAppended`, `BytesLogFileWriteEvent` | bytes log file appended |  | 0 |
| [`BytesLogFileWritten`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileOperationEvents/bytesLogFileWriteEvents/bytesLogFileWritten.py) | `BytesFileWritten`, `LogFileWritten`, `BytesLogFileWriteEvent` | bytes log file written |  | 0 |

### bytesLogFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileSerializationEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileSerializationEvents/bytesLogFileSerializationEvent.py) | `BytesFileSerializationEvent`, `LogFileSerializationEvent`, `BytesLogFileEvent` | bytes log file serialization event |  | 0 |
| [`BytesLogFileDeserialized`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileSerializationEvents/bytesLogFileDeserialized.py) | `BytesFileDeserialized`, `LogFileDeserialized`, `BytesLogFileSerializationEvent` | bytes log file deserialized |  | 0 |
| [`BytesLogFileSerialized`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileSerializationEvents/bytesLogFileSerialized.py) | `BytesFileSerialized`, `LogFileSerialized`, `BytesLogFileSerializationEvent` | bytes log file serialized |  | 0 |

### bytesLogFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileStateEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileStateEvent.py) | `BytesFileStateEvent`, `LogFileStateEvent`, `BytesLogFileEvent` | bytes log file state event |  | 0 |
| [`BytesLogFileModificationDenied`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileModificationDenied.py) | `BytesFileModificationDenied`, `LogFileModificationDenied`, `BytesLogFileStateEvent` | bytes log file modification denied |  | 2 |
| [`BytesLogFileStateChanged`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileStateChanged.py) | `BytesFileStateChanged`, `LogFileStateChanged`, `BytesLogFileStateEvent` | bytes log file state changed |  | 0 |
| [`BytesLogFileActivated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileActivated.py) | `BytesFileActivated`, `LogFileActivated`, `BytesLogFileStateChanged` | bytes log file activated |  | 0 |
| [`BytesLogFileConformityChecked`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileConformityChecked.py) | `BytesFileConformityChecked`, `LogFileConformityChecked`, `BytesLogFileStateChanged` | bytes log file conformity checked |  | 0 |
| [`BytesLogFileDisabled`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileDisabled.py) | `BytesFileDisabled`, `LogFileDisabled`, `BytesLogFileStateChanged` | bytes log file disabled |  | 0 |
| [`BytesLogFileLocked`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileLocked.py) | `BytesFileLocked`, `LogFileLocked`, `BytesLogFileStateChanged` | bytes log file locked |  | 0 |
| [`BytesLogFilePriorityChanged`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFilePriorityChanged.py) | `BytesFilePriorityChanged`, `LogFilePriorityChanged`, `BytesLogFileStateChanged` | bytes log file priority changed |  | 0 |
| [`BytesLogFileUnlocked`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStateEvents/bytesLogFileUnlocked.py) | `BytesFileUnlocked`, `LogFileUnlocked`, `BytesLogFileStateChanged` | bytes log file unlocked |  | 0 |

### bytesLogFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileStorageEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStorageEvents/bytesLogFileStorageEvent.py) | `BytesFileStorageEvent`, `LogFileStorageEvent`, `BytesLogFileEvent` | bytes log file storage event |  | 0 |
| [`BytesLogFileLoaded`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStorageEvents/bytesLogFileLoaded.py) | `BytesFileLoaded`, `LogFileLoaded`, `BytesLogFileStorageEvent` | bytes log file loaded |  | 0 |
| [`BytesLogFileRegistered`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStorageEvents/bytesLogFileRegistered.py) | `BytesFileRegistered`, `LogFileRegistered`, `BytesLogFileStorageEvent` | bytes log file registered |  | 0 |
| [`BytesLogFileSaved`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStorageEvents/bytesLogFileSaved.py) | `BytesFileSaved`, `LogFileSaved`, `BytesLogFileStorageEvent` | bytes log file saved |  | 0 |
| [`BytesLogFileUnregistered`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileStorageEvents/bytesLogFileUnregistered.py) | `BytesFileUnregistered`, `LogFileUnregistered`, `BytesLogFileStorageEvent` | bytes log file unregistered |  | 0 |

### bytesLogFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileTagsEvent`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileTagsEvents/bytesLogFileTagsEvent.py) | `BytesFileTagsEvent`, `LogFileTagsEvent`, `BytesLogFileEvent` | bytes log file tags event |  | 0 |
| [`BytesLogFileTagAdded`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileTagsEvents/bytesLogFileTagAdded.py) | `BytesFileTagAdded`, `LogFileTagAdded`, `BytesLogFileTagsEvent` | bytes log file tag added |  | 0 |
| [`BytesLogFileTagRemoved`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileTagsEvents/bytesLogFileTagRemoved.py) | `BytesFileTagRemoved`, `LogFileTagRemoved`, `BytesLogFileTagsEvent` | bytes log file tag removed |  | 0 |
| [`BytesLogFileTagsUpdated`](../../../classes/events/fileEvents/logFileEvents/bytesLogFileEvents/bytesLogFileTagsEvents/bytesLogFileTagsUpdated.py) | `BytesFileTagsUpdated`, `LogFileTagsUpdated`, `BytesLogFileTagsEvent` | bytes log file tags updated |  | 0 |

## Erreurs

### bytesLogFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileError.py) | `BytesLogFileEvent`, `BytesFileError`, `LogFileError` | bytes log file error |  | 0 |
| [`BytesLogFileAttributeNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAttributeNotConform.py) | `BytesFileAttributeNotConform`, `LogFileAttributeNotConform`, `BytesLogFileError` | bytes log file attribute not conform | 422 | 2 |
| [`BytesLogFileNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileNotConform.py) | `BytesFileNotConform`, `LogFileNotConform`, `BytesLogFileError` | bytes log file not conform | 422 | 3 |

### bytesLogFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileAccessError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileAccessError.py) | `BytesFileAccessError`, `LogFileAccessError`, `BytesLogFileError` | bytes log file access error | 403 | 2 |
| [`InvalidBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/invalidBytesLogFile.py) | `InvalidLogFile`, `BytesLogFileAccessError` | invalid bytes log file | 422 | 2 |
| [`BytesLogFileAccessDenied`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileAccessDenied.py) | `BytesFileAccessDenied`, `LogFileAccessDenied`, `BytesLogFileAccessError` | bytes log file access denied | 403 | 3 |
| [`FailedCheckBytesLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/failedCheckBytesLogFileChecksum.py) | `FailedCheckBytesFileChecksum`, `FailedCheckLogFileChecksum`, `BytesLogFileAccessError` | failed check bytes log file checksum | 500 | 2 |
| [`FailedComputeBytesLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/failedComputeBytesLogFileChecksum.py) | `FailedComputeBytesFileChecksum`, `FailedComputeLogFileChecksum`, `BytesLogFileAccessError` | failed compute bytes log file checksum | 500 | 2 |
| [`FailedInspectBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/failedInspectBytesLogFile.py) | `FailedInspectBytesFile`, `FailedInspectLogFile`, `BytesLogFileAccessError` | failed inspect bytes log file | 500 | 2 |
| [`FailedReadBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/failedReadBytesLogFile.py) | `FailedReadBytesFile`, `FailedReadLogFile`, `BytesLogFileAccessError` | failed read bytes log file | 500 | 2 |
| [`InvalidBytesLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/invalidBytesLogFileChecksum.py) | `InvalidBytesFileChecksum`, `InvalidLogFileChecksum`, `BytesLogFileAccessError` | invalid bytes log file checksum | 422 | 3 |

### bytesLogFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileInformationError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/bytesLogFileInformationError.py) | `BytesFileInformationError`, `LogFileInformationError`, `BytesLogFileAccessError` | bytes log file information | 500 | 2 |
| [`FailedCheckBytesLogFileBinary`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedCheckBytesLogFileBinary.py) | `FailedCheckBytesFileBinary`, `BytesLogFileInformationError` | failed check bytes log file binary | 500 | 2 |
| [`FailedCheckBytesLogFileValidity`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedCheckBytesLogFileValidity.py) | `FailedCheckLogFileValidity`, `BytesLogFileInformationError` | failed check bytes log file validity | 500 | 2 |
| [`FailedAnalyzeBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedAnalyzeBytesLogFile.py) | `FailedAnalyzeBytesFile`, `FailedAnalyzeLogFile`, `BytesLogFileInformationError` | failed analyze bytes log file | 500 | 2 |
| [`FailedCheckBytesLogFileExecutability`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedCheckBytesLogFileExecutability.py) | `FailedCheckBytesFileExecutability`, `FailedCheckLogFileExecutability`, `BytesLogFileInformationError` | failed check bytes log file executability | 500 | 2 |
| [`FailedCheckBytesLogFileExistence`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedCheckBytesLogFileExistence.py) | `FailedCheckBytesFileExistence`, `FailedCheckLogFileExistence`, `BytesLogFileInformationError` | failed check bytes log file existence | 500 | 2 |
| [`FailedCheckBytesLogFileReadability`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedCheckBytesLogFileReadability.py) | `FailedCheckBytesFileReadability`, `FailedCheckLogFileReadability`, `BytesLogFileInformationError` | failed check bytes log file readability | 500 | 2 |
| [`FailedCheckBytesLogFileSymlink`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedCheckBytesLogFileSymlink.py) | `FailedCheckBytesFileSymlink`, `FailedCheckLogFileSymlink`, `BytesLogFileInformationError` | failed check bytes log file symlink | 500 | 2 |
| [`FailedCheckBytesLogFileWritability`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedCheckBytesLogFileWritability.py) | `FailedCheckBytesFileWritability`, `FailedCheckLogFileWritability`, `BytesLogFileInformationError` | failed check bytes log file writability | 500 | 2 |
| [`FailedGetBytesLogFileAccessDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileAccessDatetime.py) | `FailedGetBytesFileAccessDatetime`, `FailedGetLogFileAccessDatetime`, `BytesLogFileInformationError` | failed get bytes log file access datetime | 500 | 2 |
| [`FailedGetBytesLogFileBaseName`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileBaseName.py) | `FailedGetBytesFileBaseName`, `FailedGetLogFileBaseName`, `BytesLogFileInformationError` | failed get bytes log file base name | 500 | 2 |
| [`FailedGetBytesLogFileCreationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileCreationDatetime.py) | `FailedGetBytesFileCreationDatetime`, `FailedGetLogFileCreationDatetime`, `BytesLogFileInformationError` | failed get bytes log file creation datetime | 500 | 2 |
| [`FailedGetBytesLogFileDirectory`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileDirectory.py) | `FailedGetBytesFileDirectory`, `FailedGetLogFileDirectory`, `BytesLogFileInformationError` | failed get bytes log file directory | 500 | 2 |
| [`FailedGetBytesLogFileExtension`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileExtension.py) | `FailedGetBytesFileExtension`, `FailedGetLogFileExtension`, `BytesLogFileInformationError` | failed get bytes log file extension | 500 | 2 |
| [`FailedGetBytesLogFileModificationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileModificationDatetime.py) | `FailedGetBytesFileModificationDatetime`, `FailedGetLogFileModificationDatetime`, `BytesLogFileInformationError` | failed get bytes log file modification datetime | 500 | 2 |
| [`FailedGetBytesLogFileName`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileName.py) | `FailedGetBytesFileName`, `FailedGetLogFileName`, `BytesLogFileInformationError` | failed get bytes log file name | 500 | 2 |
| [`FailedGetBytesLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFilePath.py) | `FailedGetBytesFilePath`, `FailedGetLogFilePath`, `BytesLogFileInformationError` | failed get bytes log file path | 500 | 2 |
| [`FailedGetBytesLogFilePermissions`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFilePermissions.py) | `FailedGetBytesFilePermissions`, `FailedGetLogFilePermissions`, `BytesLogFileInformationError` | failed get bytes log file permissions | 500 | 2 |
| [`FailedGetBytesLogFileRealPath`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileRealPath.py) | `FailedGetBytesFileRealPath`, `FailedGetLogFileRealPath`, `BytesLogFileInformationError` | failed get bytes log file real path | 500 | 2 |
| [`FailedGetBytesLogFileSize`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileAccessErrors/bytesLogFileInformationErrors/failedGetBytesLogFileSize.py) | `FailedGetBytesFileSize`, `FailedGetLogFileSize`, `BytesLogFileInformationError` | failed get bytes log file size | 500 | 2 |

### bytesLogFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileComparisonError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileComparisonErrors/bytesLogFileComparisonError.py) | `BytesFileComparisonError`, `LogFileComparisonError`, `BytesLogFileError` | bytes log file comparison error | 500 | 2 |
| [`FailedCheckBytesLogFileDiff`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileComparisonErrors/failedCheckBytesLogFileDiff.py) | `FailedCheckBytesFileDiff`, `FailedCheckLogFileDiff`, `BytesLogFileComparisonError` | failed check bytes log file diff | 500 | 2 |
| [`FailedCheckBytesLogFileEquality`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileComparisonErrors/failedCheckBytesLogFileEquality.py) | `FailedCheckBytesFileEquality`, `FailedCheckLogFileEquality`, `BytesLogFileComparisonError` | failed check bytes log file equality | 500 | 2 |
| [`IncompatibleBytesLogFileComparison`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileComparisonErrors/incompatibleBytesLogFileComparison.py) | `IncompatibleBytesFileComparison`, `IncompatibleLogFileComparison`, `BytesLogFileComparisonError` | incompatible bytes log file comparison | 422 | 2 |

### bytesLogFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileLifeCycleError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/bytesLogFileLifeCycleError.py) | `BytesFileLifeCycleError`, `LogFileLifeCycleError`, `BytesLogFileError` | bytes log file life cycle error | 500 | 2 |
| [`BytesLogFileExpiredError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/bytesLogFileExpiredError.py) | `BytesFileExpiredError`, `LogFileExpiredError`, `BytesLogFileLifeCycleError` | bytes log file expired error | 410 | 2 |
| [`FailedCloneBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/failedCloneBytesLogFile.py) | `FailedCloneBytesFile`, `FailedCloneLogFile`, `BytesLogFileLifeCycleError` | failed clone bytes log file | 500 | 2 |
| [`FailedCreateBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/failedCreateBytesLogFile.py) | `FailedCreateBytesFile`, `FailedCreateLogFile`, `BytesLogFileLifeCycleError` | failed create bytes log file | 500 | 2 |
| [`FailedInitializeBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/failedInitializeBytesLogFile.py) | `FailedInitializeBytesFile`, `FailedInitializeLogFile`, `BytesLogFileLifeCycleError` | failed initialize bytes log file | 500 | 2 |
| [`FailedResetBytesLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/failedResetBytesLogFileTimeToLive.py) | `FailedResetBytesFileTimeToLive`, `FailedResetLogFileTimeToLive`, `BytesLogFileLifeCycleError` | failed reset bytes log file time to live | 500 | 2 |
| [`FailedUpdateBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/failedUpdateBytesLogFile.py) | `FailedUpdateBytesFile`, `FailedUpdateLogFile`, `BytesLogFileLifeCycleError` | failed update bytes log file | 500 | 2 |
| [`FailedUpdateBytesLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileLifeCycleErrors/failedUpdateBytesLogFileTimeToLive.py) | `FailedUpdateBytesFileTimeToLive`, `FailedUpdateLogFileTimeToLive`, `BytesLogFileLifeCycleError` | failed update bytes log file time to live | 500 | 2 |

### bytesLogFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileMetadataError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileMetadataErrors/bytesLogFileMetadataError.py) | `BytesFileMetadataError`, `LogFileMetadataError`, `BytesLogFileError` | bytes log file metadata error | 500 | 2 |
| [`FailedUpdateBytesLogFileDescription`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileMetadataErrors/failedUpdateBytesLogFileDescription.py) | `FailedUpdateBytesFileDescription`, `FailedUpdateLogFileDescription`, `BytesLogFileMetadataError` | failed update bytes log file description | 500 | 2 |
| [`FailedUpdateBytesLogFileExtraData`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileMetadataErrors/failedUpdateBytesLogFileExtraData.py) | `FailedUpdateBytesFileExtraData`, `FailedUpdateLogFileExtraData`, `BytesLogFileMetadataError` | failed update bytes log file extra data | 500 | 2 |
| [`FailedUpdateBytesLogFileIdentity`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileMetadataErrors/failedUpdateBytesLogFileIdentity.py) | `FailedUpdateBytesFileIdentity`, `FailedUpdateLogFileIdentity`, `BytesLogFileMetadataError` | failed update bytes log file identity | 500 | 2 |
| [`FailedUpdateBytesLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileMetadataErrors/failedUpdateBytesLogFilePath.py) | `FailedUpdateBytesFilePath`, `FailedUpdateLogFilePath`, `BytesLogFileMetadataError` | failed update bytes log file path | 500 | 2 |
| [`FailedUpdateBytesLogFileSourceName`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileMetadataErrors/failedUpdateBytesLogFileSourceName.py) | `FailedUpdateBytesFileSourceName`, `FailedUpdateLogFileSourceName`, `BytesLogFileMetadataError` | failed update bytes log file source name | 500 | 2 |

### bytesLogFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileOperationError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileOperationError.py) | `BytesFileOperationError`, `LogFileOperationError`, `BytesLogFileError` | bytes log file operation error |  | 0 |
| [`BytesLogFileAlreadyExists`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileAlreadyExists.py) | `BytesFileAlreadyExists`, `LogFileAlreadyExists`, `BytesLogFileOperationError` | bytes log file already exists | 409 | 2 |
| [`BytesLogFileNotFound`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileNotFound.py) | `BytesFileNotFound`, `LogFileNotFound`, `BytesLogFileOperationError` | bytes log file not found | 404 | 2 |

### bytesLogFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileManipulationError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileManipulationErrors/bytesLogFileManipulationError.py) | `BytesFileManipulationError`, `LogFileManipulationError`, `BytesLogFileOperationError` | bytes log file manipulation error | 500 | 2 |
| [`FailedRotateBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileManipulationErrors/failedRotateBytesLogFile.py) | `FailedRotateLogFile`, `BytesLogFileManipulationError` | failed rotate bytes log file | 500 | 2 |
| [`FailedCopyBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileManipulationErrors/failedCopyBytesLogFile.py) | `FailedCopyBytesFile`, `FailedCopyLogFile`, `BytesLogFileManipulationError` | failed copy bytes log file | 500 | 2 |
| [`FailedDeleteBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileManipulationErrors/failedDeleteBytesLogFile.py) | `FailedDeleteBytesFile`, `FailedDeleteLogFile`, `BytesLogFileManipulationError` | failed delete bytes log file | 500 | 2 |
| [`FailedMoveBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileManipulationErrors/failedMoveBytesLogFile.py) | `FailedMoveBytesFile`, `FailedMoveLogFile`, `BytesLogFileManipulationError` | failed move bytes log file | 500 | 2 |
| [`FailedRenameBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileManipulationErrors/failedRenameBytesLogFile.py) | `FailedRenameBytesFile`, `FailedRenameLogFile`, `BytesLogFileManipulationError` | failed rename bytes log file | 500 | 2 |

### bytesLogFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileWriteError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileWriteErrors/bytesLogFileWriteError.py) | `BytesFileWriteError`, `LogFileWriteError`, `BytesLogFileOperationError` | bytes log file write error | 500 | 2 |
| [`InvalidBytesLogFileEntry`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileWriteErrors/invalidBytesLogFileEntry.py) | `InvalidBytesFileData`, `InvalidLogFileEntry`, `BytesLogFileWriteError` | invalid bytes log file entry | 422 | 2 |
| [`FailedAppendBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileWriteErrors/failedAppendBytesLogFile.py) | `FailedAppendBytesFile`, `FailedAppendLogFile`, `BytesLogFileWriteError` | failed append bytes log file | 500 | 2 |
| [`FailedWriteBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileOperationErrors/bytesLogFileWriteErrors/failedWriteBytesLogFile.py) | `FailedWriteBytesFile`, `FailedWriteLogFile`, `BytesLogFileWriteError` | failed write bytes log file | 500 | 2 |

### bytesLogFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileSerializationError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileSerializationErrors/bytesLogFileSerializationError.py) | `BytesFileSerializationError`, `LogFileSerializationError`, `BytesLogFileError` | bytes log file serialization error | 500 | 2 |
| [`FailedDeserializeBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileSerializationErrors/failedDeserializeBytesLogFile.py) | `FailedDeserializeBytesFile`, `FailedDeserializeLogFile`, `BytesLogFileSerializationError` | failed deserialize bytes log file | 422 | 2 |
| [`FailedSerializeBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileSerializationErrors/failedSerializeBytesLogFile.py) | `FailedSerializeBytesFile`, `FailedSerializeLogFile`, `BytesLogFileSerializationError` | failed serialize bytes log file | 500 | 2 |

### bytesLogFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileStateError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/bytesLogFileStateError.py) | `BytesFileStateError`, `LogFileStateError`, `BytesLogFileError` | bytes log file state error |  | 0 |
| [`BytesLogFileActiveError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/bytesLogFileActiveError.py) | `BytesFileActiveError`, `LogFileActiveError`, `BytesLogFileStateError` | bytes log file active error | 409 | 2 |
| [`BytesLogFileInactiveError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/bytesLogFileInactiveError.py) | `BytesFileInactiveError`, `LogFileInactiveError`, `BytesLogFileStateError` | bytes log file inactive error | 409 | 2 |
| [`BytesLogFileLockedError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/bytesLogFileLockedError.py) | `BytesFileLockedError`, `LogFileLockedError`, `BytesLogFileStateError` | bytes log file locked error | 423 | 2 |
| [`BytesLogFilePriorityError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/bytesLogFilePriorityError.py) | `BytesFilePriorityError`, `LogFilePriorityError`, `BytesLogFileStateError` | bytes log file priority error | 403 | 2 |
| [`BytesLogFileReadOnlyError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/bytesLogFileReadOnlyError.py) | `BytesFileReadOnlyError`, `LogFileReadOnlyError`, `BytesLogFileStateError` | bytes log file read only error | 403 | 2 |
| [`BytesLogFileUnlockedError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/bytesLogFileUnlockedError.py) | `BytesFileUnlockedError`, `LogFileUnlockedError`, `BytesLogFileStateError` | bytes log file unlocked error | 409 | 2 |
| [`FailedActivateBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/failedActivateBytesLogFile.py) | `FailedActivateBytesFile`, `FailedActivateLogFile`, `BytesLogFileStateError` | failed activate bytes log file | 500 | 2 |
| [`FailedChangeBytesLogFilePriority`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/failedChangeBytesLogFilePriority.py) | `FailedChangeBytesFilePriority`, `FailedChangeLogFilePriority`, `BytesLogFileStateError` | failed change bytes log file priority | 500 | 2 |
| [`FailedChangeBytesLogFileState`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/failedChangeBytesLogFileState.py) | `FailedChangeBytesFileState`, `FailedChangeLogFileState`, `BytesLogFileStateError` | failed change bytes log file state | 500 | 2 |
| [`FailedCheckBytesLogFileConformity`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/failedCheckBytesLogFileConformity.py) | `FailedCheckBytesFileConformity`, `FailedCheckLogFileConformity`, `BytesLogFileStateError` | failed check bytes log file conformity | 500 | 2 |
| [`FailedDisableBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/failedDisableBytesLogFile.py) | `FailedDisableBytesFile`, `FailedDisableLogFile`, `BytesLogFileStateError` | failed disable bytes log file | 500 | 2 |
| [`FailedLockBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/failedLockBytesLogFile.py) | `FailedLockBytesFile`, `FailedLockLogFile`, `BytesLogFileStateError` | failed lock bytes log file | 500 | 2 |
| [`FailedUnlockBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStateErrors/failedUnlockBytesLogFile.py) | `FailedUnlockBytesFile`, `FailedUnlockLogFile`, `BytesLogFileStateError` | failed unlock bytes log file | 500 | 2 |

### bytesLogFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileStorageError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStorageErrors/bytesLogFileStorageError.py) | `BytesFileStorageError`, `LogFileStorageError`, `BytesLogFileError` | bytes log file storage error | 500 | 2 |
| [`FailedLoadBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStorageErrors/failedLoadBytesLogFile.py) | `FailedLoadBytesFile`, `FailedLoadLogFile`, `BytesLogFileStorageError` | failed load bytes log file | 500 | 2 |
| [`FailedRegisterBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStorageErrors/failedRegisterBytesLogFile.py) | `FailedRegisterBytesFile`, `FailedRegisterLogFile`, `BytesLogFileStorageError` | failed register bytes log file | 500 | 2 |
| [`FailedSaveBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStorageErrors/failedSaveBytesLogFile.py) | `FailedSaveBytesFile`, `FailedSaveLogFile`, `BytesLogFileStorageError` | failed save bytes log file | 500 | 2 |
| [`FailedUnregisterBytesLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileStorageErrors/failedUnregisterBytesLogFile.py) | `FailedUnregisterBytesFile`, `FailedUnregisterLogFile`, `BytesLogFileStorageError` | failed unregister bytes log file | 500 | 2 |

### bytesLogFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesLogFileTagsError`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileTagsErrors/bytesLogFileTagsError.py) | `BytesFileTagsError`, `LogFileTagsError`, `BytesLogFileError` | bytes log file tags error | 500 | 2 |
| [`FailedAddBytesLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileTagsErrors/failedAddBytesLogFileTag.py) | `FailedAddBytesFileTag`, `FailedAddLogFileTag`, `BytesLogFileTagsError` | failed add bytes log file tag | 500 | 2 |
| [`FailedRemoveBytesLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileTagsErrors/failedRemoveBytesLogFileTag.py) | `FailedRemoveBytesFileTag`, `FailedRemoveLogFileTag`, `BytesLogFileTagsError` | failed remove bytes log file tag | 500 | 2 |
| [`FailedUpdateBytesLogFileTags`](../../../classes/events/errors/fileErrors/logFileErrors/bytesLogFileErrors/bytesLogFileTagsErrors/failedUpdateBytesLogFileTags.py) | `FailedUpdateBytesFileTags`, `FailedUpdateLogFileTags`, `BytesLogFileTagsError` | failed update bytes log file tags | 500 | 2 |
