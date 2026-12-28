# Référence : events et erreurs, `host`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### hostEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostEvent`](../../../classes/events/hostEvents/hostEvent.py) | `ClassEvent` | host event |  | 0 |

Attributs ajoutés par `HostEvent` :

- `targetHostName` : hostName of the target host (str)
- `targetHostState` : hostState of the target host (str)

### hostAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostAccessEvent`](../../../classes/events/hostEvents/hostAccessEvents/hostAccessEvent.py) | `ClassAccessEvent`, `HostEvent` | host access event |  | 0 |
| [`HostChecksumVerified`](../../../classes/events/hostEvents/hostAccessEvents/hostChecksumVerified.py) | `HostAccessEvent` | host checksum verified |  | 0 |
| [`HostInspected`](../../../classes/events/hostEvents/hostAccessEvents/hostInspected.py) | `HostAccessEvent` | host inspected |  | 0 |

Attributs ajoutés par `HostChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### hostComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostComparisonEvent`](../../../classes/events/hostEvents/hostComparisonEvents/hostComparisonEvent.py) | `ClassComparisonEvent`, `HostEvent` | host comparison event |  | 0 |
| [`HostDiffChecked`](../../../classes/events/hostEvents/hostComparisonEvents/hostDiffChecked.py) | `HostComparisonEvent` | host diff checked |  | 0 |
| [`HostEqualityChecked`](../../../classes/events/hostEvents/hostComparisonEvents/hostEqualityChecked.py) | `HostComparisonEvent` | host equality checked |  | 0 |

Attributs ajoutés par `HostDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `HostEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### hostLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostLifeCycleEvent`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostLifeCycleEvent.py) | `ClassLifeCycleEvent`, `HostEvent` | host life cycle event |  | 0 |
| [`HostCloned`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostCloned.py) | `HostLifeCycleEvent` | host cloned |  | 0 |
| [`HostCreated`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostCreated.py) | `HostLifeCycleEvent` | host created |  | 0 |
| [`HostExpired`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostExpired.py) | `HostLifeCycleEvent` | host expired |  | 0 |
| [`HostInitialized`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostInitialized.py) | `HostLifeCycleEvent` | host initialized |  | 0 |
| [`HostTimeToLiveUpdated`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostTimeToLiveUpdated.py) | `HostLifeCycleEvent` | host time to live updated |  | 0 |
| [`HostUpdated`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostUpdated.py) | `HostLifeCycleEvent` | host updated |  | 0 |
| [`HostTimeToLiveResetted`](../../../classes/events/hostEvents/hostLifeCycleEvents/hostTimeToLiveResetted.py) | `HostTimeToLiveUpdated` | host time to live resetted |  | 0 |

Attributs ajoutés par `HostCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `HostTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### hostMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostMetadataEvent`](../../../classes/events/hostEvents/hostMetadataEvents/hostMetadataEvent.py) | `ClassMetadataEvent`, `HostEvent` | host metadata event |  | 0 |
| [`HostDescriptionUpdated`](../../../classes/events/hostEvents/hostMetadataEvents/hostDescriptionUpdated.py) | `HostMetadataEvent` | host description updated |  | 0 |
| [`HostExtraDataUpdated`](../../../classes/events/hostEvents/hostMetadataEvents/hostExtraDataUpdated.py) | `HostMetadataEvent` | host extra data updated |  | 0 |
| [`HostIdentityUpdated`](../../../classes/events/hostEvents/hostMetadataEvents/hostIdentityUpdated.py) | `HostMetadataEvent` | host identity updated |  | 0 |
| [`HostSourceNameUpdated`](../../../classes/events/hostEvents/hostMetadataEvents/hostSourceNameUpdated.py) | `HostMetadataEvent` | host source name updated |  | 0 |

### hostSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostSerializationEvent`](../../../classes/events/hostEvents/hostSerializationEvents/hostSerializationEvent.py) | `ClassSerializationEvent`, `HostEvent` | host serialization event |  | 0 |
| [`HostDeserialized`](../../../classes/events/hostEvents/hostSerializationEvents/hostDeserialized.py) | `HostSerializationEvent` | host deserialized |  | 0 |
| [`HostSerialized`](../../../classes/events/hostEvents/hostSerializationEvents/hostSerialized.py) | `HostSerializationEvent` | host serialized |  | 0 |

### hostStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostStateEvent`](../../../classes/events/hostEvents/hostStateEvents/hostStateEvent.py) | `ClassStateEvent`, `HostEvent` | host state event |  | 0 |
| [`HostDiscovered`](../../../classes/events/hostEvents/hostStateEvents/hostDiscovered.py) | `HostStateEvent` | host discovered |  | 0 |
| [`HostLost`](../../../classes/events/hostEvents/hostStateEvents/hostLost.py) | `HostStateEvent` | host lost |  | 0 |
| [`HostModificationDenied`](../../../classes/events/hostEvents/hostStateEvents/hostModificationDenied.py) | `HostStateEvent` | host modification denied |  | 2 |
| [`HostReachable`](../../../classes/events/hostEvents/hostStateEvents/hostReachable.py) | `HostStateEvent` | host reachable |  | 0 |
| [`HostResponseNormalized`](../../../classes/events/hostEvents/hostStateEvents/hostResponseNormalized.py) | `HostStateEvent` | host response normalized |  | 0 |
| [`HostSlow`](../../../classes/events/hostEvents/hostStateEvents/hostSlow.py) | `HostStateEvent` | host slow |  | 2 |
| [`HostStateChanged`](../../../classes/events/hostEvents/hostStateEvents/hostStateChanged.py) | `HostStateEvent` | host state changed |  | 0 |
| [`HostUnreachable`](../../../classes/events/hostEvents/hostStateEvents/hostUnreachable.py) | `HostStateEvent` | host unreachable |  | 2 |
| [`HostActivated`](../../../classes/events/hostEvents/hostStateEvents/hostActivated.py) | `HostStateChanged` | host activated |  | 0 |
| [`HostConformityChecked`](../../../classes/events/hostEvents/hostStateEvents/hostConformityChecked.py) | `HostStateChanged` | host conformity checked |  | 0 |
| [`HostDisabled`](../../../classes/events/hostEvents/hostStateEvents/hostDisabled.py) | `HostStateChanged` | host disabled |  | 0 |
| [`HostLocked`](../../../classes/events/hostEvents/hostStateEvents/hostLocked.py) | `HostStateChanged` | host locked |  | 0 |
| [`HostPriorityChanged`](../../../classes/events/hostEvents/hostStateEvents/hostPriorityChanged.py) | `HostStateChanged` | host priority changed |  | 0 |
| [`HostUnlocked`](../../../classes/events/hostEvents/hostStateEvents/hostUnlocked.py) | `HostStateChanged` | host unlocked |  | 0 |

### hostStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostStorageEvent`](../../../classes/events/hostEvents/hostStorageEvents/hostStorageEvent.py) | `ClassStorageEvent`, `HostEvent` | host storage event |  | 0 |
| [`HostLoaded`](../../../classes/events/hostEvents/hostStorageEvents/hostLoaded.py) | `HostStorageEvent` | host loaded |  | 0 |
| [`HostRegistered`](../../../classes/events/hostEvents/hostStorageEvents/hostRegistered.py) | `HostStorageEvent` | host registered |  | 0 |
| [`HostSaved`](../../../classes/events/hostEvents/hostStorageEvents/hostSaved.py) | `HostStorageEvent` | host saved |  | 0 |
| [`HostUnregistered`](../../../classes/events/hostEvents/hostStorageEvents/hostUnregistered.py) | `HostStorageEvent` | host unregistered |  | 0 |

### hostTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostTagsEvent`](../../../classes/events/hostEvents/hostTagsEvents/hostTagsEvent.py) | `ClassTagsEvent`, `HostEvent` | host tags event |  | 0 |
| [`HostTagAdded`](../../../classes/events/hostEvents/hostTagsEvents/hostTagAdded.py) | `HostTagsEvent` | host tag added |  | 0 |
| [`HostTagRemoved`](../../../classes/events/hostEvents/hostTagsEvents/hostTagRemoved.py) | `HostTagsEvent` | host tag removed |  | 0 |
| [`HostTagsUpdated`](../../../classes/events/hostEvents/hostTagsEvents/hostTagsUpdated.py) | `HostTagsEvent` | host tags updated |  | 0 |

## Erreurs

### hostErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostError`](../../../classes/events/errors/hostErrors/hostError.py) | `HostEvent`, `ClassError` | host error |  | 0 |
| [`HostAttributeNotConform`](../../../classes/events/errors/hostErrors/hostAttributeNotConform.py) | `ClassAttributeNotConform`, `HostError` | host attribute not conform | 422 | 2 |
| [`HostNotConform`](../../../classes/events/errors/hostErrors/hostNotConform.py) | `ClassNotConform`, `HostError` | host not conform | 422 | 3 |

### hostAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostAccessError`](../../../classes/events/errors/hostErrors/hostAccessErrors/hostAccessError.py) | `ClassAccessError`, `HostError` | host access error | 403 | 2 |
| [`FailedCheckHostChecksum`](../../../classes/events/errors/hostErrors/hostAccessErrors/failedCheckHostChecksum.py) | `HostAccessError` | failed check host checksum | 500 | 2 |
| [`FailedInspectHost`](../../../classes/events/errors/hostErrors/hostAccessErrors/failedInspectHost.py) | `HostAccessError` | failed inspect host | 500 | 2 |
| [`HostAccessDenied`](../../../classes/events/errors/hostErrors/hostAccessErrors/hostAccessDenied.py) | `HostAccessError` | host access denied | 403 | 3 |
| [`InvalidHostChecksum`](../../../classes/events/errors/hostErrors/hostAccessErrors/invalidHostChecksum.py) | `HostAccessError` | invalid host checksum | 422 | 3 |

Attributs ajoutés par `InvalidHostChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### hostComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostComparisonError`](../../../classes/events/errors/hostErrors/hostComparisonErrors/hostComparisonError.py) | `ClassComparisonError`, `HostError` | host comparison error | 500 | 2 |
| [`FailedCheckHostDiff`](../../../classes/events/errors/hostErrors/hostComparisonErrors/failedCheckHostDiff.py) | `HostComparisonError` | failed check host diff | 500 | 2 |
| [`FailedCheckHostEquality`](../../../classes/events/errors/hostErrors/hostComparisonErrors/failedCheckHostEquality.py) | `HostComparisonError` | failed check host equality | 500 | 2 |
| [`IncompatibleHostComparison`](../../../classes/events/errors/hostErrors/hostComparisonErrors/incompatibleHostComparison.py) | `HostComparisonError` | incompatible host comparison | 422 | 2 |

### hostLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostLifeCycleError`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/hostLifeCycleError.py) | `ClassLifeCycleError`, `HostError` | host life cycle error | 500 | 2 |
| [`FailedCloneHost`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/failedCloneHost.py) | `HostLifeCycleError` | failed clone host | 500 | 2 |
| [`FailedCreateHost`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/failedCreateHost.py) | `HostLifeCycleError` | failed create host | 500 | 2 |
| [`FailedInitializeHost`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/failedInitializeHost.py) | `HostLifeCycleError` | failed initialize host | 500 | 2 |
| [`FailedResetHostTimeToLive`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/failedResetHostTimeToLive.py) | `HostLifeCycleError` | failed reset host time to live | 500 | 2 |
| [`FailedUpdateHost`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/failedUpdateHost.py) | `HostLifeCycleError` | failed update host | 500 | 2 |
| [`FailedUpdateHostTimeToLive`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/failedUpdateHostTimeToLive.py) | `HostLifeCycleError` | failed update host time to live | 500 | 2 |
| [`HostExpiredError`](../../../classes/events/errors/hostErrors/hostLifeCycleErrors/hostExpiredError.py) | `HostLifeCycleError` | host expired error | 410 | 2 |

### hostMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostMetadataError`](../../../classes/events/errors/hostErrors/hostMetadataErrors/hostMetadataError.py) | `ClassMetadataError`, `HostError` | host metadata error | 500 | 2 |
| [`FailedUpdateHostDescription`](../../../classes/events/errors/hostErrors/hostMetadataErrors/failedUpdateHostDescription.py) | `HostMetadataError` | failed update host description | 500 | 2 |
| [`FailedUpdateHostExtraData`](../../../classes/events/errors/hostErrors/hostMetadataErrors/failedUpdateHostExtraData.py) | `HostMetadataError` | failed update host extra data | 500 | 2 |
| [`FailedUpdateHostIdentity`](../../../classes/events/errors/hostErrors/hostMetadataErrors/failedUpdateHostIdentity.py) | `HostMetadataError` | failed update host identity | 500 | 2 |
| [`FailedUpdateHostSourceName`](../../../classes/events/errors/hostErrors/hostMetadataErrors/failedUpdateHostSourceName.py) | `HostMetadataError` | failed update host source name | 500 | 2 |

### hostSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostSerializationError`](../../../classes/events/errors/hostErrors/hostSerializationErrors/hostSerializationError.py) | `ClassSerializationError`, `HostError` | host serialization error | 500 | 2 |
| [`FailedDeserializeHost`](../../../classes/events/errors/hostErrors/hostSerializationErrors/failedDeserializeHost.py) | `HostSerializationError` | failed deserialize host | 422 | 2 |
| [`FailedSerializeHost`](../../../classes/events/errors/hostErrors/hostSerializationErrors/failedSerializeHost.py) | `HostSerializationError` | failed serialize host | 500 | 2 |

### hostStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostStateError`](../../../classes/events/errors/hostErrors/hostStateErrors/hostStateError.py) | `ClassStateError`, `HostError` | host state error |  | 0 |
| [`FailedActivateHost`](../../../classes/events/errors/hostErrors/hostStateErrors/failedActivateHost.py) | `HostStateError` | failed activate host | 500 | 2 |
| [`FailedChangeHostPriority`](../../../classes/events/errors/hostErrors/hostStateErrors/failedChangeHostPriority.py) | `HostStateError` | failed change host priority | 500 | 2 |
| [`FailedChangeHostState`](../../../classes/events/errors/hostErrors/hostStateErrors/failedChangeHostState.py) | `HostStateError` | failed change host state | 500 | 2 |
| [`FailedCheckHostConformity`](../../../classes/events/errors/hostErrors/hostStateErrors/failedCheckHostConformity.py) | `HostStateError` | failed check host conformity | 500 | 2 |
| [`FailedDisableHost`](../../../classes/events/errors/hostErrors/hostStateErrors/failedDisableHost.py) | `HostStateError` | failed disable host | 500 | 2 |
| [`FailedLockHost`](../../../classes/events/errors/hostErrors/hostStateErrors/failedLockHost.py) | `HostStateError` | failed lock host | 500 | 2 |
| [`FailedUnlockHost`](../../../classes/events/errors/hostErrors/hostStateErrors/failedUnlockHost.py) | `HostStateError` | failed unlock host | 500 | 2 |
| [`HostActiveError`](../../../classes/events/errors/hostErrors/hostStateErrors/hostActiveError.py) | `HostStateError` | host active error | 409 | 2 |
| [`HostInactiveError`](../../../classes/events/errors/hostErrors/hostStateErrors/hostInactiveError.py) | `HostStateError` | host inactive error | 409 | 2 |
| [`HostLockedError`](../../../classes/events/errors/hostErrors/hostStateErrors/hostLockedError.py) | `HostStateError` | host locked error | 423 | 2 |
| [`HostPriorityError`](../../../classes/events/errors/hostErrors/hostStateErrors/hostPriorityError.py) | `HostStateError` | host priority error | 403 | 2 |
| [`HostReadOnlyError`](../../../classes/events/errors/hostErrors/hostStateErrors/hostReadOnlyError.py) | `HostStateError` | host read only error | 403 | 2 |
| [`HostUnlockedError`](../../../classes/events/errors/hostErrors/hostStateErrors/hostUnlockedError.py) | `HostStateError` | host unlocked error | 409 | 2 |

### hostStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostStorageError`](../../../classes/events/errors/hostErrors/hostStorageErrors/hostStorageError.py) | `ClassStorageError`, `HostError` | host storage error | 500 | 2 |
| [`FailedLoadHost`](../../../classes/events/errors/hostErrors/hostStorageErrors/failedLoadHost.py) | `HostStorageError` | failed load host | 500 | 2 |
| [`FailedRegisterHost`](../../../classes/events/errors/hostErrors/hostStorageErrors/failedRegisterHost.py) | `HostStorageError` | failed register host | 500 | 2 |
| [`FailedSaveHost`](../../../classes/events/errors/hostErrors/hostStorageErrors/failedSaveHost.py) | `HostStorageError` | failed save host | 500 | 2 |
| [`FailedUnregisterHost`](../../../classes/events/errors/hostErrors/hostStorageErrors/failedUnregisterHost.py) | `HostStorageError` | failed unregister host | 500 | 2 |

### hostTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostTagsError`](../../../classes/events/errors/hostErrors/hostTagsErrors/hostTagsError.py) | `ClassTagsError`, `HostError` | host tags error | 500 | 2 |
| [`FailedAddHostTag`](../../../classes/events/errors/hostErrors/hostTagsErrors/failedAddHostTag.py) | `HostTagsError` | failed add host tag | 500 | 2 |
| [`FailedRemoveHostTag`](../../../classes/events/errors/hostErrors/hostTagsErrors/failedRemoveHostTag.py) | `HostTagsError` | failed remove host tag | 500 | 2 |
| [`FailedUpdateHostTags`](../../../classes/events/errors/hostErrors/hostTagsErrors/failedUpdateHostTags.py) | `HostTagsError` | failed update host tags | 500 | 2 |
