# Référence : events et erreurs, `encryptedConfigFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### encryptedConfigFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileEvent.py) | `EncryptedFileEvent`, `ConfigFileEvent` | encrypted config file event |  | 0 |

### encryptedConfigFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileAccessEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileAccessEvent.py) | `EncryptedFileAccessEvent`, `ConfigFileAccessEvent`, `EncryptedConfigFileEvent` | encrypted config file access event |  | 0 |
| [`EncryptedConfigFileAnalyzed`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileAnalyzed.py) | `EncryptedFileAnalyzed`, `EncryptedConfigFileAccessEvent` | encrypted config file analyzed |  | 0 |
| [`EncryptedConfigFileCompletenessChecked`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileCompletenessChecked.py) | `ConfigFileCompletenessChecked`, `EncryptedConfigFileAccessEvent` | encrypted config file completeness checked |  | 0 |
| [`EncryptedConfigFileValidityChecked`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileValidityChecked.py) | `ConfigFileValidityChecked`, `EncryptedConfigFileAccessEvent` | encrypted config file validity checked |  | 0 |
| [`EncryptedConfigFileChecksumComputed`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileChecksumComputed.py) | `EncryptedFileChecksumComputed`, `ConfigFileChecksumComputed`, `EncryptedConfigFileAccessEvent` | encrypted config file checksum computed |  | 0 |
| [`EncryptedConfigFileChecksumVerified`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileChecksumVerified.py) | `EncryptedFileChecksumVerified`, `ConfigFileChecksumVerified`, `EncryptedConfigFileAccessEvent` | encrypted config file checksum verified |  | 0 |
| [`EncryptedConfigFileInspected`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileInspected.py) | `EncryptedFileInspected`, `ConfigFileInspected`, `EncryptedConfigFileAccessEvent` | encrypted config file inspected |  | 0 |
| [`EncryptedConfigFileRead`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileAccessEvents/encryptedConfigFileRead.py) | `EncryptedFileRead`, `ConfigFileRead`, `EncryptedConfigFileAccessEvent` | encrypted config file read |  | 0 |

### encryptedConfigFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileComparisonEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileComparisonEvents/encryptedConfigFileComparisonEvent.py) | `EncryptedFileComparisonEvent`, `ConfigFileComparisonEvent`, `EncryptedConfigFileEvent` | encrypted config file comparison event |  | 0 |
| [`EncryptedConfigFileDiffChecked`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileComparisonEvents/encryptedConfigFileDiffChecked.py) | `EncryptedFileDiffChecked`, `ConfigFileDiffChecked`, `EncryptedConfigFileComparisonEvent` | encrypted config file diff checked |  | 0 |
| [`EncryptedConfigFileEqualityChecked`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileComparisonEvents/encryptedConfigFileEqualityChecked.py) | `EncryptedFileEqualityChecked`, `ConfigFileEqualityChecked`, `EncryptedConfigFileComparisonEvent` | encrypted config file equality checked |  | 0 |

### encryptedConfigFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileLifeCycleEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileLifeCycleEvent.py) | `EncryptedFileLifeCycleEvent`, `ConfigFileLifeCycleEvent`, `EncryptedConfigFileEvent` | encrypted config file life cycle event |  | 0 |
| [`EncryptedConfigFileCloned`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileCloned.py) | `EncryptedFileCloned`, `ConfigFileCloned`, `EncryptedConfigFileLifeCycleEvent` | encrypted config file cloned |  | 0 |
| [`EncryptedConfigFileCreated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileCreated.py) | `EncryptedFileCreated`, `ConfigFileCreated`, `EncryptedConfigFileLifeCycleEvent` | encrypted config file created |  | 0 |
| [`EncryptedConfigFileExpired`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileExpired.py) | `EncryptedFileExpired`, `ConfigFileExpired`, `EncryptedConfigFileLifeCycleEvent` | encrypted config file expired |  | 0 |
| [`EncryptedConfigFileInitialized`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileInitialized.py) | `EncryptedFileInitialized`, `ConfigFileInitialized`, `EncryptedConfigFileLifeCycleEvent` | encrypted config file initialized |  | 0 |
| [`EncryptedConfigFileTimeToLiveUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileTimeToLiveUpdated.py) | `EncryptedFileTimeToLiveUpdated`, `ConfigFileTimeToLiveUpdated`, `EncryptedConfigFileLifeCycleEvent` | encrypted config file time to live updated |  | 0 |
| [`EncryptedConfigFileUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileUpdated.py) | `EncryptedFileUpdated`, `ConfigFileUpdated`, `EncryptedConfigFileLifeCycleEvent` | encrypted config file updated |  | 0 |
| [`EncryptedConfigFileTimeToLiveResetted`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileLifeCycleEvents/encryptedConfigFileTimeToLiveResetted.py) | `EncryptedFileTimeToLiveResetted`, `ConfigFileTimeToLiveResetted`, `EncryptedConfigFileTimeToLiveUpdated` | encrypted config file time to live resetted |  | 0 |

### encryptedConfigFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileMetadataEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileMetadataEvents/encryptedConfigFileMetadataEvent.py) | `EncryptedFileMetadataEvent`, `ConfigFileMetadataEvent`, `EncryptedConfigFileEvent` | encrypted config file metadata event |  | 0 |
| [`EncryptedConfigFileRequiredKeysUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileMetadataEvents/encryptedConfigFileRequiredKeysUpdated.py) | `ConfigFileRequiredKeysUpdated`, `EncryptedConfigFileMetadataEvent` | encrypted config file required keys updated |  | 0 |
| [`EncryptedConfigFileDescriptionUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileMetadataEvents/encryptedConfigFileDescriptionUpdated.py) | `EncryptedFileDescriptionUpdated`, `ConfigFileDescriptionUpdated`, `EncryptedConfigFileMetadataEvent` | encrypted config file description updated |  | 0 |
| [`EncryptedConfigFileExtraDataUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileMetadataEvents/encryptedConfigFileExtraDataUpdated.py) | `EncryptedFileExtraDataUpdated`, `ConfigFileExtraDataUpdated`, `EncryptedConfigFileMetadataEvent` | encrypted config file extra data updated |  | 0 |
| [`EncryptedConfigFileIdentityUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileMetadataEvents/encryptedConfigFileIdentityUpdated.py) | `EncryptedFileIdentityUpdated`, `ConfigFileIdentityUpdated`, `EncryptedConfigFileMetadataEvent` | encrypted config file identity updated |  | 0 |
| [`EncryptedConfigFilePathUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileMetadataEvents/encryptedConfigFilePathUpdated.py) | `EncryptedFilePathUpdated`, `ConfigFilePathUpdated`, `EncryptedConfigFileMetadataEvent` | encrypted config file path updated |  | 0 |
| [`EncryptedConfigFileSourceNameUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileMetadataEvents/encryptedConfigFileSourceNameUpdated.py) | `EncryptedFileSourceNameUpdated`, `ConfigFileSourceNameUpdated`, `EncryptedConfigFileMetadataEvent` | encrypted config file source name updated |  | 0 |

### encryptedConfigFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileOperationEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileOperationEvent.py) | `EncryptedFileOperationEvent`, `ConfigFileOperationEvent`, `EncryptedConfigFileEvent` | encrypted config file operation event |  | 0 |

### encryptedConfigFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileManipulationEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileManipulationEvents/encryptedConfigFileManipulationEvent.py) | `EncryptedFileManipulationEvent`, `ConfigFileManipulationEvent`, `EncryptedConfigFileOperationEvent` | encrypted config file manipulation event |  | 0 |
| [`EncryptedConfigFileCopied`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileManipulationEvents/encryptedConfigFileCopied.py) | `EncryptedFileCopied`, `ConfigFileCopied`, `EncryptedConfigFileManipulationEvent` | encrypted config file copied |  | 0 |
| [`EncryptedConfigFileDeleted`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileManipulationEvents/encryptedConfigFileDeleted.py) | `EncryptedFileDeleted`, `ConfigFileDeleted`, `EncryptedConfigFileManipulationEvent` | encrypted config file deleted |  | 0 |
| [`EncryptedConfigFileMoved`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileManipulationEvents/encryptedConfigFileMoved.py) | `EncryptedFileMoved`, `ConfigFileMoved`, `EncryptedConfigFileManipulationEvent` | encrypted config file moved |  | 0 |
| [`EncryptedConfigFileRenamed`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileManipulationEvents/encryptedConfigFileRenamed.py) | `EncryptedFileRenamed`, `ConfigFileRenamed`, `EncryptedConfigFileManipulationEvent` | encrypted config file renamed |  | 0 |

### encryptedConfigFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileWriteEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileWriteEvents/encryptedConfigFileWriteEvent.py) | `EncryptedFileWriteEvent`, `ConfigFileWriteEvent`, `EncryptedConfigFileOperationEvent` | encrypted config file write event |  | 0 |
| [`EncryptedConfigFileContentUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileWriteEvents/encryptedConfigFileContentUpdated.py) | `ConfigFileContentUpdated`, `EncryptedConfigFileWriteEvent` | encrypted config file content updated |  | 0 |
| [`EncryptedConfigFileAppended`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileWriteEvents/encryptedConfigFileAppended.py) | `EncryptedFileAppended`, `ConfigFileAppended`, `EncryptedConfigFileWriteEvent` | encrypted config file appended |  | 0 |
| [`EncryptedConfigFileWritten`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileOperationEvents/encryptedConfigFileWriteEvents/encryptedConfigFileWritten.py) | `EncryptedFileWritten`, `ConfigFileWritten`, `EncryptedConfigFileWriteEvent` | encrypted config file written |  | 0 |

### encryptedConfigFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileSerializationEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileSerializationEvents/encryptedConfigFileSerializationEvent.py) | `EncryptedFileSerializationEvent`, `ConfigFileSerializationEvent`, `EncryptedConfigFileEvent` | encrypted config file serialization event |  | 0 |
| [`EncryptedConfigFileDeserialized`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileSerializationEvents/encryptedConfigFileDeserialized.py) | `EncryptedFileDeserialized`, `ConfigFileDeserialized`, `EncryptedConfigFileSerializationEvent` | encrypted config file deserialized |  | 0 |
| [`EncryptedConfigFileSerialized`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileSerializationEvents/encryptedConfigFileSerialized.py) | `EncryptedFileSerialized`, `ConfigFileSerialized`, `EncryptedConfigFileSerializationEvent` | encrypted config file serialized |  | 0 |

### encryptedConfigFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileStateEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileStateEvent.py) | `EncryptedFileStateEvent`, `ConfigFileStateEvent`, `EncryptedConfigFileEvent` | encrypted config file state event |  | 0 |
| [`EncryptedConfigFileModificationDenied`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileModificationDenied.py) | `EncryptedFileModificationDenied`, `ConfigFileModificationDenied`, `EncryptedConfigFileStateEvent` | encrypted config file modification denied |  | 2 |
| [`EncryptedConfigFileStateChanged`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileStateChanged.py) | `EncryptedFileStateChanged`, `ConfigFileStateChanged`, `EncryptedConfigFileStateEvent` | encrypted config file state changed |  | 0 |
| [`EncryptedConfigFileActivated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileActivated.py) | `EncryptedFileActivated`, `ConfigFileActivated`, `EncryptedConfigFileStateChanged` | encrypted config file activated |  | 0 |
| [`EncryptedConfigFileConformityChecked`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileConformityChecked.py) | `EncryptedFileConformityChecked`, `ConfigFileConformityChecked`, `EncryptedConfigFileStateChanged` | encrypted config file conformity checked |  | 0 |
| [`EncryptedConfigFileDisabled`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileDisabled.py) | `EncryptedFileDisabled`, `ConfigFileDisabled`, `EncryptedConfigFileStateChanged` | encrypted config file disabled |  | 0 |
| [`EncryptedConfigFileLocked`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileLocked.py) | `EncryptedFileLocked`, `ConfigFileLocked`, `EncryptedConfigFileStateChanged` | encrypted config file locked |  | 0 |
| [`EncryptedConfigFilePriorityChanged`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFilePriorityChanged.py) | `EncryptedFilePriorityChanged`, `ConfigFilePriorityChanged`, `EncryptedConfigFileStateChanged` | encrypted config file priority changed |  | 0 |
| [`EncryptedConfigFileUnlocked`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStateEvents/encryptedConfigFileUnlocked.py) | `EncryptedFileUnlocked`, `ConfigFileUnlocked`, `EncryptedConfigFileStateChanged` | encrypted config file unlocked |  | 0 |

### encryptedConfigFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileStorageEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStorageEvents/encryptedConfigFileStorageEvent.py) | `EncryptedFileStorageEvent`, `ConfigFileStorageEvent`, `EncryptedConfigFileEvent` | encrypted config file storage event |  | 0 |
| [`EncryptedConfigFileLoaded`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStorageEvents/encryptedConfigFileLoaded.py) | `EncryptedFileLoaded`, `ConfigFileLoaded`, `EncryptedConfigFileStorageEvent` | encrypted config file loaded |  | 0 |
| [`EncryptedConfigFileRegistered`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStorageEvents/encryptedConfigFileRegistered.py) | `EncryptedFileRegistered`, `ConfigFileRegistered`, `EncryptedConfigFileStorageEvent` | encrypted config file registered |  | 0 |
| [`EncryptedConfigFileSaved`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStorageEvents/encryptedConfigFileSaved.py) | `EncryptedFileSaved`, `ConfigFileSaved`, `EncryptedConfigFileStorageEvent` | encrypted config file saved |  | 0 |
| [`EncryptedConfigFileUnregistered`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileStorageEvents/encryptedConfigFileUnregistered.py) | `EncryptedFileUnregistered`, `ConfigFileUnregistered`, `EncryptedConfigFileStorageEvent` | encrypted config file unregistered |  | 0 |

### encryptedConfigFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileTagsEvent`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileTagsEvents/encryptedConfigFileTagsEvent.py) | `EncryptedFileTagsEvent`, `ConfigFileTagsEvent`, `EncryptedConfigFileEvent` | encrypted config file tags event |  | 0 |
| [`EncryptedConfigFileTagAdded`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileTagsEvents/encryptedConfigFileTagAdded.py) | `EncryptedFileTagAdded`, `ConfigFileTagAdded`, `EncryptedConfigFileTagsEvent` | encrypted config file tag added |  | 0 |
| [`EncryptedConfigFileTagRemoved`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileTagsEvents/encryptedConfigFileTagRemoved.py) | `EncryptedFileTagRemoved`, `ConfigFileTagRemoved`, `EncryptedConfigFileTagsEvent` | encrypted config file tag removed |  | 0 |
| [`EncryptedConfigFileTagsUpdated`](../../../classes/events/fileEvents/configFileEvents/encryptedConfigFileEvents/encryptedConfigFileTagsEvents/encryptedConfigFileTagsUpdated.py) | `EncryptedFileTagsUpdated`, `ConfigFileTagsUpdated`, `EncryptedConfigFileTagsEvent` | encrypted config file tags updated |  | 0 |

