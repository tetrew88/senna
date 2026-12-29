# Référence : events et erreurs, `encryptedLogFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### encryptedLogFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileEvent.py) | `EncryptedFileEvent`, `LogFileEvent` | encrypted log file event |  | 0 |

### encryptedLogFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileAccessEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileAccessEvents/encryptedLogFileAccessEvent.py) | `EncryptedFileAccessEvent`, `LogFileAccessEvent`, `EncryptedLogFileEvent` | encrypted log file access event |  | 0 |
| [`EncryptedLogFileValidityChecked`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileAccessEvents/encryptedLogFileValidityChecked.py) | `LogFileValidityChecked`, `EncryptedLogFileAccessEvent` | encrypted log file validity checked |  | 0 |
| [`EncryptedLogFileAnalyzed`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileAccessEvents/encryptedLogFileAnalyzed.py) | `EncryptedFileAnalyzed`, `LogFileAnalyzed`, `EncryptedLogFileAccessEvent` | encrypted log file analyzed |  | 0 |
| [`EncryptedLogFileChecksumComputed`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileAccessEvents/encryptedLogFileChecksumComputed.py) | `EncryptedFileChecksumComputed`, `LogFileChecksumComputed`, `EncryptedLogFileAccessEvent` | encrypted log file checksum computed |  | 0 |
| [`EncryptedLogFileChecksumVerified`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileAccessEvents/encryptedLogFileChecksumVerified.py) | `EncryptedFileChecksumVerified`, `LogFileChecksumVerified`, `EncryptedLogFileAccessEvent` | encrypted log file checksum verified |  | 0 |
| [`EncryptedLogFileInspected`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileAccessEvents/encryptedLogFileInspected.py) | `EncryptedFileInspected`, `LogFileInspected`, `EncryptedLogFileAccessEvent` | encrypted log file inspected |  | 0 |
| [`EncryptedLogFileRead`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileAccessEvents/encryptedLogFileRead.py) | `EncryptedFileRead`, `LogFileRead`, `EncryptedLogFileAccessEvent` | encrypted log file read |  | 0 |

### encryptedLogFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileComparisonEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileComparisonEvents/encryptedLogFileComparisonEvent.py) | `EncryptedFileComparisonEvent`, `LogFileComparisonEvent`, `EncryptedLogFileEvent` | encrypted log file comparison event |  | 0 |
| [`EncryptedLogFileDiffChecked`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileComparisonEvents/encryptedLogFileDiffChecked.py) | `EncryptedFileDiffChecked`, `LogFileDiffChecked`, `EncryptedLogFileComparisonEvent` | encrypted log file diff checked |  | 0 |
| [`EncryptedLogFileEqualityChecked`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileComparisonEvents/encryptedLogFileEqualityChecked.py) | `EncryptedFileEqualityChecked`, `LogFileEqualityChecked`, `EncryptedLogFileComparisonEvent` | encrypted log file equality checked |  | 0 |

### encryptedLogFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileLifeCycleEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileLifeCycleEvent.py) | `EncryptedFileLifeCycleEvent`, `LogFileLifeCycleEvent`, `EncryptedLogFileEvent` | encrypted log file life cycle event |  | 0 |
| [`EncryptedLogFileCloned`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileCloned.py) | `EncryptedFileCloned`, `LogFileCloned`, `EncryptedLogFileLifeCycleEvent` | encrypted log file cloned |  | 0 |
| [`EncryptedLogFileCreated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileCreated.py) | `EncryptedFileCreated`, `LogFileCreated`, `EncryptedLogFileLifeCycleEvent` | encrypted log file created |  | 0 |
| [`EncryptedLogFileExpired`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileExpired.py) | `EncryptedFileExpired`, `LogFileExpired`, `EncryptedLogFileLifeCycleEvent` | encrypted log file expired |  | 0 |
| [`EncryptedLogFileInitialized`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileInitialized.py) | `EncryptedFileInitialized`, `LogFileInitialized`, `EncryptedLogFileLifeCycleEvent` | encrypted log file initialized |  | 0 |
| [`EncryptedLogFileTimeToLiveUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileTimeToLiveUpdated.py) | `EncryptedFileTimeToLiveUpdated`, `LogFileTimeToLiveUpdated`, `EncryptedLogFileLifeCycleEvent` | encrypted log file time to live updated |  | 0 |
| [`EncryptedLogFileUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileUpdated.py) | `EncryptedFileUpdated`, `LogFileUpdated`, `EncryptedLogFileLifeCycleEvent` | encrypted log file updated |  | 0 |
| [`EncryptedLogFileTimeToLiveResetted`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileLifeCycleEvents/encryptedLogFileTimeToLiveResetted.py) | `EncryptedFileTimeToLiveResetted`, `LogFileTimeToLiveResetted`, `EncryptedLogFileTimeToLiveUpdated` | encrypted log file time to live resetted |  | 0 |

### encryptedLogFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileMetadataEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileMetadataEvents/encryptedLogFileMetadataEvent.py) | `EncryptedFileMetadataEvent`, `LogFileMetadataEvent`, `EncryptedLogFileEvent` | encrypted log file metadata event |  | 0 |
| [`EncryptedLogFileDescriptionUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileMetadataEvents/encryptedLogFileDescriptionUpdated.py) | `EncryptedFileDescriptionUpdated`, `LogFileDescriptionUpdated`, `EncryptedLogFileMetadataEvent` | encrypted log file description updated |  | 0 |
| [`EncryptedLogFileExtraDataUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileMetadataEvents/encryptedLogFileExtraDataUpdated.py) | `EncryptedFileExtraDataUpdated`, `LogFileExtraDataUpdated`, `EncryptedLogFileMetadataEvent` | encrypted log file extra data updated |  | 0 |
| [`EncryptedLogFileIdentityUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileMetadataEvents/encryptedLogFileIdentityUpdated.py) | `EncryptedFileIdentityUpdated`, `LogFileIdentityUpdated`, `EncryptedLogFileMetadataEvent` | encrypted log file identity updated |  | 0 |
| [`EncryptedLogFilePathUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileMetadataEvents/encryptedLogFilePathUpdated.py) | `EncryptedFilePathUpdated`, `LogFilePathUpdated`, `EncryptedLogFileMetadataEvent` | encrypted log file path updated |  | 0 |
| [`EncryptedLogFileSourceNameUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileMetadataEvents/encryptedLogFileSourceNameUpdated.py) | `EncryptedFileSourceNameUpdated`, `LogFileSourceNameUpdated`, `EncryptedLogFileMetadataEvent` | encrypted log file source name updated |  | 0 |

### encryptedLogFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileOperationEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileOperationEvent.py) | `EncryptedFileOperationEvent`, `LogFileOperationEvent`, `EncryptedLogFileEvent` | encrypted log file operation event |  | 0 |

### encryptedLogFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileManipulationEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileManipulationEvents/encryptedLogFileManipulationEvent.py) | `EncryptedFileManipulationEvent`, `LogFileManipulationEvent`, `EncryptedLogFileOperationEvent` | encrypted log file manipulation event |  | 0 |
| [`EncryptedLogFileRotated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileManipulationEvents/encryptedLogFileRotated.py) | `LogFileRotated`, `EncryptedLogFileManipulationEvent` | encrypted log file rotated |  | 0 |
| [`EncryptedLogFileCopied`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileManipulationEvents/encryptedLogFileCopied.py) | `EncryptedFileCopied`, `LogFileCopied`, `EncryptedLogFileManipulationEvent` | encrypted log file copied |  | 0 |
| [`EncryptedLogFileDeleted`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileManipulationEvents/encryptedLogFileDeleted.py) | `EncryptedFileDeleted`, `LogFileDeleted`, `EncryptedLogFileManipulationEvent` | encrypted log file deleted |  | 0 |
| [`EncryptedLogFileMoved`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileManipulationEvents/encryptedLogFileMoved.py) | `EncryptedFileMoved`, `LogFileMoved`, `EncryptedLogFileManipulationEvent` | encrypted log file moved |  | 0 |
| [`EncryptedLogFileRenamed`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileManipulationEvents/encryptedLogFileRenamed.py) | `EncryptedFileRenamed`, `LogFileRenamed`, `EncryptedLogFileManipulationEvent` | encrypted log file renamed |  | 0 |

### encryptedLogFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileWriteEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileWriteEvents/encryptedLogFileWriteEvent.py) | `EncryptedFileWriteEvent`, `LogFileWriteEvent`, `EncryptedLogFileOperationEvent` | encrypted log file write event |  | 0 |
| [`EncryptedLogFileAppended`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileWriteEvents/encryptedLogFileAppended.py) | `EncryptedFileAppended`, `LogFileAppended`, `EncryptedLogFileWriteEvent` | encrypted log file appended |  | 0 |
| [`EncryptedLogFileWritten`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileOperationEvents/encryptedLogFileWriteEvents/encryptedLogFileWritten.py) | `EncryptedFileWritten`, `LogFileWritten`, `EncryptedLogFileWriteEvent` | encrypted log file written |  | 0 |

### encryptedLogFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileSerializationEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileSerializationEvents/encryptedLogFileSerializationEvent.py) | `EncryptedFileSerializationEvent`, `LogFileSerializationEvent`, `EncryptedLogFileEvent` | encrypted log file serialization event |  | 0 |
| [`EncryptedLogFileDeserialized`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileSerializationEvents/encryptedLogFileDeserialized.py) | `EncryptedFileDeserialized`, `LogFileDeserialized`, `EncryptedLogFileSerializationEvent` | encrypted log file deserialized |  | 0 |
| [`EncryptedLogFileSerialized`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileSerializationEvents/encryptedLogFileSerialized.py) | `EncryptedFileSerialized`, `LogFileSerialized`, `EncryptedLogFileSerializationEvent` | encrypted log file serialized |  | 0 |

### encryptedLogFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileStateEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileStateEvent.py) | `EncryptedFileStateEvent`, `LogFileStateEvent`, `EncryptedLogFileEvent` | encrypted log file state event |  | 0 |
| [`EncryptedLogFileModificationDenied`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileModificationDenied.py) | `EncryptedFileModificationDenied`, `LogFileModificationDenied`, `EncryptedLogFileStateEvent` | encrypted log file modification denied |  | 2 |
| [`EncryptedLogFileStateChanged`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileStateChanged.py) | `EncryptedFileStateChanged`, `LogFileStateChanged`, `EncryptedLogFileStateEvent` | encrypted log file state changed |  | 0 |
| [`EncryptedLogFileActivated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileActivated.py) | `EncryptedFileActivated`, `LogFileActivated`, `EncryptedLogFileStateChanged` | encrypted log file activated |  | 0 |
| [`EncryptedLogFileConformityChecked`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileConformityChecked.py) | `EncryptedFileConformityChecked`, `LogFileConformityChecked`, `EncryptedLogFileStateChanged` | encrypted log file conformity checked |  | 0 |
| [`EncryptedLogFileDisabled`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileDisabled.py) | `EncryptedFileDisabled`, `LogFileDisabled`, `EncryptedLogFileStateChanged` | encrypted log file disabled |  | 0 |
| [`EncryptedLogFileLocked`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileLocked.py) | `EncryptedFileLocked`, `LogFileLocked`, `EncryptedLogFileStateChanged` | encrypted log file locked |  | 0 |
| [`EncryptedLogFilePriorityChanged`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFilePriorityChanged.py) | `EncryptedFilePriorityChanged`, `LogFilePriorityChanged`, `EncryptedLogFileStateChanged` | encrypted log file priority changed |  | 0 |
| [`EncryptedLogFileUnlocked`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStateEvents/encryptedLogFileUnlocked.py) | `EncryptedFileUnlocked`, `LogFileUnlocked`, `EncryptedLogFileStateChanged` | encrypted log file unlocked |  | 0 |

### encryptedLogFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileStorageEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStorageEvents/encryptedLogFileStorageEvent.py) | `EncryptedFileStorageEvent`, `LogFileStorageEvent`, `EncryptedLogFileEvent` | encrypted log file storage event |  | 0 |
| [`EncryptedLogFileLoaded`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStorageEvents/encryptedLogFileLoaded.py) | `EncryptedFileLoaded`, `LogFileLoaded`, `EncryptedLogFileStorageEvent` | encrypted log file loaded |  | 0 |
| [`EncryptedLogFileRegistered`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStorageEvents/encryptedLogFileRegistered.py) | `EncryptedFileRegistered`, `LogFileRegistered`, `EncryptedLogFileStorageEvent` | encrypted log file registered |  | 0 |
| [`EncryptedLogFileSaved`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStorageEvents/encryptedLogFileSaved.py) | `EncryptedFileSaved`, `LogFileSaved`, `EncryptedLogFileStorageEvent` | encrypted log file saved |  | 0 |
| [`EncryptedLogFileUnregistered`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileStorageEvents/encryptedLogFileUnregistered.py) | `EncryptedFileUnregistered`, `LogFileUnregistered`, `EncryptedLogFileStorageEvent` | encrypted log file unregistered |  | 0 |

### encryptedLogFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileTagsEvent`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileTagsEvents/encryptedLogFileTagsEvent.py) | `EncryptedFileTagsEvent`, `LogFileTagsEvent`, `EncryptedLogFileEvent` | encrypted log file tags event |  | 0 |
| [`EncryptedLogFileTagAdded`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileTagsEvents/encryptedLogFileTagAdded.py) | `EncryptedFileTagAdded`, `LogFileTagAdded`, `EncryptedLogFileTagsEvent` | encrypted log file tag added |  | 0 |
| [`EncryptedLogFileTagRemoved`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileTagsEvents/encryptedLogFileTagRemoved.py) | `EncryptedFileTagRemoved`, `LogFileTagRemoved`, `EncryptedLogFileTagsEvent` | encrypted log file tag removed |  | 0 |
| [`EncryptedLogFileTagsUpdated`](../../../classes/events/fileEvents/logFileEvents/encryptedLogFileEvents/encryptedLogFileTagsEvents/encryptedLogFileTagsUpdated.py) | `EncryptedFileTagsUpdated`, `LogFileTagsUpdated`, `EncryptedLogFileTagsEvent` | encrypted log file tags updated |  | 0 |

