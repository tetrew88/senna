# Référence : events et erreurs, `ram`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### ramEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramEvent.py) | `SystemStockageEvent` | ram event |  | 0 |

### ramAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamAccessEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramAccessEvents/ramAccessEvent.py) | `SystemStockageAccessEvent`, `RamEvent` | ram access event |  | 0 |
| [`RamChecksumVerified`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramAccessEvents/ramChecksumVerified.py) | `SystemStockageChecksumVerified`, `RamAccessEvent` | ram checksum verified |  | 0 |
| [`RamInspected`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramAccessEvents/ramInspected.py) | `SystemStockageInspected`, `RamAccessEvent` | ram inspected |  | 0 |

### ramComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamComparisonEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramComparisonEvents/ramComparisonEvent.py) | `SystemStockageComparisonEvent`, `RamEvent` | ram comparison event |  | 0 |
| [`RamDiffChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramComparisonEvents/ramDiffChecked.py) | `SystemStockageDiffChecked`, `RamComparisonEvent` | ram diff checked |  | 0 |
| [`RamEqualityChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramComparisonEvents/ramEqualityChecked.py) | `SystemStockageEqualityChecked`, `RamComparisonEvent` | ram equality checked |  | 0 |

### ramLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamLifeCycleEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramLifeCycleEvent.py) | `SystemStockageLifeCycleEvent`, `RamEvent` | ram life cycle event |  | 0 |
| [`RamRefreshed`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramRefreshed.py) | `SystemStockageRefreshed`, `RamLifeCycleEvent` | ram refreshed |  | 0 |
| [`RamCloned`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramCloned.py) | `SystemStockageCloned`, `RamLifeCycleEvent` | ram cloned |  | 0 |
| [`RamCreated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramCreated.py) | `SystemStockageCreated`, `RamLifeCycleEvent` | ram created |  | 0 |
| [`RamExpired`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramExpired.py) | `SystemStockageExpired`, `RamLifeCycleEvent` | ram expired |  | 0 |
| [`RamInitialized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramInitialized.py) | `SystemStockageInitialized`, `RamLifeCycleEvent` | ram initialized |  | 0 |
| [`RamTimeToLiveUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramTimeToLiveUpdated.py) | `SystemStockageTimeToLiveUpdated`, `RamLifeCycleEvent` | ram time to live updated |  | 0 |
| [`RamUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramUpdated.py) | `SystemStockageUpdated`, `RamLifeCycleEvent` | ram updated |  | 0 |
| [`RamTimeToLiveResetted`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramLifeCycleEvents/ramTimeToLiveResetted.py) | `SystemStockageTimeToLiveResetted`, `RamTimeToLiveUpdated` | ram time to live resetted |  | 0 |

### ramMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamMetadataEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramMetadataEvents/ramMetadataEvent.py) | `SystemStockageMetadataEvent`, `RamEvent` | ram metadata event |  | 0 |
| [`RamDescriptionUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramMetadataEvents/ramDescriptionUpdated.py) | `SystemStockageDescriptionUpdated`, `RamMetadataEvent` | ram description updated |  | 0 |
| [`RamExtraDataUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramMetadataEvents/ramExtraDataUpdated.py) | `SystemStockageExtraDataUpdated`, `RamMetadataEvent` | ram extra data updated |  | 0 |
| [`RamIdentityUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramMetadataEvents/ramIdentityUpdated.py) | `SystemStockageIdentityUpdated`, `RamMetadataEvent` | ram identity updated |  | 0 |
| [`RamSourceNameUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramMetadataEvents/ramSourceNameUpdated.py) | `SystemStockageSourceNameUpdated`, `RamMetadataEvent` | ram source name updated |  | 0 |

### ramSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamSerializationEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramSerializationEvents/ramSerializationEvent.py) | `SystemStockageSerializationEvent`, `RamEvent` | ram serialization event |  | 0 |
| [`RamDeserialized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramSerializationEvents/ramDeserialized.py) | `SystemStockageDeserialized`, `RamSerializationEvent` | ram deserialized |  | 0 |
| [`RamSerialized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramSerializationEvents/ramSerialized.py) | `SystemStockageSerialized`, `RamSerializationEvent` | ram serialized |  | 0 |

### ramStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamStateEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramStateEvent.py) | `SystemStockageStateEvent`, `RamEvent` | ram state event |  | 0 |
| [`RamAlmostFull`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramAlmostFull.py) | `SystemStockageAlmostFull`, `RamStateEvent` | ram almost full |  | 2 |
| [`RamUsageNormalized`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramUsageNormalized.py) | `SystemStockageUsageNormalized`, `RamStateEvent` | ram usage normalized |  | 0 |
| [`RamModificationDenied`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramModificationDenied.py) | `SystemStockageModificationDenied`, `RamStateEvent` | ram modification denied |  | 2 |
| [`RamStateChanged`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramStateChanged.py) | `SystemStockageStateChanged`, `RamStateEvent` | ram state changed |  | 0 |
| [`RamActivated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramActivated.py) | `SystemStockageActivated`, `RamStateChanged` | ram activated |  | 0 |
| [`RamConformityChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramConformityChecked.py) | `SystemStockageConformityChecked`, `RamStateChanged` | ram conformity checked |  | 0 |
| [`RamDisabled`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramDisabled.py) | `SystemStockageDisabled`, `RamStateChanged` | ram disabled |  | 0 |
| [`RamLocked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramLocked.py) | `SystemStockageLocked`, `RamStateChanged` | ram locked |  | 0 |
| [`RamPriorityChanged`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramPriorityChanged.py) | `SystemStockagePriorityChanged`, `RamStateChanged` | ram priority changed |  | 0 |
| [`RamUnlocked`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStateEvents/ramUnlocked.py) | `SystemStockageUnlocked`, `RamStateChanged` | ram unlocked |  | 0 |

### ramStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamStorageEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStorageEvents/ramStorageEvent.py) | `SystemStockageStorageEvent`, `RamEvent` | ram storage event |  | 0 |
| [`RamLoaded`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStorageEvents/ramLoaded.py) | `SystemStockageLoaded`, `RamStorageEvent` | ram loaded |  | 0 |
| [`RamRegistered`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStorageEvents/ramRegistered.py) | `SystemStockageRegistered`, `RamStorageEvent` | ram registered |  | 0 |
| [`RamSaved`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStorageEvents/ramSaved.py) | `SystemStockageSaved`, `RamStorageEvent` | ram saved |  | 0 |
| [`RamUnregistered`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramStorageEvents/ramUnregistered.py) | `SystemStockageUnregistered`, `RamStorageEvent` | ram unregistered |  | 0 |

### ramTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamTagsEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramTagsEvents/ramTagsEvent.py) | `SystemStockageTagsEvent`, `RamEvent` | ram tags event |  | 0 |
| [`RamTagAdded`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramTagsEvents/ramTagAdded.py) | `SystemStockageTagAdded`, `RamTagsEvent` | ram tag added |  | 0 |
| [`RamTagRemoved`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramTagsEvents/ramTagRemoved.py) | `SystemStockageTagRemoved`, `RamTagsEvent` | ram tag removed |  | 0 |
| [`RamTagsUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemStockageEvents/ramEvents/ramTagsEvents/ramTagsUpdated.py) | `SystemStockageTagsUpdated`, `RamTagsEvent` | ram tags updated |  | 0 |

## Erreurs

### ramErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramError.py) | `RamEvent`, `SystemStockageError` | ram error |  | 0 |
| [`RamAttributeNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramAttributeNotConform.py) | `SystemStockageAttributeNotConform`, `RamError` | ram attribute not conform | 422 | 2 |
| [`RamNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramNotConform.py) | `SystemStockageNotConform`, `RamError` | ram not conform | 422 | 3 |

### ramAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamAccessError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramAccessErrors/ramAccessError.py) | `SystemStockageAccessError`, `RamError` | ram access error | 403 | 2 |
| [`FailedGetRamInformations`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramAccessErrors/failedGetRamInformations.py) | `FailedGetSystemStockageInformations`, `RamAccessError` | failed get ram informations | 500 | 2 |
| [`FailedCheckRamChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramAccessErrors/failedCheckRamChecksum.py) | `FailedCheckSystemStockageChecksum`, `RamAccessError` | failed check ram checksum | 500 | 2 |
| [`FailedInspectRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramAccessErrors/failedInspectRam.py) | `FailedInspectSystemStockage`, `RamAccessError` | failed inspect ram | 500 | 2 |
| [`InvalidRamChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramAccessErrors/invalidRamChecksum.py) | `InvalidSystemStockageChecksum`, `RamAccessError` | invalid ram checksum | 422 | 3 |
| [`RamAccessDenied`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramAccessErrors/ramAccessDenied.py) | `SystemStockageAccessDenied`, `RamAccessError` | ram access denied | 403 | 3 |

### ramComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamComparisonError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramComparisonErrors/ramComparisonError.py) | `SystemStockageComparisonError`, `RamError` | ram comparison error | 500 | 2 |
| [`FailedCheckRamDiff`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramComparisonErrors/failedCheckRamDiff.py) | `FailedCheckSystemStockageDiff`, `RamComparisonError` | failed check ram diff | 500 | 2 |
| [`FailedCheckRamEquality`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramComparisonErrors/failedCheckRamEquality.py) | `FailedCheckSystemStockageEquality`, `RamComparisonError` | failed check ram equality | 500 | 2 |
| [`IncompatibleRamComparison`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramComparisonErrors/incompatibleRamComparison.py) | `IncompatibleSystemStockageComparison`, `RamComparisonError` | incompatible ram comparison | 422 | 2 |

### ramLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamLifeCycleError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/ramLifeCycleError.py) | `SystemStockageLifeCycleError`, `RamError` | ram life cycle error | 500 | 2 |
| [`FailedRefreshRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/failedRefreshRam.py) | `FailedRefreshSystemStockage`, `RamLifeCycleError` | failed refresh ram | 500 | 2 |
| [`FailedCloneRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/failedCloneRam.py) | `FailedCloneSystemStockage`, `RamLifeCycleError` | failed clone ram | 500 | 2 |
| [`FailedCreateRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/failedCreateRam.py) | `FailedCreateSystemStockage`, `RamLifeCycleError` | failed create ram | 500 | 2 |
| [`FailedInitializeRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/failedInitializeRam.py) | `FailedInitializeSystemStockage`, `RamLifeCycleError` | failed initialize ram | 500 | 2 |
| [`FailedResetRamTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/failedResetRamTimeToLive.py) | `FailedResetSystemStockageTimeToLive`, `RamLifeCycleError` | failed reset ram time to live | 500 | 2 |
| [`FailedUpdateRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/failedUpdateRam.py) | `FailedUpdateSystemStockage`, `RamLifeCycleError` | failed update ram | 500 | 2 |
| [`FailedUpdateRamTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/failedUpdateRamTimeToLive.py) | `FailedUpdateSystemStockageTimeToLive`, `RamLifeCycleError` | failed update ram time to live | 500 | 2 |
| [`RamExpiredError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramLifeCycleErrors/ramExpiredError.py) | `SystemStockageExpiredError`, `RamLifeCycleError` | ram expired error | 410 | 2 |

### ramMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamMetadataError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramMetadataErrors/ramMetadataError.py) | `SystemStockageMetadataError`, `RamError` | ram metadata error | 500 | 2 |
| [`FailedUpdateRamDescription`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramMetadataErrors/failedUpdateRamDescription.py) | `FailedUpdateSystemStockageDescription`, `RamMetadataError` | failed update ram description | 500 | 2 |
| [`FailedUpdateRamExtraData`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramMetadataErrors/failedUpdateRamExtraData.py) | `FailedUpdateSystemStockageExtraData`, `RamMetadataError` | failed update ram extra data | 500 | 2 |
| [`FailedUpdateRamIdentity`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramMetadataErrors/failedUpdateRamIdentity.py) | `FailedUpdateSystemStockageIdentity`, `RamMetadataError` | failed update ram identity | 500 | 2 |
| [`FailedUpdateRamSourceName`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramMetadataErrors/failedUpdateRamSourceName.py) | `FailedUpdateSystemStockageSourceName`, `RamMetadataError` | failed update ram source name | 500 | 2 |

### ramSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamSerializationError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramSerializationErrors/ramSerializationError.py) | `SystemStockageSerializationError`, `RamError` | ram serialization error | 500 | 2 |
| [`FailedDeserializeRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramSerializationErrors/failedDeserializeRam.py) | `FailedDeserializeSystemStockage`, `RamSerializationError` | failed deserialize ram | 422 | 2 |
| [`FailedSerializeRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramSerializationErrors/failedSerializeRam.py) | `FailedSerializeSystemStockage`, `RamSerializationError` | failed serialize ram | 500 | 2 |

### ramStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamStateError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramStateError.py) | `SystemStockageStateError`, `RamError` | ram state error |  | 0 |
| [`RamFullError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramFullError.py) | `SystemStockageFullError`, `RamStateError` | ram full error | 507 | 2 |
| [`FailedActivateRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/failedActivateRam.py) | `FailedActivateSystemStockage`, `RamStateError` | failed activate ram | 500 | 2 |
| [`FailedChangeRamPriority`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/failedChangeRamPriority.py) | `FailedChangeSystemStockagePriority`, `RamStateError` | failed change ram priority | 500 | 2 |
| [`FailedChangeRamState`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/failedChangeRamState.py) | `FailedChangeSystemStockageState`, `RamStateError` | failed change ram state | 500 | 2 |
| [`FailedCheckRamConformity`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/failedCheckRamConformity.py) | `FailedCheckSystemStockageConformity`, `RamStateError` | failed check ram conformity | 500 | 2 |
| [`FailedDisableRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/failedDisableRam.py) | `FailedDisableSystemStockage`, `RamStateError` | failed disable ram | 500 | 2 |
| [`FailedLockRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/failedLockRam.py) | `FailedLockSystemStockage`, `RamStateError` | failed lock ram | 500 | 2 |
| [`FailedUnlockRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/failedUnlockRam.py) | `FailedUnlockSystemStockage`, `RamStateError` | failed unlock ram | 500 | 2 |
| [`RamActiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramActiveError.py) | `SystemStockageActiveError`, `RamStateError` | ram active error | 409 | 2 |
| [`RamInactiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramInactiveError.py) | `SystemStockageInactiveError`, `RamStateError` | ram inactive error | 409 | 2 |
| [`RamLockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramLockedError.py) | `SystemStockageLockedError`, `RamStateError` | ram locked error | 423 | 2 |
| [`RamPriorityError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramPriorityError.py) | `SystemStockagePriorityError`, `RamStateError` | ram priority error | 403 | 2 |
| [`RamReadOnlyError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramReadOnlyError.py) | `SystemStockageReadOnlyError`, `RamStateError` | ram read only error | 403 | 2 |
| [`RamUnlockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStateErrors/ramUnlockedError.py) | `SystemStockageUnlockedError`, `RamStateError` | ram unlocked error | 409 | 2 |

### ramStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamStorageError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStorageErrors/ramStorageError.py) | `SystemStockageStorageError`, `RamError` | ram storage error | 500 | 2 |
| [`FailedLoadRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStorageErrors/failedLoadRam.py) | `FailedLoadSystemStockage`, `RamStorageError` | failed load ram | 500 | 2 |
| [`FailedRegisterRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStorageErrors/failedRegisterRam.py) | `FailedRegisterSystemStockage`, `RamStorageError` | failed register ram | 500 | 2 |
| [`FailedSaveRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStorageErrors/failedSaveRam.py) | `FailedSaveSystemStockage`, `RamStorageError` | failed save ram | 500 | 2 |
| [`FailedUnregisterRam`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramStorageErrors/failedUnregisterRam.py) | `FailedUnregisterSystemStockage`, `RamStorageError` | failed unregister ram | 500 | 2 |

### ramTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`RamTagsError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramTagsErrors/ramTagsError.py) | `SystemStockageTagsError`, `RamError` | ram tags error | 500 | 2 |
| [`FailedAddRamTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramTagsErrors/failedAddRamTag.py) | `FailedAddSystemStockageTag`, `RamTagsError` | failed add ram tag | 500 | 2 |
| [`FailedRemoveRamTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramTagsErrors/failedRemoveRamTag.py) | `FailedRemoveSystemStockageTag`, `RamTagsError` | failed remove ram tag | 500 | 2 |
| [`FailedUpdateRamTags`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemStockageErrors/ramErrors/ramTagsErrors/failedUpdateRamTags.py) | `FailedUpdateSystemStockageTags`, `RamTagsError` | failed update ram tags | 500 | 2 |
