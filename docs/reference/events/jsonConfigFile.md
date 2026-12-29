# Référence : events et erreurs, `jsonConfigFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### jsonConfigFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileEvent.py) | `JsonFileEvent`, `ConfigFileEvent` | json config file event |  | 0 |

### jsonConfigFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileAccessEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileAccessEvents/jsonConfigFileAccessEvent.py) | `JsonFileAccessEvent`, `ConfigFileAccessEvent`, `JsonConfigFileEvent` | json config file access event |  | 0 |
| [`JsonConfigFileCompletenessChecked`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileAccessEvents/jsonConfigFileCompletenessChecked.py) | `ConfigFileCompletenessChecked`, `JsonConfigFileAccessEvent` | json config file completeness checked |  | 0 |
| [`JsonConfigFileValidityChecked`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileAccessEvents/jsonConfigFileValidityChecked.py) | `JsonFileValidityChecked`, `ConfigFileValidityChecked`, `JsonConfigFileAccessEvent` | json config file validity checked |  | 0 |
| [`JsonConfigFileChecksumComputed`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileAccessEvents/jsonConfigFileChecksumComputed.py) | `JsonFileChecksumComputed`, `ConfigFileChecksumComputed`, `JsonConfigFileAccessEvent` | json config file checksum computed |  | 0 |
| [`JsonConfigFileChecksumVerified`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileAccessEvents/jsonConfigFileChecksumVerified.py) | `JsonFileChecksumVerified`, `ConfigFileChecksumVerified`, `JsonConfigFileAccessEvent` | json config file checksum verified |  | 0 |
| [`JsonConfigFileInspected`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileAccessEvents/jsonConfigFileInspected.py) | `JsonFileInspected`, `ConfigFileInspected`, `JsonConfigFileAccessEvent` | json config file inspected |  | 0 |
| [`JsonConfigFileRead`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileAccessEvents/jsonConfigFileRead.py) | `JsonFileRead`, `ConfigFileRead`, `JsonConfigFileAccessEvent` | json config file read |  | 0 |

### jsonConfigFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileComparisonEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileComparisonEvents/jsonConfigFileComparisonEvent.py) | `JsonFileComparisonEvent`, `ConfigFileComparisonEvent`, `JsonConfigFileEvent` | json config file comparison event |  | 0 |
| [`JsonConfigFileDiffChecked`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileComparisonEvents/jsonConfigFileDiffChecked.py) | `JsonFileDiffChecked`, `ConfigFileDiffChecked`, `JsonConfigFileComparisonEvent` | json config file diff checked |  | 0 |
| [`JsonConfigFileEqualityChecked`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileComparisonEvents/jsonConfigFileEqualityChecked.py) | `JsonFileEqualityChecked`, `ConfigFileEqualityChecked`, `JsonConfigFileComparisonEvent` | json config file equality checked |  | 0 |

### jsonConfigFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileLifeCycleEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileLifeCycleEvent.py) | `JsonFileLifeCycleEvent`, `ConfigFileLifeCycleEvent`, `JsonConfigFileEvent` | json config file life cycle event |  | 0 |
| [`JsonConfigFileCloned`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileCloned.py) | `JsonFileCloned`, `ConfigFileCloned`, `JsonConfigFileLifeCycleEvent` | json config file cloned |  | 0 |
| [`JsonConfigFileCreated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileCreated.py) | `JsonFileCreated`, `ConfigFileCreated`, `JsonConfigFileLifeCycleEvent` | json config file created |  | 0 |
| [`JsonConfigFileExpired`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileExpired.py) | `JsonFileExpired`, `ConfigFileExpired`, `JsonConfigFileLifeCycleEvent` | json config file expired |  | 0 |
| [`JsonConfigFileInitialized`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileInitialized.py) | `JsonFileInitialized`, `ConfigFileInitialized`, `JsonConfigFileLifeCycleEvent` | json config file initialized |  | 0 |
| [`JsonConfigFileTimeToLiveUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileTimeToLiveUpdated.py) | `JsonFileTimeToLiveUpdated`, `ConfigFileTimeToLiveUpdated`, `JsonConfigFileLifeCycleEvent` | json config file time to live updated |  | 0 |
| [`JsonConfigFileUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileUpdated.py) | `JsonFileUpdated`, `ConfigFileUpdated`, `JsonConfigFileLifeCycleEvent` | json config file updated |  | 0 |
| [`JsonConfigFileTimeToLiveResetted`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileLifeCycleEvents/jsonConfigFileTimeToLiveResetted.py) | `JsonFileTimeToLiveResetted`, `ConfigFileTimeToLiveResetted`, `JsonConfigFileTimeToLiveUpdated` | json config file time to live resetted |  | 0 |

### jsonConfigFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileMetadataEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileMetadataEvents/jsonConfigFileMetadataEvent.py) | `JsonFileMetadataEvent`, `ConfigFileMetadataEvent`, `JsonConfigFileEvent` | json config file metadata event |  | 0 |
| [`JsonConfigFileRequiredKeysUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileMetadataEvents/jsonConfigFileRequiredKeysUpdated.py) | `ConfigFileRequiredKeysUpdated`, `JsonConfigFileMetadataEvent` | json config file required keys updated |  | 0 |
| [`JsonConfigFileDescriptionUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileMetadataEvents/jsonConfigFileDescriptionUpdated.py) | `JsonFileDescriptionUpdated`, `ConfigFileDescriptionUpdated`, `JsonConfigFileMetadataEvent` | json config file description updated |  | 0 |
| [`JsonConfigFileExtraDataUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileMetadataEvents/jsonConfigFileExtraDataUpdated.py) | `JsonFileExtraDataUpdated`, `ConfigFileExtraDataUpdated`, `JsonConfigFileMetadataEvent` | json config file extra data updated |  | 0 |
| [`JsonConfigFileIdentityUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileMetadataEvents/jsonConfigFileIdentityUpdated.py) | `JsonFileIdentityUpdated`, `ConfigFileIdentityUpdated`, `JsonConfigFileMetadataEvent` | json config file identity updated |  | 0 |
| [`JsonConfigFilePathUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileMetadataEvents/jsonConfigFilePathUpdated.py) | `JsonFilePathUpdated`, `ConfigFilePathUpdated`, `JsonConfigFileMetadataEvent` | json config file path updated |  | 0 |
| [`JsonConfigFileSourceNameUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileMetadataEvents/jsonConfigFileSourceNameUpdated.py) | `JsonFileSourceNameUpdated`, `ConfigFileSourceNameUpdated`, `JsonConfigFileMetadataEvent` | json config file source name updated |  | 0 |

### jsonConfigFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileOperationEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileOperationEvent.py) | `JsonFileOperationEvent`, `ConfigFileOperationEvent`, `JsonConfigFileEvent` | json config file operation event |  | 0 |

### jsonConfigFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileManipulationEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileManipulationEvents/jsonConfigFileManipulationEvent.py) | `JsonFileManipulationEvent`, `ConfigFileManipulationEvent`, `JsonConfigFileOperationEvent` | json config file manipulation event |  | 0 |
| [`JsonConfigFileCopied`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileManipulationEvents/jsonConfigFileCopied.py) | `JsonFileCopied`, `ConfigFileCopied`, `JsonConfigFileManipulationEvent` | json config file copied |  | 0 |
| [`JsonConfigFileDeleted`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileManipulationEvents/jsonConfigFileDeleted.py) | `JsonFileDeleted`, `ConfigFileDeleted`, `JsonConfigFileManipulationEvent` | json config file deleted |  | 0 |
| [`JsonConfigFileMoved`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileManipulationEvents/jsonConfigFileMoved.py) | `JsonFileMoved`, `ConfigFileMoved`, `JsonConfigFileManipulationEvent` | json config file moved |  | 0 |
| [`JsonConfigFileRenamed`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileManipulationEvents/jsonConfigFileRenamed.py) | `JsonFileRenamed`, `ConfigFileRenamed`, `JsonConfigFileManipulationEvent` | json config file renamed |  | 0 |

### jsonConfigFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileWriteEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileWriteEvents/jsonConfigFileWriteEvent.py) | `JsonFileWriteEvent`, `ConfigFileWriteEvent`, `JsonConfigFileOperationEvent` | json config file write event |  | 0 |
| [`JsonConfigFileContentUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileWriteEvents/jsonConfigFileContentUpdated.py) | `JsonFileContentUpdated`, `ConfigFileContentUpdated`, `JsonConfigFileWriteEvent` | json config file content updated |  | 0 |
| [`JsonConfigFileAppended`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileWriteEvents/jsonConfigFileAppended.py) | `JsonFileAppended`, `ConfigFileAppended`, `JsonConfigFileWriteEvent` | json config file appended |  | 0 |
| [`JsonConfigFileWritten`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileOperationEvents/jsonConfigFileWriteEvents/jsonConfigFileWritten.py) | `JsonFileWritten`, `ConfigFileWritten`, `JsonConfigFileWriteEvent` | json config file written |  | 0 |

### jsonConfigFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileSerializationEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileSerializationEvents/jsonConfigFileSerializationEvent.py) | `JsonFileSerializationEvent`, `ConfigFileSerializationEvent`, `JsonConfigFileEvent` | json config file serialization event |  | 0 |
| [`JsonConfigFileDeserialized`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileSerializationEvents/jsonConfigFileDeserialized.py) | `JsonFileDeserialized`, `ConfigFileDeserialized`, `JsonConfigFileSerializationEvent` | json config file deserialized |  | 0 |
| [`JsonConfigFileSerialized`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileSerializationEvents/jsonConfigFileSerialized.py) | `JsonFileSerialized`, `ConfigFileSerialized`, `JsonConfigFileSerializationEvent` | json config file serialized |  | 0 |

### jsonConfigFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileStateEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileStateEvent.py) | `JsonFileStateEvent`, `ConfigFileStateEvent`, `JsonConfigFileEvent` | json config file state event |  | 0 |
| [`JsonConfigFileModificationDenied`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileModificationDenied.py) | `JsonFileModificationDenied`, `ConfigFileModificationDenied`, `JsonConfigFileStateEvent` | json config file modification denied |  | 2 |
| [`JsonConfigFileStateChanged`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileStateChanged.py) | `JsonFileStateChanged`, `ConfigFileStateChanged`, `JsonConfigFileStateEvent` | json config file state changed |  | 0 |
| [`JsonConfigFileActivated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileActivated.py) | `JsonFileActivated`, `ConfigFileActivated`, `JsonConfigFileStateChanged` | json config file activated |  | 0 |
| [`JsonConfigFileConformityChecked`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileConformityChecked.py) | `JsonFileConformityChecked`, `ConfigFileConformityChecked`, `JsonConfigFileStateChanged` | json config file conformity checked |  | 0 |
| [`JsonConfigFileDisabled`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileDisabled.py) | `JsonFileDisabled`, `ConfigFileDisabled`, `JsonConfigFileStateChanged` | json config file disabled |  | 0 |
| [`JsonConfigFileLocked`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileLocked.py) | `JsonFileLocked`, `ConfigFileLocked`, `JsonConfigFileStateChanged` | json config file locked |  | 0 |
| [`JsonConfigFilePriorityChanged`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFilePriorityChanged.py) | `JsonFilePriorityChanged`, `ConfigFilePriorityChanged`, `JsonConfigFileStateChanged` | json config file priority changed |  | 0 |
| [`JsonConfigFileUnlocked`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStateEvents/jsonConfigFileUnlocked.py) | `JsonFileUnlocked`, `ConfigFileUnlocked`, `JsonConfigFileStateChanged` | json config file unlocked |  | 0 |

### jsonConfigFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileStorageEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStorageEvents/jsonConfigFileStorageEvent.py) | `JsonFileStorageEvent`, `ConfigFileStorageEvent`, `JsonConfigFileEvent` | json config file storage event |  | 0 |
| [`JsonConfigFileLoaded`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStorageEvents/jsonConfigFileLoaded.py) | `JsonFileLoaded`, `ConfigFileLoaded`, `JsonConfigFileStorageEvent` | json config file loaded |  | 0 |
| [`JsonConfigFileRegistered`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStorageEvents/jsonConfigFileRegistered.py) | `JsonFileRegistered`, `ConfigFileRegistered`, `JsonConfigFileStorageEvent` | json config file registered |  | 0 |
| [`JsonConfigFileSaved`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStorageEvents/jsonConfigFileSaved.py) | `JsonFileSaved`, `ConfigFileSaved`, `JsonConfigFileStorageEvent` | json config file saved |  | 0 |
| [`JsonConfigFileUnregistered`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileStorageEvents/jsonConfigFileUnregistered.py) | `JsonFileUnregistered`, `ConfigFileUnregistered`, `JsonConfigFileStorageEvent` | json config file unregistered |  | 0 |

### jsonConfigFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileTagsEvent`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileTagsEvents/jsonConfigFileTagsEvent.py) | `JsonFileTagsEvent`, `ConfigFileTagsEvent`, `JsonConfigFileEvent` | json config file tags event |  | 0 |
| [`JsonConfigFileTagAdded`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileTagsEvents/jsonConfigFileTagAdded.py) | `JsonFileTagAdded`, `ConfigFileTagAdded`, `JsonConfigFileTagsEvent` | json config file tag added |  | 0 |
| [`JsonConfigFileTagRemoved`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileTagsEvents/jsonConfigFileTagRemoved.py) | `JsonFileTagRemoved`, `ConfigFileTagRemoved`, `JsonConfigFileTagsEvent` | json config file tag removed |  | 0 |
| [`JsonConfigFileTagsUpdated`](../../../classes/events/fileEvents/configFileEvents/jsonConfigFileEvents/jsonConfigFileTagsEvents/jsonConfigFileTagsUpdated.py) | `JsonFileTagsUpdated`, `ConfigFileTagsUpdated`, `JsonConfigFileTagsEvent` | json config file tags updated |  | 0 |