## Erreurs

### encryptedConfigFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileError.py) | `EncryptedConfigFileEvent`, `EncryptedFileError`, `ConfigFileError` | encrypted config file error |  | 0 |
| [`EncryptedConfigFileAttributeNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAttributeNotConform.py) | `EncryptedFileAttributeNotConform`, `ConfigFileAttributeNotConform`, `EncryptedConfigFileError` | encrypted config file attribute not conform | 422 | 2 |
| [`EncryptedConfigFileNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileNotConform.py) | `EncryptedFileNotConform`, `ConfigFileNotConform`, `EncryptedConfigFileError` | encrypted config file not conform | 422 | 3 |

### encryptedConfigFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileAccessError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileAccessError.py) | `EncryptedFileAccessError`, `ConfigFileAccessError`, `EncryptedConfigFileError` | encrypted config file access error | 403 | 2 |
| [`InvalidEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/invalidEncryptedConfigFile.py) | `InvalidConfigFile`, `EncryptedConfigFileAccessError` | invalid encrypted config file | 422 | 2 |
| [`MissingEncryptedConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/missingEncryptedConfigFileKeys.py) | `MissingConfigFileKeys`, `EncryptedConfigFileAccessError` | missing encrypted config file keys | 422 | 2 |
| [`EncryptedConfigFileAccessDenied`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileAccessDenied.py) | `EncryptedFileAccessDenied`, `ConfigFileAccessDenied`, `EncryptedConfigFileAccessError` | encrypted config file access denied | 403 | 3 |
| [`FailedCheckEncryptedConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/failedCheckEncryptedConfigFileChecksum.py) | `FailedCheckEncryptedFileChecksum`, `FailedCheckConfigFileChecksum`, `EncryptedConfigFileAccessError` | failed check encrypted config file checksum | 500 | 2 |
| [`FailedComputeEncryptedConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/failedComputeEncryptedConfigFileChecksum.py) | `FailedComputeEncryptedFileChecksum`, `FailedComputeConfigFileChecksum`, `EncryptedConfigFileAccessError` | failed compute encrypted config file checksum | 500 | 2 |
| [`FailedInspectEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/failedInspectEncryptedConfigFile.py) | `FailedInspectEncryptedFile`, `FailedInspectConfigFile`, `EncryptedConfigFileAccessError` | failed inspect encrypted config file | 500 | 2 |
| [`FailedReadEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/failedReadEncryptedConfigFile.py) | `FailedReadEncryptedFile`, `FailedReadConfigFile`, `EncryptedConfigFileAccessError` | failed read encrypted config file | 500 | 2 |
| [`InvalidEncryptedConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/invalidEncryptedConfigFileChecksum.py) | `InvalidEncryptedFileChecksum`, `InvalidConfigFileChecksum`, `EncryptedConfigFileAccessError` | invalid encrypted config file checksum | 422 | 3 |

### encryptedConfigFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileInformationError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/encryptedConfigFileInformationError.py) | `EncryptedFileInformationError`, `ConfigFileInformationError`, `EncryptedConfigFileAccessError` | encrypted config file information | 500 | 2 |
| [`FailedAnalyzeEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedAnalyzeEncryptedConfigFile.py) | `FailedAnalyzeEncryptedFile`, `EncryptedConfigFileInformationError` | failed analyze encrypted config file | 500 | 2 |
| [`FailedCheckEncryptedConfigFileCompleteness`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileCompleteness.py) | `FailedCheckConfigFileCompleteness`, `EncryptedConfigFileInformationError` | failed check encrypted config file completeness | 500 | 2 |
| [`FailedCheckEncryptedConfigFileEncryption`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileEncryption.py) | `FailedCheckEncryptedFileEncryption`, `EncryptedConfigFileInformationError` | failed check encrypted config file encryption | 500 | 2 |
| [`FailedCheckEncryptedConfigFileValidity`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileValidity.py) | `FailedCheckConfigFileValidity`, `EncryptedConfigFileInformationError` | failed check encrypted config file validity | 500 | 2 |
| [`FailedGetEncryptedConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileKeys.py) | `FailedGetConfigFileKeys`, `EncryptedConfigFileInformationError` | failed get encrypted config file keys | 500 | 2 |
| [`FailedGetEncryptedConfigFileFormat`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileFormat.py) | `FailedGetEncryptedFileFormat`, `FailedGetConfigFileFormat`, `EncryptedConfigFileInformationError` | failed get encrypted config file format | 500 | 2 |
| [`FailedCheckEncryptedConfigFileExecutability`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileExecutability.py) | `FailedCheckEncryptedFileExecutability`, `FailedCheckConfigFileExecutability`, `EncryptedConfigFileInformationError` | failed check encrypted config file executability | 500 | 2 |
| [`FailedCheckEncryptedConfigFileExistence`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileExistence.py) | `FailedCheckEncryptedFileExistence`, `FailedCheckConfigFileExistence`, `EncryptedConfigFileInformationError` | failed check encrypted config file existence | 500 | 2 |
| [`FailedCheckEncryptedConfigFileReadability`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileReadability.py) | `FailedCheckEncryptedFileReadability`, `FailedCheckConfigFileReadability`, `EncryptedConfigFileInformationError` | failed check encrypted config file readability | 500 | 2 |
| [`FailedCheckEncryptedConfigFileSymlink`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileSymlink.py) | `FailedCheckEncryptedFileSymlink`, `FailedCheckConfigFileSymlink`, `EncryptedConfigFileInformationError` | failed check encrypted config file symlink | 500 | 2 |
| [`FailedCheckEncryptedConfigFileWritability`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedCheckEncryptedConfigFileWritability.py) | `FailedCheckEncryptedFileWritability`, `FailedCheckConfigFileWritability`, `EncryptedConfigFileInformationError` | failed check encrypted config file writability | 500 | 2 |
| [`FailedGetEncryptedConfigFileAccessDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileAccessDatetime.py) | `FailedGetEncryptedFileAccessDatetime`, `FailedGetConfigFileAccessDatetime`, `EncryptedConfigFileInformationError` | failed get encrypted config file access datetime | 500 | 2 |
| [`FailedGetEncryptedConfigFileBaseName`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileBaseName.py) | `FailedGetEncryptedFileBaseName`, `FailedGetConfigFileBaseName`, `EncryptedConfigFileInformationError` | failed get encrypted config file base name | 500 | 2 |
| [`FailedGetEncryptedConfigFileCreationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileCreationDatetime.py) | `FailedGetEncryptedFileCreationDatetime`, `FailedGetConfigFileCreationDatetime`, `EncryptedConfigFileInformationError` | failed get encrypted config file creation datetime | 500 | 2 |
| [`FailedGetEncryptedConfigFileDirectory`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileDirectory.py) | `FailedGetEncryptedFileDirectory`, `FailedGetConfigFileDirectory`, `EncryptedConfigFileInformationError` | failed get encrypted config file directory | 500 | 2 |
| [`FailedGetEncryptedConfigFileExtension`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileExtension.py) | `FailedGetEncryptedFileExtension`, `FailedGetConfigFileExtension`, `EncryptedConfigFileInformationError` | failed get encrypted config file extension | 500 | 2 |
| [`FailedGetEncryptedConfigFileModificationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileModificationDatetime.py) | `FailedGetEncryptedFileModificationDatetime`, `FailedGetConfigFileModificationDatetime`, `EncryptedConfigFileInformationError` | failed get encrypted config file modification datetime | 500 | 2 |
| [`FailedGetEncryptedConfigFileName`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileName.py) | `FailedGetEncryptedFileName`, `FailedGetConfigFileName`, `EncryptedConfigFileInformationError` | failed get encrypted config file name | 500 | 2 |
| [`FailedGetEncryptedConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFilePath.py) | `FailedGetEncryptedFilePath`, `FailedGetConfigFilePath`, `EncryptedConfigFileInformationError` | failed get encrypted config file path | 500 | 2 |
| [`FailedGetEncryptedConfigFilePermissions`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFilePermissions.py) | `FailedGetEncryptedFilePermissions`, `FailedGetConfigFilePermissions`, `EncryptedConfigFileInformationError` | failed get encrypted config file permissions | 500 | 2 |
| [`FailedGetEncryptedConfigFileRealPath`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileRealPath.py) | `FailedGetEncryptedFileRealPath`, `FailedGetConfigFileRealPath`, `EncryptedConfigFileInformationError` | failed get encrypted config file real path | 500 | 2 |
| [`FailedGetEncryptedConfigFileSize`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileAccessErrors/encryptedConfigFileInformationErrors/failedGetEncryptedConfigFileSize.py) | `FailedGetEncryptedFileSize`, `FailedGetConfigFileSize`, `EncryptedConfigFileInformationError` | failed get encrypted config file size | 500 | 2 |

### encryptedConfigFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileComparisonError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileComparisonErrors/encryptedConfigFileComparisonError.py) | `EncryptedFileComparisonError`, `ConfigFileComparisonError`, `EncryptedConfigFileError` | encrypted config file comparison error | 500 | 2 |
| [`FailedCheckEncryptedConfigFileDiff`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileComparisonErrors/failedCheckEncryptedConfigFileDiff.py) | `FailedCheckEncryptedFileDiff`, `FailedCheckConfigFileDiff`, `EncryptedConfigFileComparisonError` | failed check encrypted config file diff | 500 | 2 |
| [`FailedCheckEncryptedConfigFileEquality`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileComparisonErrors/failedCheckEncryptedConfigFileEquality.py) | `FailedCheckEncryptedFileEquality`, `FailedCheckConfigFileEquality`, `EncryptedConfigFileComparisonError` | failed check encrypted config file equality | 500 | 2 |
| [`IncompatibleEncryptedConfigFileComparison`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileComparisonErrors/incompatibleEncryptedConfigFileComparison.py) | `IncompatibleEncryptedFileComparison`, `IncompatibleConfigFileComparison`, `EncryptedConfigFileComparisonError` | incompatible encrypted config file comparison | 422 | 2 |

### encryptedConfigFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileLifeCycleError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/encryptedConfigFileLifeCycleError.py) | `EncryptedFileLifeCycleError`, `ConfigFileLifeCycleError`, `EncryptedConfigFileError` | encrypted config file life cycle error | 500 | 2 |
| [`EncryptedConfigFileExpiredError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/encryptedConfigFileExpiredError.py) | `EncryptedFileExpiredError`, `ConfigFileExpiredError`, `EncryptedConfigFileLifeCycleError` | encrypted config file expired error | 410 | 2 |
| [`FailedCloneEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/failedCloneEncryptedConfigFile.py) | `FailedCloneEncryptedFile`, `FailedCloneConfigFile`, `EncryptedConfigFileLifeCycleError` | failed clone encrypted config file | 500 | 2 |
| [`FailedCreateEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/failedCreateEncryptedConfigFile.py) | `FailedCreateEncryptedFile`, `FailedCreateConfigFile`, `EncryptedConfigFileLifeCycleError` | failed create encrypted config file | 500 | 2 |
| [`FailedInitializeEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/failedInitializeEncryptedConfigFile.py) | `FailedInitializeEncryptedFile`, `FailedInitializeConfigFile`, `EncryptedConfigFileLifeCycleError` | failed initialize encrypted config file | 500 | 2 |
| [`FailedResetEncryptedConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/failedResetEncryptedConfigFileTimeToLive.py) | `FailedResetEncryptedFileTimeToLive`, `FailedResetConfigFileTimeToLive`, `EncryptedConfigFileLifeCycleError` | failed reset encrypted config file time to live | 500 | 2 |
| [`FailedUpdateEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/failedUpdateEncryptedConfigFile.py) | `FailedUpdateEncryptedFile`, `FailedUpdateConfigFile`, `EncryptedConfigFileLifeCycleError` | failed update encrypted config file | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileLifeCycleErrors/failedUpdateEncryptedConfigFileTimeToLive.py) | `FailedUpdateEncryptedFileTimeToLive`, `FailedUpdateConfigFileTimeToLive`, `EncryptedConfigFileLifeCycleError` | failed update encrypted config file time to live | 500 | 2 |

### encryptedConfigFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileMetadataError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileMetadataErrors/encryptedConfigFileMetadataError.py) | `EncryptedFileMetadataError`, `ConfigFileMetadataError`, `EncryptedConfigFileError` | encrypted config file metadata error | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileRequiredKeys`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileMetadataErrors/failedUpdateEncryptedConfigFileRequiredKeys.py) | `FailedUpdateConfigFileRequiredKeys`, `EncryptedConfigFileMetadataError` | failed update encrypted config file required keys | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileDescription`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileMetadataErrors/failedUpdateEncryptedConfigFileDescription.py) | `FailedUpdateEncryptedFileDescription`, `FailedUpdateConfigFileDescription`, `EncryptedConfigFileMetadataError` | failed update encrypted config file description | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileExtraData`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileMetadataErrors/failedUpdateEncryptedConfigFileExtraData.py) | `FailedUpdateEncryptedFileExtraData`, `FailedUpdateConfigFileExtraData`, `EncryptedConfigFileMetadataError` | failed update encrypted config file extra data | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileIdentity`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileMetadataErrors/failedUpdateEncryptedConfigFileIdentity.py) | `FailedUpdateEncryptedFileIdentity`, `FailedUpdateConfigFileIdentity`, `EncryptedConfigFileMetadataError` | failed update encrypted config file identity | 500 | 2 |
| [`FailedUpdateEncryptedConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileMetadataErrors/failedUpdateEncryptedConfigFilePath.py) | `FailedUpdateEncryptedFilePath`, `FailedUpdateConfigFilePath`, `EncryptedConfigFileMetadataError` | failed update encrypted config file path | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileSourceName`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileMetadataErrors/failedUpdateEncryptedConfigFileSourceName.py) | `FailedUpdateEncryptedFileSourceName`, `FailedUpdateConfigFileSourceName`, `EncryptedConfigFileMetadataError` | failed update encrypted config file source name | 500 | 2 |

### encryptedConfigFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileOperationError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileOperationError.py) | `EncryptedFileOperationError`, `ConfigFileOperationError`, `EncryptedConfigFileError` | encrypted config file operation error |  | 0 |
| [`EncryptedConfigFileAlreadyExists`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileAlreadyExists.py) | `EncryptedFileAlreadyExists`, `ConfigFileAlreadyExists`, `EncryptedConfigFileOperationError` | encrypted config file already exists | 409 | 2 |
| [`EncryptedConfigFileNotFound`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileNotFound.py) | `EncryptedFileNotFound`, `ConfigFileNotFound`, `EncryptedConfigFileOperationError` | encrypted config file not found | 404 | 2 |

### encryptedConfigFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileManipulationError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileManipulationErrors/encryptedConfigFileManipulationError.py) | `EncryptedFileManipulationError`, `ConfigFileManipulationError`, `EncryptedConfigFileOperationError` | encrypted config file manipulation error | 500 | 2 |
| [`FailedCopyEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileManipulationErrors/failedCopyEncryptedConfigFile.py) | `FailedCopyEncryptedFile`, `FailedCopyConfigFile`, `EncryptedConfigFileManipulationError` | failed copy encrypted config file | 500 | 2 |
| [`FailedDeleteEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileManipulationErrors/failedDeleteEncryptedConfigFile.py) | `FailedDeleteEncryptedFile`, `FailedDeleteConfigFile`, `EncryptedConfigFileManipulationError` | failed delete encrypted config file | 500 | 2 |
| [`FailedMoveEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileManipulationErrors/failedMoveEncryptedConfigFile.py) | `FailedMoveEncryptedFile`, `FailedMoveConfigFile`, `EncryptedConfigFileManipulationError` | failed move encrypted config file | 500 | 2 |
| [`FailedRenameEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileManipulationErrors/failedRenameEncryptedConfigFile.py) | `FailedRenameEncryptedFile`, `FailedRenameConfigFile`, `EncryptedConfigFileManipulationError` | failed rename encrypted config file | 500 | 2 |

### encryptedConfigFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileWriteError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileWriteErrors/encryptedConfigFileWriteError.py) | `EncryptedFileWriteError`, `ConfigFileWriteError`, `EncryptedConfigFileOperationError` | encrypted config file write error | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileContent`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileWriteErrors/failedUpdateEncryptedConfigFileContent.py) | `FailedUpdateConfigFileContent`, `EncryptedConfigFileWriteError` | failed update encrypted config file content | 500 | 2 |
| [`InvalidEncryptedConfigFileData`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileWriteErrors/invalidEncryptedConfigFileData.py) | `InvalidEncryptedFileData`, `InvalidConfigFileData`, `EncryptedConfigFileWriteError` | invalid encrypted config file data | 422 | 2 |
| [`FailedAppendEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileWriteErrors/failedAppendEncryptedConfigFile.py) | `FailedAppendEncryptedFile`, `FailedAppendConfigFile`, `EncryptedConfigFileWriteError` | failed append encrypted config file | 500 | 2 |
| [`FailedWriteEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileOperationErrors/encryptedConfigFileWriteErrors/failedWriteEncryptedConfigFile.py) | `FailedWriteEncryptedFile`, `FailedWriteConfigFile`, `EncryptedConfigFileWriteError` | failed write encrypted config file | 500 | 2 |

### encryptedConfigFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileSerializationError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileSerializationErrors/encryptedConfigFileSerializationError.py) | `EncryptedFileSerializationError`, `ConfigFileSerializationError`, `EncryptedConfigFileError` | encrypted config file serialization error | 500 | 2 |
| [`FailedDeserializeEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileSerializationErrors/failedDeserializeEncryptedConfigFile.py) | `FailedDeserializeEncryptedFile`, `FailedDeserializeConfigFile`, `EncryptedConfigFileSerializationError` | failed deserialize encrypted config file | 422 | 2 |
| [`FailedSerializeEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileSerializationErrors/failedSerializeEncryptedConfigFile.py) | `FailedSerializeEncryptedFile`, `FailedSerializeConfigFile`, `EncryptedConfigFileSerializationError` | failed serialize encrypted config file | 500 | 2 |

### encryptedConfigFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileStateError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/encryptedConfigFileStateError.py) | `EncryptedFileStateError`, `ConfigFileStateError`, `EncryptedConfigFileError` | encrypted config file state error |  | 0 |
| [`EncryptedConfigFileActiveError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/encryptedConfigFileActiveError.py) | `EncryptedFileActiveError`, `ConfigFileActiveError`, `EncryptedConfigFileStateError` | encrypted config file active error | 409 | 2 |
| [`EncryptedConfigFileInactiveError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/encryptedConfigFileInactiveError.py) | `EncryptedFileInactiveError`, `ConfigFileInactiveError`, `EncryptedConfigFileStateError` | encrypted config file inactive error | 409 | 2 |
| [`EncryptedConfigFileLockedError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/encryptedConfigFileLockedError.py) | `EncryptedFileLockedError`, `ConfigFileLockedError`, `EncryptedConfigFileStateError` | encrypted config file locked error | 423 | 2 |
| [`EncryptedConfigFilePriorityError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/encryptedConfigFilePriorityError.py) | `EncryptedFilePriorityError`, `ConfigFilePriorityError`, `EncryptedConfigFileStateError` | encrypted config file priority error | 403 | 2 |
| [`EncryptedConfigFileReadOnlyError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/encryptedConfigFileReadOnlyError.py) | `EncryptedFileReadOnlyError`, `ConfigFileReadOnlyError`, `EncryptedConfigFileStateError` | encrypted config file read only error | 403 | 2 |
| [`EncryptedConfigFileUnlockedError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/encryptedConfigFileUnlockedError.py) | `EncryptedFileUnlockedError`, `ConfigFileUnlockedError`, `EncryptedConfigFileStateError` | encrypted config file unlocked error | 409 | 2 |
| [`FailedActivateEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/failedActivateEncryptedConfigFile.py) | `FailedActivateEncryptedFile`, `FailedActivateConfigFile`, `EncryptedConfigFileStateError` | failed activate encrypted config file | 500 | 2 |
| [`FailedChangeEncryptedConfigFilePriority`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/failedChangeEncryptedConfigFilePriority.py) | `FailedChangeEncryptedFilePriority`, `FailedChangeConfigFilePriority`, `EncryptedConfigFileStateError` | failed change encrypted config file priority | 500 | 2 |
| [`FailedChangeEncryptedConfigFileState`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/failedChangeEncryptedConfigFileState.py) | `FailedChangeEncryptedFileState`, `FailedChangeConfigFileState`, `EncryptedConfigFileStateError` | failed change encrypted config file state | 500 | 2 |
| [`FailedCheckEncryptedConfigFileConformity`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/failedCheckEncryptedConfigFileConformity.py) | `FailedCheckEncryptedFileConformity`, `FailedCheckConfigFileConformity`, `EncryptedConfigFileStateError` | failed check encrypted config file conformity | 500 | 2 |
| [`FailedDisableEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/failedDisableEncryptedConfigFile.py) | `FailedDisableEncryptedFile`, `FailedDisableConfigFile`, `EncryptedConfigFileStateError` | failed disable encrypted config file | 500 | 2 |
| [`FailedLockEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/failedLockEncryptedConfigFile.py) | `FailedLockEncryptedFile`, `FailedLockConfigFile`, `EncryptedConfigFileStateError` | failed lock encrypted config file | 500 | 2 |
| [`FailedUnlockEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStateErrors/failedUnlockEncryptedConfigFile.py) | `FailedUnlockEncryptedFile`, `FailedUnlockConfigFile`, `EncryptedConfigFileStateError` | failed unlock encrypted config file | 500 | 2 |

### encryptedConfigFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileStorageError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStorageErrors/encryptedConfigFileStorageError.py) | `EncryptedFileStorageError`, `ConfigFileStorageError`, `EncryptedConfigFileError` | encrypted config file storage error | 500 | 2 |
| [`FailedLoadEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStorageErrors/failedLoadEncryptedConfigFile.py) | `FailedLoadEncryptedFile`, `FailedLoadConfigFile`, `EncryptedConfigFileStorageError` | failed load encrypted config file | 500 | 2 |
| [`FailedRegisterEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStorageErrors/failedRegisterEncryptedConfigFile.py) | `FailedRegisterEncryptedFile`, `FailedRegisterConfigFile`, `EncryptedConfigFileStorageError` | failed register encrypted config file | 500 | 2 |
| [`FailedSaveEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStorageErrors/failedSaveEncryptedConfigFile.py) | `FailedSaveEncryptedFile`, `FailedSaveConfigFile`, `EncryptedConfigFileStorageError` | failed save encrypted config file | 500 | 2 |
| [`FailedUnregisterEncryptedConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileStorageErrors/failedUnregisterEncryptedConfigFile.py) | `FailedUnregisterEncryptedFile`, `FailedUnregisterConfigFile`, `EncryptedConfigFileStorageError` | failed unregister encrypted config file | 500 | 2 |

### encryptedConfigFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EncryptedConfigFileTagsError`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileTagsErrors/encryptedConfigFileTagsError.py) | `EncryptedFileTagsError`, `ConfigFileTagsError`, `EncryptedConfigFileError` | encrypted config file tags error | 500 | 2 |
| [`FailedAddEncryptedConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileTagsErrors/failedAddEncryptedConfigFileTag.py) | `FailedAddEncryptedFileTag`, `FailedAddConfigFileTag`, `EncryptedConfigFileTagsError` | failed add encrypted config file tag | 500 | 2 |
| [`FailedRemoveEncryptedConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileTagsErrors/failedRemoveEncryptedConfigFileTag.py) | `FailedRemoveEncryptedFileTag`, `FailedRemoveConfigFileTag`, `EncryptedConfigFileTagsError` | failed remove encrypted config file tag | 500 | 2 |
| [`FailedUpdateEncryptedConfigFileTags`](../../../classes/events/errors/fileErrors/configFileErrors/encryptedConfigFileErrors/encryptedConfigFileTagsErrors/failedUpdateEncryptedConfigFileTags.py) | `FailedUpdateEncryptedFileTags`, `FailedUpdateConfigFileTags`, `EncryptedConfigFileTagsError` | failed update encrypted config file tags | 500 | 2 |
