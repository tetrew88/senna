# Référence : events et erreurs, `operatingSystem`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### operatingSystemEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemEvent.py) | `SystemComponentEvent` | operating system event |  | 0 |

Attributs ajoutés par `OperatingSystemEvent` :

- `targetOperatingSystemRelease` : operatingSystemRelease of the target operating system (str)
- `targetOperatingSystemVersion` : operatingSystemVersion of the target operating system (str)

### operatingSystemAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemAccessEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemAccessEvents/operatingSystemAccessEvent.py) | `SystemComponentAccessEvent`, `OperatingSystemEvent` | operating system access event |  | 0 |
| [`OperatingSystemChecksumVerified`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemAccessEvents/operatingSystemChecksumVerified.py) | `SystemComponentChecksumVerified`, `OperatingSystemAccessEvent` | operating system checksum verified |  | 0 |
| [`OperatingSystemInspected`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemAccessEvents/operatingSystemInspected.py) | `SystemComponentInspected`, `OperatingSystemAccessEvent` | operating system inspected |  | 0 |

### operatingSystemComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemComparisonEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemComparisonEvents/operatingSystemComparisonEvent.py) | `SystemComponentComparisonEvent`, `OperatingSystemEvent` | operating system comparison event |  | 0 |
| [`OperatingSystemDiffChecked`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemComparisonEvents/operatingSystemDiffChecked.py) | `SystemComponentDiffChecked`, `OperatingSystemComparisonEvent` | operating system diff checked |  | 0 |
| [`OperatingSystemEqualityChecked`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemComparisonEvents/operatingSystemEqualityChecked.py) | `SystemComponentEqualityChecked`, `OperatingSystemComparisonEvent` | operating system equality checked |  | 0 |

### operatingSystemLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemLifeCycleEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemLifeCycleEvent.py) | `SystemComponentLifeCycleEvent`, `OperatingSystemEvent` | operating system life cycle event |  | 0 |
| [`OperatingSystemCloned`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemCloned.py) | `SystemComponentCloned`, `OperatingSystemLifeCycleEvent` | operating system cloned |  | 0 |
| [`OperatingSystemCreated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemCreated.py) | `SystemComponentCreated`, `OperatingSystemLifeCycleEvent` | operating system created |  | 0 |
| [`OperatingSystemExpired`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemExpired.py) | `SystemComponentExpired`, `OperatingSystemLifeCycleEvent` | operating system expired |  | 0 |
| [`OperatingSystemInitialized`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemInitialized.py) | `SystemComponentInitialized`, `OperatingSystemLifeCycleEvent` | operating system initialized |  | 0 |
| [`OperatingSystemRefreshed`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemRefreshed.py) | `SystemComponentRefreshed`, `OperatingSystemLifeCycleEvent` | operating system refreshed |  | 0 |
| [`OperatingSystemTimeToLiveUpdated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemTimeToLiveUpdated.py) | `SystemComponentTimeToLiveUpdated`, `OperatingSystemLifeCycleEvent` | operating system time to live updated |  | 0 |
| [`OperatingSystemUpdated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemUpdated.py) | `SystemComponentUpdated`, `OperatingSystemLifeCycleEvent` | operating system updated |  | 0 |
| [`OperatingSystemTimeToLiveResetted`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemLifeCycleEvents/operatingSystemTimeToLiveResetted.py) | `SystemComponentTimeToLiveResetted`, `OperatingSystemTimeToLiveUpdated` | operating system time to live resetted |  | 0 |

### operatingSystemMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemMetadataEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemMetadataEvents/operatingSystemMetadataEvent.py) | `SystemComponentMetadataEvent`, `OperatingSystemEvent` | operating system metadata event |  | 0 |
| [`OperatingSystemDescriptionUpdated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemMetadataEvents/operatingSystemDescriptionUpdated.py) | `SystemComponentDescriptionUpdated`, `OperatingSystemMetadataEvent` | operating system description updated |  | 0 |
| [`OperatingSystemExtraDataUpdated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemMetadataEvents/operatingSystemExtraDataUpdated.py) | `SystemComponentExtraDataUpdated`, `OperatingSystemMetadataEvent` | operating system extra data updated |  | 0 |
| [`OperatingSystemIdentityUpdated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemMetadataEvents/operatingSystemIdentityUpdated.py) | `SystemComponentIdentityUpdated`, `OperatingSystemMetadataEvent` | operating system identity updated |  | 0 |
| [`OperatingSystemSourceNameUpdated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemMetadataEvents/operatingSystemSourceNameUpdated.py) | `SystemComponentSourceNameUpdated`, `OperatingSystemMetadataEvent` | operating system source name updated |  | 0 |

### operatingSystemSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemSerializationEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemSerializationEvents/operatingSystemSerializationEvent.py) | `SystemComponentSerializationEvent`, `OperatingSystemEvent` | operating system serialization event |  | 0 |
| [`OperatingSystemDeserialized`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemSerializationEvents/operatingSystemDeserialized.py) | `SystemComponentDeserialized`, `OperatingSystemSerializationEvent` | operating system deserialized |  | 0 |
| [`OperatingSystemSerialized`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemSerializationEvents/operatingSystemSerialized.py) | `SystemComponentSerialized`, `OperatingSystemSerializationEvent` | operating system serialized |  | 0 |

### operatingSystemStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemStateEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemStateEvent.py) | `SystemComponentStateEvent`, `OperatingSystemEvent` | operating system state event |  | 0 |
| [`OperatingSystemModificationDenied`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemModificationDenied.py) | `SystemComponentModificationDenied`, `OperatingSystemStateEvent` | operating system modification denied |  | 2 |
| [`OperatingSystemStateChanged`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemStateChanged.py) | `SystemComponentStateChanged`, `OperatingSystemStateEvent` | operating system state changed |  | 0 |
| [`OperatingSystemActivated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemActivated.py) | `SystemComponentActivated`, `OperatingSystemStateChanged` | operating system activated |  | 0 |
| [`OperatingSystemConformityChecked`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemConformityChecked.py) | `SystemComponentConformityChecked`, `OperatingSystemStateChanged` | operating system conformity checked |  | 0 |
| [`OperatingSystemDisabled`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemDisabled.py) | `SystemComponentDisabled`, `OperatingSystemStateChanged` | operating system disabled |  | 0 |
| [`OperatingSystemLocked`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemLocked.py) | `SystemComponentLocked`, `OperatingSystemStateChanged` | operating system locked |  | 0 |
| [`OperatingSystemPriorityChanged`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemPriorityChanged.py) | `SystemComponentPriorityChanged`, `OperatingSystemStateChanged` | operating system priority changed |  | 0 |
| [`OperatingSystemUnlocked`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStateEvents/operatingSystemUnlocked.py) | `SystemComponentUnlocked`, `OperatingSystemStateChanged` | operating system unlocked |  | 0 |

### operatingSystemStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemStorageEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStorageEvents/operatingSystemStorageEvent.py) | `SystemComponentStorageEvent`, `OperatingSystemEvent` | operating system storage event |  | 0 |
| [`OperatingSystemLoaded`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStorageEvents/operatingSystemLoaded.py) | `SystemComponentLoaded`, `OperatingSystemStorageEvent` | operating system loaded |  | 0 |
| [`OperatingSystemRegistered`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStorageEvents/operatingSystemRegistered.py) | `SystemComponentRegistered`, `OperatingSystemStorageEvent` | operating system registered |  | 0 |
| [`OperatingSystemSaved`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStorageEvents/operatingSystemSaved.py) | `SystemComponentSaved`, `OperatingSystemStorageEvent` | operating system saved |  | 0 |
| [`OperatingSystemUnregistered`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemStorageEvents/operatingSystemUnregistered.py) | `SystemComponentUnregistered`, `OperatingSystemStorageEvent` | operating system unregistered |  | 0 |

### operatingSystemTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemTagsEvent`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemTagsEvents/operatingSystemTagsEvent.py) | `SystemComponentTagsEvent`, `OperatingSystemEvent` | operating system tags event |  | 0 |
| [`OperatingSystemTagAdded`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemTagsEvents/operatingSystemTagAdded.py) | `SystemComponentTagAdded`, `OperatingSystemTagsEvent` | operating system tag added |  | 0 |
| [`OperatingSystemTagRemoved`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemTagsEvents/operatingSystemTagRemoved.py) | `SystemComponentTagRemoved`, `OperatingSystemTagsEvent` | operating system tag removed |  | 0 |
| [`OperatingSystemTagsUpdated`](../../../classes/events/systemEvents/systemComponentEvents/operatingSystemEvents/operatingSystemTagsEvents/operatingSystemTagsUpdated.py) | `SystemComponentTagsUpdated`, `OperatingSystemTagsEvent` | operating system tags updated |  | 0 |

## Erreurs

### operatingSystemErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemError.py) | `OperatingSystemEvent`, `SystemComponentError` | operating system error |  | 0 |
| [`OperatingSystemAttributeNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemAttributeNotConform.py) | `SystemComponentAttributeNotConform`, `OperatingSystemError` | operating system attribute not conform | 422 | 2 |
| [`OperatingSystemNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemNotConform.py) | `SystemComponentNotConform`, `OperatingSystemError` | operating system not conform | 422 | 3 |

### operatingSystemAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemAccessError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemAccessErrors/operatingSystemAccessError.py) | `SystemComponentAccessError`, `OperatingSystemError` | operating system access error | 403 | 2 |
| [`FailedCheckOperatingSystemChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemAccessErrors/failedCheckOperatingSystemChecksum.py) | `FailedCheckSystemComponentChecksum`, `OperatingSystemAccessError` | failed check operating system checksum | 500 | 2 |
| [`FailedGetOperatingSystemInformations`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemAccessErrors/failedGetOperatingSystemInformations.py) | `FailedGetSystemComponentInformations`, `OperatingSystemAccessError` | failed get operating system informations | 500 | 2 |
| [`FailedInspectOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemAccessErrors/failedInspectOperatingSystem.py) | `FailedInspectSystemComponent`, `OperatingSystemAccessError` | failed inspect operating system | 500 | 2 |
| [`InvalidOperatingSystemChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemAccessErrors/invalidOperatingSystemChecksum.py) | `InvalidSystemComponentChecksum`, `OperatingSystemAccessError` | invalid operating system checksum | 422 | 3 |
| [`OperatingSystemAccessDenied`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemAccessErrors/operatingSystemAccessDenied.py) | `SystemComponentAccessDenied`, `OperatingSystemAccessError` | operating system access denied | 403 | 3 |

### operatingSystemComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemComparisonError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemComparisonErrors/operatingSystemComparisonError.py) | `SystemComponentComparisonError`, `OperatingSystemError` | operating system comparison error | 500 | 2 |
| [`FailedCheckOperatingSystemDiff`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemComparisonErrors/failedCheckOperatingSystemDiff.py) | `FailedCheckSystemComponentDiff`, `OperatingSystemComparisonError` | failed check operating system diff | 500 | 2 |
| [`FailedCheckOperatingSystemEquality`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemComparisonErrors/failedCheckOperatingSystemEquality.py) | `FailedCheckSystemComponentEquality`, `OperatingSystemComparisonError` | failed check operating system equality | 500 | 2 |
| [`IncompatibleOperatingSystemComparison`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemComparisonErrors/incompatibleOperatingSystemComparison.py) | `IncompatibleSystemComponentComparison`, `OperatingSystemComparisonError` | incompatible operating system comparison | 422 | 2 |

### operatingSystemLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemLifeCycleError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/operatingSystemLifeCycleError.py) | `SystemComponentLifeCycleError`, `OperatingSystemError` | operating system life cycle error | 500 | 2 |
| [`FailedCloneOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/failedCloneOperatingSystem.py) | `FailedCloneSystemComponent`, `OperatingSystemLifeCycleError` | failed clone operating system | 500 | 2 |
| [`FailedCreateOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/failedCreateOperatingSystem.py) | `FailedCreateSystemComponent`, `OperatingSystemLifeCycleError` | failed create operating system | 500 | 2 |
| [`FailedInitializeOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/failedInitializeOperatingSystem.py) | `FailedInitializeSystemComponent`, `OperatingSystemLifeCycleError` | failed initialize operating system | 500 | 2 |
| [`FailedRefreshOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/failedRefreshOperatingSystem.py) | `FailedRefreshSystemComponent`, `OperatingSystemLifeCycleError` | failed refresh operating system | 500 | 2 |
| [`FailedResetOperatingSystemTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/failedResetOperatingSystemTimeToLive.py) | `FailedResetSystemComponentTimeToLive`, `OperatingSystemLifeCycleError` | failed reset operating system time to live | 500 | 2 |
| [`FailedUpdateOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/failedUpdateOperatingSystem.py) | `FailedUpdateSystemComponent`, `OperatingSystemLifeCycleError` | failed update operating system | 500 | 2 |
| [`FailedUpdateOperatingSystemTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/failedUpdateOperatingSystemTimeToLive.py) | `FailedUpdateSystemComponentTimeToLive`, `OperatingSystemLifeCycleError` | failed update operating system time to live | 500 | 2 |
| [`OperatingSystemExpiredError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemLifeCycleErrors/operatingSystemExpiredError.py) | `SystemComponentExpiredError`, `OperatingSystemLifeCycleError` | operating system expired error | 410 | 2 |

### operatingSystemMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemMetadataError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemMetadataErrors/operatingSystemMetadataError.py) | `SystemComponentMetadataError`, `OperatingSystemError` | operating system metadata error | 500 | 2 |
| [`FailedUpdateOperatingSystemDescription`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemMetadataErrors/failedUpdateOperatingSystemDescription.py) | `FailedUpdateSystemComponentDescription`, `OperatingSystemMetadataError` | failed update operating system description | 500 | 2 |
| [`FailedUpdateOperatingSystemExtraData`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemMetadataErrors/failedUpdateOperatingSystemExtraData.py) | `FailedUpdateSystemComponentExtraData`, `OperatingSystemMetadataError` | failed update operating system extra data | 500 | 2 |
| [`FailedUpdateOperatingSystemIdentity`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemMetadataErrors/failedUpdateOperatingSystemIdentity.py) | `FailedUpdateSystemComponentIdentity`, `OperatingSystemMetadataError` | failed update operating system identity | 500 | 2 |
| [`FailedUpdateOperatingSystemSourceName`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemMetadataErrors/failedUpdateOperatingSystemSourceName.py) | `FailedUpdateSystemComponentSourceName`, `OperatingSystemMetadataError` | failed update operating system source name | 500 | 2 |

### operatingSystemSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemSerializationError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemSerializationErrors/operatingSystemSerializationError.py) | `SystemComponentSerializationError`, `OperatingSystemError` | operating system serialization error | 500 | 2 |
| [`FailedDeserializeOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemSerializationErrors/failedDeserializeOperatingSystem.py) | `FailedDeserializeSystemComponent`, `OperatingSystemSerializationError` | failed deserialize operating system | 422 | 2 |
| [`FailedSerializeOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemSerializationErrors/failedSerializeOperatingSystem.py) | `FailedSerializeSystemComponent`, `OperatingSystemSerializationError` | failed serialize operating system | 500 | 2 |

### operatingSystemStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemStateError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/operatingSystemStateError.py) | `SystemComponentStateError`, `OperatingSystemError` | operating system state error |  | 0 |
| [`FailedActivateOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/failedActivateOperatingSystem.py) | `FailedActivateSystemComponent`, `OperatingSystemStateError` | failed activate operating system | 500 | 2 |
| [`FailedChangeOperatingSystemPriority`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/failedChangeOperatingSystemPriority.py) | `FailedChangeSystemComponentPriority`, `OperatingSystemStateError` | failed change operating system priority | 500 | 2 |
| [`FailedChangeOperatingSystemState`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/failedChangeOperatingSystemState.py) | `FailedChangeSystemComponentState`, `OperatingSystemStateError` | failed change operating system state | 500 | 2 |
| [`FailedCheckOperatingSystemConformity`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/failedCheckOperatingSystemConformity.py) | `FailedCheckSystemComponentConformity`, `OperatingSystemStateError` | failed check operating system conformity | 500 | 2 |
| [`FailedDisableOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/failedDisableOperatingSystem.py) | `FailedDisableSystemComponent`, `OperatingSystemStateError` | failed disable operating system | 500 | 2 |
| [`FailedLockOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/failedLockOperatingSystem.py) | `FailedLockSystemComponent`, `OperatingSystemStateError` | failed lock operating system | 500 | 2 |
| [`FailedUnlockOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/failedUnlockOperatingSystem.py) | `FailedUnlockSystemComponent`, `OperatingSystemStateError` | failed unlock operating system | 500 | 2 |
| [`OperatingSystemActiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/operatingSystemActiveError.py) | `SystemComponentActiveError`, `OperatingSystemStateError` | operating system active error | 409 | 2 |
| [`OperatingSystemInactiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/operatingSystemInactiveError.py) | `SystemComponentInactiveError`, `OperatingSystemStateError` | operating system inactive error | 409 | 2 |
| [`OperatingSystemLockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/operatingSystemLockedError.py) | `SystemComponentLockedError`, `OperatingSystemStateError` | operating system locked error | 423 | 2 |
| [`OperatingSystemPriorityError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/operatingSystemPriorityError.py) | `SystemComponentPriorityError`, `OperatingSystemStateError` | operating system priority error | 403 | 2 |
| [`OperatingSystemReadOnlyError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/operatingSystemReadOnlyError.py) | `SystemComponentReadOnlyError`, `OperatingSystemStateError` | operating system read only error | 403 | 2 |
| [`OperatingSystemUnlockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStateErrors/operatingSystemUnlockedError.py) | `SystemComponentUnlockedError`, `OperatingSystemStateError` | operating system unlocked error | 409 | 2 |

### operatingSystemStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemStorageError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStorageErrors/operatingSystemStorageError.py) | `SystemComponentStorageError`, `OperatingSystemError` | operating system storage error | 500 | 2 |
| [`FailedLoadOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStorageErrors/failedLoadOperatingSystem.py) | `FailedLoadSystemComponent`, `OperatingSystemStorageError` | failed load operating system | 500 | 2 |
| [`FailedRegisterOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStorageErrors/failedRegisterOperatingSystem.py) | `FailedRegisterSystemComponent`, `OperatingSystemStorageError` | failed register operating system | 500 | 2 |
| [`FailedSaveOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStorageErrors/failedSaveOperatingSystem.py) | `FailedSaveSystemComponent`, `OperatingSystemStorageError` | failed save operating system | 500 | 2 |
| [`FailedUnregisterOperatingSystem`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemStorageErrors/failedUnregisterOperatingSystem.py) | `FailedUnregisterSystemComponent`, `OperatingSystemStorageError` | failed unregister operating system | 500 | 2 |

### operatingSystemTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`OperatingSystemTagsError`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemTagsErrors/operatingSystemTagsError.py) | `SystemComponentTagsError`, `OperatingSystemError` | operating system tags error | 500 | 2 |
| [`FailedAddOperatingSystemTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemTagsErrors/failedAddOperatingSystemTag.py) | `FailedAddSystemComponentTag`, `OperatingSystemTagsError` | failed add operating system tag | 500 | 2 |
| [`FailedRemoveOperatingSystemTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemTagsErrors/failedRemoveOperatingSystemTag.py) | `FailedRemoveSystemComponentTag`, `OperatingSystemTagsError` | failed remove operating system tag | 500 | 2 |
| [`FailedUpdateOperatingSystemTags`](../../../classes/events/errors/systemErrors/systemComponentErrors/operatingSystemErrors/operatingSystemTagsErrors/failedUpdateOperatingSystemTags.py) | `FailedUpdateSystemComponentTags`, `OperatingSystemTagsError` | failed update operating system tags | 500 | 2 |