## Erreurs

### jsonConfigFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileError.py) | `JsonConfigFileEvent`, `JsonFileError`, `ConfigFileError` | json config file error |  | 0 |
| [`JsonConfigFileAttributeNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAttributeNotConform.py) | `JsonFileAttributeNotConform`, `ConfigFileAttributeNotConform`, `JsonConfigFileError` | json config file attribute not conform | 422 | 2 |
| [`JsonConfigFileNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileNotConform.py) | `JsonFileNotConform`, `ConfigFileNotConform`, `JsonConfigFileError` | json config file not conform | 422 | 3 |

### jsonConfigFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileAccessError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileAccessError.py) | `JsonFileAccessError`, `ConfigFileAccessError`, `JsonConfigFileError` | json config file access error | 403 | 2 |
| [`InvalidJsonConfigFileRootType`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/invalidJsonConfigFileRootType.py) | `InvalidJsonFileRootType`, `JsonConfigFileAccessError` | invalid json config file root type | 422 | 2 |
| [`MissingJsonConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/missingJsonConfigFileKeys.py) | `MissingConfigFileKeys`, `JsonConfigFileAccessError` | missing json config file keys | 422 | 2 |
| [`InvalidJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/invalidJsonConfigFile.py) | `InvalidJsonFile`, `InvalidConfigFile`, `JsonConfigFileAccessError` | invalid json config file | 422 | 2 |
| [`FailedCheckJsonConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/failedCheckJsonConfigFileChecksum.py) | `FailedCheckJsonFileChecksum`, `FailedCheckConfigFileChecksum`, `JsonConfigFileAccessError` | failed check json config file checksum | 500 | 2 |
| [`FailedComputeJsonConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/failedComputeJsonConfigFileChecksum.py) | `FailedComputeJsonFileChecksum`, `FailedComputeConfigFileChecksum`, `JsonConfigFileAccessError` | failed compute json config file checksum | 500 | 2 |
| [`FailedInspectJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/failedInspectJsonConfigFile.py) | `FailedInspectJsonFile`, `FailedInspectConfigFile`, `JsonConfigFileAccessError` | failed inspect json config file | 500 | 2 |
| [`FailedReadJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/failedReadJsonConfigFile.py) | `FailedReadJsonFile`, `FailedReadConfigFile`, `JsonConfigFileAccessError` | failed read json config file | 500 | 2 |
| [`InvalidJsonConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/invalidJsonConfigFileChecksum.py) | `InvalidJsonFileChecksum`, `InvalidConfigFileChecksum`, `JsonConfigFileAccessError` | invalid json config file checksum | 422 | 3 |
| [`JsonConfigFileAccessDenied`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileAccessDenied.py) | `JsonFileAccessDenied`, `ConfigFileAccessDenied`, `JsonConfigFileAccessError` | json config file access denied | 403 | 3 |

### jsonConfigFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileInformationError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/jsonConfigFileInformationError.py) | `JsonFileInformationError`, `ConfigFileInformationError`, `JsonConfigFileAccessError` | json config file information | 500 | 2 |
| [`FailedCheckJsonConfigFileCompleteness`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedCheckJsonConfigFileCompleteness.py) | `FailedCheckConfigFileCompleteness`, `JsonConfigFileInformationError` | failed check json config file completeness | 500 | 2 |
| [`FailedGetJsonConfigFileLength`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileLength.py) | `FailedGetJsonFileLength`, `JsonConfigFileInformationError` | failed get json config file length | 500 | 2 |
| [`FailedCheckJsonConfigFileValidity`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedCheckJsonConfigFileValidity.py) | `FailedCheckJsonFileValidity`, `FailedCheckConfigFileValidity`, `JsonConfigFileInformationError` | failed check json config file validity | 500 | 2 |
| [`FailedGetJsonConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileKeys.py) | `FailedGetJsonFileKeys`, `FailedGetConfigFileKeys`, `JsonConfigFileInformationError` | failed get json config file keys | 500 | 2 |
| [`FailedGetJsonConfigFileRootType`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileRootType.py) | `FailedGetJsonFileRootType`, `FailedGetConfigFileFormat`, `JsonConfigFileInformationError` | failed get json config file root type | 500 | 2 |
| [`FailedCheckJsonConfigFileExecutability`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedCheckJsonConfigFileExecutability.py) | `FailedCheckJsonFileExecutability`, `FailedCheckConfigFileExecutability`, `JsonConfigFileInformationError` | failed check json config file executability | 500 | 2 |
| [`FailedCheckJsonConfigFileExistence`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedCheckJsonConfigFileExistence.py) | `FailedCheckJsonFileExistence`, `FailedCheckConfigFileExistence`, `JsonConfigFileInformationError` | failed check json config file existence | 500 | 2 |
| [`FailedCheckJsonConfigFileReadability`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedCheckJsonConfigFileReadability.py) | `FailedCheckJsonFileReadability`, `FailedCheckConfigFileReadability`, `JsonConfigFileInformationError` | failed check json config file readability | 500 | 2 |
| [`FailedCheckJsonConfigFileSymlink`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedCheckJsonConfigFileSymlink.py) | `FailedCheckJsonFileSymlink`, `FailedCheckConfigFileSymlink`, `JsonConfigFileInformationError` | failed check json config file symlink | 500 | 2 |
| [`FailedCheckJsonConfigFileWritability`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedCheckJsonConfigFileWritability.py) | `FailedCheckJsonFileWritability`, `FailedCheckConfigFileWritability`, `JsonConfigFileInformationError` | failed check json config file writability | 500 | 2 |
| [`FailedGetJsonConfigFileAccessDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileAccessDatetime.py) | `FailedGetJsonFileAccessDatetime`, `FailedGetConfigFileAccessDatetime`, `JsonConfigFileInformationError` | failed get json config file access datetime | 500 | 2 |
| [`FailedGetJsonConfigFileBaseName`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileBaseName.py) | `FailedGetJsonFileBaseName`, `FailedGetConfigFileBaseName`, `JsonConfigFileInformationError` | failed get json config file base name | 500 | 2 |
| [`FailedGetJsonConfigFileCreationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileCreationDatetime.py) | `FailedGetJsonFileCreationDatetime`, `FailedGetConfigFileCreationDatetime`, `JsonConfigFileInformationError` | failed get json config file creation datetime | 500 | 2 |
| [`FailedGetJsonConfigFileDirectory`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileDirectory.py) | `FailedGetJsonFileDirectory`, `FailedGetConfigFileDirectory`, `JsonConfigFileInformationError` | failed get json config file directory | 500 | 2 |
| [`FailedGetJsonConfigFileExtension`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileExtension.py) | `FailedGetJsonFileExtension`, `FailedGetConfigFileExtension`, `JsonConfigFileInformationError` | failed get json config file extension | 500 | 2 |
| [`FailedGetJsonConfigFileModificationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileModificationDatetime.py) | `FailedGetJsonFileModificationDatetime`, `FailedGetConfigFileModificationDatetime`, `JsonConfigFileInformationError` | failed get json config file modification datetime | 500 | 2 |
| [`FailedGetJsonConfigFileName`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileName.py) | `FailedGetJsonFileName`, `FailedGetConfigFileName`, `JsonConfigFileInformationError` | failed get json config file name | 500 | 2 |
| [`FailedGetJsonConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFilePath.py) | `FailedGetJsonFilePath`, `FailedGetConfigFilePath`, `JsonConfigFileInformationError` | failed get json config file path | 500 | 2 |
| [`FailedGetJsonConfigFilePermissions`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFilePermissions.py) | `FailedGetJsonFilePermissions`, `FailedGetConfigFilePermissions`, `JsonConfigFileInformationError` | failed get json config file permissions | 500 | 2 |
| [`FailedGetJsonConfigFileRealPath`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileRealPath.py) | `FailedGetJsonFileRealPath`, `FailedGetConfigFileRealPath`, `JsonConfigFileInformationError` | failed get json config file real path | 500 | 2 |
| [`FailedGetJsonConfigFileSize`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileAccessErrors/jsonConfigFileInformationErrors/failedGetJsonConfigFileSize.py) | `FailedGetJsonFileSize`, `FailedGetConfigFileSize`, `JsonConfigFileInformationError` | failed get json config file size | 500 | 2 |

### jsonConfigFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileComparisonError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileComparisonErrors/jsonConfigFileComparisonError.py) | `JsonFileComparisonError`, `ConfigFileComparisonError`, `JsonConfigFileError` | json config file comparison error | 500 | 2 |
| [`FailedCheckJsonConfigFileDiff`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileComparisonErrors/failedCheckJsonConfigFileDiff.py) | `FailedCheckJsonFileDiff`, `FailedCheckConfigFileDiff`, `JsonConfigFileComparisonError` | failed check json config file diff | 500 | 2 |
| [`FailedCheckJsonConfigFileEquality`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileComparisonErrors/failedCheckJsonConfigFileEquality.py) | `FailedCheckJsonFileEquality`, `FailedCheckConfigFileEquality`, `JsonConfigFileComparisonError` | failed check json config file equality | 500 | 2 |
| [`IncompatibleJsonConfigFileComparison`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileComparisonErrors/incompatibleJsonConfigFileComparison.py) | `IncompatibleJsonFileComparison`, `IncompatibleConfigFileComparison`, `JsonConfigFileComparisonError` | incompatible json config file comparison | 422 | 2 |

### jsonConfigFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileLifeCycleError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/jsonConfigFileLifeCycleError.py) | `JsonFileLifeCycleError`, `ConfigFileLifeCycleError`, `JsonConfigFileError` | json config file life cycle error | 500 | 2 |
| [`FailedCloneJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/failedCloneJsonConfigFile.py) | `FailedCloneJsonFile`, `FailedCloneConfigFile`, `JsonConfigFileLifeCycleError` | failed clone json config file | 500 | 2 |
| [`FailedCreateJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/failedCreateJsonConfigFile.py) | `FailedCreateJsonFile`, `FailedCreateConfigFile`, `JsonConfigFileLifeCycleError` | failed create json config file | 500 | 2 |
| [`FailedInitializeJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/failedInitializeJsonConfigFile.py) | `FailedInitializeJsonFile`, `FailedInitializeConfigFile`, `JsonConfigFileLifeCycleError` | failed initialize json config file | 500 | 2 |
| [`FailedResetJsonConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/failedResetJsonConfigFileTimeToLive.py) | `FailedResetJsonFileTimeToLive`, `FailedResetConfigFileTimeToLive`, `JsonConfigFileLifeCycleError` | failed reset json config file time to live | 500 | 2 |
| [`FailedUpdateJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/failedUpdateJsonConfigFile.py) | `FailedUpdateJsonFile`, `FailedUpdateConfigFile`, `JsonConfigFileLifeCycleError` | failed update json config file | 500 | 2 |
| [`FailedUpdateJsonConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/failedUpdateJsonConfigFileTimeToLive.py) | `FailedUpdateJsonFileTimeToLive`, `FailedUpdateConfigFileTimeToLive`, `JsonConfigFileLifeCycleError` | failed update json config file time to live | 500 | 2 |
| [`JsonConfigFileExpiredError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileLifeCycleErrors/jsonConfigFileExpiredError.py) | `JsonFileExpiredError`, `ConfigFileExpiredError`, `JsonConfigFileLifeCycleError` | json config file expired error | 410 | 2 |

### jsonConfigFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileMetadataError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileMetadataErrors/jsonConfigFileMetadataError.py) | `JsonFileMetadataError`, `ConfigFileMetadataError`, `JsonConfigFileError` | json config file metadata error | 500 | 2 |
| [`FailedUpdateJsonConfigFileRequiredKeys`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileMetadataErrors/failedUpdateJsonConfigFileRequiredKeys.py) | `FailedUpdateConfigFileRequiredKeys`, `JsonConfigFileMetadataError` | failed update json config file required keys | 500 | 2 |
| [`FailedUpdateJsonConfigFileDescription`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileMetadataErrors/failedUpdateJsonConfigFileDescription.py) | `FailedUpdateJsonFileDescription`, `FailedUpdateConfigFileDescription`, `JsonConfigFileMetadataError` | failed update json config file description | 500 | 2 |
| [`FailedUpdateJsonConfigFileExtraData`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileMetadataErrors/failedUpdateJsonConfigFileExtraData.py) | `FailedUpdateJsonFileExtraData`, `FailedUpdateConfigFileExtraData`, `JsonConfigFileMetadataError` | failed update json config file extra data | 500 | 2 |
| [`FailedUpdateJsonConfigFileIdentity`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileMetadataErrors/failedUpdateJsonConfigFileIdentity.py) | `FailedUpdateJsonFileIdentity`, `FailedUpdateConfigFileIdentity`, `JsonConfigFileMetadataError` | failed update json config file identity | 500 | 2 |
| [`FailedUpdateJsonConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileMetadataErrors/failedUpdateJsonConfigFilePath.py) | `FailedUpdateJsonFilePath`, `FailedUpdateConfigFilePath`, `JsonConfigFileMetadataError` | failed update json config file path | 500 | 2 |
| [`FailedUpdateJsonConfigFileSourceName`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileMetadataErrors/failedUpdateJsonConfigFileSourceName.py) | `FailedUpdateJsonFileSourceName`, `FailedUpdateConfigFileSourceName`, `JsonConfigFileMetadataError` | failed update json config file source name | 500 | 2 |

### jsonConfigFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileOperationError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileOperationError.py) | `JsonFileOperationError`, `ConfigFileOperationError`, `JsonConfigFileError` | json config file operation error |  | 0 |
| [`JsonConfigFileAlreadyExists`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileAlreadyExists.py) | `JsonFileAlreadyExists`, `ConfigFileAlreadyExists`, `JsonConfigFileOperationError` | json config file already exists | 409 | 2 |
| [`JsonConfigFileNotFound`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileNotFound.py) | `JsonFileNotFound`, `ConfigFileNotFound`, `JsonConfigFileOperationError` | json config file not found | 404 | 2 |

### jsonConfigFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileManipulationError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileManipulationErrors/jsonConfigFileManipulationError.py) | `JsonFileManipulationError`, `ConfigFileManipulationError`, `JsonConfigFileOperationError` | json config file manipulation error | 500 | 2 |
| [`FailedCopyJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileManipulationErrors/failedCopyJsonConfigFile.py) | `FailedCopyJsonFile`, `FailedCopyConfigFile`, `JsonConfigFileManipulationError` | failed copy json config file | 500 | 2 |
| [`FailedDeleteJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileManipulationErrors/failedDeleteJsonConfigFile.py) | `FailedDeleteJsonFile`, `FailedDeleteConfigFile`, `JsonConfigFileManipulationError` | failed delete json config file | 500 | 2 |
| [`FailedMoveJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileManipulationErrors/failedMoveJsonConfigFile.py) | `FailedMoveJsonFile`, `FailedMoveConfigFile`, `JsonConfigFileManipulationError` | failed move json config file | 500 | 2 |
| [`FailedRenameJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileManipulationErrors/failedRenameJsonConfigFile.py) | `FailedRenameJsonFile`, `FailedRenameConfigFile`, `JsonConfigFileManipulationError` | failed rename json config file | 500 | 2 |

### jsonConfigFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileWriteError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileWriteErrors/jsonConfigFileWriteError.py) | `JsonFileWriteError`, `ConfigFileWriteError`, `JsonConfigFileOperationError` | json config file write error | 500 | 2 |
| [`FailedUpdateJsonConfigFileContent`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileWriteErrors/failedUpdateJsonConfigFileContent.py) | `FailedUpdateJsonFileContent`, `FailedUpdateConfigFileContent`, `JsonConfigFileWriteError` | failed update json config file content | 500 | 2 |
| [`InvalidJsonConfigFileData`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileWriteErrors/invalidJsonConfigFileData.py) | `InvalidJsonFileData`, `InvalidConfigFileData`, `JsonConfigFileWriteError` | invalid json config file data | 422 | 2 |
| [`FailedAppendJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileWriteErrors/failedAppendJsonConfigFile.py) | `FailedAppendJsonFile`, `FailedAppendConfigFile`, `JsonConfigFileWriteError` | failed append json config file | 500 | 2 |
| [`FailedWriteJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileOperationErrors/jsonConfigFileWriteErrors/failedWriteJsonConfigFile.py) | `FailedWriteJsonFile`, `FailedWriteConfigFile`, `JsonConfigFileWriteError` | failed write json config file | 500 | 2 |

### jsonConfigFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileSerializationError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileSerializationErrors/jsonConfigFileSerializationError.py) | `JsonFileSerializationError`, `ConfigFileSerializationError`, `JsonConfigFileError` | json config file serialization error | 500 | 2 |
| [`FailedDeserializeJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileSerializationErrors/failedDeserializeJsonConfigFile.py) | `FailedDeserializeJsonFile`, `FailedDeserializeConfigFile`, `JsonConfigFileSerializationError` | failed deserialize json config file | 422 | 2 |
| [`FailedSerializeJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileSerializationErrors/failedSerializeJsonConfigFile.py) | `FailedSerializeJsonFile`, `FailedSerializeConfigFile`, `JsonConfigFileSerializationError` | failed serialize json config file | 500 | 2 |

### jsonConfigFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileStateError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/jsonConfigFileStateError.py) | `JsonFileStateError`, `ConfigFileStateError`, `JsonConfigFileError` | json config file state error |  | 0 |
| [`FailedActivateJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/failedActivateJsonConfigFile.py) | `FailedActivateJsonFile`, `FailedActivateConfigFile`, `JsonConfigFileStateError` | failed activate json config file | 500 | 2 |
| [`FailedChangeJsonConfigFilePriority`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/failedChangeJsonConfigFilePriority.py) | `FailedChangeJsonFilePriority`, `FailedChangeConfigFilePriority`, `JsonConfigFileStateError` | failed change json config file priority | 500 | 2 |
| [`FailedChangeJsonConfigFileState`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/failedChangeJsonConfigFileState.py) | `FailedChangeJsonFileState`, `FailedChangeConfigFileState`, `JsonConfigFileStateError` | failed change json config file state | 500 | 2 |
| [`FailedCheckJsonConfigFileConformity`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/failedCheckJsonConfigFileConformity.py) | `FailedCheckJsonFileConformity`, `FailedCheckConfigFileConformity`, `JsonConfigFileStateError` | failed check json config file conformity | 500 | 2 |
| [`FailedDisableJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/failedDisableJsonConfigFile.py) | `FailedDisableJsonFile`, `FailedDisableConfigFile`, `JsonConfigFileStateError` | failed disable json config file | 500 | 2 |
| [`FailedLockJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/failedLockJsonConfigFile.py) | `FailedLockJsonFile`, `FailedLockConfigFile`, `JsonConfigFileStateError` | failed lock json config file | 500 | 2 |
| [`FailedUnlockJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/failedUnlockJsonConfigFile.py) | `FailedUnlockJsonFile`, `FailedUnlockConfigFile`, `JsonConfigFileStateError` | failed unlock json config file | 500 | 2 |
| [`JsonConfigFileActiveError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/jsonConfigFileActiveError.py) | `JsonFileActiveError`, `ConfigFileActiveError`, `JsonConfigFileStateError` | json config file active error | 409 | 2 |
| [`JsonConfigFileInactiveError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/jsonConfigFileInactiveError.py) | `JsonFileInactiveError`, `ConfigFileInactiveError`, `JsonConfigFileStateError` | json config file inactive error | 409 | 2 |
| [`JsonConfigFileLockedError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/jsonConfigFileLockedError.py) | `JsonFileLockedError`, `ConfigFileLockedError`, `JsonConfigFileStateError` | json config file locked error | 423 | 2 |
| [`JsonConfigFilePriorityError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/jsonConfigFilePriorityError.py) | `JsonFilePriorityError`, `ConfigFilePriorityError`, `JsonConfigFileStateError` | json config file priority error | 403 | 2 |
| [`JsonConfigFileReadOnlyError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/jsonConfigFileReadOnlyError.py) | `JsonFileReadOnlyError`, `ConfigFileReadOnlyError`, `JsonConfigFileStateError` | json config file read only error | 403 | 2 |
| [`JsonConfigFileUnlockedError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStateErrors/jsonConfigFileUnlockedError.py) | `JsonFileUnlockedError`, `ConfigFileUnlockedError`, `JsonConfigFileStateError` | json config file unlocked error | 409 | 2 |

### jsonConfigFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileStorageError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStorageErrors/jsonConfigFileStorageError.py) | `JsonFileStorageError`, `ConfigFileStorageError`, `JsonConfigFileError` | json config file storage error | 500 | 2 |
| [`FailedLoadJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStorageErrors/failedLoadJsonConfigFile.py) | `FailedLoadJsonFile`, `FailedLoadConfigFile`, `JsonConfigFileStorageError` | failed load json config file | 500 | 2 |
| [`FailedRegisterJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStorageErrors/failedRegisterJsonConfigFile.py) | `FailedRegisterJsonFile`, `FailedRegisterConfigFile`, `JsonConfigFileStorageError` | failed register json config file | 500 | 2 |
| [`FailedSaveJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStorageErrors/failedSaveJsonConfigFile.py) | `FailedSaveJsonFile`, `FailedSaveConfigFile`, `JsonConfigFileStorageError` | failed save json config file | 500 | 2 |
| [`FailedUnregisterJsonConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileStorageErrors/failedUnregisterJsonConfigFile.py) | `FailedUnregisterJsonFile`, `FailedUnregisterConfigFile`, `JsonConfigFileStorageError` | failed unregister json config file | 500 | 2 |

### jsonConfigFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`JsonConfigFileTagsError`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileTagsErrors/jsonConfigFileTagsError.py) | `JsonFileTagsError`, `ConfigFileTagsError`, `JsonConfigFileError` | json config file tags error | 500 | 2 |
| [`FailedAddJsonConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileTagsErrors/failedAddJsonConfigFileTag.py) | `FailedAddJsonFileTag`, `FailedAddConfigFileTag`, `JsonConfigFileTagsError` | failed add json config file tag | 500 | 2 |
| [`FailedRemoveJsonConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileTagsErrors/failedRemoveJsonConfigFileTag.py) | `FailedRemoveJsonFileTag`, `FailedRemoveConfigFileTag`, `JsonConfigFileTagsError` | failed remove json config file tag | 500 | 2 |
| [`FailedUpdateJsonConfigFileTags`](../../../classes/events/errors/fileErrors/configFileErrors/jsonConfigFileErrors/jsonConfigFileTagsErrors/failedUpdateJsonConfigFileTags.py) | `FailedUpdateJsonFileTags`, `FailedUpdateConfigFileTags`, `JsonConfigFileTagsError` | failed update json config file tags | 500 | 2 |
