# Référence : events et erreurs, `systemStockage`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### systemStockageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageEvent.py) | `SystemComponentEvent`, `FolderEvent` | system stockage event |  | 0 |

Attributs ajoutés par `SystemStockageEvent` :

- `targetStockageTotalMemory` : stockageTotalMemory of the target system stockage, in bytes (-1: unknown) (int)
- `targetStockageAvailableMemory` : stockageAvailableMemory of the target system stockage, in bytes (-1: unknown) (int)
- `targetStockageUsagePercentage` : stockageUsagePercentage of the target system stockage (-1.0: unknown) (float)

### systemStockageAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageAccessEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageAccessEvents/systemStockageAccessEvent.py) | `SystemComponentAccessEvent`, `FolderAccessEvent`, `SystemStockageEvent` | system stockage access event |  | 0 |
| [`SystemStockageChecksumVerified`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageAccessEvents/systemStockageChecksumVerified.py) | `SystemComponentChecksumVerified`, `FolderChecksumVerified`, `SystemStockageAccessEvent` | system stockage checksum verified |  | 0 |
| [`SystemStockageInspected`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageAccessEvents/systemStockageInspected.py) | `SystemComponentInspected`, `FolderInspected`, `SystemStockageAccessEvent` | system stockage inspected |  | 0 |

### systemStockageComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageComparisonEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageComparisonEvents/systemStockageComparisonEvent.py) | `SystemComponentComparisonEvent`, `FolderComparisonEvent`, `SystemStockageEvent` | system stockage comparison event |  | 0 |
| [`SystemStockageDiffChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageComparisonEvents/systemStockageDiffChecked.py) | `SystemComponentDiffChecked`, `FolderDiffChecked`, `SystemStockageComparisonEvent` | system stockage diff checked |  | 0 |
| [`SystemStockageEqualityChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageComparisonEvents/systemStockageEqualityChecked.py) | `SystemComponentEqualityChecked`, `FolderEqualityChecked`, `SystemStockageComparisonEvent` | system stockage equality checked |  | 0 |

### systemStockageLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageLifeCycleEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageLifeCycleEvent.py) | `SystemComponentLifeCycleEvent`, `FolderLifeCycleEvent`, `SystemStockageEvent` | system stockage life cycle event |  | 0 |
| [`SystemStockageRefreshed`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageRefreshed.py) | `SystemComponentRefreshed`, `SystemStockageLifeCycleEvent` | system stockage refreshed |  | 0 |
| [`SystemStockageCloned`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageCloned.py) | `SystemComponentCloned`, `FolderCloned`, `SystemStockageLifeCycleEvent` | system stockage cloned |  | 0 |
| [`SystemStockageCreated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageCreated.py) | `SystemComponentCreated`, `FolderCreated`, `SystemStockageLifeCycleEvent` | system stockage created |  | 0 |
| [`SystemStockageExpired`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageExpired.py) | `SystemComponentExpired`, `FolderExpired`, `SystemStockageLifeCycleEvent` | system stockage expired |  | 0 |
| [`SystemStockageInitialized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageInitialized.py) | `SystemComponentInitialized`, `FolderInitialized`, `SystemStockageLifeCycleEvent` | system stockage initialized |  | 0 |
| [`SystemStockageTimeToLiveUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageTimeToLiveUpdated.py) | `SystemComponentTimeToLiveUpdated`, `FolderTimeToLiveUpdated`, `SystemStockageLifeCycleEvent` | system stockage time to live updated |  | 0 |
| [`SystemStockageUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageUpdated.py) | `SystemComponentUpdated`, `FolderUpdated`, `SystemStockageLifeCycleEvent` | system stockage updated |  | 0 |
| [`SystemStockageTimeToLiveResetted`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageLifeCycleEvents/systemStockageTimeToLiveResetted.py) | `SystemComponentTimeToLiveResetted`, `FolderTimeToLiveResetted`, `SystemStockageTimeToLiveUpdated` | system stockage time to live resetted |  | 0 |

### systemStockageMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageMetadataEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageMetadataEvents/systemStockageMetadataEvent.py) | `SystemComponentMetadataEvent`, `FolderMetadataEvent`, `SystemStockageEvent` | system stockage metadata event |  | 0 |
| [`SystemStockageDescriptionUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageMetadataEvents/systemStockageDescriptionUpdated.py) | `SystemComponentDescriptionUpdated`, `FolderDescriptionUpdated`, `SystemStockageMetadataEvent` | system stockage description updated |  | 0 |
| [`SystemStockageExtraDataUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageMetadataEvents/systemStockageExtraDataUpdated.py) | `SystemComponentExtraDataUpdated`, `FolderExtraDataUpdated`, `SystemStockageMetadataEvent` | system stockage extra data updated |  | 0 |
| [`SystemStockageIdentityUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageMetadataEvents/systemStockageIdentityUpdated.py) | `SystemComponentIdentityUpdated`, `FolderIdentityUpdated`, `SystemStockageMetadataEvent` | system stockage identity updated |  | 0 |
| [`SystemStockageSourceNameUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageMetadataEvents/systemStockageSourceNameUpdated.py) | `SystemComponentSourceNameUpdated`, `FolderSourceNameUpdated`, `SystemStockageMetadataEvent` | system stockage source name updated |  | 0 |

### systemStockageSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageSerializationEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageSerializationEvents/systemStockageSerializationEvent.py) | `SystemComponentSerializationEvent`, `FolderSerializationEvent`, `SystemStockageEvent` | system stockage serialization event |  | 0 |
| [`SystemStockageDeserialized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageSerializationEvents/systemStockageDeserialized.py) | `SystemComponentDeserialized`, `FolderDeserialized`, `SystemStockageSerializationEvent` | system stockage deserialized |  | 0 |
| [`SystemStockageSerialized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageSerializationEvents/systemStockageSerialized.py) | `SystemComponentSerialized`, `FolderSerialized`, `SystemStockageSerializationEvent` | system stockage serialized |  | 0 |

### systemStockageStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageStateEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageStateEvent.py) | `SystemComponentStateEvent`, `FolderStateEvent`, `SystemStockageEvent` | system stockage state event |  | 0 |
| [`SystemStockageAlmostFull`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageAlmostFull.py) | `SystemStockageStateEvent` | system stockage almost full |  | 2 |
| [`SystemStockageUsageNormalized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageUsageNormalized.py) | `SystemStockageStateEvent` | system stockage usage normalized |  | 0 |
| [`SystemStockageModificationDenied`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageModificationDenied.py) | `SystemComponentModificationDenied`, `FolderModificationDenied`, `SystemStockageStateEvent` | system stockage modification denied |  | 2 |
| [`SystemStockageStateChanged`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageStateChanged.py) | `SystemComponentStateChanged`, `FolderStateChanged`, `SystemStockageStateEvent` | system stockage state changed |  | 0 |
| [`SystemStockageActivated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageActivated.py) | `SystemComponentActivated`, `FolderActivated`, `SystemStockageStateChanged` | system stockage activated |  | 0 |
| [`SystemStockageConformityChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageConformityChecked.py) | `SystemComponentConformityChecked`, `FolderConformityChecked`, `SystemStockageStateChanged` | system stockage conformity checked |  | 0 |
| [`SystemStockageDisabled`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageDisabled.py) | `SystemComponentDisabled`, `FolderDisabled`, `SystemStockageStateChanged` | system stockage disabled |  | 0 |
| [`SystemStockageLocked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageLocked.py) | `SystemComponentLocked`, `FolderLocked`, `SystemStockageStateChanged` | system stockage locked |  | 0 |
| [`SystemStockagePriorityChanged`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockagePriorityChanged.py) | `SystemComponentPriorityChanged`, `FolderPriorityChanged`, `SystemStockageStateChanged` | system stockage priority changed |  | 0 |
| [`SystemStockageUnlocked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStateEvents/systemStockageUnlocked.py) | `SystemComponentUnlocked`, `FolderUnlocked`, `SystemStockageStateChanged` | system stockage unlocked |  | 0 |

### systemStockageStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageStorageEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStorageEvents/systemStockageStorageEvent.py) | `SystemComponentStorageEvent`, `FolderStorageEvent`, `SystemStockageEvent` | system stockage storage event |  | 0 |
| [`SystemStockageLoaded`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStorageEvents/systemStockageLoaded.py) | `SystemComponentLoaded`, `FolderLoaded`, `SystemStockageStorageEvent` | system stockage loaded |  | 0 |
| [`SystemStockageRegistered`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStorageEvents/systemStockageRegistered.py) | `SystemComponentRegistered`, `FolderRegistered`, `SystemStockageStorageEvent` | system stockage registered |  | 0 |
| [`SystemStockageSaved`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStorageEvents/systemStockageSaved.py) | `SystemComponentSaved`, `FolderSaved`, `SystemStockageStorageEvent` | system stockage saved |  | 0 |
| [`SystemStockageUnregistered`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageStorageEvents/systemStockageUnregistered.py) | `SystemComponentUnregistered`, `FolderUnregistered`, `SystemStockageStorageEvent` | system stockage unregistered |  | 0 |

### systemStockageTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageTagsEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageTagsEvents/systemStockageTagsEvent.py) | `SystemComponentTagsEvent`, `FolderTagsEvent`, `SystemStockageEvent` | system stockage tags event |  | 0 |
| [`SystemStockageTagAdded`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageTagsEvents/systemStockageTagAdded.py) | `SystemComponentTagAdded`, `FolderTagAdded`, `SystemStockageTagsEvent` | system stockage tag added |  | 0 |
| [`SystemStockageTagRemoved`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageTagsEvents/systemStockageTagRemoved.py) | `SystemComponentTagRemoved`, `FolderTagRemoved`, `SystemStockageTagsEvent` | system stockage tag removed |  | 0 |
| [`SystemStockageTagsUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/systemStockageTagsEvents/systemStockageTagsUpdated.py) | `SystemComponentTagsUpdated`, `FolderTagsUpdated`, `SystemStockageTagsEvent` | system stockage tags updated |  | 0 |

