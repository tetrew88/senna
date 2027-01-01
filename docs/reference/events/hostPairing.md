# Référence : events et erreurs, `hostPairing`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### hostPairingEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingEvent`](../../../classes/events/hostPairingEvents/hostPairingEvent.py) | `ClassEvent` | host pairing event |  | 0 |

Attributs ajoutés par `HostPairingEvent` :

- `targetHostPairingName` : hostPairingName of the target host pairing (str)
- `targetHostPairingPort` : hostPairingPort of the target host pairing (int)
- `targetHostPairingRefusedCodesCount` : hostPairingRefusedCodesCount of the target host pairing (int)
- `targetHostPairingIsRunning` : hostPairingIsRunning of the target host pairing (bool)

### hostPairingAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingAccessEvent`](../../../classes/events/hostPairingEvents/hostPairingAccessEvents/hostPairingAccessEvent.py) | `ClassAccessEvent`, `HostPairingEvent` | host pairing access event |  | 0 |
| [`HostPairingChecksumVerified`](../../../classes/events/hostPairingEvents/hostPairingAccessEvents/hostPairingChecksumVerified.py) | `HostPairingAccessEvent` | host pairing checksum verified |  | 0 |
| [`HostPairingInspected`](../../../classes/events/hostPairingEvents/hostPairingAccessEvents/hostPairingInspected.py) | `HostPairingAccessEvent` | host pairing inspected |  | 0 |

Attributs ajoutés par `HostPairingChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### hostPairingComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingComparisonEvent`](../../../classes/events/hostPairingEvents/hostPairingComparisonEvents/hostPairingComparisonEvent.py) | `ClassComparisonEvent`, `HostPairingEvent` | host pairing comparison event |  | 0 |
| [`HostPairingDiffChecked`](../../../classes/events/hostPairingEvents/hostPairingComparisonEvents/hostPairingDiffChecked.py) | `HostPairingComparisonEvent` | host pairing diff checked |  | 0 |
| [`HostPairingEqualityChecked`](../../../classes/events/hostPairingEvents/hostPairingComparisonEvents/hostPairingEqualityChecked.py) | `HostPairingComparisonEvent` | host pairing equality checked |  | 0 |

Attributs ajoutés par `HostPairingDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `HostPairingEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### hostPairingLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingLifeCycleEvent`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingLifeCycleEvent.py) | `ClassLifeCycleEvent`, `HostPairingEvent` | host pairing life cycle event |  | 0 |
| [`HostPairingCloned`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingCloned.py) | `HostPairingLifeCycleEvent` | host pairing cloned |  | 0 |
| [`HostPairingCreated`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingCreated.py) | `HostPairingLifeCycleEvent` | host pairing created |  | 0 |
| [`HostPairingExpired`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingExpired.py) | `HostPairingLifeCycleEvent` | host pairing expired |  | 0 |
| [`HostPairingInitialized`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingInitialized.py) | `HostPairingLifeCycleEvent` | host pairing initialized |  | 0 |
| [`HostPairingTimeToLiveUpdated`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingTimeToLiveUpdated.py) | `HostPairingLifeCycleEvent` | host pairing time to live updated |  | 0 |
| [`HostPairingUpdated`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingUpdated.py) | `HostPairingLifeCycleEvent` | host pairing updated |  | 0 |
| [`HostPairingTimeToLiveResetted`](../../../classes/events/hostPairingEvents/hostPairingLifeCycleEvents/hostPairingTimeToLiveResetted.py) | `HostPairingTimeToLiveUpdated` | host pairing time to live resetted |  | 0 |

Attributs ajoutés par `HostPairingCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `HostPairingTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### hostPairingMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingMetadataEvent`](../../../classes/events/hostPairingEvents/hostPairingMetadataEvents/hostPairingMetadataEvent.py) | `ClassMetadataEvent`, `HostPairingEvent` | host pairing metadata event |  | 0 |
| [`HostPairingDescriptionUpdated`](../../../classes/events/hostPairingEvents/hostPairingMetadataEvents/hostPairingDescriptionUpdated.py) | `HostPairingMetadataEvent` | host pairing description updated |  | 0 |
| [`HostPairingExtraDataUpdated`](../../../classes/events/hostPairingEvents/hostPairingMetadataEvents/hostPairingExtraDataUpdated.py) | `HostPairingMetadataEvent` | host pairing extra data updated |  | 0 |
| [`HostPairingIdentityUpdated`](../../../classes/events/hostPairingEvents/hostPairingMetadataEvents/hostPairingIdentityUpdated.py) | `HostPairingMetadataEvent` | host pairing identity updated |  | 0 |
| [`HostPairingSourceNameUpdated`](../../../classes/events/hostPairingEvents/hostPairingMetadataEvents/hostPairingSourceNameUpdated.py) | `HostPairingMetadataEvent` | host pairing source name updated |  | 0 |

### hostPairingOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingOperationEvent`](../../../classes/events/hostPairingEvents/hostPairingOperationEvents/hostPairingOperationEvent.py) | `HostPairingEvent` | host pairing operation event |  | 0 |
| [`HostPaired`](../../../classes/events/hostPairingEvents/hostPairingOperationEvents/hostPaired.py) | `HostPairingOperationEvent` | host paired |  | 0 |
| [`HostPairingStarted`](../../../classes/events/hostPairingEvents/hostPairingOperationEvents/hostPairingStarted.py) | `HostPairingOperationEvent` | host pairing started |  | 0 |
| [`HostPairingStopped`](../../../classes/events/hostPairingEvents/hostPairingOperationEvents/hostPairingStopped.py) | `HostPairingOperationEvent` | host pairing stopped |  | 0 |

Attributs ajoutés par `HostPairingOperationEvent` :

- `hostPairingAction` : host pairing operation performed (str: start, stop, connect, disconnect, process)
- `pairedHostName` : name of the other computer concerned by the operation (str ("" if no other computer is concerned))

### hostPairingSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingSerializationEvent`](../../../classes/events/hostPairingEvents/hostPairingSerializationEvents/hostPairingSerializationEvent.py) | `ClassSerializationEvent`, `HostPairingEvent` | host pairing serialization event |  | 0 |
| [`HostPairingDeserialized`](../../../classes/events/hostPairingEvents/hostPairingSerializationEvents/hostPairingDeserialized.py) | `HostPairingSerializationEvent` | host pairing deserialized |  | 0 |
| [`HostPairingSerialized`](../../../classes/events/hostPairingEvents/hostPairingSerializationEvents/hostPairingSerialized.py) | `HostPairingSerializationEvent` | host pairing serialized |  | 0 |

### hostPairingStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingStateEvent`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingStateEvent.py) | `ClassStateEvent`, `HostPairingEvent` | host pairing state event |  | 0 |
| [`HostPairingModificationDenied`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingModificationDenied.py) | `HostPairingStateEvent` | host pairing modification denied |  | 2 |
| [`HostPairingStateChanged`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingStateChanged.py) | `HostPairingStateEvent` | host pairing state changed |  | 0 |
| [`HostPairingActivated`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingActivated.py) | `HostPairingStateChanged` | host pairing activated |  | 0 |
| [`HostPairingConformityChecked`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingConformityChecked.py) | `HostPairingStateChanged` | host pairing conformity checked |  | 0 |
| [`HostPairingDisabled`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingDisabled.py) | `HostPairingStateChanged` | host pairing disabled |  | 0 |
| [`HostPairingLocked`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingLocked.py) | `HostPairingStateChanged` | host pairing locked |  | 0 |
| [`HostPairingPriorityChanged`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingPriorityChanged.py) | `HostPairingStateChanged` | host pairing priority changed |  | 0 |
| [`HostPairingUnlocked`](../../../classes/events/hostPairingEvents/hostPairingStateEvents/hostPairingUnlocked.py) | `HostPairingStateChanged` | host pairing unlocked |  | 0 |

### hostPairingStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingStorageEvent`](../../../classes/events/hostPairingEvents/hostPairingStorageEvents/hostPairingStorageEvent.py) | `ClassStorageEvent`, `HostPairingEvent` | host pairing storage event |  | 0 |
| [`HostPairingLoaded`](../../../classes/events/hostPairingEvents/hostPairingStorageEvents/hostPairingLoaded.py) | `HostPairingStorageEvent` | host pairing loaded |  | 0 |
| [`HostPairingRegistered`](../../../classes/events/hostPairingEvents/hostPairingStorageEvents/hostPairingRegistered.py) | `HostPairingStorageEvent` | host pairing registered |  | 0 |
| [`HostPairingSaved`](../../../classes/events/hostPairingEvents/hostPairingStorageEvents/hostPairingSaved.py) | `HostPairingStorageEvent` | host pairing saved |  | 0 |
| [`HostPairingUnregistered`](../../../classes/events/hostPairingEvents/hostPairingStorageEvents/hostPairingUnregistered.py) | `HostPairingStorageEvent` | host pairing unregistered |  | 0 |

### hostPairingTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingTagsEvent`](../../../classes/events/hostPairingEvents/hostPairingTagsEvents/hostPairingTagsEvent.py) | `ClassTagsEvent`, `HostPairingEvent` | host pairing tags event |  | 0 |
| [`HostPairingTagAdded`](../../../classes/events/hostPairingEvents/hostPairingTagsEvents/hostPairingTagAdded.py) | `HostPairingTagsEvent` | host pairing tag added |  | 0 |
| [`HostPairingTagRemoved`](../../../classes/events/hostPairingEvents/hostPairingTagsEvents/hostPairingTagRemoved.py) | `HostPairingTagsEvent` | host pairing tag removed |  | 0 |
| [`HostPairingTagsUpdated`](../../../classes/events/hostPairingEvents/hostPairingTagsEvents/hostPairingTagsUpdated.py) | `HostPairingTagsEvent` | host pairing tags updated |  | 0 |

## Erreurs

### hostPairingErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingError`](../../../classes/events/errors/hostPairingErrors/hostPairingError.py) | `HostPairingEvent`, `ClassError` | host pairing error |  | 0 |
| [`HostPairingAttributeNotConform`](../../../classes/events/errors/hostPairingErrors/hostPairingAttributeNotConform.py) | `ClassAttributeNotConform`, `HostPairingError` | host pairing attribute not conform | 422 | 2 |
| [`HostPairingNotConform`](../../../classes/events/errors/hostPairingErrors/hostPairingNotConform.py) | `ClassNotConform`, `HostPairingError` | host pairing not conform | 422 | 3 |

### hostPairingAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingAccessError`](../../../classes/events/errors/hostPairingErrors/hostPairingAccessErrors/hostPairingAccessError.py) | `ClassAccessError`, `HostPairingError` | host pairing access error | 403 | 2 |
| [`FailedCheckHostPairingChecksum`](../../../classes/events/errors/hostPairingErrors/hostPairingAccessErrors/failedCheckHostPairingChecksum.py) | `HostPairingAccessError` | failed check host pairing checksum | 500 | 2 |
| [`FailedInspectHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingAccessErrors/failedInspectHostPairing.py) | `HostPairingAccessError` | failed inspect host pairing | 500 | 2 |
| [`HostPairingAccessDenied`](../../../classes/events/errors/hostPairingErrors/hostPairingAccessErrors/hostPairingAccessDenied.py) | `HostPairingAccessError` | host pairing access denied | 403 | 3 |
| [`InvalidHostPairingChecksum`](../../../classes/events/errors/hostPairingErrors/hostPairingAccessErrors/invalidHostPairingChecksum.py) | `HostPairingAccessError` | invalid host pairing checksum | 422 | 3 |

Attributs ajoutés par `InvalidHostPairingChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### hostPairingComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingComparisonError`](../../../classes/events/errors/hostPairingErrors/hostPairingComparisonErrors/hostPairingComparisonError.py) | `ClassComparisonError`, `HostPairingError` | host pairing comparison error | 500 | 2 |
| [`FailedCheckHostPairingDiff`](../../../classes/events/errors/hostPairingErrors/hostPairingComparisonErrors/failedCheckHostPairingDiff.py) | `HostPairingComparisonError` | failed check host pairing diff | 500 | 2 |
| [`FailedCheckHostPairingEquality`](../../../classes/events/errors/hostPairingErrors/hostPairingComparisonErrors/failedCheckHostPairingEquality.py) | `HostPairingComparisonError` | failed check host pairing equality | 500 | 2 |
| [`IncompatibleHostPairingComparison`](../../../classes/events/errors/hostPairingErrors/hostPairingComparisonErrors/incompatibleHostPairingComparison.py) | `HostPairingComparisonError` | incompatible host pairing comparison | 422 | 2 |

### hostPairingLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingLifeCycleError`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/hostPairingLifeCycleError.py) | `ClassLifeCycleError`, `HostPairingError` | host pairing life cycle error | 500 | 2 |
| [`FailedCloneHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/failedCloneHostPairing.py) | `HostPairingLifeCycleError` | failed clone host pairing | 500 | 2 |
| [`FailedCreateHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/failedCreateHostPairing.py) | `HostPairingLifeCycleError` | failed create host pairing | 500 | 2 |
| [`FailedInitializeHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/failedInitializeHostPairing.py) | `HostPairingLifeCycleError` | failed initialize host pairing | 500 | 2 |
| [`FailedResetHostPairingTimeToLive`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/failedResetHostPairingTimeToLive.py) | `HostPairingLifeCycleError` | failed reset host pairing time to live | 500 | 2 |
| [`FailedUpdateHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/failedUpdateHostPairing.py) | `HostPairingLifeCycleError` | failed update host pairing | 500 | 2 |
| [`FailedUpdateHostPairingTimeToLive`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/failedUpdateHostPairingTimeToLive.py) | `HostPairingLifeCycleError` | failed update host pairing time to live | 500 | 2 |
| [`HostPairingExpiredError`](../../../classes/events/errors/hostPairingErrors/hostPairingLifeCycleErrors/hostPairingExpiredError.py) | `HostPairingLifeCycleError` | host pairing expired error | 410 | 2 |

### hostPairingMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingMetadataError`](../../../classes/events/errors/hostPairingErrors/hostPairingMetadataErrors/hostPairingMetadataError.py) | `ClassMetadataError`, `HostPairingError` | host pairing metadata error | 500 | 2 |
| [`FailedUpdateHostPairingDescription`](../../../classes/events/errors/hostPairingErrors/hostPairingMetadataErrors/failedUpdateHostPairingDescription.py) | `HostPairingMetadataError` | failed update host pairing description | 500 | 2 |
| [`FailedUpdateHostPairingExtraData`](../../../classes/events/errors/hostPairingErrors/hostPairingMetadataErrors/failedUpdateHostPairingExtraData.py) | `HostPairingMetadataError` | failed update host pairing extra data | 500 | 2 |
| [`FailedUpdateHostPairingIdentity`](../../../classes/events/errors/hostPairingErrors/hostPairingMetadataErrors/failedUpdateHostPairingIdentity.py) | `HostPairingMetadataError` | failed update host pairing identity | 500 | 2 |
| [`FailedUpdateHostPairingSourceName`](../../../classes/events/errors/hostPairingErrors/hostPairingMetadataErrors/failedUpdateHostPairingSourceName.py) | `HostPairingMetadataError` | failed update host pairing source name | 500 | 2 |

### hostPairingOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingOperationError`](../../../classes/events/errors/hostPairingErrors/hostPairingOperationErrors/hostPairingOperationError.py) | `HostPairingOperationEvent`, `HostPairingError` | host pairing operation error |  | 0 |
| [`FailedPairHost`](../../../classes/events/errors/hostPairingErrors/hostPairingOperationErrors/failedPairHost.py) | `HostPairingOperationError` | failed pair host | 500 | 2 |
| [`FailedStartHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingOperationErrors/failedStartHostPairing.py) | `HostPairingOperationError` | failed start host pairing | 500 | 2 |
| [`FailedStopHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingOperationErrors/failedStopHostPairing.py) | `HostPairingOperationError` | failed stop host pairing | 500 | 2 |
| [`HostPairingCodeRefused`](../../../classes/events/errors/hostPairingErrors/hostPairingOperationErrors/hostPairingCodeRefused.py) | `HostPairingOperationError` | host pairing code refused | 403 | 2 |

### hostPairingSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingSerializationError`](../../../classes/events/errors/hostPairingErrors/hostPairingSerializationErrors/hostPairingSerializationError.py) | `ClassSerializationError`, `HostPairingError` | host pairing serialization error | 500 | 2 |
| [`FailedDeserializeHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingSerializationErrors/failedDeserializeHostPairing.py) | `HostPairingSerializationError` | failed deserialize host pairing | 422 | 2 |
| [`FailedSerializeHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingSerializationErrors/failedSerializeHostPairing.py) | `HostPairingSerializationError` | failed serialize host pairing | 500 | 2 |

### hostPairingStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingStateError`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/hostPairingStateError.py) | `ClassStateError`, `HostPairingError` | host pairing state error |  | 0 |
| [`FailedActivateHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/failedActivateHostPairing.py) | `HostPairingStateError` | failed activate host pairing | 500 | 2 |
| [`FailedChangeHostPairingPriority`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/failedChangeHostPairingPriority.py) | `HostPairingStateError` | failed change host pairing priority | 500 | 2 |
| [`FailedChangeHostPairingState`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/failedChangeHostPairingState.py) | `HostPairingStateError` | failed change host pairing state | 500 | 2 |
| [`FailedCheckHostPairingConformity`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/failedCheckHostPairingConformity.py) | `HostPairingStateError` | failed check host pairing conformity | 500 | 2 |
| [`FailedDisableHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/failedDisableHostPairing.py) | `HostPairingStateError` | failed disable host pairing | 500 | 2 |
| [`FailedLockHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/failedLockHostPairing.py) | `HostPairingStateError` | failed lock host pairing | 500 | 2 |
| [`FailedUnlockHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/failedUnlockHostPairing.py) | `HostPairingStateError` | failed unlock host pairing | 500 | 2 |
| [`HostPairingActiveError`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/hostPairingActiveError.py) | `HostPairingStateError` | host pairing active error | 409 | 2 |
| [`HostPairingInactiveError`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/hostPairingInactiveError.py) | `HostPairingStateError` | host pairing inactive error | 409 | 2 |
| [`HostPairingLockedError`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/hostPairingLockedError.py) | `HostPairingStateError` | host pairing locked error | 423 | 2 |
| [`HostPairingPriorityError`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/hostPairingPriorityError.py) | `HostPairingStateError` | host pairing priority error | 403 | 2 |
| [`HostPairingReadOnlyError`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/hostPairingReadOnlyError.py) | `HostPairingStateError` | host pairing read only error | 403 | 2 |
| [`HostPairingUnlockedError`](../../../classes/events/errors/hostPairingErrors/hostPairingStateErrors/hostPairingUnlockedError.py) | `HostPairingStateError` | host pairing unlocked error | 409 | 2 |

### hostPairingStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingStorageError`](../../../classes/events/errors/hostPairingErrors/hostPairingStorageErrors/hostPairingStorageError.py) | `ClassStorageError`, `HostPairingError` | host pairing storage error | 500 | 2 |
| [`FailedLoadHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStorageErrors/failedLoadHostPairing.py) | `HostPairingStorageError` | failed load host pairing | 500 | 2 |
| [`FailedRegisterHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStorageErrors/failedRegisterHostPairing.py) | `HostPairingStorageError` | failed register host pairing | 500 | 2 |
| [`FailedSaveHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStorageErrors/failedSaveHostPairing.py) | `HostPairingStorageError` | failed save host pairing | 500 | 2 |
| [`FailedUnregisterHostPairing`](../../../classes/events/errors/hostPairingErrors/hostPairingStorageErrors/failedUnregisterHostPairing.py) | `HostPairingStorageError` | failed unregister host pairing | 500 | 2 |

### hostPairingTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HostPairingTagsError`](../../../classes/events/errors/hostPairingErrors/hostPairingTagsErrors/hostPairingTagsError.py) | `ClassTagsError`, `HostPairingError` | host pairing tags error | 500 | 2 |
| [`FailedAddHostPairingTag`](../../../classes/events/errors/hostPairingErrors/hostPairingTagsErrors/failedAddHostPairingTag.py) | `HostPairingTagsError` | failed add host pairing tag | 500 | 2 |
| [`FailedRemoveHostPairingTag`](../../../classes/events/errors/hostPairingErrors/hostPairingTagsErrors/failedRemoveHostPairingTag.py) | `HostPairingTagsError` | failed remove host pairing tag | 500 | 2 |
| [`FailedUpdateHostPairingTags`](../../../classes/events/errors/hostPairingErrors/hostPairingTagsErrors/failedUpdateHostPairingTags.py) | `HostPairingTagsError` | failed update host pairing tags | 500 | 2 |
