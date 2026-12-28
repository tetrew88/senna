# Référence : events et erreurs, `systemComponent`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### systemComponentEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentEvent.py) | `ClassEvent` | system component event |  | 0 |

Attributs ajoutés par `SystemComponentEvent` :

- `targetComponentName` : componentName of the target system component (str)
- `targetComponentType` : componentType of the target system component (str)
- `targetSystemId` : systemId of the target system component (int)

### systemComponentAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentAccessEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentAccessEvents/systemComponentAccessEvent.py) | `ClassAccessEvent`, `SystemComponentEvent` | system component access event |  | 0 |
| [`SystemComponentChecksumVerified`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentAccessEvents/systemComponentChecksumVerified.py) | `SystemComponentAccessEvent` | system component checksum verified |  | 0 |
| [`SystemComponentInspected`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentAccessEvents/systemComponentInspected.py) | `SystemComponentAccessEvent` | system component inspected |  | 0 |

Attributs ajoutés par `SystemComponentChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### systemComponentComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentComparisonEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentComparisonEvents/systemComponentComparisonEvent.py) | `ClassComparisonEvent`, `SystemComponentEvent` | system component comparison event |  | 0 |
| [`SystemComponentDiffChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentComparisonEvents/systemComponentDiffChecked.py) | `SystemComponentComparisonEvent` | system component diff checked |  | 0 |
| [`SystemComponentEqualityChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentComparisonEvents/systemComponentEqualityChecked.py) | `SystemComponentComparisonEvent` | system component equality checked |  | 0 |

Attributs ajoutés par `SystemComponentDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `SystemComponentEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### systemComponentLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentLifeCycleEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentLifeCycleEvent.py) | `ClassLifeCycleEvent`, `SystemComponentEvent` | system component life cycle event |  | 0 |
| [`SystemComponentCloned`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentCloned.py) | `SystemComponentLifeCycleEvent` | system component cloned |  | 0 |
| [`SystemComponentCreated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentCreated.py) | `SystemComponentLifeCycleEvent` | system component created |  | 0 |
| [`SystemComponentExpired`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentExpired.py) | `SystemComponentLifeCycleEvent` | system component expired |  | 0 |
| [`SystemComponentInitialized`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentInitialized.py) | `SystemComponentLifeCycleEvent` | system component initialized |  | 0 |
| [`SystemComponentRefreshed`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentRefreshed.py) | `SystemComponentLifeCycleEvent` | system component refreshed |  | 0 |
| [`SystemComponentTimeToLiveUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentTimeToLiveUpdated.py) | `SystemComponentLifeCycleEvent` | system component time to live updated |  | 0 |
| [`SystemComponentUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentUpdated.py) | `SystemComponentLifeCycleEvent` | system component updated |  | 0 |
| [`SystemComponentTimeToLiveResetted`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentLifeCycleEvents/systemComponentTimeToLiveResetted.py) | `SystemComponentTimeToLiveUpdated` | system component time to live resetted |  | 0 |

Attributs ajoutés par `SystemComponentCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `SystemComponentTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### systemComponentMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentMetadataEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentMetadataEvents/systemComponentMetadataEvent.py) | `ClassMetadataEvent`, `SystemComponentEvent` | system component metadata event |  | 0 |
| [`SystemComponentDescriptionUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentMetadataEvents/systemComponentDescriptionUpdated.py) | `SystemComponentMetadataEvent` | system component description updated |  | 0 |
| [`SystemComponentExtraDataUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentMetadataEvents/systemComponentExtraDataUpdated.py) | `SystemComponentMetadataEvent` | system component extra data updated |  | 0 |
| [`SystemComponentIdentityUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentMetadataEvents/systemComponentIdentityUpdated.py) | `SystemComponentMetadataEvent` | system component identity updated |  | 0 |
| [`SystemComponentSourceNameUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentMetadataEvents/systemComponentSourceNameUpdated.py) | `SystemComponentMetadataEvent` | system component source name updated |  | 0 |

### systemComponentSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentSerializationEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentSerializationEvents/systemComponentSerializationEvent.py) | `ClassSerializationEvent`, `SystemComponentEvent` | system component serialization event |  | 0 |
| [`SystemComponentDeserialized`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentSerializationEvents/systemComponentDeserialized.py) | `SystemComponentSerializationEvent` | system component deserialized |  | 0 |
| [`SystemComponentSerialized`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentSerializationEvents/systemComponentSerialized.py) | `SystemComponentSerializationEvent` | system component serialized |  | 0 |

### systemComponentStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentStateEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentStateEvent.py) | `ClassStateEvent`, `SystemComponentEvent` | system component state event |  | 0 |
| [`SystemComponentModificationDenied`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentModificationDenied.py) | `SystemComponentStateEvent` | system component modification denied |  | 2 |
| [`SystemComponentStateChanged`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentStateChanged.py) | `SystemComponentStateEvent` | system component state changed |  | 0 |
| [`SystemComponentActivated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentActivated.py) | `SystemComponentStateChanged` | system component activated |  | 0 |
| [`SystemComponentConformityChecked`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentConformityChecked.py) | `SystemComponentStateChanged` | system component conformity checked |  | 0 |
| [`SystemComponentDisabled`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentDisabled.py) | `SystemComponentStateChanged` | system component disabled |  | 0 |
| [`SystemComponentLocked`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentLocked.py) | `SystemComponentStateChanged` | system component locked |  | 0 |
| [`SystemComponentPriorityChanged`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentPriorityChanged.py) | `SystemComponentStateChanged` | system component priority changed |  | 0 |
| [`SystemComponentUnlocked`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStateEvents/systemComponentUnlocked.py) | `SystemComponentStateChanged` | system component unlocked |  | 0 |

### systemComponentStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentStorageEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStorageEvents/systemComponentStorageEvent.py) | `ClassStorageEvent`, `SystemComponentEvent` | system component storage event |  | 0 |
| [`SystemComponentLoaded`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStorageEvents/systemComponentLoaded.py) | `SystemComponentStorageEvent` | system component loaded |  | 0 |
| [`SystemComponentRegistered`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStorageEvents/systemComponentRegistered.py) | `SystemComponentStorageEvent` | system component registered |  | 0 |
| [`SystemComponentSaved`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStorageEvents/systemComponentSaved.py) | `SystemComponentStorageEvent` | system component saved |  | 0 |
| [`SystemComponentUnregistered`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentStorageEvents/systemComponentUnregistered.py) | `SystemComponentStorageEvent` | system component unregistered |  | 0 |

### systemComponentTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentTagsEvent`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentTagsEvents/systemComponentTagsEvent.py) | `ClassTagsEvent`, `SystemComponentEvent` | system component tags event |  | 0 |
| [`SystemComponentTagAdded`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentTagsEvents/systemComponentTagAdded.py) | `SystemComponentTagsEvent` | system component tag added |  | 0 |
| [`SystemComponentTagRemoved`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentTagsEvents/systemComponentTagRemoved.py) | `SystemComponentTagsEvent` | system component tag removed |  | 0 |
| [`SystemComponentTagsUpdated`](../../../classes/events/systemEvents/systemComponentEvents/systemComponentTagsEvents/systemComponentTagsUpdated.py) | `SystemComponentTagsEvent` | system component tags updated |  | 0 |

## Erreurs

### systemComponentErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentError.py) | `SystemComponentEvent`, `ClassError` | system component error |  | 0 |
| [`SystemComponentAttributeNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentAttributeNotConform.py) | `ClassAttributeNotConform`, `SystemComponentError` | system component attribute not conform | 422 | 2 |
| [`SystemComponentNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentNotConform.py) | `ClassNotConform`, `SystemComponentError` | system component not conform | 422 | 3 |

### systemComponentAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentAccessError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentAccessErrors/systemComponentAccessError.py) | `ClassAccessError`, `SystemComponentError` | system component access error | 403 | 2 |
| [`FailedCheckSystemComponentChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentAccessErrors/failedCheckSystemComponentChecksum.py) | `SystemComponentAccessError` | failed check system component checksum | 500 | 2 |
| [`FailedGetSystemComponentInformations`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentAccessErrors/failedGetSystemComponentInformations.py) | `SystemComponentAccessError` | failed get system component informations | 500 | 2 |
| [`FailedInspectSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentAccessErrors/failedInspectSystemComponent.py) | `SystemComponentAccessError` | failed inspect system component | 500 | 2 |
| [`InvalidSystemComponentChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentAccessErrors/invalidSystemComponentChecksum.py) | `SystemComponentAccessError` | invalid system component checksum | 422 | 3 |
| [`SystemComponentAccessDenied`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentAccessErrors/systemComponentAccessDenied.py) | `SystemComponentAccessError` | system component access denied | 403 | 3 |

Attributs ajoutés par `InvalidSystemComponentChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### systemComponentComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentComparisonError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentComparisonErrors/systemComponentComparisonError.py) | `ClassComparisonError`, `SystemComponentError` | system component comparison error | 500 | 2 |
| [`FailedCheckSystemComponentDiff`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentComparisonErrors/failedCheckSystemComponentDiff.py) | `SystemComponentComparisonError` | failed check system component diff | 500 | 2 |
| [`FailedCheckSystemComponentEquality`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentComparisonErrors/failedCheckSystemComponentEquality.py) | `SystemComponentComparisonError` | failed check system component equality | 500 | 2 |
| [`IncompatibleSystemComponentComparison`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentComparisonErrors/incompatibleSystemComponentComparison.py) | `SystemComponentComparisonError` | incompatible system component comparison | 422 | 2 |

### systemComponentLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentLifeCycleError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/systemComponentLifeCycleError.py) | `ClassLifeCycleError`, `SystemComponentError` | system component life cycle error | 500 | 2 |
| [`FailedCloneSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/failedCloneSystemComponent.py) | `SystemComponentLifeCycleError` | failed clone system component | 500 | 2 |
| [`FailedCreateSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/failedCreateSystemComponent.py) | `SystemComponentLifeCycleError` | failed create system component | 500 | 2 |
| [`FailedInitializeSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/failedInitializeSystemComponent.py) | `SystemComponentLifeCycleError` | failed initialize system component | 500 | 2 |
| [`FailedRefreshSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/failedRefreshSystemComponent.py) | `SystemComponentLifeCycleError` | failed refresh system component | 500 | 2 |
| [`FailedResetSystemComponentTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/failedResetSystemComponentTimeToLive.py) | `SystemComponentLifeCycleError` | failed reset system component time to live | 500 | 2 |
| [`FailedUpdateSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/failedUpdateSystemComponent.py) | `SystemComponentLifeCycleError` | failed update system component | 500 | 2 |
| [`FailedUpdateSystemComponentTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/failedUpdateSystemComponentTimeToLive.py) | `SystemComponentLifeCycleError` | failed update system component time to live | 500 | 2 |
| [`SystemComponentExpiredError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentLifeCycleErrors/systemComponentExpiredError.py) | `SystemComponentLifeCycleError` | system component expired error | 410 | 2 |

### systemComponentMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentMetadataError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentMetadataErrors/systemComponentMetadataError.py) | `ClassMetadataError`, `SystemComponentError` | system component metadata error | 500 | 2 |
| [`FailedUpdateSystemComponentDescription`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentMetadataErrors/failedUpdateSystemComponentDescription.py) | `SystemComponentMetadataError` | failed update system component description | 500 | 2 |
| [`FailedUpdateSystemComponentExtraData`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentMetadataErrors/failedUpdateSystemComponentExtraData.py) | `SystemComponentMetadataError` | failed update system component extra data | 500 | 2 |
| [`FailedUpdateSystemComponentIdentity`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentMetadataErrors/failedUpdateSystemComponentIdentity.py) | `SystemComponentMetadataError` | failed update system component identity | 500 | 2 |
| [`FailedUpdateSystemComponentSourceName`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentMetadataErrors/failedUpdateSystemComponentSourceName.py) | `SystemComponentMetadataError` | failed update system component source name | 500 | 2 |

### systemComponentSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentSerializationError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentSerializationErrors/systemComponentSerializationError.py) | `ClassSerializationError`, `SystemComponentError` | system component serialization error | 500 | 2 |
| [`FailedDeserializeSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentSerializationErrors/failedDeserializeSystemComponent.py) | `SystemComponentSerializationError` | failed deserialize system component | 422 | 2 |
| [`FailedSerializeSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentSerializationErrors/failedSerializeSystemComponent.py) | `SystemComponentSerializationError` | failed serialize system component | 500 | 2 |

### systemComponentStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentStateError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/systemComponentStateError.py) | `ClassStateError`, `SystemComponentError` | system component state error |  | 0 |
| [`FailedActivateSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/failedActivateSystemComponent.py) | `SystemComponentStateError` | failed activate system component | 500 | 2 |
| [`FailedChangeSystemComponentPriority`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/failedChangeSystemComponentPriority.py) | `SystemComponentStateError` | failed change system component priority | 500 | 2 |
| [`FailedChangeSystemComponentState`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/failedChangeSystemComponentState.py) | `SystemComponentStateError` | failed change system component state | 500 | 2 |
| [`FailedCheckSystemComponentConformity`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/failedCheckSystemComponentConformity.py) | `SystemComponentStateError` | failed check system component conformity | 500 | 2 |
| [`FailedDisableSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/failedDisableSystemComponent.py) | `SystemComponentStateError` | failed disable system component | 500 | 2 |
| [`FailedLockSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/failedLockSystemComponent.py) | `SystemComponentStateError` | failed lock system component | 500 | 2 |
| [`FailedUnlockSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/failedUnlockSystemComponent.py) | `SystemComponentStateError` | failed unlock system component | 500 | 2 |
| [`SystemComponentActiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/systemComponentActiveError.py) | `SystemComponentStateError` | system component active error | 409 | 2 |
| [`SystemComponentInactiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/systemComponentInactiveError.py) | `SystemComponentStateError` | system component inactive error | 409 | 2 |
| [`SystemComponentLockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/systemComponentLockedError.py) | `SystemComponentStateError` | system component locked error | 423 | 2 |
| [`SystemComponentPriorityError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/systemComponentPriorityError.py) | `SystemComponentStateError` | system component priority error | 403 | 2 |
| [`SystemComponentReadOnlyError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/systemComponentReadOnlyError.py) | `SystemComponentStateError` | system component read only error | 403 | 2 |
| [`SystemComponentUnlockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStateErrors/systemComponentUnlockedError.py) | `SystemComponentStateError` | system component unlocked error | 409 | 2 |

### systemComponentStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentStorageError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStorageErrors/systemComponentStorageError.py) | `ClassStorageError`, `SystemComponentError` | system component storage error | 500 | 2 |
| [`FailedLoadSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStorageErrors/failedLoadSystemComponent.py) | `SystemComponentStorageError` | failed load system component | 500 | 2 |
| [`FailedRegisterSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStorageErrors/failedRegisterSystemComponent.py) | `SystemComponentStorageError` | failed register system component | 500 | 2 |
| [`FailedSaveSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStorageErrors/failedSaveSystemComponent.py) | `SystemComponentStorageError` | failed save system component | 500 | 2 |
| [`FailedUnregisterSystemComponent`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentStorageErrors/failedUnregisterSystemComponent.py) | `SystemComponentStorageError` | failed unregister system component | 500 | 2 |

### systemComponentTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SystemComponentTagsError`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentTagsErrors/systemComponentTagsError.py) | `ClassTagsError`, `SystemComponentError` | system component tags error | 500 | 2 |
| [`FailedAddSystemComponentTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentTagsErrors/failedAddSystemComponentTag.py) | `SystemComponentTagsError` | failed add system component tag | 500 | 2 |
| [`FailedRemoveSystemComponentTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentTagsErrors/failedRemoveSystemComponentTag.py) | `SystemComponentTagsError` | failed remove system component tag | 500 | 2 |
| [`FailedUpdateSystemComponentTags`](../../../classes/events/errors/systemErrors/systemComponentErrors/systemComponentTagsErrors/failedUpdateSystemComponentTags.py) | `SystemComponentTagsError` | failed update system component tags | 500 | 2 |