## Erreurs

### systemStockageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageError.py) | `SystemStockageEvent`, `SystemComponentError`, `FolderError` | system stockage error |  | 0 |
| [`SystemStockageAttributeNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAttributeNotConform.py) | `SystemComponentAttributeNotConform`, `FolderAttributeNotConform`, `SystemStockageError` | system stockage attribute not conform | 422 | 2 |
| [`SystemStockageNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageNotConform.py) | `SystemComponentNotConform`, `FolderNotConform`, `SystemStockageError` | system stockage not conform | 422 | 3 |

### systemStockageAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageAccessError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAccessErrors/systemStockageAccessError.py) | `SystemComponentAccessError`, `FolderAccessError`, `SystemStockageError` | system stockage access error | 403 | 2 |
| [`SystemStockageNotFound`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAccessErrors/systemStockageNotFound.py) | `SystemStockageAccessError` | system stockage not found | 404 | 3 |
| [`FailedGetSystemStockageInformations`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAccessErrors/failedGetSystemStockageInformations.py) | `FailedGetSystemComponentInformations`, `SystemStockageAccessError` | failed get system stockage informations | 500 | 2 |
| [`FailedCheckSystemStockageChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAccessErrors/failedCheckSystemStockageChecksum.py) | `FailedCheckSystemComponentChecksum`, `FailedCheckFolderChecksum`, `SystemStockageAccessError` | failed check system stockage checksum | 500 | 2 |
| [`FailedInspectSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAccessErrors/failedInspectSystemStockage.py) | `FailedInspectSystemComponent`, `FailedInspectFolder`, `SystemStockageAccessError` | failed inspect system stockage | 500 | 2 |
| [`InvalidSystemStockageChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAccessErrors/invalidSystemStockageChecksum.py) | `InvalidSystemComponentChecksum`, `InvalidFolderChecksum`, `SystemStockageAccessError` | invalid system stockage checksum | 422 | 3 |
| [`SystemStockageAccessDenied`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageAccessErrors/systemStockageAccessDenied.py) | `SystemComponentAccessDenied`, `FolderAccessDenied`, `SystemStockageAccessError` | system stockage access denied | 403 | 3 |

### systemStockageComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageComparisonError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageComparisonErrors/systemStockageComparisonError.py) | `SystemComponentComparisonError`, `FolderComparisonError`, `SystemStockageError` | system stockage comparison error | 500 | 2 |
| [`FailedCheckSystemStockageDiff`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageComparisonErrors/failedCheckSystemStockageDiff.py) | `FailedCheckSystemComponentDiff`, `FailedCheckFolderDiff`, `SystemStockageComparisonError` | failed check system stockage diff | 500 | 2 |
| [`FailedCheckSystemStockageEquality`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageComparisonErrors/failedCheckSystemStockageEquality.py) | `FailedCheckSystemComponentEquality`, `FailedCheckFolderEquality`, `SystemStockageComparisonError` | failed check system stockage equality | 500 | 2 |
| [`IncompatibleSystemStockageComparison`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageComparisonErrors/incompatibleSystemStockageComparison.py) | `IncompatibleSystemComponentComparison`, `IncompatibleFolderComparison`, `SystemStockageComparisonError` | incompatible system stockage comparison | 422 | 2 |

### systemStockageLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageLifeCycleError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/systemStockageLifeCycleError.py) | `SystemComponentLifeCycleError`, `FolderLifeCycleError`, `SystemStockageError` | system stockage life cycle error | 500 | 2 |
| [`FailedRefreshSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/failedRefreshSystemStockage.py) | `FailedRefreshSystemComponent`, `SystemStockageLifeCycleError` | failed refresh system stockage | 500 | 2 |
| [`FailedCloneSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/failedCloneSystemStockage.py) | `FailedCloneSystemComponent`, `FailedCloneFolder`, `SystemStockageLifeCycleError` | failed clone system stockage | 500 | 2 |
| [`FailedCreateSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/failedCreateSystemStockage.py) | `FailedCreateSystemComponent`, `FailedCreateFolder`, `SystemStockageLifeCycleError` | failed create system stockage | 500 | 2 |
| [`FailedInitializeSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/failedInitializeSystemStockage.py) | `FailedInitializeSystemComponent`, `FailedInitializeFolder`, `SystemStockageLifeCycleError` | failed initialize system stockage | 500 | 2 |
| [`FailedResetSystemStockageTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/failedResetSystemStockageTimeToLive.py) | `FailedResetSystemComponentTimeToLive`, `FailedResetFolderTimeToLive`, `SystemStockageLifeCycleError` | failed reset system stockage time to live | 500 | 2 |
| [`FailedUpdateSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/failedUpdateSystemStockage.py) | `FailedUpdateSystemComponent`, `FailedUpdateFolder`, `SystemStockageLifeCycleError` | failed update system stockage | 500 | 2 |
| [`FailedUpdateSystemStockageTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/failedUpdateSystemStockageTimeToLive.py) | `FailedUpdateSystemComponentTimeToLive`, `FailedUpdateFolderTimeToLive`, `SystemStockageLifeCycleError` | failed update system stockage time to live | 500 | 2 |
| [`SystemStockageExpiredError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageLifeCycleErrors/systemStockageExpiredError.py) | `SystemComponentExpiredError`, `FolderExpiredError`, `SystemStockageLifeCycleError` | system stockage expired error | 410 | 2 |

### systemStockageMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageMetadataError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageMetadataErrors/systemStockageMetadataError.py) | `SystemComponentMetadataError`, `FolderMetadataError`, `SystemStockageError` | system stockage metadata error | 500 | 2 |
| [`FailedUpdateSystemStockageDescription`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageMetadataErrors/failedUpdateSystemStockageDescription.py) | `FailedUpdateSystemComponentDescription`, `FailedUpdateFolderDescription`, `SystemStockageMetadataError` | failed update system stockage description | 500 | 2 |
| [`FailedUpdateSystemStockageExtraData`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageMetadataErrors/failedUpdateSystemStockageExtraData.py) | `FailedUpdateSystemComponentExtraData`, `FailedUpdateFolderExtraData`, `SystemStockageMetadataError` | failed update system stockage extra data | 500 | 2 |
| [`FailedUpdateSystemStockageIdentity`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageMetadataErrors/failedUpdateSystemStockageIdentity.py) | `FailedUpdateSystemComponentIdentity`, `FailedUpdateFolderIdentity`, `SystemStockageMetadataError` | failed update system stockage identity | 500 | 2 |
| [`FailedUpdateSystemStockageSourceName`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageMetadataErrors/failedUpdateSystemStockageSourceName.py) | `FailedUpdateSystemComponentSourceName`, `FailedUpdateFolderSourceName`, `SystemStockageMetadataError` | failed update system stockage source name | 500 | 2 |

### systemStockageSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageSerializationError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageSerializationErrors/systemStockageSerializationError.py) | `SystemComponentSerializationError`, `FolderSerializationError`, `SystemStockageError` | system stockage serialization error | 500 | 2 |
| [`FailedDeserializeSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageSerializationErrors/failedDeserializeSystemStockage.py) | `FailedDeserializeSystemComponent`, `FailedDeserializeFolder`, `SystemStockageSerializationError` | failed deserialize system stockage | 422 | 2 |
| [`FailedSerializeSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageSerializationErrors/failedSerializeSystemStockage.py) | `FailedSerializeSystemComponent`, `FailedSerializeFolder`, `SystemStockageSerializationError` | failed serialize system stockage | 500 | 2 |

### systemStockageStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageStateError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockageStateError.py) | `SystemComponentStateError`, `FolderStateError`, `SystemStockageError` | system stockage state error |  | 0 |
| [`SystemStockageFullError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockageFullError.py) | `SystemStockageStateError` | system stockage full error | 507 | 2 |
| [`FailedActivateSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/failedActivateSystemStockage.py) | `FailedActivateSystemComponent`, `FailedActivateFolder`, `SystemStockageStateError` | failed activate system stockage | 500 | 2 |
| [`FailedChangeSystemStockagePriority`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/failedChangeSystemStockagePriority.py) | `FailedChangeSystemComponentPriority`, `FailedChangeFolderPriority`, `SystemStockageStateError` | failed change system stockage priority | 500 | 2 |
| [`FailedChangeSystemStockageState`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/failedChangeSystemStockageState.py) | `FailedChangeSystemComponentState`, `FailedChangeFolderState`, `SystemStockageStateError` | failed change system stockage state | 500 | 2 |
| [`FailedCheckSystemStockageConformity`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/failedCheckSystemStockageConformity.py) | `FailedCheckSystemComponentConformity`, `FailedCheckFolderConformity`, `SystemStockageStateError` | failed check system stockage conformity | 500 | 2 |
| [`FailedDisableSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/failedDisableSystemStockage.py) | `FailedDisableSystemComponent`, `FailedDisableFolder`, `SystemStockageStateError` | failed disable system stockage | 500 | 2 |
| [`FailedLockSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/failedLockSystemStockage.py) | `FailedLockSystemComponent`, `FailedLockFolder`, `SystemStockageStateError` | failed lock system stockage | 500 | 2 |
| [`FailedUnlockSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/failedUnlockSystemStockage.py) | `FailedUnlockSystemComponent`, `FailedUnlockFolder`, `SystemStockageStateError` | failed unlock system stockage | 500 | 2 |
| [`SystemStockageActiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockageActiveError.py) | `SystemComponentActiveError`, `FolderActiveError`, `SystemStockageStateError` | system stockage active error | 409 | 2 |
| [`SystemStockageInactiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockageInactiveError.py) | `SystemComponentInactiveError`, `FolderInactiveError`, `SystemStockageStateError` | system stockage inactive error | 409 | 2 |
| [`SystemStockageLockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockageLockedError.py) | `SystemComponentLockedError`, `FolderLockedError`, `SystemStockageStateError` | system stockage locked error | 423 | 2 |
| [`SystemStockagePriorityError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockagePriorityError.py) | `SystemComponentPriorityError`, `FolderPriorityError`, `SystemStockageStateError` | system stockage priority error | 403 | 2 |
| [`SystemStockageReadOnlyError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockageReadOnlyError.py) | `SystemComponentReadOnlyError`, `FolderReadOnlyError`, `SystemStockageStateError` | system stockage read only error | 403 | 2 |
| [`SystemStockageUnlockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStateErrors/systemStockageUnlockedError.py) | `SystemComponentUnlockedError`, `FolderUnlockedError`, `SystemStockageStateError` | system stockage unlocked error | 409 | 2 |

### systemStockageStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageStorageError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStorageErrors/systemStockageStorageError.py) | `SystemComponentStorageError`, `FolderStorageError`, `SystemStockageError` | system stockage storage error | 500 | 2 |
| [`FailedLoadSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStorageErrors/failedLoadSystemStockage.py) | `FailedLoadSystemComponent`, `FailedLoadFolder`, `SystemStockageStorageError` | failed load system stockage | 500 | 2 |
| [`FailedRegisterSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStorageErrors/failedRegisterSystemStockage.py) | `FailedRegisterSystemComponent`, `FailedRegisterFolder`, `SystemStockageStorageError` | failed register system stockage | 500 | 2 |
| [`FailedSaveSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStorageErrors/failedSaveSystemStockage.py) | `FailedSaveSystemComponent`, `FailedSaveFolder`, `SystemStockageStorageError` | failed save system stockage | 500 | 2 |
| [`FailedUnregisterSystemStockage`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageStorageErrors/failedUnregisterSystemStockage.py) | `FailedUnregisterSystemComponent`, `FailedUnregisterFolder`, `SystemStockageStorageError` | failed unregister system stockage | 500 | 2 |

### systemStockageTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStockageTagsError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageTagsErrors/systemStockageTagsError.py) | `SystemComponentTagsError`, `FolderTagsError`, `SystemStockageError` | system stockage tags error | 500 | 2 |
| [`FailedAddSystemStockageTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageTagsErrors/failedAddSystemStockageTag.py) | `FailedAddSystemComponentTag`, `FailedAddFolderTag`, `SystemStockageTagsError` | failed add system stockage tag | 500 | 2 |
| [`FailedRemoveSystemStockageTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageTagsErrors/failedRemoveSystemStockageTag.py) | `FailedRemoveSystemComponentTag`, `FailedRemoveFolderTag`, `SystemStockageTagsError` | failed remove system stockage tag | 500 | 2 |
| [`FailedUpdateSystemStockageTags`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/systemStockageTagsErrors/failedUpdateSystemStockageTags.py) | `FailedUpdateSystemComponentTags`, `FailedUpdateFolderTags`, `SystemStockageTagsError` | failed update system stockage tags | 500 | 2 |
