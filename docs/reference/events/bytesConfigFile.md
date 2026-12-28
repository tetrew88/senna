# Référence : events et erreurs, `bytesConfigFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### bytesConfigFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileEvent.py) | `BytesFileEvent`, `ConfigFileEvent` | bytes config file event |  | 0 |

### bytesConfigFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileAccessEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileAccessEvent.py) | `BytesFileAccessEvent`, `ConfigFileAccessEvent`, `BytesConfigFileEvent` | bytes config file access event |  | 0 |
| [`BytesConfigFileAnalyzed`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileAnalyzed.py) | `BytesFileAnalyzed`, `BytesConfigFileAccessEvent` | bytes config file analyzed |  | 0 |
| [`BytesConfigFileCompletenessChecked`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileCompletenessChecked.py) | `ConfigFileCompletenessChecked`, `BytesConfigFileAccessEvent` | bytes config file completeness checked |  | 0 |
| [`BytesConfigFileValidityChecked`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileValidityChecked.py) | `ConfigFileValidityChecked`, `BytesConfigFileAccessEvent` | bytes config file validity checked |  | 0 |
| [`BytesConfigFileChecksumComputed`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileChecksumComputed.py) | `BytesFileChecksumComputed`, `ConfigFileChecksumComputed`, `BytesConfigFileAccessEvent` | bytes config file checksum computed |  | 0 |
| [`BytesConfigFileChecksumVerified`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileChecksumVerified.py) | `BytesFileChecksumVerified`, `ConfigFileChecksumVerified`, `BytesConfigFileAccessEvent` | bytes config file checksum verified |  | 0 |
| [`BytesConfigFileInspected`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileInspected.py) | `BytesFileInspected`, `ConfigFileInspected`, `BytesConfigFileAccessEvent` | bytes config file inspected |  | 0 |
| [`BytesConfigFileRead`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileAccessEvents/bytesConfigFileRead.py) | `BytesFileRead`, `ConfigFileRead`, `BytesConfigFileAccessEvent` | bytes config file read |  | 0 |

### bytesConfigFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileComparisonEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileComparisonEvents/bytesConfigFileComparisonEvent.py) | `BytesFileComparisonEvent`, `ConfigFileComparisonEvent`, `BytesConfigFileEvent` | bytes config file comparison event |  | 0 |
| [`BytesConfigFileDiffChecked`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileComparisonEvents/bytesConfigFileDiffChecked.py) | `BytesFileDiffChecked`, `ConfigFileDiffChecked`, `BytesConfigFileComparisonEvent` | bytes config file diff checked |  | 0 |
| [`BytesConfigFileEqualityChecked`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileComparisonEvents/bytesConfigFileEqualityChecked.py) | `BytesFileEqualityChecked`, `ConfigFileEqualityChecked`, `BytesConfigFileComparisonEvent` | bytes config file equality checked |  | 0 |

### bytesConfigFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileLifeCycleEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileLifeCycleEvent.py) | `BytesFileLifeCycleEvent`, `ConfigFileLifeCycleEvent`, `BytesConfigFileEvent` | bytes config file life cycle event |  | 0 |
| [`BytesConfigFileCloned`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileCloned.py) | `BytesFileCloned`, `ConfigFileCloned`, `BytesConfigFileLifeCycleEvent` | bytes config file cloned |  | 0 |
| [`BytesConfigFileCreated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileCreated.py) | `BytesFileCreated`, `ConfigFileCreated`, `BytesConfigFileLifeCycleEvent` | bytes config file created |  | 0 |
| [`BytesConfigFileExpired`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileExpired.py) | `BytesFileExpired`, `ConfigFileExpired`, `BytesConfigFileLifeCycleEvent` | bytes config file expired |  | 0 |
| [`BytesConfigFileInitialized`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileInitialized.py) | `BytesFileInitialized`, `ConfigFileInitialized`, `BytesConfigFileLifeCycleEvent` | bytes config file initialized |  | 0 |
| [`BytesConfigFileTimeToLiveUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileTimeToLiveUpdated.py) | `BytesFileTimeToLiveUpdated`, `ConfigFileTimeToLiveUpdated`, `BytesConfigFileLifeCycleEvent` | bytes config file time to live updated |  | 0 |
| [`BytesConfigFileUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileUpdated.py) | `BytesFileUpdated`, `ConfigFileUpdated`, `BytesConfigFileLifeCycleEvent` | bytes config file updated |  | 0 |
| [`BytesConfigFileTimeToLiveResetted`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileLifeCycleEvents/bytesConfigFileTimeToLiveResetted.py) | `BytesFileTimeToLiveResetted`, `ConfigFileTimeToLiveResetted`, `BytesConfigFileTimeToLiveUpdated` | bytes config file time to live resetted |  | 0 |

### bytesConfigFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileMetadataEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileMetadataEvents/bytesConfigFileMetadataEvent.py) | `BytesFileMetadataEvent`, `ConfigFileMetadataEvent`, `BytesConfigFileEvent` | bytes config file metadata event |  | 0 |
| [`BytesConfigFileRequiredKeysUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileMetadataEvents/bytesConfigFileRequiredKeysUpdated.py) | `ConfigFileRequiredKeysUpdated`, `BytesConfigFileMetadataEvent` | bytes config file required keys updated |  | 0 |
| [`BytesConfigFileDescriptionUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileMetadataEvents/bytesConfigFileDescriptionUpdated.py) | `BytesFileDescriptionUpdated`, `ConfigFileDescriptionUpdated`, `BytesConfigFileMetadataEvent` | bytes config file description updated |  | 0 |
| [`BytesConfigFileExtraDataUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileMetadataEvents/bytesConfigFileExtraDataUpdated.py) | `BytesFileExtraDataUpdated`, `ConfigFileExtraDataUpdated`, `BytesConfigFileMetadataEvent` | bytes config file extra data updated |  | 0 |
| [`BytesConfigFileIdentityUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileMetadataEvents/bytesConfigFileIdentityUpdated.py) | `BytesFileIdentityUpdated`, `ConfigFileIdentityUpdated`, `BytesConfigFileMetadataEvent` | bytes config file identity updated |  | 0 |
| [`BytesConfigFilePathUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileMetadataEvents/bytesConfigFilePathUpdated.py) | `BytesFilePathUpdated`, `ConfigFilePathUpdated`, `BytesConfigFileMetadataEvent` | bytes config file path updated |  | 0 |
| [`BytesConfigFileSourceNameUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileMetadataEvents/bytesConfigFileSourceNameUpdated.py) | `BytesFileSourceNameUpdated`, `ConfigFileSourceNameUpdated`, `BytesConfigFileMetadataEvent` | bytes config file source name updated |  | 0 |

### bytesConfigFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileOperationEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileOperationEvent.py) | `BytesFileOperationEvent`, `ConfigFileOperationEvent`, `BytesConfigFileEvent` | bytes config file operation event |  | 0 |

### bytesConfigFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileManipulationEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileManipulationEvents/bytesConfigFileManipulationEvent.py) | `BytesFileManipulationEvent`, `ConfigFileManipulationEvent`, `BytesConfigFileOperationEvent` | bytes config file manipulation event |  | 0 |
| [`BytesConfigFileCopied`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileManipulationEvents/bytesConfigFileCopied.py) | `BytesFileCopied`, `ConfigFileCopied`, `BytesConfigFileManipulationEvent` | bytes config file copied |  | 0 |
| [`BytesConfigFileDeleted`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileManipulationEvents/bytesConfigFileDeleted.py) | `BytesFileDeleted`, `ConfigFileDeleted`, `BytesConfigFileManipulationEvent` | bytes config file deleted |  | 0 |
| [`BytesConfigFileMoved`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileManipulationEvents/bytesConfigFileMoved.py) | `BytesFileMoved`, `ConfigFileMoved`, `BytesConfigFileManipulationEvent` | bytes config file moved |  | 0 |
| [`BytesConfigFileRenamed`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileManipulationEvents/bytesConfigFileRenamed.py) | `BytesFileRenamed`, `ConfigFileRenamed`, `BytesConfigFileManipulationEvent` | bytes config file renamed |  | 0 |

### bytesConfigFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileWriteEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileWriteEvents/bytesConfigFileWriteEvent.py) | `BytesFileWriteEvent`, `ConfigFileWriteEvent`, `BytesConfigFileOperationEvent` | bytes config file write event |  | 0 |
| [`BytesConfigFileContentUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileWriteEvents/bytesConfigFileContentUpdated.py) | `ConfigFileContentUpdated`, `BytesConfigFileWriteEvent` | bytes config file content updated |  | 0 |
| [`BytesConfigFileAppended`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileWriteEvents/bytesConfigFileAppended.py) | `BytesFileAppended`, `ConfigFileAppended`, `BytesConfigFileWriteEvent` | bytes config file appended |  | 0 |
| [`BytesConfigFileWritten`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileOperationEvents/bytesConfigFileWriteEvents/bytesConfigFileWritten.py) | `BytesFileWritten`, `ConfigFileWritten`, `BytesConfigFileWriteEvent` | bytes config file written |  | 0 |

### bytesConfigFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileSerializationEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileSerializationEvents/bytesConfigFileSerializationEvent.py) | `BytesFileSerializationEvent`, `ConfigFileSerializationEvent`, `BytesConfigFileEvent` | bytes config file serialization event |  | 0 |
| [`BytesConfigFileDeserialized`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileSerializationEvents/bytesConfigFileDeserialized.py) | `BytesFileDeserialized`, `ConfigFileDeserialized`, `BytesConfigFileSerializationEvent` | bytes config file deserialized |  | 0 |
| [`BytesConfigFileSerialized`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileSerializationEvents/bytesConfigFileSerialized.py) | `BytesFileSerialized`, `ConfigFileSerialized`, `BytesConfigFileSerializationEvent` | bytes config file serialized |  | 0 |

### bytesConfigFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileStateEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileStateEvent.py) | `BytesFileStateEvent`, `ConfigFileStateEvent`, `BytesConfigFileEvent` | bytes config file state event |  | 0 |
| [`BytesConfigFileModificationDenied`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileModificationDenied.py) | `BytesFileModificationDenied`, `ConfigFileModificationDenied`, `BytesConfigFileStateEvent` | bytes config file modification denied |  | 2 |
| [`BytesConfigFileStateChanged`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileStateChanged.py) | `BytesFileStateChanged`, `ConfigFileStateChanged`, `BytesConfigFileStateEvent` | bytes config file state changed |  | 0 |
| [`BytesConfigFileActivated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileActivated.py) | `BytesFileActivated`, `ConfigFileActivated`, `BytesConfigFileStateChanged` | bytes config file activated |  | 0 |
| [`BytesConfigFileConformityChecked`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileConformityChecked.py) | `BytesFileConformityChecked`, `ConfigFileConformityChecked`, `BytesConfigFileStateChanged` | bytes config file conformity checked |  | 0 |
| [`BytesConfigFileDisabled`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileDisabled.py) | `BytesFileDisabled`, `ConfigFileDisabled`, `BytesConfigFileStateChanged` | bytes config file disabled |  | 0 |
| [`BytesConfigFileLocked`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileLocked.py) | `BytesFileLocked`, `ConfigFileLocked`, `BytesConfigFileStateChanged` | bytes config file locked |  | 0 |
| [`BytesConfigFilePriorityChanged`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFilePriorityChanged.py) | `BytesFilePriorityChanged`, `ConfigFilePriorityChanged`, `BytesConfigFileStateChanged` | bytes config file priority changed |  | 0 |
| [`BytesConfigFileUnlocked`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStateEvents/bytesConfigFileUnlocked.py) | `BytesFileUnlocked`, `ConfigFileUnlocked`, `BytesConfigFileStateChanged` | bytes config file unlocked |  | 0 |

### bytesConfigFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileStorageEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStorageEvents/bytesConfigFileStorageEvent.py) | `BytesFileStorageEvent`, `ConfigFileStorageEvent`, `BytesConfigFileEvent` | bytes config file storage event |  | 0 |
| [`BytesConfigFileLoaded`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStorageEvents/bytesConfigFileLoaded.py) | `BytesFileLoaded`, `ConfigFileLoaded`, `BytesConfigFileStorageEvent` | bytes config file loaded |  | 0 |
| [`BytesConfigFileRegistered`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStorageEvents/bytesConfigFileRegistered.py) | `BytesFileRegistered`, `ConfigFileRegistered`, `BytesConfigFileStorageEvent` | bytes config file registered |  | 0 |
| [`BytesConfigFileSaved`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStorageEvents/bytesConfigFileSaved.py) | `BytesFileSaved`, `ConfigFileSaved`, `BytesConfigFileStorageEvent` | bytes config file saved |  | 0 |
| [`BytesConfigFileUnregistered`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileStorageEvents/bytesConfigFileUnregistered.py) | `BytesFileUnregistered`, `ConfigFileUnregistered`, `BytesConfigFileStorageEvent` | bytes config file unregistered |  | 0 |

### bytesConfigFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileTagsEvent`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileTagsEvents/bytesConfigFileTagsEvent.py) | `BytesFileTagsEvent`, `ConfigFileTagsEvent`, `BytesConfigFileEvent` | bytes config file tags event |  | 0 |
| [`BytesConfigFileTagAdded`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileTagsEvents/bytesConfigFileTagAdded.py) | `BytesFileTagAdded`, `ConfigFileTagAdded`, `BytesConfigFileTagsEvent` | bytes config file tag added |  | 0 |
| [`BytesConfigFileTagRemoved`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileTagsEvents/bytesConfigFileTagRemoved.py) | `BytesFileTagRemoved`, `ConfigFileTagRemoved`, `BytesConfigFileTagsEvent` | bytes config file tag removed |  | 0 |
| [`BytesConfigFileTagsUpdated`](../../../classes/events/fileEvents/configFileEvents/bytesConfigFileEvents/bytesConfigFileTagsEvents/bytesConfigFileTagsUpdated.py) | `BytesFileTagsUpdated`, `ConfigFileTagsUpdated`, `BytesConfigFileTagsEvent` | bytes config file tags updated |  | 0 |

