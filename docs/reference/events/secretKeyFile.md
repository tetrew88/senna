# Référence : events et erreurs, `secretKeyFile`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### secretKeyFileEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileEvent.py) | `FileEvent` | secret key file event |  | 0 |

Attributs ajoutés par `SecretKeyFileEvent` :

- `targetSecretKeyIsValid` : secretKeyIsValid of the target secret key file (bool)
- `targetSecretKeyFingerprint` : secretKeyFingerprint of the target secret key file (str("": no conform secret key))
- `targetSecretKeyFileIsProtected` : secretKeyFileIsProtected of the target secret key file (bool)

### secretKeyFileAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileAccessEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileAccessEvents/secretKeyFileAccessEvent.py) | `FileAccessEvent`, `SecretKeyFileEvent` | secret key file access event |  | 0 |
| [`SecretKeyFileChecksumVerified`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileAccessEvents/secretKeyFileChecksumVerified.py) | `FileChecksumVerified`, `SecretKeyFileAccessEvent` | secret key file checksum verified |  | 0 |
| [`SecretKeyFileInspected`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileAccessEvents/secretKeyFileInspected.py) | `FileInspected`, `SecretKeyFileAccessEvent` | secret key file inspected |  | 0 |
| [`SecretKeyFileRead`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileAccessEvents/secretKeyFileRead.py) | `FileRead`, `SecretKeyFileAccessEvent` | secret key file read |  | 0 |

### secretKeyFileComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileComparisonEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileComparisonEvents/secretKeyFileComparisonEvent.py) | `FileComparisonEvent`, `SecretKeyFileEvent` | secret key file comparison event |  | 0 |
| [`SecretKeyFileDiffChecked`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileComparisonEvents/secretKeyFileDiffChecked.py) | `FileDiffChecked`, `SecretKeyFileComparisonEvent` | secret key file diff checked |  | 0 |
| [`SecretKeyFileEqualityChecked`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileComparisonEvents/secretKeyFileEqualityChecked.py) | `FileEqualityChecked`, `SecretKeyFileComparisonEvent` | secret key file equality checked |  | 0 |

### secretKeyFileLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileLifeCycleEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileLifeCycleEvent.py) | `FileLifeCycleEvent`, `SecretKeyFileEvent` | secret key file life cycle event |  | 0 |
| [`SecretKeyFileCloned`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileCloned.py) | `FileCloned`, `SecretKeyFileLifeCycleEvent` | secret key file cloned |  | 0 |
| [`SecretKeyFileCreated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileCreated.py) | `FileCreated`, `SecretKeyFileLifeCycleEvent` | secret key file created |  | 0 |
| [`SecretKeyFileExpired`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileExpired.py) | `FileExpired`, `SecretKeyFileLifeCycleEvent` | secret key file expired |  | 0 |
| [`SecretKeyFileInitialized`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileInitialized.py) | `FileInitialized`, `SecretKeyFileLifeCycleEvent` | secret key file initialized |  | 0 |
| [`SecretKeyFileTimeToLiveUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileTimeToLiveUpdated.py) | `FileTimeToLiveUpdated`, `SecretKeyFileLifeCycleEvent` | secret key file time to live updated |  | 0 |
| [`SecretKeyFileUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileUpdated.py) | `FileUpdated`, `SecretKeyFileLifeCycleEvent` | secret key file updated |  | 0 |
| [`SecretKeyFileTimeToLiveResetted`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileLifeCycleEvents/secretKeyFileTimeToLiveResetted.py) | `FileTimeToLiveResetted`, `SecretKeyFileTimeToLiveUpdated` | secret key file time to live resetted |  | 0 |

### secretKeyFileMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileMetadataEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileMetadataEvents/secretKeyFileMetadataEvent.py) | `FileMetadataEvent`, `SecretKeyFileEvent` | secret key file metadata event |  | 0 |
| [`SecretKeyFileDescriptionUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileMetadataEvents/secretKeyFileDescriptionUpdated.py) | `FileDescriptionUpdated`, `SecretKeyFileMetadataEvent` | secret key file description updated |  | 0 |
| [`SecretKeyFileExtraDataUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileMetadataEvents/secretKeyFileExtraDataUpdated.py) | `FileExtraDataUpdated`, `SecretKeyFileMetadataEvent` | secret key file extra data updated |  | 0 |
| [`SecretKeyFileIdentityUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileMetadataEvents/secretKeyFileIdentityUpdated.py) | `FileIdentityUpdated`, `SecretKeyFileMetadataEvent` | secret key file identity updated |  | 0 |
| [`SecretKeyFilePathUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileMetadataEvents/secretKeyFilePathUpdated.py) | `FilePathUpdated`, `SecretKeyFileMetadataEvent` | secret key file path updated |  | 0 |
| [`SecretKeyFileSourceNameUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileMetadataEvents/secretKeyFileSourceNameUpdated.py) | `FileSourceNameUpdated`, `SecretKeyFileMetadataEvent` | secret key file source name updated |  | 0 |

### secretKeyFileOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileOperationEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileOperationEvent.py) | `FileOperationEvent`, `SecretKeyFileEvent` | secret key file operation event |  | 0 |
| [`SecretKeyFileProtected`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileProtected.py) | `SecretKeyFileOperationEvent` | secret key file protected |  | 0 |

### secretKeyFileManipulationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileManipulationEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileManipulationEvents/secretKeyFileManipulationEvent.py) | `FileManipulationEvent`, `SecretKeyFileOperationEvent` | secret key file manipulation event |  | 0 |
| [`SecretKeyFileCopied`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileManipulationEvents/secretKeyFileCopied.py) | `FileCopied`, `SecretKeyFileManipulationEvent` | secret key file copied |  | 0 |
| [`SecretKeyFileDeleted`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileManipulationEvents/secretKeyFileDeleted.py) | `FileDeleted`, `SecretKeyFileManipulationEvent` | secret key file deleted |  | 0 |
| [`SecretKeyFileMoved`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileManipulationEvents/secretKeyFileMoved.py) | `FileMoved`, `SecretKeyFileManipulationEvent` | secret key file moved |  | 0 |
| [`SecretKeyFileRenamed`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileManipulationEvents/secretKeyFileRenamed.py) | `FileRenamed`, `SecretKeyFileManipulationEvent` | secret key file renamed |  | 0 |

### secretKeyFileWriteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileWriteEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileWriteEvents/secretKeyFileWriteEvent.py) | `FileWriteEvent`, `SecretKeyFileOperationEvent` | secret key file write event |  | 0 |
| [`SecretKeyFileWritten`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileOperationEvents/secretKeyFileWriteEvents/secretKeyFileWritten.py) | `FileWritten`, `SecretKeyFileWriteEvent` | secret key file written |  | 0 |

### secretKeyFileSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileSerializationEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileSerializationEvents/secretKeyFileSerializationEvent.py) | `FileSerializationEvent`, `SecretKeyFileEvent` | secret key file serialization event |  | 0 |
| [`SecretKeyFileDeserialized`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileSerializationEvents/secretKeyFileDeserialized.py) | `FileDeserialized`, `SecretKeyFileSerializationEvent` | secret key file deserialized |  | 0 |
| [`SecretKeyFileSerialized`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileSerializationEvents/secretKeyFileSerialized.py) | `FileSerialized`, `SecretKeyFileSerializationEvent` | secret key file serialized |  | 0 |

### secretKeyFileStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileStateEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileStateEvent.py) | `FileStateEvent`, `SecretKeyFileEvent` | secret key file state event |  | 0 |
| [`SecretKeyFileModificationDenied`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileModificationDenied.py) | `FileModificationDenied`, `SecretKeyFileStateEvent` | secret key file modification denied |  | 2 |
| [`SecretKeyFileStateChanged`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileStateChanged.py) | `FileStateChanged`, `SecretKeyFileStateEvent` | secret key file state changed |  | 0 |
| [`SecretKeyFileActivated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileActivated.py) | `FileActivated`, `SecretKeyFileStateChanged` | secret key file activated |  | 0 |
| [`SecretKeyFileConformityChecked`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileConformityChecked.py) | `FileConformityChecked`, `SecretKeyFileStateChanged` | secret key file conformity checked |  | 0 |
| [`SecretKeyFileDisabled`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileDisabled.py) | `FileDisabled`, `SecretKeyFileStateChanged` | secret key file disabled |  | 0 |
| [`SecretKeyFileLocked`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileLocked.py) | `FileLocked`, `SecretKeyFileStateChanged` | secret key file locked |  | 0 |
| [`SecretKeyFilePriorityChanged`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFilePriorityChanged.py) | `FilePriorityChanged`, `SecretKeyFileStateChanged` | secret key file priority changed |  | 0 |
| [`SecretKeyFileUnlocked`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStateEvents/secretKeyFileUnlocked.py) | `FileUnlocked`, `SecretKeyFileStateChanged` | secret key file unlocked |  | 0 |

### secretKeyFileStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileStorageEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStorageEvents/secretKeyFileStorageEvent.py) | `FileStorageEvent`, `SecretKeyFileEvent` | secret key file storage event |  | 0 |
| [`SecretKeyFileLoaded`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStorageEvents/secretKeyFileLoaded.py) | `FileLoaded`, `SecretKeyFileStorageEvent` | secret key file loaded |  | 0 |
| [`SecretKeyFileRegistered`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStorageEvents/secretKeyFileRegistered.py) | `FileRegistered`, `SecretKeyFileStorageEvent` | secret key file registered |  | 0 |
| [`SecretKeyFileSaved`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStorageEvents/secretKeyFileSaved.py) | `FileSaved`, `SecretKeyFileStorageEvent` | secret key file saved |  | 0 |
| [`SecretKeyFileUnregistered`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileStorageEvents/secretKeyFileUnregistered.py) | `FileUnregistered`, `SecretKeyFileStorageEvent` | secret key file unregistered |  | 0 |

### secretKeyFileTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileTagsEvent`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileTagsEvents/secretKeyFileTagsEvent.py) | `FileTagsEvent`, `SecretKeyFileEvent` | secret key file tags event |  | 0 |
| [`SecretKeyFileTagAdded`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileTagsEvents/secretKeyFileTagAdded.py) | `FileTagAdded`, `SecretKeyFileTagsEvent` | secret key file tag added |  | 0 |
| [`SecretKeyFileTagRemoved`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileTagsEvents/secretKeyFileTagRemoved.py) | `FileTagRemoved`, `SecretKeyFileTagsEvent` | secret key file tag removed |  | 0 |
| [`SecretKeyFileTagsUpdated`](../../../classes/events/fileEvents/secretKeyFileEvents/secretKeyFileTagsEvents/secretKeyFileTagsUpdated.py) | `FileTagsUpdated`, `SecretKeyFileTagsEvent` | secret key file tags updated |  | 0 |

## Erreurs

### secretKeyFileErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileError.py) | `SecretKeyFileEvent`, `FileError` | secret key file error |  | 0 |
| [`SecretKeyFileAttributeNotConform`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAttributeNotConform.py) | `FileAttributeNotConform`, `SecretKeyFileError` | secret key file attribute not conform | 422 | 2 |
| [`SecretKeyFileNotConform`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileNotConform.py) | `FileNotConform`, `SecretKeyFileError` | secret key file not conform | 422 | 3 |

### secretKeyFileAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileAccessError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileAccessError.py) | `FileAccessError`, `SecretKeyFileError` | secret key file access error | 403 | 2 |
| [`InvalidSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/invalidSecretKeyFile.py) | `SecretKeyFileAccessError` | invalid secret key file | 422 | 2 |
| [`FailedCheckSecretKeyFileChecksum`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/failedCheckSecretKeyFileChecksum.py) | `FailedCheckFileChecksum`, `SecretKeyFileAccessError` | failed check secret key file checksum | 500 | 2 |
| [`FailedInspectSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/failedInspectSecretKeyFile.py) | `FailedInspectFile`, `SecretKeyFileAccessError` | failed inspect secret key file | 500 | 2 |
| [`FailedReadSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/failedReadSecretKeyFile.py) | `FailedReadFile`, `SecretKeyFileAccessError` | failed read secret key file | 500 | 2 |
| [`InvalidSecretKeyFileChecksum`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/invalidSecretKeyFileChecksum.py) | `InvalidFileChecksum`, `SecretKeyFileAccessError` | invalid secret key file checksum | 422 | 3 |
| [`SecretKeyFileAccessDenied`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileAccessDenied.py) | `FileAccessDenied`, `SecretKeyFileAccessError` | secret key file access denied | 403 | 3 |

### secretKeyFileInformationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileInformationError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/secretKeyFileInformationError.py) | `FileInformationError`, `SecretKeyFileAccessError` | secret key file information | 500 | 2 |
| [`FailedCheckSecretKeyFileProtection`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedCheckSecretKeyFileProtection.py) | `SecretKeyFileInformationError` | failed check secret key file protection | 500 | 2 |
| [`FailedCheckSecretKeyFileValidity`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedCheckSecretKeyFileValidity.py) | `SecretKeyFileInformationError` | failed check secret key file validity | 500 | 2 |
| [`FailedGetSecretKeyFileFingerprint`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileFingerprint.py) | `SecretKeyFileInformationError` | failed get secret key file fingerprint | 500 | 2 |
| [`FailedCheckSecretKeyFileExecutability`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedCheckSecretKeyFileExecutability.py) | `FailedCheckFileExecutability`, `SecretKeyFileInformationError` | failed check secret key file executability | 500 | 2 |
| [`FailedCheckSecretKeyFileExistence`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedCheckSecretKeyFileExistence.py) | `FailedCheckFileExistence`, `SecretKeyFileInformationError` | failed check secret key file existence | 500 | 2 |
| [`FailedCheckSecretKeyFileReadability`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedCheckSecretKeyFileReadability.py) | `FailedCheckFileReadability`, `SecretKeyFileInformationError` | failed check secret key file readability | 500 | 2 |
| [`FailedCheckSecretKeyFileSymlink`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedCheckSecretKeyFileSymlink.py) | `FailedCheckFileSymlink`, `SecretKeyFileInformationError` | failed check secret key file symlink | 500 | 2 |
| [`FailedCheckSecretKeyFileWritability`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedCheckSecretKeyFileWritability.py) | `FailedCheckFileWritability`, `SecretKeyFileInformationError` | failed check secret key file writability | 500 | 2 |
| [`FailedGetSecretKeyFileAccessDatetime`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileAccessDatetime.py) | `FailedGetFileAccessDatetime`, `SecretKeyFileInformationError` | failed get secret key file access datetime | 500 | 2 |
| [`FailedGetSecretKeyFileBaseName`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileBaseName.py) | `FailedGetFileBaseName`, `SecretKeyFileInformationError` | failed get secret key file base name | 500 | 2 |
| [`FailedGetSecretKeyFileCreationDatetime`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileCreationDatetime.py) | `FailedGetFileCreationDatetime`, `SecretKeyFileInformationError` | failed get secret key file creation datetime | 500 | 2 |
| [`FailedGetSecretKeyFileDirectory`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileDirectory.py) | `FailedGetFileDirectory`, `SecretKeyFileInformationError` | failed get secret key file directory | 500 | 2 |
| [`FailedGetSecretKeyFileExtension`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileExtension.py) | `FailedGetFileExtension`, `SecretKeyFileInformationError` | failed get secret key file extension | 500 | 2 |
| [`FailedGetSecretKeyFileModificationDatetime`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileModificationDatetime.py) | `FailedGetFileModificationDatetime`, `SecretKeyFileInformationError` | failed get secret key file modification datetime | 500 | 2 |
| [`FailedGetSecretKeyFileName`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileName.py) | `FailedGetFileName`, `SecretKeyFileInformationError` | failed get secret key file name | 500 | 2 |
| [`FailedGetSecretKeyFilePath`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFilePath.py) | `FailedGetFilePath`, `SecretKeyFileInformationError` | failed get secret key file path | 500 | 2 |
| [`FailedGetSecretKeyFilePermissions`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFilePermissions.py) | `FailedGetFilePermissions`, `SecretKeyFileInformationError` | failed get secret key file permissions | 500 | 2 |
| [`FailedGetSecretKeyFileRealPath`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileRealPath.py) | `FailedGetFileRealPath`, `SecretKeyFileInformationError` | failed get secret key file real path | 500 | 2 |
| [`FailedGetSecretKeyFileSize`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileAccessErrors/secretKeyFileInformationErrors/failedGetSecretKeyFileSize.py) | `FailedGetFileSize`, `SecretKeyFileInformationError` | failed get secret key file size | 500 | 2 |

### secretKeyFileComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileComparisonError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileComparisonErrors/secretKeyFileComparisonError.py) | `FileComparisonError`, `SecretKeyFileError` | secret key file comparison error | 500 | 2 |
| [`FailedCheckSecretKeyFileDiff`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileComparisonErrors/failedCheckSecretKeyFileDiff.py) | `FailedCheckFileDiff`, `SecretKeyFileComparisonError` | failed check secret key file diff | 500 | 2 |
| [`FailedCheckSecretKeyFileEquality`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileComparisonErrors/failedCheckSecretKeyFileEquality.py) | `FailedCheckFileEquality`, `SecretKeyFileComparisonError` | failed check secret key file equality | 500 | 2 |
| [`IncompatibleSecretKeyFileComparison`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileComparisonErrors/incompatibleSecretKeyFileComparison.py) | `IncompatibleFileComparison`, `SecretKeyFileComparisonError` | incompatible secret key file comparison | 422 | 2 |

### secretKeyFileLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileLifeCycleError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/secretKeyFileLifeCycleError.py) | `FileLifeCycleError`, `SecretKeyFileError` | secret key file life cycle error | 500 | 2 |
| [`FailedCloneSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/failedCloneSecretKeyFile.py) | `FailedCloneFile`, `SecretKeyFileLifeCycleError` | failed clone secret key file | 500 | 2 |
| [`FailedCreateSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/failedCreateSecretKeyFile.py) | `FailedCreateFile`, `SecretKeyFileLifeCycleError` | failed create secret key file | 500 | 2 |
| [`FailedInitializeSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/failedInitializeSecretKeyFile.py) | `FailedInitializeFile`, `SecretKeyFileLifeCycleError` | failed initialize secret key file | 500 | 2 |
| [`FailedResetSecretKeyFileTimeToLive`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/failedResetSecretKeyFileTimeToLive.py) | `FailedResetFileTimeToLive`, `SecretKeyFileLifeCycleError` | failed reset secret key file time to live | 500 | 2 |
| [`FailedUpdateSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/failedUpdateSecretKeyFile.py) | `FailedUpdateFile`, `SecretKeyFileLifeCycleError` | failed update secret key file | 500 | 2 |
| [`FailedUpdateSecretKeyFileTimeToLive`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/failedUpdateSecretKeyFileTimeToLive.py) | `FailedUpdateFileTimeToLive`, `SecretKeyFileLifeCycleError` | failed update secret key file time to live | 500 | 2 |
| [`SecretKeyFileExpiredError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileLifeCycleErrors/secretKeyFileExpiredError.py) | `FileExpiredError`, `SecretKeyFileLifeCycleError` | secret key file expired error | 410 | 2 |

### secretKeyFileMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileMetadataError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileMetadataErrors/secretKeyFileMetadataError.py) | `FileMetadataError`, `SecretKeyFileError` | secret key file metadata error | 500 | 2 |
| [`FailedUpdateSecretKeyFileDescription`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileMetadataErrors/failedUpdateSecretKeyFileDescription.py) | `FailedUpdateFileDescription`, `SecretKeyFileMetadataError` | failed update secret key file description | 500 | 2 |
| [`FailedUpdateSecretKeyFileExtraData`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileMetadataErrors/failedUpdateSecretKeyFileExtraData.py) | `FailedUpdateFileExtraData`, `SecretKeyFileMetadataError` | failed update secret key file extra data | 500 | 2 |
| [`FailedUpdateSecretKeyFileIdentity`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileMetadataErrors/failedUpdateSecretKeyFileIdentity.py) | `FailedUpdateFileIdentity`, `SecretKeyFileMetadataError` | failed update secret key file identity | 500 | 2 |
| [`FailedUpdateSecretKeyFilePath`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileMetadataErrors/failedUpdateSecretKeyFilePath.py) | `FailedUpdateFilePath`, `SecretKeyFileMetadataError` | failed update secret key file path | 500 | 2 |
| [`FailedUpdateSecretKeyFileSourceName`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileMetadataErrors/failedUpdateSecretKeyFileSourceName.py) | `FailedUpdateFileSourceName`, `SecretKeyFileMetadataError` | failed update secret key file source name | 500 | 2 |

### secretKeyFileOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileOperationError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileOperationError.py) | `FileOperationError`, `SecretKeyFileError` | secret key file operation error |  | 0 |
| [`FailedProtectSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/failedProtectSecretKeyFile.py) | `SecretKeyFileOperationError` | failed protect secret key file | 500 | 2 |
| [`SecretKeyFileNotProtected`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileNotProtected.py) | `SecretKeyFileOperationError` | secret key file not protected | 422 | 2 |
| [`SecretKeyFileAlreadyExists`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileAlreadyExists.py) | `FileAlreadyExists`, `SecretKeyFileOperationError` | secret key file already exists | 409 | 2 |
| [`SecretKeyFileNotFound`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileNotFound.py) | `FileNotFound`, `SecretKeyFileOperationError` | secret key file not found | 404 | 2 |

### secretKeyFileManipulationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileManipulationError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileManipulationErrors/secretKeyFileManipulationError.py) | `FileManipulationError`, `SecretKeyFileOperationError` | secret key file manipulation error | 500 | 2 |
| [`FailedCopySecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileManipulationErrors/failedCopySecretKeyFile.py) | `FailedCopyFile`, `SecretKeyFileManipulationError` | failed copy secret key file | 500 | 2 |
| [`FailedDeleteSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileManipulationErrors/failedDeleteSecretKeyFile.py) | `FailedDeleteFile`, `SecretKeyFileManipulationError` | failed delete secret key file | 500 | 2 |
| [`FailedMoveSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileManipulationErrors/failedMoveSecretKeyFile.py) | `FailedMoveFile`, `SecretKeyFileManipulationError` | failed move secret key file | 500 | 2 |
| [`FailedRenameSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileManipulationErrors/failedRenameSecretKeyFile.py) | `FailedRenameFile`, `SecretKeyFileManipulationError` | failed rename secret key file | 500 | 2 |

### secretKeyFileWriteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileWriteError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileWriteErrors/secretKeyFileWriteError.py) | `FileWriteError`, `SecretKeyFileOperationError` | secret key file write error | 500 | 2 |
| [`InvalidSecretKeyFileData`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileWriteErrors/invalidSecretKeyFileData.py) | `SecretKeyFileWriteError` | invalid secret key file data | 422 | 2 |
| [`FailedWriteSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileOperationErrors/secretKeyFileWriteErrors/failedWriteSecretKeyFile.py) | `FailedWriteFile`, `SecretKeyFileWriteError` | failed write secret key file | 500 | 2 |

### secretKeyFileSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileSerializationError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileSerializationErrors/secretKeyFileSerializationError.py) | `FileSerializationError`, `SecretKeyFileError` | secret key file serialization error | 500 | 2 |
| [`FailedDeserializeSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileSerializationErrors/failedDeserializeSecretKeyFile.py) | `FailedDeserializeFile`, `SecretKeyFileSerializationError` | failed deserialize secret key file | 422 | 2 |
| [`FailedSerializeSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileSerializationErrors/failedSerializeSecretKeyFile.py) | `FailedSerializeFile`, `SecretKeyFileSerializationError` | failed serialize secret key file | 500 | 2 |

### secretKeyFileStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileStateError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/secretKeyFileStateError.py) | `FileStateError`, `SecretKeyFileError` | secret key file state error |  | 0 |
| [`FailedActivateSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/failedActivateSecretKeyFile.py) | `FailedActivateFile`, `SecretKeyFileStateError` | failed activate secret key file | 500 | 2 |
| [`FailedChangeSecretKeyFilePriority`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/failedChangeSecretKeyFilePriority.py) | `FailedChangeFilePriority`, `SecretKeyFileStateError` | failed change secret key file priority | 500 | 2 |
| [`FailedChangeSecretKeyFileState`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/failedChangeSecretKeyFileState.py) | `FailedChangeFileState`, `SecretKeyFileStateError` | failed change secret key file state | 500 | 2 |
| [`FailedCheckSecretKeyFileConformity`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/failedCheckSecretKeyFileConformity.py) | `FailedCheckFileConformity`, `SecretKeyFileStateError` | failed check secret key file conformity | 500 | 2 |
| [`FailedDisableSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/failedDisableSecretKeyFile.py) | `FailedDisableFile`, `SecretKeyFileStateError` | failed disable secret key file | 500 | 2 |
| [`FailedLockSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/failedLockSecretKeyFile.py) | `FailedLockFile`, `SecretKeyFileStateError` | failed lock secret key file | 500 | 2 |
| [`FailedUnlockSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/failedUnlockSecretKeyFile.py) | `FailedUnlockFile`, `SecretKeyFileStateError` | failed unlock secret key file | 500 | 2 |
| [`SecretKeyFileActiveError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/secretKeyFileActiveError.py) | `FileActiveError`, `SecretKeyFileStateError` | secret key file active error | 409 | 2 |
| [`SecretKeyFileInactiveError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/secretKeyFileInactiveError.py) | `FileInactiveError`, `SecretKeyFileStateError` | secret key file inactive error | 409 | 2 |
| [`SecretKeyFileLockedError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/secretKeyFileLockedError.py) | `FileLockedError`, `SecretKeyFileStateError` | secret key file locked error | 423 | 2 |
| [`SecretKeyFilePriorityError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/secretKeyFilePriorityError.py) | `FilePriorityError`, `SecretKeyFileStateError` | secret key file priority error | 403 | 2 |
| [`SecretKeyFileReadOnlyError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/secretKeyFileReadOnlyError.py) | `FileReadOnlyError`, `SecretKeyFileStateError` | secret key file read only error | 403 | 2 |
| [`SecretKeyFileUnlockedError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStateErrors/secretKeyFileUnlockedError.py) | `FileUnlockedError`, `SecretKeyFileStateError` | secret key file unlocked error | 409 | 2 |

### secretKeyFileStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileStorageError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStorageErrors/secretKeyFileStorageError.py) | `FileStorageError`, `SecretKeyFileError` | secret key file storage error | 500 | 2 |
| [`FailedLoadSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStorageErrors/failedLoadSecretKeyFile.py) | `FailedLoadFile`, `SecretKeyFileStorageError` | failed load secret key file | 500 | 2 |
| [`FailedRegisterSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStorageErrors/failedRegisterSecretKeyFile.py) | `FailedRegisterFile`, `SecretKeyFileStorageError` | failed register secret key file | 500 | 2 |
| [`FailedSaveSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStorageErrors/failedSaveSecretKeyFile.py) | `FailedSaveFile`, `SecretKeyFileStorageError` | failed save secret key file | 500 | 2 |
| [`FailedUnregisterSecretKeyFile`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileStorageErrors/failedUnregisterSecretKeyFile.py) | `FailedUnregisterFile`, `SecretKeyFileStorageError` | failed unregister secret key file | 500 | 2 |

### secretKeyFileTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SecretKeyFileTagsError`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileTagsErrors/secretKeyFileTagsError.py) | `FileTagsError`, `SecretKeyFileError` | secret key file tags error | 500 | 2 |
| [`FailedAddSecretKeyFileTag`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileTagsErrors/failedAddSecretKeyFileTag.py) | `FailedAddFileTag`, `SecretKeyFileTagsError` | failed add secret key file tag | 500 | 2 |
| [`FailedRemoveSecretKeyFileTag`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileTagsErrors/failedRemoveSecretKeyFileTag.py) | `FailedRemoveFileTag`, `SecretKeyFileTagsError` | failed remove secret key file tag | 500 | 2 |
| [`FailedUpdateSecretKeyFileTags`](../../../classes/events/errors/fileErrors/secretKeyFileErrors/secretKeyFileTagsErrors/failedUpdateSecretKeyFileTags.py) | `FailedUpdateFileTags`, `SecretKeyFileTagsError` | failed update secret key file tags | 500 | 2 |
