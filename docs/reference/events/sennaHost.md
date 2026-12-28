# Référence : events et erreurs, `sennaHost`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### sennaHostEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostEvent.py) | `HostEvent` | senna host event |  | 0 |

### sennaHostAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostAccessEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostAccessEvents/sennaHostAccessEvent.py) | `HostAccessEvent`, `SennaHostEvent` | senna host access event |  | 0 |
| [`SennaHostChecksumVerified`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostAccessEvents/sennaHostChecksumVerified.py) | `HostChecksumVerified`, `SennaHostAccessEvent` | senna host checksum verified |  | 0 |
| [`SennaHostInspected`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostAccessEvents/sennaHostInspected.py) | `HostInspected`, `SennaHostAccessEvent` | senna host inspected |  | 0 |

### sennaHostComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostComparisonEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostComparisonEvents/sennaHostComparisonEvent.py) | `HostComparisonEvent`, `SennaHostEvent` | senna host comparison event |  | 0 |
| [`SennaHostDiffChecked`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostComparisonEvents/sennaHostDiffChecked.py) | `HostDiffChecked`, `SennaHostComparisonEvent` | senna host diff checked |  | 0 |
| [`SennaHostEqualityChecked`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostComparisonEvents/sennaHostEqualityChecked.py) | `HostEqualityChecked`, `SennaHostComparisonEvent` | senna host equality checked |  | 0 |

### sennaHostLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostLifeCycleEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostLifeCycleEvent.py) | `HostLifeCycleEvent`, `SennaHostEvent` | senna host life cycle event |  | 0 |
| [`SennaHostCloned`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostCloned.py) | `HostCloned`, `SennaHostLifeCycleEvent` | senna host cloned |  | 0 |
| [`SennaHostCreated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostCreated.py) | `HostCreated`, `SennaHostLifeCycleEvent` | senna host created |  | 0 |
| [`SennaHostExpired`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostExpired.py) | `HostExpired`, `SennaHostLifeCycleEvent` | senna host expired |  | 0 |
| [`SennaHostInitialized`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostInitialized.py) | `HostInitialized`, `SennaHostLifeCycleEvent` | senna host initialized |  | 0 |
| [`SennaHostTimeToLiveUpdated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostTimeToLiveUpdated.py) | `HostTimeToLiveUpdated`, `SennaHostLifeCycleEvent` | senna host time to live updated |  | 0 |
| [`SennaHostUpdated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostUpdated.py) | `HostUpdated`, `SennaHostLifeCycleEvent` | senna host updated |  | 0 |
| [`SennaHostTimeToLiveResetted`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostLifeCycleEvents/sennaHostTimeToLiveResetted.py) | `HostTimeToLiveResetted`, `SennaHostTimeToLiveUpdated` | senna host time to live resetted |  | 0 |

### sennaHostMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostMetadataEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostMetadataEvents/sennaHostMetadataEvent.py) | `HostMetadataEvent`, `SennaHostEvent` | senna host metadata event |  | 0 |
| [`SennaHostDescriptionUpdated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostMetadataEvents/sennaHostDescriptionUpdated.py) | `HostDescriptionUpdated`, `SennaHostMetadataEvent` | senna host description updated |  | 0 |
| [`SennaHostExtraDataUpdated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostMetadataEvents/sennaHostExtraDataUpdated.py) | `HostExtraDataUpdated`, `SennaHostMetadataEvent` | senna host extra data updated |  | 0 |
| [`SennaHostIdentityUpdated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostMetadataEvents/sennaHostIdentityUpdated.py) | `HostIdentityUpdated`, `SennaHostMetadataEvent` | senna host identity updated |  | 0 |
| [`SennaHostSourceNameUpdated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostMetadataEvents/sennaHostSourceNameUpdated.py) | `HostSourceNameUpdated`, `SennaHostMetadataEvent` | senna host source name updated |  | 0 |

### sennaHostSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostSerializationEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostSerializationEvents/sennaHostSerializationEvent.py) | `HostSerializationEvent`, `SennaHostEvent` | senna host serialization event |  | 0 |
| [`SennaHostDeserialized`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostSerializationEvents/sennaHostDeserialized.py) | `HostDeserialized`, `SennaHostSerializationEvent` | senna host deserialized |  | 0 |
| [`SennaHostSerialized`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostSerializationEvents/sennaHostSerialized.py) | `HostSerialized`, `SennaHostSerializationEvent` | senna host serialized |  | 0 |

### sennaHostStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostStateEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostStateEvent.py) | `HostStateEvent`, `SennaHostEvent` | senna host state event |  | 0 |
| [`SennaHostDiscovered`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostDiscovered.py) | `HostDiscovered`, `SennaHostStateEvent` | senna host discovered |  | 0 |
| [`SennaHostLost`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostLost.py) | `HostLost`, `SennaHostStateEvent` | senna host lost |  | 0 |
| [`SennaHostModificationDenied`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostModificationDenied.py) | `HostModificationDenied`, `SennaHostStateEvent` | senna host modification denied |  | 2 |
| [`SennaHostReachable`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostReachable.py) | `HostReachable`, `SennaHostStateEvent` | senna host reachable |  | 0 |
| [`SennaHostResponseNormalized`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostResponseNormalized.py) | `HostResponseNormalized`, `SennaHostStateEvent` | senna host response normalized |  | 0 |
| [`SennaHostSlow`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostSlow.py) | `HostSlow`, `SennaHostStateEvent` | senna host slow |  | 2 |
| [`SennaHostStateChanged`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostStateChanged.py) | `HostStateChanged`, `SennaHostStateEvent` | senna host state changed |  | 0 |
| [`SennaHostUnreachable`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostUnreachable.py) | `HostUnreachable`, `SennaHostStateEvent` | senna host unreachable |  | 2 |
| [`SennaHostActivated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostActivated.py) | `HostActivated`, `SennaHostStateChanged` | senna host activated |  | 0 |
| [`SennaHostConformityChecked`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostConformityChecked.py) | `HostConformityChecked`, `SennaHostStateChanged` | senna host conformity checked |  | 0 |
| [`SennaHostDisabled`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostDisabled.py) | `HostDisabled`, `SennaHostStateChanged` | senna host disabled |  | 0 |
| [`SennaHostLocked`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostLocked.py) | `HostLocked`, `SennaHostStateChanged` | senna host locked |  | 0 |
| [`SennaHostPriorityChanged`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostPriorityChanged.py) | `HostPriorityChanged`, `SennaHostStateChanged` | senna host priority changed |  | 0 |
| [`SennaHostUnlocked`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStateEvents/sennaHostUnlocked.py) | `HostUnlocked`, `SennaHostStateChanged` | senna host unlocked |  | 0 |

### sennaHostStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostStorageEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStorageEvents/sennaHostStorageEvent.py) | `HostStorageEvent`, `SennaHostEvent` | senna host storage event |  | 0 |
| [`SennaHostLoaded`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStorageEvents/sennaHostLoaded.py) | `HostLoaded`, `SennaHostStorageEvent` | senna host loaded |  | 0 |
| [`SennaHostRegistered`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStorageEvents/sennaHostRegistered.py) | `HostRegistered`, `SennaHostStorageEvent` | senna host registered |  | 0 |
| [`SennaHostSaved`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStorageEvents/sennaHostSaved.py) | `HostSaved`, `SennaHostStorageEvent` | senna host saved |  | 0 |
| [`SennaHostUnregistered`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostStorageEvents/sennaHostUnregistered.py) | `HostUnregistered`, `SennaHostStorageEvent` | senna host unregistered |  | 0 |

### sennaHostTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostTagsEvent`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostTagsEvents/sennaHostTagsEvent.py) | `HostTagsEvent`, `SennaHostEvent` | senna host tags event |  | 0 |
| [`SennaHostTagAdded`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostTagsEvents/sennaHostTagAdded.py) | `HostTagAdded`, `SennaHostTagsEvent` | senna host tag added |  | 0 |
| [`SennaHostTagRemoved`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostTagsEvents/sennaHostTagRemoved.py) | `HostTagRemoved`, `SennaHostTagsEvent` | senna host tag removed |  | 0 |
| [`SennaHostTagsUpdated`](../../../classes/events/hostEvents/sennaHostEvents/sennaHostTagsEvents/sennaHostTagsUpdated.py) | `HostTagsUpdated`, `SennaHostTagsEvent` | senna host tags updated |  | 0 |

## Erreurs

### sennaHostErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostError.py) | `SennaHostEvent`, `HostError` | senna host error |  | 0 |
| [`SennaHostAttributeNotConform`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostAttributeNotConform.py) | `HostAttributeNotConform`, `SennaHostError` | senna host attribute not conform | 422 | 2 |
| [`SennaHostNotConform`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostNotConform.py) | `HostNotConform`, `SennaHostError` | senna host not conform | 422 | 3 |

### sennaHostAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostAccessError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostAccessErrors/sennaHostAccessError.py) | `HostAccessError`, `SennaHostError` | senna host access error | 403 | 2 |
| [`FailedCheckSennaHostChecksum`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostAccessErrors/failedCheckSennaHostChecksum.py) | `FailedCheckHostChecksum`, `SennaHostAccessError` | failed check senna host checksum | 500 | 2 |
| [`FailedInspectSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostAccessErrors/failedInspectSennaHost.py) | `FailedInspectHost`, `SennaHostAccessError` | failed inspect senna host | 500 | 2 |
| [`InvalidSennaHostChecksum`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostAccessErrors/invalidSennaHostChecksum.py) | `InvalidHostChecksum`, `SennaHostAccessError` | invalid senna host checksum | 422 | 3 |
| [`SennaHostAccessDenied`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostAccessErrors/sennaHostAccessDenied.py) | `HostAccessDenied`, `SennaHostAccessError` | senna host access denied | 403 | 3 |

### sennaHostComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostComparisonError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostComparisonErrors/sennaHostComparisonError.py) | `HostComparisonError`, `SennaHostError` | senna host comparison error | 500 | 2 |
| [`FailedCheckSennaHostDiff`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostComparisonErrors/failedCheckSennaHostDiff.py) | `FailedCheckHostDiff`, `SennaHostComparisonError` | failed check senna host diff | 500 | 2 |
| [`FailedCheckSennaHostEquality`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostComparisonErrors/failedCheckSennaHostEquality.py) | `FailedCheckHostEquality`, `SennaHostComparisonError` | failed check senna host equality | 500 | 2 |
| [`IncompatibleSennaHostComparison`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostComparisonErrors/incompatibleSennaHostComparison.py) | `IncompatibleHostComparison`, `SennaHostComparisonError` | incompatible senna host comparison | 422 | 2 |

### sennaHostLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostLifeCycleError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/sennaHostLifeCycleError.py) | `HostLifeCycleError`, `SennaHostError` | senna host life cycle error | 500 | 2 |
| [`FailedCloneSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/failedCloneSennaHost.py) | `FailedCloneHost`, `SennaHostLifeCycleError` | failed clone senna host | 500 | 2 |
| [`FailedCreateSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/failedCreateSennaHost.py) | `FailedCreateHost`, `SennaHostLifeCycleError` | failed create senna host | 500 | 2 |
| [`FailedInitializeSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/failedInitializeSennaHost.py) | `FailedInitializeHost`, `SennaHostLifeCycleError` | failed initialize senna host | 500 | 2 |
| [`FailedResetSennaHostTimeToLive`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/failedResetSennaHostTimeToLive.py) | `FailedResetHostTimeToLive`, `SennaHostLifeCycleError` | failed reset senna host time to live | 500 | 2 |
| [`FailedUpdateSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/failedUpdateSennaHost.py) | `FailedUpdateHost`, `SennaHostLifeCycleError` | failed update senna host | 500 | 2 |
| [`FailedUpdateSennaHostTimeToLive`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/failedUpdateSennaHostTimeToLive.py) | `FailedUpdateHostTimeToLive`, `SennaHostLifeCycleError` | failed update senna host time to live | 500 | 2 |
| [`SennaHostExpiredError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostLifeCycleErrors/sennaHostExpiredError.py) | `HostExpiredError`, `SennaHostLifeCycleError` | senna host expired error | 410 | 2 |

### sennaHostMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostMetadataError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostMetadataErrors/sennaHostMetadataError.py) | `HostMetadataError`, `SennaHostError` | senna host metadata error | 500 | 2 |
| [`FailedUpdateSennaHostDescription`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostMetadataErrors/failedUpdateSennaHostDescription.py) | `FailedUpdateHostDescription`, `SennaHostMetadataError` | failed update senna host description | 500 | 2 |
| [`FailedUpdateSennaHostExtraData`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostMetadataErrors/failedUpdateSennaHostExtraData.py) | `FailedUpdateHostExtraData`, `SennaHostMetadataError` | failed update senna host extra data | 500 | 2 |
| [`FailedUpdateSennaHostIdentity`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostMetadataErrors/failedUpdateSennaHostIdentity.py) | `FailedUpdateHostIdentity`, `SennaHostMetadataError` | failed update senna host identity | 500 | 2 |
| [`FailedUpdateSennaHostSourceName`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostMetadataErrors/failedUpdateSennaHostSourceName.py) | `FailedUpdateHostSourceName`, `SennaHostMetadataError` | failed update senna host source name | 500 | 2 |

### sennaHostSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostSerializationError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostSerializationErrors/sennaHostSerializationError.py) | `HostSerializationError`, `SennaHostError` | senna host serialization error | 500 | 2 |
| [`FailedDeserializeSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostSerializationErrors/failedDeserializeSennaHost.py) | `FailedDeserializeHost`, `SennaHostSerializationError` | failed deserialize senna host | 422 | 2 |
| [`FailedSerializeSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostSerializationErrors/failedSerializeSennaHost.py) | `FailedSerializeHost`, `SennaHostSerializationError` | failed serialize senna host | 500 | 2 |

### sennaHostStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostStateError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/sennaHostStateError.py) | `HostStateError`, `SennaHostError` | senna host state error |  | 0 |
| [`FailedActivateSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/failedActivateSennaHost.py) | `FailedActivateHost`, `SennaHostStateError` | failed activate senna host | 500 | 2 |
| [`FailedChangeSennaHostPriority`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/failedChangeSennaHostPriority.py) | `FailedChangeHostPriority`, `SennaHostStateError` | failed change senna host priority | 500 | 2 |
| [`FailedChangeSennaHostState`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/failedChangeSennaHostState.py) | `FailedChangeHostState`, `SennaHostStateError` | failed change senna host state | 500 | 2 |
| [`FailedCheckSennaHostConformity`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/failedCheckSennaHostConformity.py) | `FailedCheckHostConformity`, `SennaHostStateError` | failed check senna host conformity | 500 | 2 |
| [`FailedDisableSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/failedDisableSennaHost.py) | `FailedDisableHost`, `SennaHostStateError` | failed disable senna host | 500 | 2 |
| [`FailedLockSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/failedLockSennaHost.py) | `FailedLockHost`, `SennaHostStateError` | failed lock senna host | 500 | 2 |
| [`FailedUnlockSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/failedUnlockSennaHost.py) | `FailedUnlockHost`, `SennaHostStateError` | failed unlock senna host | 500 | 2 |
| [`SennaHostActiveError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/sennaHostActiveError.py) | `HostActiveError`, `SennaHostStateError` | senna host active error | 409 | 2 |
| [`SennaHostInactiveError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/sennaHostInactiveError.py) | `HostInactiveError`, `SennaHostStateError` | senna host inactive error | 409 | 2 |
| [`SennaHostLockedError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/sennaHostLockedError.py) | `HostLockedError`, `SennaHostStateError` | senna host locked error | 423 | 2 |
| [`SennaHostPriorityError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/sennaHostPriorityError.py) | `HostPriorityError`, `SennaHostStateError` | senna host priority error | 403 | 2 |
| [`SennaHostReadOnlyError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/sennaHostReadOnlyError.py) | `HostReadOnlyError`, `SennaHostStateError` | senna host read only error | 403 | 2 |
| [`SennaHostUnlockedError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStateErrors/sennaHostUnlockedError.py) | `HostUnlockedError`, `SennaHostStateError` | senna host unlocked error | 409 | 2 |

### sennaHostStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostStorageError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStorageErrors/sennaHostStorageError.py) | `HostStorageError`, `SennaHostError` | senna host storage error | 500 | 2 |
| [`FailedLoadSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStorageErrors/failedLoadSennaHost.py) | `FailedLoadHost`, `SennaHostStorageError` | failed load senna host | 500 | 2 |
| [`FailedRegisterSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStorageErrors/failedRegisterSennaHost.py) | `FailedRegisterHost`, `SennaHostStorageError` | failed register senna host | 500 | 2 |
| [`FailedSaveSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStorageErrors/failedSaveSennaHost.py) | `FailedSaveHost`, `SennaHostStorageError` | failed save senna host | 500 | 2 |
| [`FailedUnregisterSennaHost`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostStorageErrors/failedUnregisterSennaHost.py) | `FailedUnregisterHost`, `SennaHostStorageError` | failed unregister senna host | 500 | 2 |

### sennaHostTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`SennaHostTagsError`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostTagsErrors/sennaHostTagsError.py) | `HostTagsError`, `SennaHostError` | senna host tags error | 500 | 2 |
| [`FailedAddSennaHostTag`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostTagsErrors/failedAddSennaHostTag.py) | `FailedAddHostTag`, `SennaHostTagsError` | failed add senna host tag | 500 | 2 |
| [`FailedRemoveSennaHostTag`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostTagsErrors/failedRemoveSennaHostTag.py) | `FailedRemoveHostTag`, `SennaHostTagsError` | failed remove senna host tag | 500 | 2 |
| [`FailedUpdateSennaHostTags`](../../../classes/events/errors/hostErrors/sennaHostErrors/sennaHostTagsErrors/failedUpdateSennaHostTags.py) | `FailedUpdateHostTags`, `SennaHostTagsError` | failed update senna host tags | 500 | 2 |