## Erreurs

### bytesConfigFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileError.py) | `BytesConfigFileEvent`, `BytesFileError`, `ConfigFileError` | bytes config file error |  | 0 |
| [`BytesConfigFileAttributeNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAttributeNotConform.py) | `BytesFileAttributeNotConform`, `ConfigFileAttributeNotConform`, `BytesConfigFileError` | bytes config file attribute not conform | 422 | 2 |
| [`BytesConfigFileNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileNotConform.py) | `BytesFileNotConform`, `ConfigFileNotConform`, `BytesConfigFileError` | bytes config file not conform | 422 | 3 |

### bytesConfigFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileAccessError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileAccessError.py) | `BytesFileAccessError`, `ConfigFileAccessError`, `BytesConfigFileError` | bytes config file access error | 403 | 2 |
| [`InvalidBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/invalidBytesConfigFile.py) | `InvalidConfigFile`, `BytesConfigFileAccessError` | invalid bytes config file | 422 | 2 |
| [`MissingBytesConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/missingBytesConfigFileKeys.py) | `MissingConfigFileKeys`, `BytesConfigFileAccessError` | missing bytes config file keys | 422 | 2 |
| [`BytesConfigFileAccessDenied`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileAccessDenied.py) | `BytesFileAccessDenied`, `ConfigFileAccessDenied`, `BytesConfigFileAccessError` | bytes config file access denied | 403 | 3 |
| [`FailedCheckBytesConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/failedCheckBytesConfigFileChecksum.py) | `FailedCheckBytesFileChecksum`, `FailedCheckConfigFileChecksum`, `BytesConfigFileAccessError` | failed check bytes config file checksum | 500 | 2 |
| [`FailedComputeBytesConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/failedComputeBytesConfigFileChecksum.py) | `FailedComputeBytesFileChecksum`, `FailedComputeConfigFileChecksum`, `BytesConfigFileAccessError` | failed compute bytes config file checksum | 500 | 2 |
| [`FailedInspectBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/failedInspectBytesConfigFile.py) | `FailedInspectBytesFile`, `FailedInspectConfigFile`, `BytesConfigFileAccessError` | failed inspect bytes config file | 500 | 2 |
| [`FailedReadBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/failedReadBytesConfigFile.py) | `FailedReadBytesFile`, `FailedReadConfigFile`, `BytesConfigFileAccessError` | failed read bytes config file | 500 | 2 |
| [`InvalidBytesConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/invalidBytesConfigFileChecksum.py) | `InvalidBytesFileChecksum`, `InvalidConfigFileChecksum`, `BytesConfigFileAccessError` | invalid bytes config file checksum | 422 | 3 |

### bytesConfigFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileInformationError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/bytesConfigFileInformationError.py) | `BytesFileInformationError`, `ConfigFileInformationError`, `BytesConfigFileAccessError` | bytes config file information | 500 | 2 |
| [`FailedAnalyzeBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedAnalyzeBytesConfigFile.py) | `FailedAnalyzeBytesFile`, `BytesConfigFileInformationError` | failed analyze bytes config file | 500 | 2 |
| [`FailedCheckBytesConfigFileBinary`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileBinary.py) | `FailedCheckBytesFileBinary`, `BytesConfigFileInformationError` | failed check bytes config file binary | 500 | 2 |
| [`FailedCheckBytesConfigFileCompleteness`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileCompleteness.py) | `FailedCheckConfigFileCompleteness`, `BytesConfigFileInformationError` | failed check bytes config file completeness | 500 | 2 |
| [`FailedCheckBytesConfigFileValidity`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileValidity.py) | `FailedCheckConfigFileValidity`, `BytesConfigFileInformationError` | failed check bytes config file validity | 500 | 2 |
| [`FailedGetBytesConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileKeys.py) | `FailedGetConfigFileKeys`, `BytesConfigFileInformationError` | failed get bytes config file keys | 500 | 2 |
| [`FailedGetBytesConfigFileFormat`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileFormat.py) | `FailedGetBytesFileFormat`, `FailedGetConfigFileFormat`, `BytesConfigFileInformationError` | failed get bytes config file format | 500 | 2 |
| [`FailedCheckBytesConfigFileExecutability`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileExecutability.py) | `FailedCheckBytesFileExecutability`, `FailedCheckConfigFileExecutability`, `BytesConfigFileInformationError` | failed check bytes config file executability | 500 | 2 |
| [`FailedCheckBytesConfigFileExistence`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileExistence.py) | `FailedCheckBytesFileExistence`, `FailedCheckConfigFileExistence`, `BytesConfigFileInformationError` | failed check bytes config file existence | 500 | 2 |
| [`FailedCheckBytesConfigFileReadability`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileReadability.py) | `FailedCheckBytesFileReadability`, `FailedCheckConfigFileReadability`, `BytesConfigFileInformationError` | failed check bytes config file readability | 500 | 2 |
| [`FailedCheckBytesConfigFileSymlink`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileSymlink.py) | `FailedCheckBytesFileSymlink`, `FailedCheckConfigFileSymlink`, `BytesConfigFileInformationError` | failed check bytes config file symlink | 500 | 2 |
| [`FailedCheckBytesConfigFileWritability`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedCheckBytesConfigFileWritability.py) | `FailedCheckBytesFileWritability`, `FailedCheckConfigFileWritability`, `BytesConfigFileInformationError` | failed check bytes config file writability | 500 | 2 |
| [`FailedGetBytesConfigFileAccessDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileAccessDatetime.py) | `FailedGetBytesFileAccessDatetime`, `FailedGetConfigFileAccessDatetime`, `BytesConfigFileInformationError` | failed get bytes config file access datetime | 500 | 2 |
| [`FailedGetBytesConfigFileBaseName`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileBaseName.py) | `FailedGetBytesFileBaseName`, `FailedGetConfigFileBaseName`, `BytesConfigFileInformationError` | failed get bytes config file base name | 500 | 2 |
| [`FailedGetBytesConfigFileCreationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileCreationDatetime.py) | `FailedGetBytesFileCreationDatetime`, `FailedGetConfigFileCreationDatetime`, `BytesConfigFileInformationError` | failed get bytes config file creation datetime | 500 | 2 |
| [`FailedGetBytesConfigFileDirectory`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileDirectory.py) | `FailedGetBytesFileDirectory`, `FailedGetConfigFileDirectory`, `BytesConfigFileInformationError` | failed get bytes config file directory | 500 | 2 |
| [`FailedGetBytesConfigFileExtension`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileExtension.py) | `FailedGetBytesFileExtension`, `FailedGetConfigFileExtension`, `BytesConfigFileInformationError` | failed get bytes config file extension | 500 | 2 |
| [`FailedGetBytesConfigFileModificationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileModificationDatetime.py) | `FailedGetBytesFileModificationDatetime`, `FailedGetConfigFileModificationDatetime`, `BytesConfigFileInformationError` | failed get bytes config file modification datetime | 500 | 2 |
| [`FailedGetBytesConfigFileName`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileName.py) | `FailedGetBytesFileName`, `FailedGetConfigFileName`, `BytesConfigFileInformationError` | failed get bytes config file name | 500 | 2 |
| [`FailedGetBytesConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFilePath.py) | `FailedGetBytesFilePath`, `FailedGetConfigFilePath`, `BytesConfigFileInformationError` | failed get bytes config file path | 500 | 2 |
| [`FailedGetBytesConfigFilePermissions`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFilePermissions.py) | `FailedGetBytesFilePermissions`, `FailedGetConfigFilePermissions`, `BytesConfigFileInformationError` | failed get bytes config file permissions | 500 | 2 |
| [`FailedGetBytesConfigFileRealPath`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileRealPath.py) | `FailedGetBytesFileRealPath`, `FailedGetConfigFileRealPath`, `BytesConfigFileInformationError` | failed get bytes config file real path | 500 | 2 |
| [`FailedGetBytesConfigFileSize`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileAccessErrors/bytesConfigFileInformationErrors/failedGetBytesConfigFileSize.py) | `FailedGetBytesFileSize`, `FailedGetConfigFileSize`, `BytesConfigFileInformationError` | failed get bytes config file size | 500 | 2 |

### bytesConfigFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileComparisonError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileComparisonErrors/bytesConfigFileComparisonError.py) | `BytesFileComparisonError`, `ConfigFileComparisonError`, `BytesConfigFileError` | bytes config file comparison error | 500 | 2 |
| [`FailedCheckBytesConfigFileDiff`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileComparisonErrors/failedCheckBytesConfigFileDiff.py) | `FailedCheckBytesFileDiff`, `FailedCheckConfigFileDiff`, `BytesConfigFileComparisonError` | failed check bytes config file diff | 500 | 2 |
| [`FailedCheckBytesConfigFileEquality`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileComparisonErrors/failedCheckBytesConfigFileEquality.py) | `FailedCheckBytesFileEquality`, `FailedCheckConfigFileEquality`, `BytesConfigFileComparisonError` | failed check bytes config file equality | 500 | 2 |
| [`IncompatibleBytesConfigFileComparison`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileComparisonErrors/incompatibleBytesConfigFileComparison.py) | `IncompatibleBytesFileComparison`, `IncompatibleConfigFileComparison`, `BytesConfigFileComparisonError` | incompatible bytes config file comparison | 422 | 2 |

### bytesConfigFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileLifeCycleError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/bytesConfigFileLifeCycleError.py) | `BytesFileLifeCycleError`, `ConfigFileLifeCycleError`, `BytesConfigFileError` | bytes config file life cycle error | 500 | 2 |
| [`BytesConfigFileExpiredError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/bytesConfigFileExpiredError.py) | `BytesFileExpiredError`, `ConfigFileExpiredError`, `BytesConfigFileLifeCycleError` | bytes config file expired error | 410 | 2 |
| [`FailedCloneBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/failedCloneBytesConfigFile.py) | `FailedCloneBytesFile`, `FailedCloneConfigFile`, `BytesConfigFileLifeCycleError` | failed clone bytes config file | 500 | 2 |
| [`FailedCreateBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/failedCreateBytesConfigFile.py) | `FailedCreateBytesFile`, `FailedCreateConfigFile`, `BytesConfigFileLifeCycleError` | failed create bytes config file | 500 | 2 |
| [`FailedInitializeBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/failedInitializeBytesConfigFile.py) | `FailedInitializeBytesFile`, `FailedInitializeConfigFile`, `BytesConfigFileLifeCycleError` | failed initialize bytes config file | 500 | 2 |
| [`FailedResetBytesConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/failedResetBytesConfigFileTimeToLive.py) | `FailedResetBytesFileTimeToLive`, `FailedResetConfigFileTimeToLive`, `BytesConfigFileLifeCycleError` | failed reset bytes config file time to live | 500 | 2 |
| [`FailedUpdateBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/failedUpdateBytesConfigFile.py) | `FailedUpdateBytesFile`, `FailedUpdateConfigFile`, `BytesConfigFileLifeCycleError` | failed update bytes config file | 500 | 2 |
| [`FailedUpdateBytesConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileLifeCycleErrors/failedUpdateBytesConfigFileTimeToLive.py) | `FailedUpdateBytesFileTimeToLive`, `FailedUpdateConfigFileTimeToLive`, `BytesConfigFileLifeCycleError` | failed update bytes config file time to live | 500 | 2 |

### bytesConfigFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileMetadataError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileMetadataErrors/bytesConfigFileMetadataError.py) | `BytesFileMetadataError`, `ConfigFileMetadataError`, `BytesConfigFileError` | bytes config file metadata error | 500 | 2 |
| [`FailedUpdateBytesConfigFileRequiredKeys`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileMetadataErrors/failedUpdateBytesConfigFileRequiredKeys.py) | `FailedUpdateConfigFileRequiredKeys`, `BytesConfigFileMetadataError` | failed update bytes config file required keys | 500 | 2 |
| [`FailedUpdateBytesConfigFileDescription`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileMetadataErrors/failedUpdateBytesConfigFileDescription.py) | `FailedUpdateBytesFileDescription`, `FailedUpdateConfigFileDescription`, `BytesConfigFileMetadataError` | failed update bytes config file description | 500 | 2 |
| [`FailedUpdateBytesConfigFileExtraData`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileMetadataErrors/failedUpdateBytesConfigFileExtraData.py) | `FailedUpdateBytesFileExtraData`, `FailedUpdateConfigFileExtraData`, `BytesConfigFileMetadataError` | failed update bytes config file extra data | 500 | 2 |
| [`FailedUpdateBytesConfigFileIdentity`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileMetadataErrors/failedUpdateBytesConfigFileIdentity.py) | `FailedUpdateBytesFileIdentity`, `FailedUpdateConfigFileIdentity`, `BytesConfigFileMetadataError` | failed update bytes config file identity | 500 | 2 |
| [`FailedUpdateBytesConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileMetadataErrors/failedUpdateBytesConfigFilePath.py) | `FailedUpdateBytesFilePath`, `FailedUpdateConfigFilePath`, `BytesConfigFileMetadataError` | failed update bytes config file path | 500 | 2 |
| [`FailedUpdateBytesConfigFileSourceName`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileMetadataErrors/failedUpdateBytesConfigFileSourceName.py) | `FailedUpdateBytesFileSourceName`, `FailedUpdateConfigFileSourceName`, `BytesConfigFileMetadataError` | failed update bytes config file source name | 500 | 2 |

### bytesConfigFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileOperationError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileOperationError.py) | `BytesFileOperationError`, `ConfigFileOperationError`, `BytesConfigFileError` | bytes config file operation error |  | 0 |
| [`BytesConfigFileAlreadyExists`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileAlreadyExists.py) | `BytesFileAlreadyExists`, `ConfigFileAlreadyExists`, `BytesConfigFileOperationError` | bytes config file already exists | 409 | 2 |
| [`BytesConfigFileNotFound`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileNotFound.py) | `BytesFileNotFound`, `ConfigFileNotFound`, `BytesConfigFileOperationError` | bytes config file not found | 404 | 2 |

### bytesConfigFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileManipulationError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileManipulationErrors/bytesConfigFileManipulationError.py) | `BytesFileManipulationError`, `ConfigFileManipulationError`, `BytesConfigFileOperationError` | bytes config file manipulation error | 500 | 2 |
| [`FailedCopyBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileManipulationErrors/failedCopyBytesConfigFile.py) | `FailedCopyBytesFile`, `FailedCopyConfigFile`, `BytesConfigFileManipulationError` | failed copy bytes config file | 500 | 2 |
| [`FailedDeleteBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileManipulationErrors/failedDeleteBytesConfigFile.py) | `FailedDeleteBytesFile`, `FailedDeleteConfigFile`, `BytesConfigFileManipulationError` | failed delete bytes config file | 500 | 2 |
| [`FailedMoveBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileManipulationErrors/failedMoveBytesConfigFile.py) | `FailedMoveBytesFile`, `FailedMoveConfigFile`, `BytesConfigFileManipulationError` | failed move bytes config file | 500 | 2 |
| [`FailedRenameBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileManipulationErrors/failedRenameBytesConfigFile.py) | `FailedRenameBytesFile`, `FailedRenameConfigFile`, `BytesConfigFileManipulationError` | failed rename bytes config file | 500 | 2 |

### bytesConfigFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileWriteError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileWriteErrors/bytesConfigFileWriteError.py) | `BytesFileWriteError`, `ConfigFileWriteError`, `BytesConfigFileOperationError` | bytes config file write error | 500 | 2 |
| [`FailedUpdateBytesConfigFileContent`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileWriteErrors/failedUpdateBytesConfigFileContent.py) | `FailedUpdateConfigFileContent`, `BytesConfigFileWriteError` | failed update bytes config file content | 500 | 2 |
| [`InvalidBytesConfigFileData`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileWriteErrors/invalidBytesConfigFileData.py) | `InvalidBytesFileData`, `InvalidConfigFileData`, `BytesConfigFileWriteError` | invalid bytes config file data | 422 | 2 |
| [`FailedAppendBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileWriteErrors/failedAppendBytesConfigFile.py) | `FailedAppendBytesFile`, `FailedAppendConfigFile`, `BytesConfigFileWriteError` | failed append bytes config file | 500 | 2 |
| [`FailedWriteBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileOperationErrors/bytesConfigFileWriteErrors/failedWriteBytesConfigFile.py) | `FailedWriteBytesFile`, `FailedWriteConfigFile`, `BytesConfigFileWriteError` | failed write bytes config file | 500 | 2 |

### bytesConfigFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileSerializationError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileSerializationErrors/bytesConfigFileSerializationError.py) | `BytesFileSerializationError`, `ConfigFileSerializationError`, `BytesConfigFileError` | bytes config file serialization error | 500 | 2 |
| [`FailedDeserializeBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileSerializationErrors/failedDeserializeBytesConfigFile.py) | `FailedDeserializeBytesFile`, `FailedDeserializeConfigFile`, `BytesConfigFileSerializationError` | failed deserialize bytes config file | 422 | 2 |
| [`FailedSerializeBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileSerializationErrors/failedSerializeBytesConfigFile.py) | `FailedSerializeBytesFile`, `FailedSerializeConfigFile`, `BytesConfigFileSerializationError` | failed serialize bytes config file | 500 | 2 |

### bytesConfigFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileStateError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/bytesConfigFileStateError.py) | `BytesFileStateError`, `ConfigFileStateError`, `BytesConfigFileError` | bytes config file state error |  | 0 |
| [`BytesConfigFileActiveError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/bytesConfigFileActiveError.py) | `BytesFileActiveError`, `ConfigFileActiveError`, `BytesConfigFileStateError` | bytes config file active error | 409 | 2 |
| [`BytesConfigFileInactiveError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/bytesConfigFileInactiveError.py) | `BytesFileInactiveError`, `ConfigFileInactiveError`, `BytesConfigFileStateError` | bytes config file inactive error | 409 | 2 |
| [`BytesConfigFileLockedError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/bytesConfigFileLockedError.py) | `BytesFileLockedError`, `ConfigFileLockedError`, `BytesConfigFileStateError` | bytes config file locked error | 423 | 2 |
| [`BytesConfigFilePriorityError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/bytesConfigFilePriorityError.py) | `BytesFilePriorityError`, `ConfigFilePriorityError`, `BytesConfigFileStateError` | bytes config file priority error | 403 | 2 |
| [`BytesConfigFileReadOnlyError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/bytesConfigFileReadOnlyError.py) | `BytesFileReadOnlyError`, `ConfigFileReadOnlyError`, `BytesConfigFileStateError` | bytes config file read only error | 403 | 2 |
| [`BytesConfigFileUnlockedError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/bytesConfigFileUnlockedError.py) | `BytesFileUnlockedError`, `ConfigFileUnlockedError`, `BytesConfigFileStateError` | bytes config file unlocked error | 409 | 2 |
| [`FailedActivateBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/failedActivateBytesConfigFile.py) | `FailedActivateBytesFile`, `FailedActivateConfigFile`, `BytesConfigFileStateError` | failed activate bytes config file | 500 | 2 |
| [`FailedChangeBytesConfigFilePriority`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/failedChangeBytesConfigFilePriority.py) | `FailedChangeBytesFilePriority`, `FailedChangeConfigFilePriority`, `BytesConfigFileStateError` | failed change bytes config file priority | 500 | 2 |
| [`FailedChangeBytesConfigFileState`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/failedChangeBytesConfigFileState.py) | `FailedChangeBytesFileState`, `FailedChangeConfigFileState`, `BytesConfigFileStateError` | failed change bytes config file state | 500 | 2 |
| [`FailedCheckBytesConfigFileConformity`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/failedCheckBytesConfigFileConformity.py) | `FailedCheckBytesFileConformity`, `FailedCheckConfigFileConformity`, `BytesConfigFileStateError` | failed check bytes config file conformity | 500 | 2 |
| [`FailedDisableBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/failedDisableBytesConfigFile.py) | `FailedDisableBytesFile`, `FailedDisableConfigFile`, `BytesConfigFileStateError` | failed disable bytes config file | 500 | 2 |
| [`FailedLockBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/failedLockBytesConfigFile.py) | `FailedLockBytesFile`, `FailedLockConfigFile`, `BytesConfigFileStateError` | failed lock bytes config file | 500 | 2 |
| [`FailedUnlockBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStateErrors/failedUnlockBytesConfigFile.py) | `FailedUnlockBytesFile`, `FailedUnlockConfigFile`, `BytesConfigFileStateError` | failed unlock bytes config file | 500 | 2 |

### bytesConfigFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileStorageError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStorageErrors/bytesConfigFileStorageError.py) | `BytesFileStorageError`, `ConfigFileStorageError`, `BytesConfigFileError` | bytes config file storage error | 500 | 2 |
| [`FailedLoadBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStorageErrors/failedLoadBytesConfigFile.py) | `FailedLoadBytesFile`, `FailedLoadConfigFile`, `BytesConfigFileStorageError` | failed load bytes config file | 500 | 2 |
| [`FailedRegisterBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStorageErrors/failedRegisterBytesConfigFile.py) | `FailedRegisterBytesFile`, `FailedRegisterConfigFile`, `BytesConfigFileStorageError` | failed register bytes config file | 500 | 2 |
| [`FailedSaveBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStorageErrors/failedSaveBytesConfigFile.py) | `FailedSaveBytesFile`, `FailedSaveConfigFile`, `BytesConfigFileStorageError` | failed save bytes config file | 500 | 2 |
| [`FailedUnregisterBytesConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileStorageErrors/failedUnregisterBytesConfigFile.py) | `FailedUnregisterBytesFile`, `FailedUnregisterConfigFile`, `BytesConfigFileStorageError` | failed unregister bytes config file | 500 | 2 |

### bytesConfigFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`BytesConfigFileTagsError`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileTagsErrors/bytesConfigFileTagsError.py) | `BytesFileTagsError`, `ConfigFileTagsError`, `BytesConfigFileError` | bytes config file tags error | 500 | 2 |
| [`FailedAddBytesConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileTagsErrors/failedAddBytesConfigFileTag.py) | `FailedAddBytesFileTag`, `FailedAddConfigFileTag`, `BytesConfigFileTagsError` | failed add bytes config file tag | 500 | 2 |
| [`FailedRemoveBytesConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileTagsErrors/failedRemoveBytesConfigFileTag.py) | `FailedRemoveBytesFileTag`, `FailedRemoveConfigFileTag`, `BytesConfigFileTagsError` | failed remove bytes config file tag | 500 | 2 |
| [`FailedUpdateBytesConfigFileTags`](../../../classes/events/errors/fileErrors/configFileErrors/bytesConfigFileErrors/bytesConfigFileTagsErrors/failedUpdateBytesConfigFileTags.py) | `FailedUpdateBytesFileTags`, `FailedUpdateConfigFileTags`, `BytesConfigFileTagsError` | failed update bytes config file tags | 500 | 2 |