## Erreurs

### encryptedLogFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileError.py) | `EncryptedLogFileEvent`, `EncryptedFileError`, `LogFileError` | encrypted log file error |  | 0 |
| [`EncryptedLogFileAttributeNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAttributeNotConform.py) | `EncryptedFileAttributeNotConform`, `LogFileAttributeNotConform`, `EncryptedLogFileError` | encrypted log file attribute not conform | 422 | 2 |
| [`EncryptedLogFileNotConform`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileNotConform.py) | `EncryptedFileNotConform`, `LogFileNotConform`, `EncryptedLogFileError` | encrypted log file not conform | 422 | 3 |

### encryptedLogFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileAccessError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileAccessError.py) | `EncryptedFileAccessError`, `LogFileAccessError`, `EncryptedLogFileError` | encrypted log file access error | 403 | 2 |
| [`InvalidEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/invalidEncryptedLogFile.py) | `InvalidLogFile`, `EncryptedLogFileAccessError` | invalid encrypted log file | 422 | 2 |
| [`EncryptedLogFileAccessDenied`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileAccessDenied.py) | `EncryptedFileAccessDenied`, `LogFileAccessDenied`, `EncryptedLogFileAccessError` | encrypted log file access denied | 403 | 3 |
| [`FailedCheckEncryptedLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/failedCheckEncryptedLogFileChecksum.py) | `FailedCheckEncryptedFileChecksum`, `FailedCheckLogFileChecksum`, `EncryptedLogFileAccessError` | failed check encrypted log file checksum | 500 | 2 |
| [`FailedComputeEncryptedLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/failedComputeEncryptedLogFileChecksum.py) | `FailedComputeEncryptedFileChecksum`, `FailedComputeLogFileChecksum`, `EncryptedLogFileAccessError` | failed compute encrypted log file checksum | 500 | 2 |
| [`FailedInspectEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/failedInspectEncryptedLogFile.py) | `FailedInspectEncryptedFile`, `FailedInspectLogFile`, `EncryptedLogFileAccessError` | failed inspect encrypted log file | 500 | 2 |
| [`FailedReadEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/failedReadEncryptedLogFile.py) | `FailedReadEncryptedFile`, `FailedReadLogFile`, `EncryptedLogFileAccessError` | failed read encrypted log file | 500 | 2 |
| [`InvalidEncryptedLogFileChecksum`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/invalidEncryptedLogFileChecksum.py) | `InvalidEncryptedFileChecksum`, `InvalidLogFileChecksum`, `EncryptedLogFileAccessError` | invalid encrypted log file checksum | 422 | 3 |

### encryptedLogFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileInformationError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/encryptedLogFileInformationError.py) | `EncryptedFileInformationError`, `LogFileInformationError`, `EncryptedLogFileAccessError` | encrypted log file information | 500 | 2 |
| [`FailedCheckEncryptedLogFileEncryption`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedCheckEncryptedLogFileEncryption.py) | `FailedCheckEncryptedFileEncryption`, `EncryptedLogFileInformationError` | failed check encrypted log file encryption | 500 | 2 |
| [`FailedCheckEncryptedLogFileValidity`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedCheckEncryptedLogFileValidity.py) | `FailedCheckLogFileValidity`, `EncryptedLogFileInformationError` | failed check encrypted log file validity | 500 | 2 |
| [`FailedAnalyzeEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedAnalyzeEncryptedLogFile.py) | `FailedAnalyzeEncryptedFile`, `FailedAnalyzeLogFile`, `EncryptedLogFileInformationError` | failed analyze encrypted log file | 500 | 2 |
| [`FailedCheckEncryptedLogFileExecutability`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedCheckEncryptedLogFileExecutability.py) | `FailedCheckEncryptedFileExecutability`, `FailedCheckLogFileExecutability`, `EncryptedLogFileInformationError` | failed check encrypted log file executability | 500 | 2 |
| [`FailedCheckEncryptedLogFileExistence`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedCheckEncryptedLogFileExistence.py) | `FailedCheckEncryptedFileExistence`, `FailedCheckLogFileExistence`, `EncryptedLogFileInformationError` | failed check encrypted log file existence | 500 | 2 |
| [`FailedCheckEncryptedLogFileReadability`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedCheckEncryptedLogFileReadability.py) | `FailedCheckEncryptedFileReadability`, `FailedCheckLogFileReadability`, `EncryptedLogFileInformationError` | failed check encrypted log file readability | 500 | 2 |
| [`FailedCheckEncryptedLogFileSymlink`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedCheckEncryptedLogFileSymlink.py) | `FailedCheckEncryptedFileSymlink`, `FailedCheckLogFileSymlink`, `EncryptedLogFileInformationError` | failed check encrypted log file symlink | 500 | 2 |
| [`FailedCheckEncryptedLogFileWritability`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedCheckEncryptedLogFileWritability.py) | `FailedCheckEncryptedFileWritability`, `FailedCheckLogFileWritability`, `EncryptedLogFileInformationError` | failed check encrypted log file writability | 500 | 2 |
| [`FailedGetEncryptedLogFileAccessDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileAccessDatetime.py) | `FailedGetEncryptedFileAccessDatetime`, `FailedGetLogFileAccessDatetime`, `EncryptedLogFileInformationError` | failed get encrypted log file access datetime | 500 | 2 |
| [`FailedGetEncryptedLogFileBaseName`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileBaseName.py) | `FailedGetEncryptedFileBaseName`, `FailedGetLogFileBaseName`, `EncryptedLogFileInformationError` | failed get encrypted log file base name | 500 | 2 |
| [`FailedGetEncryptedLogFileCreationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileCreationDatetime.py) | `FailedGetEncryptedFileCreationDatetime`, `FailedGetLogFileCreationDatetime`, `EncryptedLogFileInformationError` | failed get encrypted log file creation datetime | 500 | 2 |
| [`FailedGetEncryptedLogFileDirectory`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileDirectory.py) | `FailedGetEncryptedFileDirectory`, `FailedGetLogFileDirectory`, `EncryptedLogFileInformationError` | failed get encrypted log file directory | 500 | 2 |
| [`FailedGetEncryptedLogFileExtension`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileExtension.py) | `FailedGetEncryptedFileExtension`, `FailedGetLogFileExtension`, `EncryptedLogFileInformationError` | failed get encrypted log file extension | 500 | 2 |
| [`FailedGetEncryptedLogFileModificationDatetime`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileModificationDatetime.py) | `FailedGetEncryptedFileModificationDatetime`, `FailedGetLogFileModificationDatetime`, `EncryptedLogFileInformationError` | failed get encrypted log file modification datetime | 500 | 2 |
| [`FailedGetEncryptedLogFileName`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileName.py) | `FailedGetEncryptedFileName`, `FailedGetLogFileName`, `EncryptedLogFileInformationError` | failed get encrypted log file name | 500 | 2 |
| [`FailedGetEncryptedLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFilePath.py) | `FailedGetEncryptedFilePath`, `FailedGetLogFilePath`, `EncryptedLogFileInformationError` | failed get encrypted log file path | 500 | 2 |
| [`FailedGetEncryptedLogFilePermissions`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFilePermissions.py) | `FailedGetEncryptedFilePermissions`, `FailedGetLogFilePermissions`, `EncryptedLogFileInformationError` | failed get encrypted log file permissions | 500 | 2 |
| [`FailedGetEncryptedLogFileRealPath`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileRealPath.py) | `FailedGetEncryptedFileRealPath`, `FailedGetLogFileRealPath`, `EncryptedLogFileInformationError` | failed get encrypted log file real path | 500 | 2 |
| [`FailedGetEncryptedLogFileSize`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileAccessErrors/encryptedLogFileInformationErrors/failedGetEncryptedLogFileSize.py) | `FailedGetEncryptedFileSize`, `FailedGetLogFileSize`, `EncryptedLogFileInformationError` | failed get encrypted log file size | 500 | 2 |

### encryptedLogFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileComparisonError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileComparisonErrors/encryptedLogFileComparisonError.py) | `EncryptedFileComparisonError`, `LogFileComparisonError`, `EncryptedLogFileError` | encrypted log file comparison error | 500 | 2 |
| [`FailedCheckEncryptedLogFileDiff`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileComparisonErrors/failedCheckEncryptedLogFileDiff.py) | `FailedCheckEncryptedFileDiff`, `FailedCheckLogFileDiff`, `EncryptedLogFileComparisonError` | failed check encrypted log file diff | 500 | 2 |
| [`FailedCheckEncryptedLogFileEquality`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileComparisonErrors/failedCheckEncryptedLogFileEquality.py) | `FailedCheckEncryptedFileEquality`, `FailedCheckLogFileEquality`, `EncryptedLogFileComparisonError` | failed check encrypted log file equality | 500 | 2 |
| [`IncompatibleEncryptedLogFileComparison`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileComparisonErrors/incompatibleEncryptedLogFileComparison.py) | `IncompatibleEncryptedFileComparison`, `IncompatibleLogFileComparison`, `EncryptedLogFileComparisonError` | incompatible encrypted log file comparison | 422 | 2 |

### encryptedLogFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileLifeCycleError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/encryptedLogFileLifeCycleError.py) | `EncryptedFileLifeCycleError`, `LogFileLifeCycleError`, `EncryptedLogFileError` | encrypted log file life cycle error | 500 | 2 |
| [`EncryptedLogFileExpiredError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/encryptedLogFileExpiredError.py) | `EncryptedFileExpiredError`, `LogFileExpiredError`, `EncryptedLogFileLifeCycleError` | encrypted log file expired error | 410 | 2 |
| [`FailedCloneEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/failedCloneEncryptedLogFile.py) | `FailedCloneEncryptedFile`, `FailedCloneLogFile`, `EncryptedLogFileLifeCycleError` | failed clone encrypted log file | 500 | 2 |
| [`FailedCreateEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/failedCreateEncryptedLogFile.py) | `FailedCreateEncryptedFile`, `FailedCreateLogFile`, `EncryptedLogFileLifeCycleError` | failed create encrypted log file | 500 | 2 |
| [`FailedInitializeEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/failedInitializeEncryptedLogFile.py) | `FailedInitializeEncryptedFile`, `FailedInitializeLogFile`, `EncryptedLogFileLifeCycleError` | failed initialize encrypted log file | 500 | 2 |
| [`FailedResetEncryptedLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/failedResetEncryptedLogFileTimeToLive.py) | `FailedResetEncryptedFileTimeToLive`, `FailedResetLogFileTimeToLive`, `EncryptedLogFileLifeCycleError` | failed reset encrypted log file time to live | 500 | 2 |
| [`FailedUpdateEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/failedUpdateEncryptedLogFile.py) | `FailedUpdateEncryptedFile`, `FailedUpdateLogFile`, `EncryptedLogFileLifeCycleError` | failed update encrypted log file | 500 | 2 |
| [`FailedUpdateEncryptedLogFileTimeToLive`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileLifeCycleErrors/failedUpdateEncryptedLogFileTimeToLive.py) | `FailedUpdateEncryptedFileTimeToLive`, `FailedUpdateLogFileTimeToLive`, `EncryptedLogFileLifeCycleError` | failed update encrypted log file time to live | 500 | 2 |

### encryptedLogFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileMetadataError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileMetadataErrors/encryptedLogFileMetadataError.py) | `EncryptedFileMetadataError`, `LogFileMetadataError`, `EncryptedLogFileError` | encrypted log file metadata error | 500 | 2 |
| [`FailedUpdateEncryptedLogFileDescription`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileMetadataErrors/failedUpdateEncryptedLogFileDescription.py) | `FailedUpdateEncryptedFileDescription`, `FailedUpdateLogFileDescription`, `EncryptedLogFileMetadataError` | failed update encrypted log file description | 500 | 2 |
| [`FailedUpdateEncryptedLogFileExtraData`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileMetadataErrors/failedUpdateEncryptedLogFileExtraData.py) | `FailedUpdateEncryptedFileExtraData`, `FailedUpdateLogFileExtraData`, `EncryptedLogFileMetadataError` | failed update encrypted log file extra data | 500 | 2 |
| [`FailedUpdateEncryptedLogFileIdentity`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileMetadataErrors/failedUpdateEncryptedLogFileIdentity.py) | `FailedUpdateEncryptedFileIdentity`, `FailedUpdateLogFileIdentity`, `EncryptedLogFileMetadataError` | failed update encrypted log file identity | 500 | 2 |
| [`FailedUpdateEncryptedLogFilePath`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileMetadataErrors/failedUpdateEncryptedLogFilePath.py) | `FailedUpdateEncryptedFilePath`, `FailedUpdateLogFilePath`, `EncryptedLogFileMetadataError` | failed update encrypted log file path | 500 | 2 |
| [`FailedUpdateEncryptedLogFileSourceName`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileMetadataErrors/failedUpdateEncryptedLogFileSourceName.py) | `FailedUpdateEncryptedFileSourceName`, `FailedUpdateLogFileSourceName`, `EncryptedLogFileMetadataError` | failed update encrypted log file source name | 500 | 2 |

### encryptedLogFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileOperationError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileOperationError.py) | `EncryptedFileOperationError`, `LogFileOperationError`, `EncryptedLogFileError` | encrypted log file operation error |  | 0 |
| [`EncryptedLogFileAlreadyExists`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileAlreadyExists.py) | `EncryptedFileAlreadyExists`, `LogFileAlreadyExists`, `EncryptedLogFileOperationError` | encrypted log file already exists | 409 | 2 |
| [`EncryptedLogFileNotFound`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileNotFound.py) | `EncryptedFileNotFound`, `LogFileNotFound`, `EncryptedLogFileOperationError` | encrypted log file not found | 404 | 2 |

### encryptedLogFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileManipulationError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileManipulationErrors/encryptedLogFileManipulationError.py) | `EncryptedFileManipulationError`, `LogFileManipulationError`, `EncryptedLogFileOperationError` | encrypted log file manipulation error | 500 | 2 |
| [`FailedRotateEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileManipulationErrors/failedRotateEncryptedLogFile.py) | `FailedRotateLogFile`, `EncryptedLogFileManipulationError` | failed rotate encrypted log file | 500 | 2 |
| [`FailedCopyEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileManipulationErrors/failedCopyEncryptedLogFile.py) | `FailedCopyEncryptedFile`, `FailedCopyLogFile`, `EncryptedLogFileManipulationError` | failed copy encrypted log file | 500 | 2 |
| [`FailedDeleteEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileManipulationErrors/failedDeleteEncryptedLogFile.py) | `FailedDeleteEncryptedFile`, `FailedDeleteLogFile`, `EncryptedLogFileManipulationError` | failed delete encrypted log file | 500 | 2 |
| [`FailedMoveEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileManipulationErrors/failedMoveEncryptedLogFile.py) | `FailedMoveEncryptedFile`, `FailedMoveLogFile`, `EncryptedLogFileManipulationError` | failed move encrypted log file | 500 | 2 |
| [`FailedRenameEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileManipulationErrors/failedRenameEncryptedLogFile.py) | `FailedRenameEncryptedFile`, `FailedRenameLogFile`, `EncryptedLogFileManipulationError` | failed rename encrypted log file | 500 | 2 |

### encryptedLogFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileWriteError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileWriteErrors/encryptedLogFileWriteError.py) | `EncryptedFileWriteError`, `LogFileWriteError`, `EncryptedLogFileOperationError` | encrypted log file write error | 500 | 2 |
| [`InvalidEncryptedLogFileEntry`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileWriteErrors/invalidEncryptedLogFileEntry.py) | `InvalidEncryptedFileData`, `InvalidLogFileEntry`, `EncryptedLogFileWriteError` | invalid encrypted log file entry | 422 | 2 |
| [`FailedAppendEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileWriteErrors/failedAppendEncryptedLogFile.py) | `FailedAppendEncryptedFile`, `FailedAppendLogFile`, `EncryptedLogFileWriteError` | failed append encrypted log file | 500 | 2 |
| [`FailedWriteEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileOperationErrors/encryptedLogFileWriteErrors/failedWriteEncryptedLogFile.py) | `FailedWriteEncryptedFile`, `FailedWriteLogFile`, `EncryptedLogFileWriteError` | failed write encrypted log file | 500 | 2 |

### encryptedLogFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileSerializationError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileSerializationErrors/encryptedLogFileSerializationError.py) | `EncryptedFileSerializationError`, `LogFileSerializationError`, `EncryptedLogFileError` | encrypted log file serialization error | 500 | 2 |
| [`FailedDeserializeEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileSerializationErrors/failedDeserializeEncryptedLogFile.py) | `FailedDeserializeEncryptedFile`, `FailedDeserializeLogFile`, `EncryptedLogFileSerializationError` | failed deserialize encrypted log file | 422 | 2 |
| [`FailedSerializeEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileSerializationErrors/failedSerializeEncryptedLogFile.py) | `FailedSerializeEncryptedFile`, `FailedSerializeLogFile`, `EncryptedLogFileSerializationError` | failed serialize encrypted log file | 500 | 2 |

### encryptedLogFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileStateError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/encryptedLogFileStateError.py) | `EncryptedFileStateError`, `LogFileStateError`, `EncryptedLogFileError` | encrypted log file state error |  | 0 |
| [`EncryptedLogFileActiveError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/encryptedLogFileActiveError.py) | `EncryptedFileActiveError`, `LogFileActiveError`, `EncryptedLogFileStateError` | encrypted log file active error | 409 | 2 |
| [`EncryptedLogFileInactiveError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/encryptedLogFileInactiveError.py) | `EncryptedFileInactiveError`, `LogFileInactiveError`, `EncryptedLogFileStateError` | encrypted log file inactive error | 409 | 2 |
| [`EncryptedLogFileLockedError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/encryptedLogFileLockedError.py) | `EncryptedFileLockedError`, `LogFileLockedError`, `EncryptedLogFileStateError` | encrypted log file locked error | 423 | 2 |
| [`EncryptedLogFilePriorityError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/encryptedLogFilePriorityError.py) | `EncryptedFilePriorityError`, `LogFilePriorityError`, `EncryptedLogFileStateError` | encrypted log file priority error | 403 | 2 |
| [`EncryptedLogFileReadOnlyError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/encryptedLogFileReadOnlyError.py) | `EncryptedFileReadOnlyError`, `LogFileReadOnlyError`, `EncryptedLogFileStateError` | encrypted log file read only error | 403 | 2 |
| [`EncryptedLogFileUnlockedError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/encryptedLogFileUnlockedError.py) | `EncryptedFileUnlockedError`, `LogFileUnlockedError`, `EncryptedLogFileStateError` | encrypted log file unlocked error | 409 | 2 |
| [`FailedActivateEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/failedActivateEncryptedLogFile.py) | `FailedActivateEncryptedFile`, `FailedActivateLogFile`, `EncryptedLogFileStateError` | failed activate encrypted log file | 500 | 2 |
| [`FailedChangeEncryptedLogFilePriority`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/failedChangeEncryptedLogFilePriority.py) | `FailedChangeEncryptedFilePriority`, `FailedChangeLogFilePriority`, `EncryptedLogFileStateError` | failed change encrypted log file priority | 500 | 2 |
| [`FailedChangeEncryptedLogFileState`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/failedChangeEncryptedLogFileState.py) | `FailedChangeEncryptedFileState`, `FailedChangeLogFileState`, `EncryptedLogFileStateError` | failed change encrypted log file state | 500 | 2 |
| [`FailedCheckEncryptedLogFileConformity`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/failedCheckEncryptedLogFileConformity.py) | `FailedCheckEncryptedFileConformity`, `FailedCheckLogFileConformity`, `EncryptedLogFileStateError` | failed check encrypted log file conformity | 500 | 2 |
| [`FailedDisableEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/failedDisableEncryptedLogFile.py) | `FailedDisableEncryptedFile`, `FailedDisableLogFile`, `EncryptedLogFileStateError` | failed disable encrypted log file | 500 | 2 |
| [`FailedLockEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/failedLockEncryptedLogFile.py) | `FailedLockEncryptedFile`, `FailedLockLogFile`, `EncryptedLogFileStateError` | failed lock encrypted log file | 500 | 2 |
| [`FailedUnlockEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStateErrors/failedUnlockEncryptedLogFile.py) | `FailedUnlockEncryptedFile`, `FailedUnlockLogFile`, `EncryptedLogFileStateError` | failed unlock encrypted log file | 500 | 2 |

### encryptedLogFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileStorageError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStorageErrors/encryptedLogFileStorageError.py) | `EncryptedFileStorageError`, `LogFileStorageError`, `EncryptedLogFileError` | encrypted log file storage error | 500 | 2 |
| [`FailedLoadEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStorageErrors/failedLoadEncryptedLogFile.py) | `FailedLoadEncryptedFile`, `FailedLoadLogFile`, `EncryptedLogFileStorageError` | failed load encrypted log file | 500 | 2 |
| [`FailedRegisterEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStorageErrors/failedRegisterEncryptedLogFile.py) | `FailedRegisterEncryptedFile`, `FailedRegisterLogFile`, `EncryptedLogFileStorageError` | failed register encrypted log file | 500 | 2 |
| [`FailedSaveEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStorageErrors/failedSaveEncryptedLogFile.py) | `FailedSaveEncryptedFile`, `FailedSaveLogFile`, `EncryptedLogFileStorageError` | failed save encrypted log file | 500 | 2 |
| [`FailedUnregisterEncryptedLogFile`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileStorageErrors/failedUnregisterEncryptedLogFile.py) | `FailedUnregisterEncryptedFile`, `FailedUnregisterLogFile`, `EncryptedLogFileStorageError` | failed unregister encrypted log file | 500 | 2 |

### encryptedLogFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedLogFileTagsError`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileTagsErrors/encryptedLogFileTagsError.py) | `EncryptedFileTagsError`, `LogFileTagsError`, `EncryptedLogFileError` | encrypted log file tags error | 500 | 2 |
| [`FailedAddEncryptedLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileTagsErrors/failedAddEncryptedLogFileTag.py) | `FailedAddEncryptedFileTag`, `FailedAddLogFileTag`, `EncryptedLogFileTagsError` | failed add encrypted log file tag | 500 | 2 |
| [`FailedRemoveEncryptedLogFileTag`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileTagsErrors/failedRemoveEncryptedLogFileTag.py) | `FailedRemoveEncryptedFileTag`, `FailedRemoveLogFileTag`, `EncryptedLogFileTagsError` | failed remove encrypted log file tag | 500 | 2 |
| [`FailedUpdateEncryptedLogFileTags`](../../../classes/events/errors/fileErrors/logFileErrors/encryptedLogFileErrors/encryptedLogFileTagsErrors/failedUpdateEncryptedLogFileTags.py) | `FailedUpdateEncryptedFileTags`, `FailedUpdateLogFileTags`, `EncryptedLogFileTagsError` | failed update encrypted log file tags | 500 | 2 |
