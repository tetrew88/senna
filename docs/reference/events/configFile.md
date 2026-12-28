# Référence : events et erreurs, `configFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### configFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileEvent`](../../../classes/events/fileEvents/configFileEvents/configFileEvent.py) | `FileEvent` | config file event |  | 0 |

Attributs ajoutés par `ConfigFileEvent` :

- `targetConfigIsValid` : configIsValid of the target config file (bool)
- `targetConfigFormat` : configFormat of the target config file (str("": format not known))
- `targetConfigIsComplete` : configIsComplete of the target config file (bool)

### configFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileAccessEvent`](../../../classes/events/fileEvents/configFileEvents/configFileAccessEvents/configFileAccessEvent.py) | `FileAccessEvent`, `ConfigFileEvent` | config file access event |  | 0 |
| [`ConfigFileCompletenessChecked`](../../../classes/events/fileEvents/configFileEvents/configFileAccessEvents/configFileCompletenessChecked.py) | `ConfigFileAccessEvent` | config file completeness checked |  | 0 |
| [`ConfigFileValidityChecked`](../../../classes/events/fileEvents/configFileEvents/configFileAccessEvents/configFileValidityChecked.py) | `ConfigFileAccessEvent` | config file validity checked |  | 0 |
| [`ConfigFileChecksumComputed`](../../../classes/events/fileEvents/configFileEvents/configFileAccessEvents/configFileChecksumComputed.py) | `FileChecksumComputed`, `ConfigFileAccessEvent` | config file checksum computed |  | 0 |
| [`ConfigFileChecksumVerified`](../../../classes/events/fileEvents/configFileEvents/configFileAccessEvents/configFileChecksumVerified.py) | `FileChecksumVerified`, `ConfigFileAccessEvent` | config file checksum verified |  | 0 |
| [`ConfigFileInspected`](../../../classes/events/fileEvents/configFileEvents/configFileAccessEvents/configFileInspected.py) | `FileInspected`, `ConfigFileAccessEvent` | config file inspected |  | 0 |
| [`ConfigFileRead`](../../../classes/events/fileEvents/configFileEvents/configFileAccessEvents/configFileRead.py) | `FileRead`, `ConfigFileAccessEvent` | config file read |  | 0 |

### configFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileComparisonEvent`](../../../classes/events/fileEvents/configFileEvents/configFileComparisonEvents/configFileComparisonEvent.py) | `FileComparisonEvent`, `ConfigFileEvent` | config file comparison event |  | 0 |
| [`ConfigFileDiffChecked`](../../../classes/events/fileEvents/configFileEvents/configFileComparisonEvents/configFileDiffChecked.py) | `FileDiffChecked`, `ConfigFileComparisonEvent` | config file diff checked |  | 0 |
| [`ConfigFileEqualityChecked`](../../../classes/events/fileEvents/configFileEvents/configFileComparisonEvents/configFileEqualityChecked.py) | `FileEqualityChecked`, `ConfigFileComparisonEvent` | config file equality checked |  | 0 |

### configFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileLifeCycleEvent`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileLifeCycleEvent.py) | `FileLifeCycleEvent`, `ConfigFileEvent` | config file life cycle event |  | 0 |
| [`ConfigFileCloned`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileCloned.py) | `FileCloned`, `ConfigFileLifeCycleEvent` | config file cloned |  | 0 |
| [`ConfigFileCreated`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileCreated.py) | `FileCreated`, `ConfigFileLifeCycleEvent` | config file created |  | 0 |
| [`ConfigFileExpired`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileExpired.py) | `FileExpired`, `ConfigFileLifeCycleEvent` | config file expired |  | 0 |
| [`ConfigFileInitialized`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileInitialized.py) | `FileInitialized`, `ConfigFileLifeCycleEvent` | config file initialized |  | 0 |
| [`ConfigFileTimeToLiveUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileTimeToLiveUpdated.py) | `FileTimeToLiveUpdated`, `ConfigFileLifeCycleEvent` | config file time to live updated |  | 0 |
| [`ConfigFileUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileUpdated.py) | `FileUpdated`, `ConfigFileLifeCycleEvent` | config file updated |  | 0 |
| [`ConfigFileTimeToLiveResetted`](../../../classes/events/fileEvents/configFileEvents/configFileLifeCycleEvents/configFileTimeToLiveResetted.py) | `FileTimeToLiveResetted`, `ConfigFileTimeToLiveUpdated` | config file time to live resetted |  | 0 |

### configFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileMetadataEvent`](../../../classes/events/fileEvents/configFileEvents/configFileMetadataEvents/configFileMetadataEvent.py) | `FileMetadataEvent`, `ConfigFileEvent` | config file metadata event |  | 0 |
| [`ConfigFileRequiredKeysUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileMetadataEvents/configFileRequiredKeysUpdated.py) | `ConfigFileMetadataEvent` | config file required keys updated |  | 0 |
| [`ConfigFileDescriptionUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileMetadataEvents/configFileDescriptionUpdated.py) | `FileDescriptionUpdated`, `ConfigFileMetadataEvent` | config file description updated |  | 0 |
| [`ConfigFileExtraDataUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileMetadataEvents/configFileExtraDataUpdated.py) | `FileExtraDataUpdated`, `ConfigFileMetadataEvent` | config file extra data updated |  | 0 |
| [`ConfigFileIdentityUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileMetadataEvents/configFileIdentityUpdated.py) | `FileIdentityUpdated`, `ConfigFileMetadataEvent` | config file identity updated |  | 0 |
| [`ConfigFilePathUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileMetadataEvents/configFilePathUpdated.py) | `FilePathUpdated`, `ConfigFileMetadataEvent` | config file path updated |  | 0 |
| [`ConfigFileSourceNameUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileMetadataEvents/configFileSourceNameUpdated.py) | `FileSourceNameUpdated`, `ConfigFileMetadataEvent` | config file source name updated |  | 0 |

### configFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileOperationEvent`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileOperationEvent.py) | `FileOperationEvent`, `ConfigFileEvent` | config file operation event |  | 0 |

### configFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileManipulationEvent`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileManipulationEvents/configFileManipulationEvent.py) | `FileManipulationEvent`, `ConfigFileOperationEvent` | config file manipulation event |  | 0 |
| [`ConfigFileCopied`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileManipulationEvents/configFileCopied.py) | `FileCopied`, `ConfigFileManipulationEvent` | config file copied |  | 0 |
| [`ConfigFileDeleted`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileManipulationEvents/configFileDeleted.py) | `FileDeleted`, `ConfigFileManipulationEvent` | config file deleted |  | 0 |
| [`ConfigFileMoved`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileManipulationEvents/configFileMoved.py) | `FileMoved`, `ConfigFileManipulationEvent` | config file moved |  | 0 |
| [`ConfigFileRenamed`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileManipulationEvents/configFileRenamed.py) | `FileRenamed`, `ConfigFileManipulationEvent` | config file renamed |  | 0 |

### configFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileWriteEvent`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileWriteEvents/configFileWriteEvent.py) | `FileWriteEvent`, `ConfigFileOperationEvent` | config file write event |  | 0 |
| [`ConfigFileContentUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileWriteEvents/configFileContentUpdated.py) | `ConfigFileWriteEvent` | config file content updated |  | 0 |
| [`ConfigFileAppended`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileWriteEvents/configFileAppended.py) | `FileAppended`, `ConfigFileWriteEvent` | config file appended |  | 0 |
| [`ConfigFileWritten`](../../../classes/events/fileEvents/configFileEvents/configFileOperationEvents/configFileWriteEvents/configFileWritten.py) | `FileWritten`, `ConfigFileWriteEvent` | config file written |  | 0 |

Attributs ajoutés par `ConfigFileContentUpdated` :

- `modifiedKeys` : name of the keys of the root modified in the config, never their values (list(str))

### configFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileSerializationEvent`](../../../classes/events/fileEvents/configFileEvents/configFileSerializationEvents/configFileSerializationEvent.py) | `FileSerializationEvent`, `ConfigFileEvent` | config file serialization event |  | 0 |
| [`ConfigFileDeserialized`](../../../classes/events/fileEvents/configFileEvents/configFileSerializationEvents/configFileDeserialized.py) | `FileDeserialized`, `ConfigFileSerializationEvent` | config file deserialized |  | 0 |
| [`ConfigFileSerialized`](../../../classes/events/fileEvents/configFileEvents/configFileSerializationEvents/configFileSerialized.py) | `FileSerialized`, `ConfigFileSerializationEvent` | config file serialized |  | 0 |

### configFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileStateEvent`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileStateEvent.py) | `FileStateEvent`, `ConfigFileEvent` | config file state event |  | 0 |
| [`ConfigFileModificationDenied`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileModificationDenied.py) | `FileModificationDenied`, `ConfigFileStateEvent` | config file modification denied |  | 2 |
| [`ConfigFileStateChanged`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileStateChanged.py) | `FileStateChanged`, `ConfigFileStateEvent` | config file state changed |  | 0 |
| [`ConfigFileActivated`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileActivated.py) | `FileActivated`, `ConfigFileStateChanged` | config file activated |  | 0 |
| [`ConfigFileConformityChecked`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileConformityChecked.py) | `FileConformityChecked`, `ConfigFileStateChanged` | config file conformity checked |  | 0 |
| [`ConfigFileDisabled`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileDisabled.py) | `FileDisabled`, `ConfigFileStateChanged` | config file disabled |  | 0 |
| [`ConfigFileLocked`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileLocked.py) | `FileLocked`, `ConfigFileStateChanged` | config file locked |  | 0 |
| [`ConfigFilePriorityChanged`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFilePriorityChanged.py) | `FilePriorityChanged`, `ConfigFileStateChanged` | config file priority changed |  | 0 |
| [`ConfigFileUnlocked`](../../../classes/events/fileEvents/configFileEvents/configFileStateEvents/configFileUnlocked.py) | `FileUnlocked`, `ConfigFileStateChanged` | config file unlocked |  | 0 |

### configFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileStorageEvent`](../../../classes/events/fileEvents/configFileEvents/configFileStorageEvents/configFileStorageEvent.py) | `FileStorageEvent`, `ConfigFileEvent` | config file storage event |  | 0 |
| [`ConfigFileLoaded`](../../../classes/events/fileEvents/configFileEvents/configFileStorageEvents/configFileLoaded.py) | `FileLoaded`, `ConfigFileStorageEvent` | config file loaded |  | 0 |
| [`ConfigFileRegistered`](../../../classes/events/fileEvents/configFileEvents/configFileStorageEvents/configFileRegistered.py) | `FileRegistered`, `ConfigFileStorageEvent` | config file registered |  | 0 |
| [`ConfigFileSaved`](../../../classes/events/fileEvents/configFileEvents/configFileStorageEvents/configFileSaved.py) | `FileSaved`, `ConfigFileStorageEvent` | config file saved |  | 0 |
| [`ConfigFileUnregistered`](../../../classes/events/fileEvents/configFileEvents/configFileStorageEvents/configFileUnregistered.py) | `FileUnregistered`, `ConfigFileStorageEvent` | config file unregistered |  | 0 |

### configFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileTagsEvent`](../../../classes/events/fileEvents/configFileEvents/configFileTagsEvents/configFileTagsEvent.py) | `FileTagsEvent`, `ConfigFileEvent` | config file tags event |  | 0 |
| [`ConfigFileTagAdded`](../../../classes/events/fileEvents/configFileEvents/configFileTagsEvents/configFileTagAdded.py) | `FileTagAdded`, `ConfigFileTagsEvent` | config file tag added |  | 0 |
| [`ConfigFileTagRemoved`](../../../classes/events/fileEvents/configFileEvents/configFileTagsEvents/configFileTagRemoved.py) | `FileTagRemoved`, `ConfigFileTagsEvent` | config file tag removed |  | 0 |
| [`ConfigFileTagsUpdated`](../../../classes/events/fileEvents/configFileEvents/configFileTagsEvents/configFileTagsUpdated.py) | `FileTagsUpdated`, `ConfigFileTagsEvent` | config file tags updated |  | 0 |

## Erreurs

### configFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileError.py) | `ConfigFileEvent`, `FileError` | config file error |  | 0 |
| [`ConfigFileAttributeNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAttributeNotConform.py) | `FileAttributeNotConform`, `ConfigFileError` | config file attribute not conform | 422 | 2 |
| [`ConfigFileNotConform`](../../../classes/events/errors/fileErrors/configFileErrors/configFileNotConform.py) | `FileNotConform`, `ConfigFileError` | config file not conform | 422 | 3 |

### configFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileAccessError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileAccessError.py) | `FileAccessError`, `ConfigFileError` | config file access error | 403 | 2 |
| [`InvalidConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/invalidConfigFile.py) | `ConfigFileAccessError` | invalid config file | 422 | 2 |
| [`MissingConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/missingConfigFileKeys.py) | `ConfigFileAccessError` | missing config file keys | 422 | 2 |
| [`UnsupportedConfigFileFormat`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/unsupportedConfigFileFormat.py) | `ConfigFileAccessError` | unsupported config file format | 415 | 2 |
| [`ConfigFileAccessDenied`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileAccessDenied.py) | `FileAccessDenied`, `ConfigFileAccessError` | config file access denied | 403 | 3 |
| [`FailedCheckConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/failedCheckConfigFileChecksum.py) | `FailedCheckFileChecksum`, `ConfigFileAccessError` | failed check config file checksum | 500 | 2 |
| [`FailedComputeConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/failedComputeConfigFileChecksum.py) | `FailedComputeFileChecksum`, `ConfigFileAccessError` | failed compute config file checksum | 500 | 2 |
| [`FailedInspectConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/failedInspectConfigFile.py) | `FailedInspectFile`, `ConfigFileAccessError` | failed inspect config file | 500 | 2 |
| [`FailedReadConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/failedReadConfigFile.py) | `FailedReadFile`, `ConfigFileAccessError` | failed read config file | 500 | 2 |
| [`InvalidConfigFileChecksum`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/invalidConfigFileChecksum.py) | `InvalidFileChecksum`, `ConfigFileAccessError` | invalid config file checksum | 422 | 3 |

Attributs ajoutés par `MissingConfigFileKeys` :

- `missingKeys` : name of the required keys who are not in the config, never their values (list(str))

### configFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileInformationError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/configFileInformationError.py) | `FileInformationError`, `ConfigFileAccessError` | config file information | 500 | 2 |
| [`FailedCheckConfigFileCompleteness`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedCheckConfigFileCompleteness.py) | `ConfigFileInformationError` | failed check config file completeness | 500 | 2 |
| [`FailedCheckConfigFileValidity`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedCheckConfigFileValidity.py) | `ConfigFileInformationError` | failed check config file validity | 500 | 2 |
| [`FailedGetConfigFileFormat`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileFormat.py) | `ConfigFileInformationError` | failed get config file format | 500 | 2 |
| [`FailedGetConfigFileKeys`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileKeys.py) | `ConfigFileInformationError` | failed get config file keys | 500 | 2 |
| [`FailedCheckConfigFileExecutability`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedCheckConfigFileExecutability.py) | `FailedCheckFileExecutability`, `ConfigFileInformationError` | failed check config file executability | 500 | 2 |
| [`FailedCheckConfigFileExistence`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedCheckConfigFileExistence.py) | `FailedCheckFileExistence`, `ConfigFileInformationError` | failed check config file existence | 500 | 2 |
| [`FailedCheckConfigFileReadability`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedCheckConfigFileReadability.py) | `FailedCheckFileReadability`, `ConfigFileInformationError` | failed check config file readability | 500 | 2 |
| [`FailedCheckConfigFileSymlink`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedCheckConfigFileSymlink.py) | `FailedCheckFileSymlink`, `ConfigFileInformationError` | failed check config file symlink | 500 | 2 |
| [`FailedCheckConfigFileWritability`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedCheckConfigFileWritability.py) | `FailedCheckFileWritability`, `ConfigFileInformationError` | failed check config file writability | 500 | 2 |
| [`FailedGetConfigFileAccessDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileAccessDatetime.py) | `FailedGetFileAccessDatetime`, `ConfigFileInformationError` | failed get config file access datetime | 500 | 2 |
| [`FailedGetConfigFileBaseName`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileBaseName.py) | `FailedGetFileBaseName`, `ConfigFileInformationError` | failed get config file base name | 500 | 2 |
| [`FailedGetConfigFileCreationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileCreationDatetime.py) | `FailedGetFileCreationDatetime`, `ConfigFileInformationError` | failed get config file creation datetime | 500 | 2 |
| [`FailedGetConfigFileDirectory`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileDirectory.py) | `FailedGetFileDirectory`, `ConfigFileInformationError` | failed get config file directory | 500 | 2 |
| [`FailedGetConfigFileExtension`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileExtension.py) | `FailedGetFileExtension`, `ConfigFileInformationError` | failed get config file extension | 500 | 2 |
| [`FailedGetConfigFileModificationDatetime`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileModificationDatetime.py) | `FailedGetFileModificationDatetime`, `ConfigFileInformationError` | failed get config file modification datetime | 500 | 2 |
| [`FailedGetConfigFileName`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileName.py) | `FailedGetFileName`, `ConfigFileInformationError` | failed get config file name | 500 | 2 |
| [`FailedGetConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFilePath.py) | `FailedGetFilePath`, `ConfigFileInformationError` | failed get config file path | 500 | 2 |
| [`FailedGetConfigFilePermissions`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFilePermissions.py) | `FailedGetFilePermissions`, `ConfigFileInformationError` | failed get config file permissions | 500 | 2 |
| [`FailedGetConfigFileRealPath`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileRealPath.py) | `FailedGetFileRealPath`, `ConfigFileInformationError` | failed get config file real path | 500 | 2 |
| [`FailedGetConfigFileSize`](../../../classes/events/errors/fileErrors/configFileErrors/configFileAccessErrors/configFileInformationErrors/failedGetConfigFileSize.py) | `FailedGetFileSize`, `ConfigFileInformationError` | failed get config file size | 500 | 2 |

### configFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileComparisonError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileComparisonErrors/configFileComparisonError.py) | `FileComparisonError`, `ConfigFileError` | config file comparison error | 500 | 2 |
| [`FailedCheckConfigFileDiff`](../../../classes/events/errors/fileErrors/configFileErrors/configFileComparisonErrors/failedCheckConfigFileDiff.py) | `FailedCheckFileDiff`, `ConfigFileComparisonError` | failed check config file diff | 500 | 2 |
| [`FailedCheckConfigFileEquality`](../../../classes/events/errors/fileErrors/configFileErrors/configFileComparisonErrors/failedCheckConfigFileEquality.py) | `FailedCheckFileEquality`, `ConfigFileComparisonError` | failed check config file equality | 500 | 2 |
| [`IncompatibleConfigFileComparison`](../../../classes/events/errors/fileErrors/configFileErrors/configFileComparisonErrors/incompatibleConfigFileComparison.py) | `IncompatibleFileComparison`, `ConfigFileComparisonError` | incompatible config file comparison | 422 | 2 |

### configFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileLifeCycleError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/configFileLifeCycleError.py) | `FileLifeCycleError`, `ConfigFileError` | config file life cycle error | 500 | 2 |
| [`ConfigFileExpiredError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/configFileExpiredError.py) | `FileExpiredError`, `ConfigFileLifeCycleError` | config file expired error | 410 | 2 |
| [`FailedCloneConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/failedCloneConfigFile.py) | `FailedCloneFile`, `ConfigFileLifeCycleError` | failed clone config file | 500 | 2 |
| [`FailedCreateConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/failedCreateConfigFile.py) | `FailedCreateFile`, `ConfigFileLifeCycleError` | failed create config file | 500 | 2 |
| [`FailedInitializeConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/failedInitializeConfigFile.py) | `FailedInitializeFile`, `ConfigFileLifeCycleError` | failed initialize config file | 500 | 2 |
| [`FailedResetConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/failedResetConfigFileTimeToLive.py) | `FailedResetFileTimeToLive`, `ConfigFileLifeCycleError` | failed reset config file time to live | 500 | 2 |
| [`FailedUpdateConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/failedUpdateConfigFile.py) | `FailedUpdateFile`, `ConfigFileLifeCycleError` | failed update config file | 500 | 2 |
| [`FailedUpdateConfigFileTimeToLive`](../../../classes/events/errors/fileErrors/configFileErrors/configFileLifeCycleErrors/failedUpdateConfigFileTimeToLive.py) | `FailedUpdateFileTimeToLive`, `ConfigFileLifeCycleError` | failed update config file time to live | 500 | 2 |

### configFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileMetadataError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileMetadataErrors/configFileMetadataError.py) | `FileMetadataError`, `ConfigFileError` | config file metadata error | 500 | 2 |
| [`FailedUpdateConfigFileRequiredKeys`](../../../classes/events/errors/fileErrors/configFileErrors/configFileMetadataErrors/failedUpdateConfigFileRequiredKeys.py) | `ConfigFileMetadataError` | failed update config file required keys | 500 | 2 |
| [`FailedUpdateConfigFileDescription`](../../../classes/events/errors/fileErrors/configFileErrors/configFileMetadataErrors/failedUpdateConfigFileDescription.py) | `FailedUpdateFileDescription`, `ConfigFileMetadataError` | failed update config file description | 500 | 2 |
| [`FailedUpdateConfigFileExtraData`](../../../classes/events/errors/fileErrors/configFileErrors/configFileMetadataErrors/failedUpdateConfigFileExtraData.py) | `FailedUpdateFileExtraData`, `ConfigFileMetadataError` | failed update config file extra data | 500 | 2 |
| [`FailedUpdateConfigFileIdentity`](../../../classes/events/errors/fileErrors/configFileErrors/configFileMetadataErrors/failedUpdateConfigFileIdentity.py) | `FailedUpdateFileIdentity`, `ConfigFileMetadataError` | failed update config file identity | 500 | 2 |
| [`FailedUpdateConfigFilePath`](../../../classes/events/errors/fileErrors/configFileErrors/configFileMetadataErrors/failedUpdateConfigFilePath.py) | `FailedUpdateFilePath`, `ConfigFileMetadataError` | failed update config file path | 500 | 2 |
| [`FailedUpdateConfigFileSourceName`](../../../classes/events/errors/fileErrors/configFileErrors/configFileMetadataErrors/failedUpdateConfigFileSourceName.py) | `FailedUpdateFileSourceName`, `ConfigFileMetadataError` | failed update config file source name | 500 | 2 |

### configFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileOperationError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileOperationError.py) | `FileOperationError`, `ConfigFileError` | config file operation error |  | 0 |
| [`ConfigFileAlreadyExists`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileAlreadyExists.py) | `FileAlreadyExists`, `ConfigFileOperationError` | config file already exists | 409 | 2 |
| [`ConfigFileNotFound`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileNotFound.py) | `FileNotFound`, `ConfigFileOperationError` | config file not found | 404 | 2 |

### configFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileManipulationError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileManipulationErrors/configFileManipulationError.py) | `FileManipulationError`, `ConfigFileOperationError` | config file manipulation error | 500 | 2 |
| [`FailedCopyConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileManipulationErrors/failedCopyConfigFile.py) | `FailedCopyFile`, `ConfigFileManipulationError` | failed copy config file | 500 | 2 |
| [`FailedDeleteConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileManipulationErrors/failedDeleteConfigFile.py) | `FailedDeleteFile`, `ConfigFileManipulationError` | failed delete config file | 500 | 2 |
| [`FailedMoveConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileManipulationErrors/failedMoveConfigFile.py) | `FailedMoveFile`, `ConfigFileManipulationError` | failed move config file | 500 | 2 |
| [`FailedRenameConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileManipulationErrors/failedRenameConfigFile.py) | `FailedRenameFile`, `ConfigFileManipulationError` | failed rename config file | 500 | 2 |

### configFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileWriteError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileWriteErrors/configFileWriteError.py) | `FileWriteError`, `ConfigFileOperationError` | config file write error | 500 | 2 |
| [`FailedUpdateConfigFileContent`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileWriteErrors/failedUpdateConfigFileContent.py) | `ConfigFileWriteError` | failed update config file content | 500 | 2 |
| [`InvalidConfigFileData`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileWriteErrors/invalidConfigFileData.py) | `ConfigFileWriteError` | invalid config file data | 422 | 2 |
| [`FailedAppendConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileWriteErrors/failedAppendConfigFile.py) | `FailedAppendFile`, `ConfigFileWriteError` | failed append config file | 500 | 2 |
| [`FailedWriteConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileOperationErrors/configFileWriteErrors/failedWriteConfigFile.py) | `FailedWriteFile`, `ConfigFileWriteError` | failed write config file | 500 | 2 |

Attributs ajoutés par `FailedUpdateConfigFileContent` :

- `modifiedKeys` : name of the keys of the root whose modification failed, never their values (list(str))

### configFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileSerializationError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileSerializationErrors/configFileSerializationError.py) | `FileSerializationError`, `ConfigFileError` | config file serialization error | 500 | 2 |
| [`FailedDeserializeConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileSerializationErrors/failedDeserializeConfigFile.py) | `FailedDeserializeFile`, `ConfigFileSerializationError` | failed deserialize config file | 422 | 2 |
| [`FailedSerializeConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileSerializationErrors/failedSerializeConfigFile.py) | `FailedSerializeFile`, `ConfigFileSerializationError` | failed serialize config file | 500 | 2 |

### configFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileStateError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/configFileStateError.py) | `FileStateError`, `ConfigFileError` | config file state error |  | 0 |
| [`ConfigFileActiveError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/configFileActiveError.py) | `FileActiveError`, `ConfigFileStateError` | config file active error | 409 | 2 |
| [`ConfigFileInactiveError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/configFileInactiveError.py) | `FileInactiveError`, `ConfigFileStateError` | config file inactive error | 409 | 2 |
| [`ConfigFileLockedError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/configFileLockedError.py) | `FileLockedError`, `ConfigFileStateError` | config file locked error | 423 | 2 |
| [`ConfigFilePriorityError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/configFilePriorityError.py) | `FilePriorityError`, `ConfigFileStateError` | config file priority error | 403 | 2 |
| [`ConfigFileReadOnlyError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/configFileReadOnlyError.py) | `FileReadOnlyError`, `ConfigFileStateError` | config file read only error | 403 | 2 |
| [`ConfigFileUnlockedError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/configFileUnlockedError.py) | `FileUnlockedError`, `ConfigFileStateError` | config file unlocked error | 409 | 2 |
| [`FailedActivateConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/failedActivateConfigFile.py) | `FailedActivateFile`, `ConfigFileStateError` | failed activate config file | 500 | 2 |
| [`FailedChangeConfigFilePriority`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/failedChangeConfigFilePriority.py) | `FailedChangeFilePriority`, `ConfigFileStateError` | failed change config file priority | 500 | 2 |
| [`FailedChangeConfigFileState`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/failedChangeConfigFileState.py) | `FailedChangeFileState`, `ConfigFileStateError` | failed change config file state | 500 | 2 |
| [`FailedCheckConfigFileConformity`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/failedCheckConfigFileConformity.py) | `FailedCheckFileConformity`, `ConfigFileStateError` | failed check config file conformity | 500 | 2 |
| [`FailedDisableConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/failedDisableConfigFile.py) | `FailedDisableFile`, `ConfigFileStateError` | failed disable config file | 500 | 2 |
| [`FailedLockConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/failedLockConfigFile.py) | `FailedLockFile`, `ConfigFileStateError` | failed lock config file | 500 | 2 |
| [`FailedUnlockConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStateErrors/failedUnlockConfigFile.py) | `FailedUnlockFile`, `ConfigFileStateError` | failed unlock config file | 500 | 2 |

### configFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileStorageError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStorageErrors/configFileStorageError.py) | `FileStorageError`, `ConfigFileError` | config file storage error | 500 | 2 |
| [`FailedLoadConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStorageErrors/failedLoadConfigFile.py) | `FailedLoadFile`, `ConfigFileStorageError` | failed load config file | 500 | 2 |
| [`FailedRegisterConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStorageErrors/failedRegisterConfigFile.py) | `FailedRegisterFile`, `ConfigFileStorageError` | failed register config file | 500 | 2 |
| [`FailedSaveConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStorageErrors/failedSaveConfigFile.py) | `FailedSaveFile`, `ConfigFileStorageError` | failed save config file | 500 | 2 |
| [`FailedUnregisterConfigFile`](../../../classes/events/errors/fileErrors/configFileErrors/configFileStorageErrors/failedUnregisterConfigFile.py) | `FailedUnregisterFile`, `ConfigFileStorageError` | failed unregister config file | 500 | 2 |

### configFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ConfigFileTagsError`](../../../classes/events/errors/fileErrors/configFileErrors/configFileTagsErrors/configFileTagsError.py) | `FileTagsError`, `ConfigFileError` | config file tags error | 500 | 2 |
| [`FailedAddConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/configFileTagsErrors/failedAddConfigFileTag.py) | `FailedAddFileTag`, `ConfigFileTagsError` | failed add config file tag | 500 | 2 |
| [`FailedRemoveConfigFileTag`](../../../classes/events/errors/fileErrors/configFileErrors/configFileTagsErrors/failedRemoveConfigFileTag.py) | `FailedRemoveFileTag`, `ConfigFileTagsError` | failed remove config file tag | 500 | 2 |
| [`FailedUpdateConfigFileTags`](../../../classes/events/errors/fileErrors/configFileErrors/configFileTagsErrors/failedUpdateConfigFileTags.py) | `FailedUpdateFileTags`, `ConfigFileTagsError` | failed update config file tags | 500 | 2 |
