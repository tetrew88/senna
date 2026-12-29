# Référence : events et erreurs, `externalHost`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### externalHostEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostEvent.py) | `HostEvent` | external host event |  | 0 |

### externalHostAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostAccessEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostAccessEvents/externalHostAccessEvent.py) | `HostAccessEvent`, `ExternalHostEvent` | external host access event |  | 0 |
| [`ExternalHostChecksumVerified`](../../../classes/events/hostEvents/externalHostEvents/externalHostAccessEvents/externalHostChecksumVerified.py) | `HostChecksumVerified`, `ExternalHostAccessEvent` | external host checksum verified |  | 0 |
| [`ExternalHostInspected`](../../../classes/events/hostEvents/externalHostEvents/externalHostAccessEvents/externalHostInspected.py) | `HostInspected`, `ExternalHostAccessEvent` | external host inspected |  | 0 |

### externalHostComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostComparisonEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostComparisonEvents/externalHostComparisonEvent.py) | `HostComparisonEvent`, `ExternalHostEvent` | external host comparison event |  | 0 |
| [`ExternalHostDiffChecked`](../../../classes/events/hostEvents/externalHostEvents/externalHostComparisonEvents/externalHostDiffChecked.py) | `HostDiffChecked`, `ExternalHostComparisonEvent` | external host diff checked |  | 0 |
| [`ExternalHostEqualityChecked`](../../../classes/events/hostEvents/externalHostEvents/externalHostComparisonEvents/externalHostEqualityChecked.py) | `HostEqualityChecked`, `ExternalHostComparisonEvent` | external host equality checked |  | 0 |

### externalHostLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostLifeCycleEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostLifeCycleEvent.py) | `HostLifeCycleEvent`, `ExternalHostEvent` | external host life cycle event |  | 0 |
| [`ExternalHostCloned`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostCloned.py) | `HostCloned`, `ExternalHostLifeCycleEvent` | external host cloned |  | 0 |
| [`ExternalHostCreated`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostCreated.py) | `HostCreated`, `ExternalHostLifeCycleEvent` | external host created |  | 0 |
| [`ExternalHostExpired`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostExpired.py) | `HostExpired`, `ExternalHostLifeCycleEvent` | external host expired |  | 0 |
| [`ExternalHostInitialized`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostInitialized.py) | `HostInitialized`, `ExternalHostLifeCycleEvent` | external host initialized |  | 0 |
| [`ExternalHostTimeToLiveUpdated`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostTimeToLiveUpdated.py) | `HostTimeToLiveUpdated`, `ExternalHostLifeCycleEvent` | external host time to live updated |  | 0 |
| [`ExternalHostUpdated`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostUpdated.py) | `HostUpdated`, `ExternalHostLifeCycleEvent` | external host updated |  | 0 |
| [`ExternalHostTimeToLiveResetted`](../../../classes/events/hostEvents/externalHostEvents/externalHostLifeCycleEvents/externalHostTimeToLiveResetted.py) | `HostTimeToLiveResetted`, `ExternalHostTimeToLiveUpdated` | external host time to live resetted |  | 0 |

### externalHostMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostMetadataEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostMetadataEvents/externalHostMetadataEvent.py) | `HostMetadataEvent`, `ExternalHostEvent` | external host metadata event |  | 0 |
| [`ExternalHostDescriptionUpdated`](../../../classes/events/hostEvents/externalHostEvents/externalHostMetadataEvents/externalHostDescriptionUpdated.py) | `HostDescriptionUpdated`, `ExternalHostMetadataEvent` | external host description updated |  | 0 |
| [`ExternalHostExtraDataUpdated`](../../../classes/events/hostEvents/externalHostEvents/externalHostMetadataEvents/externalHostExtraDataUpdated.py) | `HostExtraDataUpdated`, `ExternalHostMetadataEvent` | external host extra data updated |  | 0 |
| [`ExternalHostIdentityUpdated`](../../../classes/events/hostEvents/externalHostEvents/externalHostMetadataEvents/externalHostIdentityUpdated.py) | `HostIdentityUpdated`, `ExternalHostMetadataEvent` | external host identity updated |  | 0 |
| [`ExternalHostSourceNameUpdated`](../../../classes/events/hostEvents/externalHostEvents/externalHostMetadataEvents/externalHostSourceNameUpdated.py) | `HostSourceNameUpdated`, `ExternalHostMetadataEvent` | external host source name updated |  | 0 |

### externalHostSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostSerializationEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostSerializationEvents/externalHostSerializationEvent.py) | `HostSerializationEvent`, `ExternalHostEvent` | external host serialization event |  | 0 |
| [`ExternalHostDeserialized`](../../../classes/events/hostEvents/externalHostEvents/externalHostSerializationEvents/externalHostDeserialized.py) | `HostDeserialized`, `ExternalHostSerializationEvent` | external host deserialized |  | 0 |
| [`ExternalHostSerialized`](../../../classes/events/hostEvents/externalHostEvents/externalHostSerializationEvents/externalHostSerialized.py) | `HostSerialized`, `ExternalHostSerializationEvent` | external host serialized |  | 0 |

### externalHostStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostStateEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostStateEvent.py) | `HostStateEvent`, `ExternalHostEvent` | external host state event |  | 0 |
| [`ExternalHostDiscovered`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostDiscovered.py) | `HostDiscovered`, `ExternalHostStateEvent` | external host discovered |  | 0 |
| [`ExternalHostLost`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostLost.py) | `HostLost`, `ExternalHostStateEvent` | external host lost |  | 0 |
| [`ExternalHostModificationDenied`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostModificationDenied.py) | `HostModificationDenied`, `ExternalHostStateEvent` | external host modification denied |  | 2 |
| [`ExternalHostReachable`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostReachable.py) | `HostReachable`, `ExternalHostStateEvent` | external host reachable |  | 0 |
| [`ExternalHostResponseNormalized`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostResponseNormalized.py) | `HostResponseNormalized`, `ExternalHostStateEvent` | external host response normalized |  | 0 |
| [`ExternalHostSlow`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostSlow.py) | `HostSlow`, `ExternalHostStateEvent` | external host slow |  | 2 |
| [`ExternalHostStateChanged`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostStateChanged.py) | `HostStateChanged`, `ExternalHostStateEvent` | external host state changed |  | 0 |
| [`ExternalHostUnreachable`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostUnreachable.py) | `HostUnreachable`, `ExternalHostStateEvent` | external host unreachable |  | 2 |
| [`ExternalHostActivated`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostActivated.py) | `HostActivated`, `ExternalHostStateChanged` | external host activated |  | 0 |
| [`ExternalHostConformityChecked`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostConformityChecked.py) | `HostConformityChecked`, `ExternalHostStateChanged` | external host conformity checked |  | 0 |
| [`ExternalHostDisabled`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostDisabled.py) | `HostDisabled`, `ExternalHostStateChanged` | external host disabled |  | 0 |
| [`ExternalHostLocked`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostLocked.py) | `HostLocked`, `ExternalHostStateChanged` | external host locked |  | 0 |
| [`ExternalHostPriorityChanged`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostPriorityChanged.py) | `HostPriorityChanged`, `ExternalHostStateChanged` | external host priority changed |  | 0 |
| [`ExternalHostUnlocked`](../../../classes/events/hostEvents/externalHostEvents/externalHostStateEvents/externalHostUnlocked.py) | `HostUnlocked`, `ExternalHostStateChanged` | external host unlocked |  | 0 |

### externalHostStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostStorageEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostStorageEvents/externalHostStorageEvent.py) | `HostStorageEvent`, `ExternalHostEvent` | external host storage event |  | 0 |
| [`ExternalHostLoaded`](../../../classes/events/hostEvents/externalHostEvents/externalHostStorageEvents/externalHostLoaded.py) | `HostLoaded`, `ExternalHostStorageEvent` | external host loaded |  | 0 |
| [`ExternalHostRegistered`](../../../classes/events/hostEvents/externalHostEvents/externalHostStorageEvents/externalHostRegistered.py) | `HostRegistered`, `ExternalHostStorageEvent` | external host registered |  | 0 |
| [`ExternalHostSaved`](../../../classes/events/hostEvents/externalHostEvents/externalHostStorageEvents/externalHostSaved.py) | `HostSaved`, `ExternalHostStorageEvent` | external host saved |  | 0 |
| [`ExternalHostUnregistered`](../../../classes/events/hostEvents/externalHostEvents/externalHostStorageEvents/externalHostUnregistered.py) | `HostUnregistered`, `ExternalHostStorageEvent` | external host unregistered |  | 0 |

### externalHostTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostTagsEvent`](../../../classes/events/hostEvents/externalHostEvents/externalHostTagsEvents/externalHostTagsEvent.py) | `HostTagsEvent`, `ExternalHostEvent` | external host tags event |  | 0 |
| [`ExternalHostTagAdded`](../../../classes/events/hostEvents/externalHostEvents/externalHostTagsEvents/externalHostTagAdded.py) | `HostTagAdded`, `ExternalHostTagsEvent` | external host tag added |  | 0 |
| [`ExternalHostTagRemoved`](../../../classes/events/hostEvents/externalHostEvents/externalHostTagsEvents/externalHostTagRemoved.py) | `HostTagRemoved`, `ExternalHostTagsEvent` | external host tag removed |  | 0 |
| [`ExternalHostTagsUpdated`](../../../classes/events/hostEvents/externalHostEvents/externalHostTagsEvents/externalHostTagsUpdated.py) | `HostTagsUpdated`, `ExternalHostTagsEvent` | external host tags updated |  | 0 |

## Erreurs

### externalHostErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostError.py) | `ExternalHostEvent`, `HostError` | external host error |  | 0 |
| [`ExternalHostAttributeNotConform`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostAttributeNotConform.py) | `HostAttributeNotConform`, `ExternalHostError` | external host attribute not conform | 422 | 2 |
| [`ExternalHostNotConform`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostNotConform.py) | `HostNotConform`, `ExternalHostError` | external host not conform | 422 | 3 |

### externalHostAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostAccessError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostAccessErrors/externalHostAccessError.py) | `HostAccessError`, `ExternalHostError` | external host access error | 403 | 2 |
| [`ExternalHostAccessDenied`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostAccessErrors/externalHostAccessDenied.py) | `HostAccessDenied`, `ExternalHostAccessError` | external host access denied | 403 | 3 |
| [`FailedCheckExternalHostChecksum`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostAccessErrors/failedCheckExternalHostChecksum.py) | `FailedCheckHostChecksum`, `ExternalHostAccessError` | failed check external host checksum | 500 | 2 |
| [`FailedInspectExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostAccessErrors/failedInspectExternalHost.py) | `FailedInspectHost`, `ExternalHostAccessError` | failed inspect external host | 500 | 2 |
| [`InvalidExternalHostChecksum`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostAccessErrors/invalidExternalHostChecksum.py) | `InvalidHostChecksum`, `ExternalHostAccessError` | invalid external host checksum | 422 | 3 |

### externalHostComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostComparisonError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostComparisonErrors/externalHostComparisonError.py) | `HostComparisonError`, `ExternalHostError` | external host comparison error | 500 | 2 |
| [`FailedCheckExternalHostDiff`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostComparisonErrors/failedCheckExternalHostDiff.py) | `FailedCheckHostDiff`, `ExternalHostComparisonError` | failed check external host diff | 500 | 2 |
| [`FailedCheckExternalHostEquality`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostComparisonErrors/failedCheckExternalHostEquality.py) | `FailedCheckHostEquality`, `ExternalHostComparisonError` | failed check external host equality | 500 | 2 |
| [`IncompatibleExternalHostComparison`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostComparisonErrors/incompatibleExternalHostComparison.py) | `IncompatibleHostComparison`, `ExternalHostComparisonError` | incompatible external host comparison | 422 | 2 |

### externalHostLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostLifeCycleError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/externalHostLifeCycleError.py) | `HostLifeCycleError`, `ExternalHostError` | external host life cycle error | 500 | 2 |
| [`ExternalHostExpiredError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/externalHostExpiredError.py) | `HostExpiredError`, `ExternalHostLifeCycleError` | external host expired error | 410 | 2 |
| [`FailedCloneExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/failedCloneExternalHost.py) | `FailedCloneHost`, `ExternalHostLifeCycleError` | failed clone external host | 500 | 2 |
| [`FailedCreateExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/failedCreateExternalHost.py) | `FailedCreateHost`, `ExternalHostLifeCycleError` | failed create external host | 500 | 2 |
| [`FailedInitializeExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/failedInitializeExternalHost.py) | `FailedInitializeHost`, `ExternalHostLifeCycleError` | failed initialize external host | 500 | 2 |
| [`FailedResetExternalHostTimeToLive`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/failedResetExternalHostTimeToLive.py) | `FailedResetHostTimeToLive`, `ExternalHostLifeCycleError` | failed reset external host time to live | 500 | 2 |
| [`FailedUpdateExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/failedUpdateExternalHost.py) | `FailedUpdateHost`, `ExternalHostLifeCycleError` | failed update external host | 500 | 2 |
| [`FailedUpdateExternalHostTimeToLive`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostLifeCycleErrors/failedUpdateExternalHostTimeToLive.py) | `FailedUpdateHostTimeToLive`, `ExternalHostLifeCycleError` | failed update external host time to live | 500 | 2 |

### externalHostMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostMetadataError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostMetadataErrors/externalHostMetadataError.py) | `HostMetadataError`, `ExternalHostError` | external host metadata error | 500 | 2 |
| [`FailedUpdateExternalHostDescription`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostMetadataErrors/failedUpdateExternalHostDescription.py) | `FailedUpdateHostDescription`, `ExternalHostMetadataError` | failed update external host description | 500 | 2 |
| [`FailedUpdateExternalHostExtraData`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostMetadataErrors/failedUpdateExternalHostExtraData.py) | `FailedUpdateHostExtraData`, `ExternalHostMetadataError` | failed update external host extra data | 500 | 2 |
| [`FailedUpdateExternalHostIdentity`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostMetadataErrors/failedUpdateExternalHostIdentity.py) | `FailedUpdateHostIdentity`, `ExternalHostMetadataError` | failed update external host identity | 500 | 2 |
| [`FailedUpdateExternalHostSourceName`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostMetadataErrors/failedUpdateExternalHostSourceName.py) | `FailedUpdateHostSourceName`, `ExternalHostMetadataError` | failed update external host source name | 500 | 2 |

### externalHostSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostSerializationError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostSerializationErrors/externalHostSerializationError.py) | `HostSerializationError`, `ExternalHostError` | external host serialization error | 500 | 2 |
| [`FailedDeserializeExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostSerializationErrors/failedDeserializeExternalHost.py) | `FailedDeserializeHost`, `ExternalHostSerializationError` | failed deserialize external host | 422 | 2 |
| [`FailedSerializeExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostSerializationErrors/failedSerializeExternalHost.py) | `FailedSerializeHost`, `ExternalHostSerializationError` | failed serialize external host | 500 | 2 |

### externalHostStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostStateError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/externalHostStateError.py) | `HostStateError`, `ExternalHostError` | external host state error |  | 0 |
| [`ExternalHostActiveError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/externalHostActiveError.py) | `HostActiveError`, `ExternalHostStateError` | external host active error | 409 | 2 |
| [`ExternalHostInactiveError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/externalHostInactiveError.py) | `HostInactiveError`, `ExternalHostStateError` | external host inactive error | 409 | 2 |
| [`ExternalHostLockedError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/externalHostLockedError.py) | `HostLockedError`, `ExternalHostStateError` | external host locked error | 423 | 2 |
| [`ExternalHostPriorityError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/externalHostPriorityError.py) | `HostPriorityError`, `ExternalHostStateError` | external host priority error | 403 | 2 |
| [`ExternalHostReadOnlyError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/externalHostReadOnlyError.py) | `HostReadOnlyError`, `ExternalHostStateError` | external host read only error | 403 | 2 |
| [`ExternalHostUnlockedError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/externalHostUnlockedError.py) | `HostUnlockedError`, `ExternalHostStateError` | external host unlocked error | 409 | 2 |
| [`FailedActivateExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/failedActivateExternalHost.py) | `FailedActivateHost`, `ExternalHostStateError` | failed activate external host | 500 | 2 |
| [`FailedChangeExternalHostPriority`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/failedChangeExternalHostPriority.py) | `FailedChangeHostPriority`, `ExternalHostStateError` | failed change external host priority | 500 | 2 |
| [`FailedChangeExternalHostState`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/failedChangeExternalHostState.py) | `FailedChangeHostState`, `ExternalHostStateError` | failed change external host state | 500 | 2 |
| [`FailedCheckExternalHostConformity`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/failedCheckExternalHostConformity.py) | `FailedCheckHostConformity`, `ExternalHostStateError` | failed check external host conformity | 500 | 2 |
| [`FailedDisableExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/failedDisableExternalHost.py) | `FailedDisableHost`, `ExternalHostStateError` | failed disable external host | 500 | 2 |
| [`FailedLockExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/failedLockExternalHost.py) | `FailedLockHost`, `ExternalHostStateError` | failed lock external host | 500 | 2 |
| [`FailedUnlockExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStateErrors/failedUnlockExternalHost.py) | `FailedUnlockHost`, `ExternalHostStateError` | failed unlock external host | 500 | 2 |

### externalHostStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostStorageError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStorageErrors/externalHostStorageError.py) | `HostStorageError`, `ExternalHostError` | external host storage error | 500 | 2 |
| [`FailedLoadExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStorageErrors/failedLoadExternalHost.py) | `FailedLoadHost`, `ExternalHostStorageError` | failed load external host | 500 | 2 |
| [`FailedRegisterExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStorageErrors/failedRegisterExternalHost.py) | `FailedRegisterHost`, `ExternalHostStorageError` | failed register external host | 500 | 2 |
| [`FailedSaveExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStorageErrors/failedSaveExternalHost.py) | `FailedSaveHost`, `ExternalHostStorageError` | failed save external host | 500 | 2 |
| [`FailedUnregisterExternalHost`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostStorageErrors/failedUnregisterExternalHost.py) | `FailedUnregisterHost`, `ExternalHostStorageError` | failed unregister external host | 500 | 2 |

### externalHostTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ExternalHostTagsError`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostTagsErrors/externalHostTagsError.py) | `HostTagsError`, `ExternalHostError` | external host tags error | 500 | 2 |
| [`FailedAddExternalHostTag`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostTagsErrors/failedAddExternalHostTag.py) | `FailedAddHostTag`, `ExternalHostTagsError` | failed add external host tag | 500 | 2 |
| [`FailedRemoveExternalHostTag`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostTagsErrors/failedRemoveExternalHostTag.py) | `FailedRemoveHostTag`, `ExternalHostTagsError` | failed remove external host tag | 500 | 2 |
| [`FailedUpdateExternalHostTags`](../../../classes/events/errors/hostErrors/externalHostErrors/externalHostTagsErrors/failedUpdateExternalHostTags.py) | `FailedUpdateHostTags`, `ExternalHostTagsError` | failed update external host tags | 500 | 2 |
