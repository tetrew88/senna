# Référence : events et erreurs, `system`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### systemEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemEvent`](../../../classes/events/systemEvents/systemEvent.py) | `ClassEvent` | system event |  | 0 |

Attributs ajoutés par `SystemEvent` :

- `targetSystemName` : systemName of the target system (str)
- `targetSystemMachine` : systemMachine of the target system (str)
- `targetSystemComponentCount` : number of components of the target system (int)

### systemAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemAccessEvent`](../../../classes/events/systemEvents/systemAccessEvents/systemAccessEvent.py) | `ClassAccessEvent`, `SystemEvent` | system access event |  | 0 |
| [`SystemChecksumVerified`](../../../classes/events/systemEvents/systemAccessEvents/systemChecksumVerified.py) | `SystemAccessEvent` | system checksum verified |  | 0 |
| [`SystemInspected`](../../../classes/events/systemEvents/systemAccessEvents/systemInspected.py) | `SystemAccessEvent` | system inspected |  | 0 |

Attributs ajoutés par `SystemChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### systemComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComparisonEvent`](../../../classes/events/systemEvents/systemComparisonEvents/systemComparisonEvent.py) | `ClassComparisonEvent`, `SystemEvent` | system comparison event |  | 0 |
| [`SystemDiffChecked`](../../../classes/events/systemEvents/systemComparisonEvents/systemDiffChecked.py) | `SystemComparisonEvent` | system diff checked |  | 0 |
| [`SystemEqualityChecked`](../../../classes/events/systemEvents/systemComparisonEvents/systemEqualityChecked.py) | `SystemComparisonEvent` | system equality checked |  | 0 |

Attributs ajoutés par `SystemDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `SystemEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### systemLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemLifeCycleEvent`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemLifeCycleEvent.py) | `ClassLifeCycleEvent`, `SystemEvent` | system life cycle event |  | 0 |
| [`SystemCloned`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemCloned.py) | `SystemLifeCycleEvent` | system cloned |  | 0 |
| [`SystemCreated`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemCreated.py) | `SystemLifeCycleEvent` | system created |  | 0 |
| [`SystemExpired`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemExpired.py) | `SystemLifeCycleEvent` | system expired |  | 0 |
| [`SystemInitialized`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemInitialized.py) | `SystemLifeCycleEvent` | system initialized |  | 0 |
| [`SystemRefreshed`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemRefreshed.py) | `SystemLifeCycleEvent` | system refreshed |  | 0 |
| [`SystemTimeToLiveUpdated`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemTimeToLiveUpdated.py) | `SystemLifeCycleEvent` | system time to live updated |  | 0 |
| [`SystemUpdated`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemUpdated.py) | `SystemLifeCycleEvent` | system updated |  | 0 |
| [`SystemTimeToLiveResetted`](../../../classes/events/systemEvents/systemLifeCycleEvents/systemTimeToLiveResetted.py) | `SystemTimeToLiveUpdated` | system time to live resetted |  | 0 |

Attributs ajoutés par `SystemCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `SystemTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### systemMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMetadataEvent`](../../../classes/events/systemEvents/systemMetadataEvents/systemMetadataEvent.py) | `ClassMetadataEvent`, `SystemEvent` | system metadata event |  | 0 |
| [`SystemComponentAdded`](../../../classes/events/systemEvents/systemMetadataEvents/systemComponentAdded.py) | `SystemMetadataEvent` | component added to the system |  | 0 |
| [`SystemComponentRemoved`](../../../classes/events/systemEvents/systemMetadataEvents/systemComponentRemoved.py) | `SystemMetadataEvent` | component removed from the system |  | 0 |
| [`SystemDescriptionUpdated`](../../../classes/events/systemEvents/systemMetadataEvents/systemDescriptionUpdated.py) | `SystemMetadataEvent` | system description updated |  | 0 |
| [`SystemExtraDataUpdated`](../../../classes/events/systemEvents/systemMetadataEvents/systemExtraDataUpdated.py) | `SystemMetadataEvent` | system extra data updated |  | 0 |
| [`SystemIdentityUpdated`](../../../classes/events/systemEvents/systemMetadataEvents/systemIdentityUpdated.py) | `SystemMetadataEvent` | system identity updated |  | 0 |
| [`SystemSourceNameUpdated`](../../../classes/events/systemEvents/systemMetadataEvents/systemSourceNameUpdated.py) | `SystemMetadataEvent` | system source name updated |  | 0 |

### systemSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemSerializationEvent`](../../../classes/events/systemEvents/systemSerializationEvents/systemSerializationEvent.py) | `ClassSerializationEvent`, `SystemEvent` | system serialization event |  | 0 |
| [`SystemDeserialized`](../../../classes/events/systemEvents/systemSerializationEvents/systemDeserialized.py) | `SystemSerializationEvent` | system deserialized |  | 0 |
| [`SystemSerialized`](../../../classes/events/systemEvents/systemSerializationEvents/systemSerialized.py) | `SystemSerializationEvent` | system serialized |  | 0 |

### systemStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStateEvent`](../../../classes/events/systemEvents/systemStateEvents/systemStateEvent.py) | `ClassStateEvent`, `SystemEvent` | system state event |  | 0 |
| [`SystemModificationDenied`](../../../classes/events/systemEvents/systemStateEvents/systemModificationDenied.py) | `SystemStateEvent` | system modification denied |  | 2 |
| [`SystemStateChanged`](../../../classes/events/systemEvents/systemStateEvents/systemStateChanged.py) | `SystemStateEvent` | system state changed |  | 0 |
| [`SystemActivated`](../../../classes/events/systemEvents/systemStateEvents/systemActivated.py) | `SystemStateChanged` | system activated |  | 0 |
| [`SystemConformityChecked`](../../../classes/events/systemEvents/systemStateEvents/systemConformityChecked.py) | `SystemStateChanged` | system conformity checked |  | 0 |
| [`SystemDisabled`](../../../classes/events/systemEvents/systemStateEvents/systemDisabled.py) | `SystemStateChanged` | system disabled |  | 0 |
| [`SystemLocked`](../../../classes/events/systemEvents/systemStateEvents/systemLocked.py) | `SystemStateChanged` | system locked |  | 0 |
| [`SystemPriorityChanged`](../../../classes/events/systemEvents/systemStateEvents/systemPriorityChanged.py) | `SystemStateChanged` | system priority changed |  | 0 |
| [`SystemUnlocked`](../../../classes/events/systemEvents/systemStateEvents/systemUnlocked.py) | `SystemStateChanged` | system unlocked |  | 0 |

### systemStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStorageEvent`](../../../classes/events/systemEvents/systemStorageEvents/systemStorageEvent.py) | `ClassStorageEvent`, `SystemEvent` | system storage event |  | 0 |
| [`SystemLoaded`](../../../classes/events/systemEvents/systemStorageEvents/systemLoaded.py) | `SystemStorageEvent` | system loaded |  | 0 |
| [`SystemRegistered`](../../../classes/events/systemEvents/systemStorageEvents/systemRegistered.py) | `SystemStorageEvent` | system registered |  | 0 |
| [`SystemSaved`](../../../classes/events/systemEvents/systemStorageEvents/systemSaved.py) | `SystemStorageEvent` | system saved |  | 0 |
| [`SystemUnregistered`](../../../classes/events/systemEvents/systemStorageEvents/systemUnregistered.py) | `SystemStorageEvent` | system unregistered |  | 0 |

### systemTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemTagsEvent`](../../../classes/events/systemEvents/systemTagsEvents/systemTagsEvent.py) | `ClassTagsEvent`, `SystemEvent` | system tags event |  | 0 |
| [`SystemTagAdded`](../../../classes/events/systemEvents/systemTagsEvents/systemTagAdded.py) | `SystemTagsEvent` | system tag added |  | 0 |
| [`SystemTagRemoved`](../../../classes/events/systemEvents/systemTagsEvents/systemTagRemoved.py) | `SystemTagsEvent` | system tag removed |  | 0 |
| [`SystemTagsUpdated`](../../../classes/events/systemEvents/systemTagsEvents/systemTagsUpdated.py) | `SystemTagsEvent` | system tags updated |  | 0 |

## Erreurs

### systemErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemError`](../../../classes/events/errors/systemErrors/systemError.py) | `SystemEvent`, `ClassError` | system error |  | 0 |
| [`SystemAttributeNotConform`](../../../classes/events/errors/systemErrors/systemAttributeNotConform.py) | `ClassAttributeNotConform`, `SystemError` | system attribute not conform | 422 | 2 |
| [`SystemNotConform`](../../../classes/events/errors/systemErrors/systemNotConform.py) | `ClassNotConform`, `SystemError` | system not conform | 422 | 3 |

### systemAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemAccessError`](../../../classes/events/errors/systemErrors/systemAccessErrors/systemAccessError.py) | `ClassAccessError`, `SystemError` | system access error | 403 | 2 |
| [`FailedCheckSystemChecksum`](../../../classes/events/errors/systemErrors/systemAccessErrors/failedCheckSystemChecksum.py) | `SystemAccessError` | failed check system checksum | 500 | 2 |
| [`FailedGetSystemInformations`](../../../classes/events/errors/systemErrors/systemAccessErrors/failedGetSystemInformations.py) | `SystemAccessError` | failed get system informations | 500 | 2 |
| [`FailedInspectSystem`](../../../classes/events/errors/systemErrors/systemAccessErrors/failedInspectSystem.py) | `SystemAccessError` | failed inspect system | 500 | 2 |
| [`InvalidSystemChecksum`](../../../classes/events/errors/systemErrors/systemAccessErrors/invalidSystemChecksum.py) | `SystemAccessError` | invalid system checksum | 422 | 3 |
| [`SystemAccessDenied`](../../../classes/events/errors/systemErrors/systemAccessErrors/systemAccessDenied.py) | `SystemAccessError` | system access denied | 403 | 3 |

Attributs ajoutés par `InvalidSystemChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### systemComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComparisonError`](../../../classes/events/errors/systemErrors/systemComparisonErrors/systemComparisonError.py) | `ClassComparisonError`, `SystemError` | system comparison error | 500 | 2 |
| [`FailedCheckSystemDiff`](../../../classes/events/errors/systemErrors/systemComparisonErrors/failedCheckSystemDiff.py) | `SystemComparisonError` | failed check system diff | 500 | 2 |
| [`FailedCheckSystemEquality`](../../../classes/events/errors/systemErrors/systemComparisonErrors/failedCheckSystemEquality.py) | `SystemComparisonError` | failed check system equality | 500 | 2 |
| [`IncompatibleSystemComparison`](../../../classes/events/errors/systemErrors/systemComparisonErrors/incompatibleSystemComparison.py) | `SystemComparisonError` | incompatible system comparison | 422 | 2 |

### systemLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemLifeCycleError`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/systemLifeCycleError.py) | `ClassLifeCycleError`, `SystemError` | system life cycle error | 500 | 2 |
| [`FailedCloneSystem`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/failedCloneSystem.py) | `SystemLifeCycleError` | failed clone system | 500 | 2 |
| [`FailedCreateSystem`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/failedCreateSystem.py) | `SystemLifeCycleError` | failed create system | 500 | 2 |
| [`FailedInitializeSystem`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/failedInitializeSystem.py) | `SystemLifeCycleError` | failed initialize system | 500 | 2 |
| [`FailedRefreshSystem`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/failedRefreshSystem.py) | `SystemLifeCycleError` | failed refresh system | 500 | 2 |
| [`FailedResetSystemTimeToLive`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/failedResetSystemTimeToLive.py) | `SystemLifeCycleError` | failed reset system time to live | 500 | 2 |
| [`FailedUpdateSystem`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/failedUpdateSystem.py) | `SystemLifeCycleError` | failed update system | 500 | 2 |
| [`FailedUpdateSystemTimeToLive`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/failedUpdateSystemTimeToLive.py) | `SystemLifeCycleError` | failed update system time to live | 500 | 2 |
| [`SystemExpiredError`](../../../classes/events/errors/systemErrors/systemLifeCycleErrors/systemExpiredError.py) | `SystemLifeCycleError` | system expired error | 410 | 2 |

### systemMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemMetadataError`](../../../classes/events/errors/systemErrors/systemMetadataErrors/systemMetadataError.py) | `ClassMetadataError`, `SystemError` | system metadata error | 500 | 2 |
| [`FailedAddSystemComponent`](../../../classes/events/errors/systemErrors/systemMetadataErrors/failedAddSystemComponent.py) | `SystemMetadataError` | failed add system component | 500 | 2 |
| [`FailedRemoveSystemComponent`](../../../classes/events/errors/systemErrors/systemMetadataErrors/failedRemoveSystemComponent.py) | `SystemMetadataError` | failed remove system component | 500 | 2 |
| [`FailedUpdateSystemDescription`](../../../classes/events/errors/systemErrors/systemMetadataErrors/failedUpdateSystemDescription.py) | `SystemMetadataError` | failed update system description | 500 | 2 |
| [`FailedUpdateSystemExtraData`](../../../classes/events/errors/systemErrors/systemMetadataErrors/failedUpdateSystemExtraData.py) | `SystemMetadataError` | failed update system extra data | 500 | 2 |
| [`FailedUpdateSystemIdentity`](../../../classes/events/errors/systemErrors/systemMetadataErrors/failedUpdateSystemIdentity.py) | `SystemMetadataError` | failed update system identity | 500 | 2 |
| [`FailedUpdateSystemSourceName`](../../../classes/events/errors/systemErrors/systemMetadataErrors/failedUpdateSystemSourceName.py) | `SystemMetadataError` | failed update system source name | 500 | 2 |
| [`SystemComponentAlreadyExists`](../../../classes/events/errors/systemErrors/systemMetadataErrors/systemComponentAlreadyExists.py) | `SystemMetadataError` | system component already exists | 409 | 2 |
| [`SystemComponentNotFound`](../../../classes/events/errors/systemErrors/systemMetadataErrors/systemComponentNotFound.py) | `SystemMetadataError` | system component not found | 404 | 2 |

### systemSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemSerializationError`](../../../classes/events/errors/systemErrors/systemSerializationErrors/systemSerializationError.py) | `ClassSerializationError`, `SystemError` | system serialization error | 500 | 2 |
| [`FailedDeserializeSystem`](../../../classes/events/errors/systemErrors/systemSerializationErrors/failedDeserializeSystem.py) | `SystemSerializationError` | failed deserialize system | 422 | 2 |
| [`FailedSerializeSystem`](../../../classes/events/errors/systemErrors/systemSerializationErrors/failedSerializeSystem.py) | `SystemSerializationError` | failed serialize system | 500 | 2 |

### systemStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStateError`](../../../classes/events/errors/systemErrors/systemStateErrors/systemStateError.py) | `ClassStateError`, `SystemError` | system state error |  | 0 |
| [`FailedActivateSystem`](../../../classes/events/errors/systemErrors/systemStateErrors/failedActivateSystem.py) | `SystemStateError` | failed activate system | 500 | 2 |
| [`FailedChangeSystemPriority`](../../../classes/events/errors/systemErrors/systemStateErrors/failedChangeSystemPriority.py) | `SystemStateError` | failed change system priority | 500 | 2 |
| [`FailedChangeSystemState`](../../../classes/events/errors/systemErrors/systemStateErrors/failedChangeSystemState.py) | `SystemStateError` | failed change system state | 500 | 2 |
| [`FailedCheckSystemConformity`](../../../classes/events/errors/systemErrors/systemStateErrors/failedCheckSystemConformity.py) | `SystemStateError` | failed check system conformity | 500 | 2 |
| [`FailedDisableSystem`](../../../classes/events/errors/systemErrors/systemStateErrors/failedDisableSystem.py) | `SystemStateError` | failed disable system | 500 | 2 |
| [`FailedLockSystem`](../../../classes/events/errors/systemErrors/systemStateErrors/failedLockSystem.py) | `SystemStateError` | failed lock system | 500 | 2 |
| [`FailedUnlockSystem`](../../../classes/events/errors/systemErrors/systemStateErrors/failedUnlockSystem.py) | `SystemStateError` | failed unlock system | 500 | 2 |
| [`SystemActiveError`](../../../classes/events/errors/systemErrors/systemStateErrors/systemActiveError.py) | `SystemStateError` | system active error | 409 | 2 |
| [`SystemInactiveError`](../../../classes/events/errors/systemErrors/systemStateErrors/systemInactiveError.py) | `SystemStateError` | system inactive error | 409 | 2 |
| [`SystemLockedError`](../../../classes/events/errors/systemErrors/systemStateErrors/systemLockedError.py) | `SystemStateError` | system locked error | 423 | 2 |
| [`SystemPriorityError`](../../../classes/events/errors/systemErrors/systemStateErrors/systemPriorityError.py) | `SystemStateError` | system priority error | 403 | 2 |
| [`SystemReadOnlyError`](../../../classes/events/errors/systemErrors/systemStateErrors/systemReadOnlyError.py) | `SystemStateError` | system read only error | 403 | 2 |
| [`SystemUnlockedError`](../../../classes/events/errors/systemErrors/systemStateErrors/systemUnlockedError.py) | `SystemStateError` | system unlocked error | 409 | 2 |

### systemStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemStorageError`](../../../classes/events/errors/systemErrors/systemStorageErrors/systemStorageError.py) | `ClassStorageError`, `SystemError` | system storage error | 500 | 2 |
| [`FailedLoadSystem`](../../../classes/events/errors/systemErrors/systemStorageErrors/failedLoadSystem.py) | `SystemStorageError` | failed load system | 500 | 2 |
| [`FailedRegisterSystem`](../../../classes/events/errors/systemErrors/systemStorageErrors/failedRegisterSystem.py) | `SystemStorageError` | failed register system | 500 | 2 |
| [`FailedSaveSystem`](../../../classes/events/errors/systemErrors/systemStorageErrors/failedSaveSystem.py) | `SystemStorageError` | failed save system | 500 | 2 |
| [`FailedUnregisterSystem`](../../../classes/events/errors/systemErrors/systemStorageErrors/failedUnregisterSystem.py) | `SystemStorageError` | failed unregister system | 500 | 2 |

### systemTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemTagsError`](../../../classes/events/errors/systemErrors/systemTagsErrors/systemTagsError.py) | `ClassTagsError`, `SystemError` | system tags error | 500 | 2 |
| [`FailedAddSystemTag`](../../../classes/events/errors/systemErrors/systemTagsErrors/failedAddSystemTag.py) | `SystemTagsError` | failed add system tag | 500 | 2 |
| [`FailedRemoveSystemTag`](../../../classes/events/errors/systemErrors/systemTagsErrors/failedRemoveSystemTag.py) | `SystemTagsError` | failed remove system tag | 500 | 2 |
| [`FailedUpdateSystemTags`](../../../classes/events/errors/systemErrors/systemTagsErrors/failedUpdateSystemTags.py) | `SystemTagsError` | failed update system tags | 500 | 2 |
