# Référence : events et erreurs, `processor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### processorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorEvent.py) | `SystemComponentEvent` | processor event |  | 0 |

Attributs ajoutés par `ProcessorEvent` :

- `targetProcessorCurrentFrequency` : processorCurrentFrequency of the target processor, in MHz (-1.0: unknown) (float)
- `targetProcessorUsagePercentage` : processorUsagePercentage of the target processor (-1.0: unknown) (float)

### processorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorAccessEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorAccessEvents/processorAccessEvent.py) | `SystemComponentAccessEvent`, `ProcessorEvent` | processor access event |  | 0 |
| [`ProcessorChecksumVerified`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorAccessEvents/processorChecksumVerified.py) | `SystemComponentChecksumVerified`, `ProcessorAccessEvent` | processor checksum verified |  | 0 |
| [`ProcessorInspected`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorAccessEvents/processorInspected.py) | `SystemComponentInspected`, `ProcessorAccessEvent` | processor inspected |  | 0 |

### processorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorComparisonEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorComparisonEvents/processorComparisonEvent.py) | `SystemComponentComparisonEvent`, `ProcessorEvent` | processor comparison event |  | 0 |
| [`ProcessorDiffChecked`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorComparisonEvents/processorDiffChecked.py) | `SystemComponentDiffChecked`, `ProcessorComparisonEvent` | processor diff checked |  | 0 |
| [`ProcessorEqualityChecked`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorComparisonEvents/processorEqualityChecked.py) | `SystemComponentEqualityChecked`, `ProcessorComparisonEvent` | processor equality checked |  | 0 |

### processorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorLifeCycleEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorLifeCycleEvent.py) | `SystemComponentLifeCycleEvent`, `ProcessorEvent` | processor life cycle event |  | 0 |
| [`ProcessorCloned`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorCloned.py) | `SystemComponentCloned`, `ProcessorLifeCycleEvent` | processor cloned |  | 0 |
| [`ProcessorCreated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorCreated.py) | `SystemComponentCreated`, `ProcessorLifeCycleEvent` | processor created |  | 0 |
| [`ProcessorExpired`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorExpired.py) | `SystemComponentExpired`, `ProcessorLifeCycleEvent` | processor expired |  | 0 |
| [`ProcessorInitialized`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorInitialized.py) | `SystemComponentInitialized`, `ProcessorLifeCycleEvent` | processor initialized |  | 0 |
| [`ProcessorRefreshed`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorRefreshed.py) | `SystemComponentRefreshed`, `ProcessorLifeCycleEvent` | processor refreshed |  | 0 |
| [`ProcessorTimeToLiveUpdated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorTimeToLiveUpdated.py) | `SystemComponentTimeToLiveUpdated`, `ProcessorLifeCycleEvent` | processor time to live updated |  | 0 |
| [`ProcessorUpdated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorUpdated.py) | `SystemComponentUpdated`, `ProcessorLifeCycleEvent` | processor updated |  | 0 |
| [`ProcessorTimeToLiveResetted`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorLifeCycleEvents/processorTimeToLiveResetted.py) | `SystemComponentTimeToLiveResetted`, `ProcessorTimeToLiveUpdated` | processor time to live resetted |  | 0 |

### processorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorMetadataEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorMetadataEvents/processorMetadataEvent.py) | `SystemComponentMetadataEvent`, `ProcessorEvent` | processor metadata event |  | 0 |
| [`ProcessorDescriptionUpdated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorMetadataEvents/processorDescriptionUpdated.py) | `SystemComponentDescriptionUpdated`, `ProcessorMetadataEvent` | processor description updated |  | 0 |
| [`ProcessorExtraDataUpdated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorMetadataEvents/processorExtraDataUpdated.py) | `SystemComponentExtraDataUpdated`, `ProcessorMetadataEvent` | processor extra data updated |  | 0 |
| [`ProcessorIdentityUpdated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorMetadataEvents/processorIdentityUpdated.py) | `SystemComponentIdentityUpdated`, `ProcessorMetadataEvent` | processor identity updated |  | 0 |
| [`ProcessorSourceNameUpdated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorMetadataEvents/processorSourceNameUpdated.py) | `SystemComponentSourceNameUpdated`, `ProcessorMetadataEvent` | processor source name updated |  | 0 |

### processorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorSerializationEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorSerializationEvents/processorSerializationEvent.py) | `SystemComponentSerializationEvent`, `ProcessorEvent` | processor serialization event |  | 0 |
| [`ProcessorDeserialized`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorSerializationEvents/processorDeserialized.py) | `SystemComponentDeserialized`, `ProcessorSerializationEvent` | processor deserialized |  | 0 |
| [`ProcessorSerialized`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorSerializationEvents/processorSerialized.py) | `SystemComponentSerialized`, `ProcessorSerializationEvent` | processor serialized |  | 0 |

### processorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorStateEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorStateEvent.py) | `SystemComponentStateEvent`, `ProcessorEvent` | processor state event |  | 0 |
| [`ProcessorLoadNormalized`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorLoadNormalized.py) | `ProcessorStateEvent` | processor load normalized |  | 0 |
| [`ProcessorOverheated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorOverheated.py) | `ProcessorStateEvent` | processor overheated |  | 2 |
| [`ProcessorOverloaded`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorOverloaded.py) | `ProcessorStateEvent` | processor overloaded |  | 2 |
| [`ProcessorTemperatureNormalized`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorTemperatureNormalized.py) | `ProcessorStateEvent` | processor temperature normalized |  | 0 |
| [`ProcessorModificationDenied`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorModificationDenied.py) | `SystemComponentModificationDenied`, `ProcessorStateEvent` | processor modification denied |  | 2 |
| [`ProcessorStateChanged`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorStateChanged.py) | `SystemComponentStateChanged`, `ProcessorStateEvent` | processor state changed |  | 0 |
| [`ProcessorActivated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorActivated.py) | `SystemComponentActivated`, `ProcessorStateChanged` | processor activated |  | 0 |
| [`ProcessorConformityChecked`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorConformityChecked.py) | `SystemComponentConformityChecked`, `ProcessorStateChanged` | processor conformity checked |  | 0 |
| [`ProcessorDisabled`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorDisabled.py) | `SystemComponentDisabled`, `ProcessorStateChanged` | processor disabled |  | 0 |
| [`ProcessorLocked`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorLocked.py) | `SystemComponentLocked`, `ProcessorStateChanged` | processor locked |  | 0 |
| [`ProcessorPriorityChanged`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorPriorityChanged.py) | `SystemComponentPriorityChanged`, `ProcessorStateChanged` | processor priority changed |  | 0 |
| [`ProcessorUnlocked`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStateEvents/processorUnlocked.py) | `SystemComponentUnlocked`, `ProcessorStateChanged` | processor unlocked |  | 0 |

### processorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorStorageEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStorageEvents/processorStorageEvent.py) | `SystemComponentStorageEvent`, `ProcessorEvent` | processor storage event |  | 0 |
| [`ProcessorLoaded`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStorageEvents/processorLoaded.py) | `SystemComponentLoaded`, `ProcessorStorageEvent` | processor loaded |  | 0 |
| [`ProcessorRegistered`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStorageEvents/processorRegistered.py) | `SystemComponentRegistered`, `ProcessorStorageEvent` | processor registered |  | 0 |
| [`ProcessorSaved`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStorageEvents/processorSaved.py) | `SystemComponentSaved`, `ProcessorStorageEvent` | processor saved |  | 0 |
| [`ProcessorUnregistered`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorStorageEvents/processorUnregistered.py) | `SystemComponentUnregistered`, `ProcessorStorageEvent` | processor unregistered |  | 0 |

### processorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorTagsEvent`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorTagsEvents/processorTagsEvent.py) | `SystemComponentTagsEvent`, `ProcessorEvent` | processor tags event |  | 0 |
| [`ProcessorTagAdded`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorTagsEvents/processorTagAdded.py) | `SystemComponentTagAdded`, `ProcessorTagsEvent` | processor tag added |  | 0 |
| [`ProcessorTagRemoved`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorTagsEvents/processorTagRemoved.py) | `SystemComponentTagRemoved`, `ProcessorTagsEvent` | processor tag removed |  | 0 |
| [`ProcessorTagsUpdated`](../../../classes/events/systemEvents/systemComponentEvents/processorEvents/processorTagsEvents/processorTagsUpdated.py) | `SystemComponentTagsUpdated`, `ProcessorTagsEvent` | processor tags updated |  | 0 |

## Erreurs

### processorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorError.py) | `ProcessorEvent`, `SystemComponentError` | processor error |  | 0 |
| [`ProcessorAttributeNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorAttributeNotConform.py) | `SystemComponentAttributeNotConform`, `ProcessorError` | processor attribute not conform | 422 | 2 |
| [`ProcessorNotConform`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorNotConform.py) | `SystemComponentNotConform`, `ProcessorError` | processor not conform | 422 | 3 |

### processorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorAccessError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorAccessErrors/processorAccessError.py) | `SystemComponentAccessError`, `ProcessorError` | processor access error | 403 | 2 |
| [`FailedCheckProcessorChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorAccessErrors/failedCheckProcessorChecksum.py) | `FailedCheckSystemComponentChecksum`, `ProcessorAccessError` | failed check processor checksum | 500 | 2 |
| [`FailedGetProcessorInformations`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorAccessErrors/failedGetProcessorInformations.py) | `FailedGetSystemComponentInformations`, `ProcessorAccessError` | failed get processor informations | 500 | 2 |
| [`FailedInspectProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorAccessErrors/failedInspectProcessor.py) | `FailedInspectSystemComponent`, `ProcessorAccessError` | failed inspect processor | 500 | 2 |
| [`InvalidProcessorChecksum`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorAccessErrors/invalidProcessorChecksum.py) | `InvalidSystemComponentChecksum`, `ProcessorAccessError` | invalid processor checksum | 422 | 3 |
| [`ProcessorAccessDenied`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorAccessErrors/processorAccessDenied.py) | `SystemComponentAccessDenied`, `ProcessorAccessError` | processor access denied | 403 | 3 |

### processorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorComparisonError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorComparisonErrors/processorComparisonError.py) | `SystemComponentComparisonError`, `ProcessorError` | processor comparison error | 500 | 2 |
| [`FailedCheckProcessorDiff`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorComparisonErrors/failedCheckProcessorDiff.py) | `FailedCheckSystemComponentDiff`, `ProcessorComparisonError` | failed check processor diff | 500 | 2 |
| [`FailedCheckProcessorEquality`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorComparisonErrors/failedCheckProcessorEquality.py) | `FailedCheckSystemComponentEquality`, `ProcessorComparisonError` | failed check processor equality | 500 | 2 |
| [`IncompatibleProcessorComparison`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorComparisonErrors/incompatibleProcessorComparison.py) | `IncompatibleSystemComponentComparison`, `ProcessorComparisonError` | incompatible processor comparison | 422 | 2 |

### processorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorLifeCycleError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/processorLifeCycleError.py) | `SystemComponentLifeCycleError`, `ProcessorError` | processor life cycle error | 500 | 2 |
| [`FailedCloneProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/failedCloneProcessor.py) | `FailedCloneSystemComponent`, `ProcessorLifeCycleError` | failed clone processor | 500 | 2 |
| [`FailedCreateProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/failedCreateProcessor.py) | `FailedCreateSystemComponent`, `ProcessorLifeCycleError` | failed create processor | 500 | 2 |
| [`FailedInitializeProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/failedInitializeProcessor.py) | `FailedInitializeSystemComponent`, `ProcessorLifeCycleError` | failed initialize processor | 500 | 2 |
| [`FailedRefreshProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/failedRefreshProcessor.py) | `FailedRefreshSystemComponent`, `ProcessorLifeCycleError` | failed refresh processor | 500 | 2 |
| [`FailedResetProcessorTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/failedResetProcessorTimeToLive.py) | `FailedResetSystemComponentTimeToLive`, `ProcessorLifeCycleError` | failed reset processor time to live | 500 | 2 |
| [`FailedUpdateProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/failedUpdateProcessor.py) | `FailedUpdateSystemComponent`, `ProcessorLifeCycleError` | failed update processor | 500 | 2 |
| [`FailedUpdateProcessorTimeToLive`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/failedUpdateProcessorTimeToLive.py) | `FailedUpdateSystemComponentTimeToLive`, `ProcessorLifeCycleError` | failed update processor time to live | 500 | 2 |
| [`ProcessorExpiredError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorLifeCycleErrors/processorExpiredError.py) | `SystemComponentExpiredError`, `ProcessorLifeCycleError` | processor expired error | 410 | 2 |

### processorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorMetadataError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorMetadataErrors/processorMetadataError.py) | `SystemComponentMetadataError`, `ProcessorError` | processor metadata error | 500 | 2 |
| [`FailedUpdateProcessorDescription`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorMetadataErrors/failedUpdateProcessorDescription.py) | `FailedUpdateSystemComponentDescription`, `ProcessorMetadataError` | failed update processor description | 500 | 2 |
| [`FailedUpdateProcessorExtraData`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorMetadataErrors/failedUpdateProcessorExtraData.py) | `FailedUpdateSystemComponentExtraData`, `ProcessorMetadataError` | failed update processor extra data | 500 | 2 |
| [`FailedUpdateProcessorIdentity`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorMetadataErrors/failedUpdateProcessorIdentity.py) | `FailedUpdateSystemComponentIdentity`, `ProcessorMetadataError` | failed update processor identity | 500 | 2 |
| [`FailedUpdateProcessorSourceName`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorMetadataErrors/failedUpdateProcessorSourceName.py) | `FailedUpdateSystemComponentSourceName`, `ProcessorMetadataError` | failed update processor source name | 500 | 2 |

### processorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorSerializationError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorSerializationErrors/processorSerializationError.py) | `SystemComponentSerializationError`, `ProcessorError` | processor serialization error | 500 | 2 |
| [`FailedDeserializeProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorSerializationErrors/failedDeserializeProcessor.py) | `FailedDeserializeSystemComponent`, `ProcessorSerializationError` | failed deserialize processor | 422 | 2 |
| [`FailedSerializeProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorSerializationErrors/failedSerializeProcessor.py) | `FailedSerializeSystemComponent`, `ProcessorSerializationError` | failed serialize processor | 500 | 2 |

### processorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorStateError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/processorStateError.py) | `SystemComponentStateError`, `ProcessorError` | processor state error |  | 0 |
| [`FailedActivateProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/failedActivateProcessor.py) | `FailedActivateSystemComponent`, `ProcessorStateError` | failed activate processor | 500 | 2 |
| [`FailedChangeProcessorPriority`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/failedChangeProcessorPriority.py) | `FailedChangeSystemComponentPriority`, `ProcessorStateError` | failed change processor priority | 500 | 2 |
| [`FailedChangeProcessorState`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/failedChangeProcessorState.py) | `FailedChangeSystemComponentState`, `ProcessorStateError` | failed change processor state | 500 | 2 |
| [`FailedCheckProcessorConformity`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/failedCheckProcessorConformity.py) | `FailedCheckSystemComponentConformity`, `ProcessorStateError` | failed check processor conformity | 500 | 2 |
| [`FailedDisableProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/failedDisableProcessor.py) | `FailedDisableSystemComponent`, `ProcessorStateError` | failed disable processor | 500 | 2 |
| [`FailedLockProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/failedLockProcessor.py) | `FailedLockSystemComponent`, `ProcessorStateError` | failed lock processor | 500 | 2 |
| [`FailedUnlockProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/failedUnlockProcessor.py) | `FailedUnlockSystemComponent`, `ProcessorStateError` | failed unlock processor | 500 | 2 |
| [`ProcessorActiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/processorActiveError.py) | `SystemComponentActiveError`, `ProcessorStateError` | processor active error | 409 | 2 |
| [`ProcessorInactiveError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/processorInactiveError.py) | `SystemComponentInactiveError`, `ProcessorStateError` | processor inactive error | 409 | 2 |
| [`ProcessorLockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/processorLockedError.py) | `SystemComponentLockedError`, `ProcessorStateError` | processor locked error | 423 | 2 |
| [`ProcessorPriorityError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/processorPriorityError.py) | `SystemComponentPriorityError`, `ProcessorStateError` | processor priority error | 403 | 2 |
| [`ProcessorReadOnlyError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/processorReadOnlyError.py) | `SystemComponentReadOnlyError`, `ProcessorStateError` | processor read only error | 403 | 2 |
| [`ProcessorUnlockedError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStateErrors/processorUnlockedError.py) | `SystemComponentUnlockedError`, `ProcessorStateError` | processor unlocked error | 409 | 2 |

### processorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorStorageError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStorageErrors/processorStorageError.py) | `SystemComponentStorageError`, `ProcessorError` | processor storage error | 500 | 2 |
| [`FailedLoadProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStorageErrors/failedLoadProcessor.py) | `FailedLoadSystemComponent`, `ProcessorStorageError` | failed load processor | 500 | 2 |
| [`FailedRegisterProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStorageErrors/failedRegisterProcessor.py) | `FailedRegisterSystemComponent`, `ProcessorStorageError` | failed register processor | 500 | 2 |
| [`FailedSaveProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStorageErrors/failedSaveProcessor.py) | `FailedSaveSystemComponent`, `ProcessorStorageError` | failed save processor | 500 | 2 |
| [`FailedUnregisterProcessor`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorStorageErrors/failedUnregisterProcessor.py) | `FailedUnregisterSystemComponent`, `ProcessorStorageError` | failed unregister processor | 500 | 2 |

### processorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProcessorTagsError`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorTagsErrors/processorTagsError.py) | `SystemComponentTagsError`, `ProcessorError` | processor tags error | 500 | 2 |
| [`FailedAddProcessorTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorTagsErrors/failedAddProcessorTag.py) | `FailedAddSystemComponentTag`, `ProcessorTagsError` | failed add processor tag | 500 | 2 |
| [`FailedRemoveProcessorTag`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorTagsErrors/failedRemoveProcessorTag.py) | `FailedRemoveSystemComponentTag`, `ProcessorTagsError` | failed remove processor tag | 500 | 2 |
| [`FailedUpdateProcessorTags`](../../../classes/events/errors/systemErrors/systemComponentErrors/processorErrors/processorTagsErrors/failedUpdateProcessorTags.py) | `FailedUpdateSystemComponentTags`, `ProcessorTagsError` | failed update processor tags | 500 | 2 |
