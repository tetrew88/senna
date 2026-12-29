# Référence : events et erreurs, `networkClient`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### networkClientEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientEvent`](../../../classes/events/networkClientEvents/networkClientEvent.py) | `ClassEvent` | network client event |  | 0 |

Attributs ajoutés par `NetworkClientEvent` :

- `targetNetworkClientName` : networkClientName of the target network client (str)
- `targetNetworkClientServerName` : networkClientServerName of the target network client (str)
- `targetNetworkClientIsConnected` : networkClientIsConnected of the target network client (bool)
- `targetNetworkClientIsRunning` : networkClientIsRunning of the target network client (bool)

### networkClientAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientAccessEvent`](../../../classes/events/networkClientEvents/networkClientAccessEvents/networkClientAccessEvent.py) | `ClassAccessEvent`, `NetworkClientEvent` | network client access event |  | 0 |
| [`NetworkClientChecksumVerified`](../../../classes/events/networkClientEvents/networkClientAccessEvents/networkClientChecksumVerified.py) | `NetworkClientAccessEvent` | network client checksum verified |  | 0 |
| [`NetworkClientInspected`](../../../classes/events/networkClientEvents/networkClientAccessEvents/networkClientInspected.py) | `NetworkClientAccessEvent` | network client inspected |  | 0 |

Attributs ajoutés par `NetworkClientChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### networkClientComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientComparisonEvent`](../../../classes/events/networkClientEvents/networkClientComparisonEvents/networkClientComparisonEvent.py) | `ClassComparisonEvent`, `NetworkClientEvent` | network client comparison event |  | 0 |
| [`NetworkClientDiffChecked`](../../../classes/events/networkClientEvents/networkClientComparisonEvents/networkClientDiffChecked.py) | `NetworkClientComparisonEvent` | network client diff checked |  | 0 |
| [`NetworkClientEqualityChecked`](../../../classes/events/networkClientEvents/networkClientComparisonEvents/networkClientEqualityChecked.py) | `NetworkClientComparisonEvent` | network client equality checked |  | 0 |

Attributs ajoutés par `NetworkClientDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `NetworkClientEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### networkClientLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientLifeCycleEvent`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientLifeCycleEvent.py) | `ClassLifeCycleEvent`, `NetworkClientEvent` | network client life cycle event |  | 0 |
| [`NetworkClientCloned`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientCloned.py) | `NetworkClientLifeCycleEvent` | network client cloned |  | 0 |
| [`NetworkClientCreated`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientCreated.py) | `NetworkClientLifeCycleEvent` | network client created |  | 0 |
| [`NetworkClientExpired`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientExpired.py) | `NetworkClientLifeCycleEvent` | network client expired |  | 0 |
| [`NetworkClientInitialized`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientInitialized.py) | `NetworkClientLifeCycleEvent` | network client initialized |  | 0 |
| [`NetworkClientTimeToLiveUpdated`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientTimeToLiveUpdated.py) | `NetworkClientLifeCycleEvent` | network client time to live updated |  | 0 |
| [`NetworkClientUpdated`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientUpdated.py) | `NetworkClientLifeCycleEvent` | network client updated |  | 0 |
| [`NetworkClientTimeToLiveResetted`](../../../classes/events/networkClientEvents/networkClientLifeCycleEvents/networkClientTimeToLiveResetted.py) | `NetworkClientTimeToLiveUpdated` | network client time to live resetted |  | 0 |

Attributs ajoutés par `NetworkClientCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `NetworkClientTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### networkClientMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientMetadataEvent`](../../../classes/events/networkClientEvents/networkClientMetadataEvents/networkClientMetadataEvent.py) | `ClassMetadataEvent`, `NetworkClientEvent` | network client metadata event |  | 0 |
| [`NetworkClientDescriptionUpdated`](../../../classes/events/networkClientEvents/networkClientMetadataEvents/networkClientDescriptionUpdated.py) | `NetworkClientMetadataEvent` | network client description updated |  | 0 |
| [`NetworkClientExtraDataUpdated`](../../../classes/events/networkClientEvents/networkClientMetadataEvents/networkClientExtraDataUpdated.py) | `NetworkClientMetadataEvent` | network client extra data updated |  | 0 |
| [`NetworkClientIdentityUpdated`](../../../classes/events/networkClientEvents/networkClientMetadataEvents/networkClientIdentityUpdated.py) | `NetworkClientMetadataEvent` | network client identity updated |  | 0 |
| [`NetworkClientSourceNameUpdated`](../../../classes/events/networkClientEvents/networkClientMetadataEvents/networkClientSourceNameUpdated.py) | `NetworkClientMetadataEvent` | network client source name updated |  | 0 |

### networkClientOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientOperationEvent`](../../../classes/events/networkClientEvents/networkClientOperationEvents/networkClientOperationEvent.py) | `NetworkClientEvent` | network client operation event |  | 0 |
| [`NetworkClientConnected`](../../../classes/events/networkClientEvents/networkClientOperationEvents/networkClientConnected.py) | `NetworkClientOperationEvent` | network client connected |  | 0 |
| [`NetworkClientDisconnected`](../../../classes/events/networkClientEvents/networkClientOperationEvents/networkClientDisconnected.py) | `NetworkClientOperationEvent` | network client disconnected |  | 0 |
| [`NetworkClientStarted`](../../../classes/events/networkClientEvents/networkClientOperationEvents/networkClientStarted.py) | `NetworkClientOperationEvent` | network client started |  | 0 |
| [`NetworkClientStopped`](../../../classes/events/networkClientEvents/networkClientOperationEvents/networkClientStopped.py) | `NetworkClientOperationEvent` | network client stopped |  | 0 |

Attributs ajoutés par `NetworkClientOperationEvent` :

- `networkClientAction` : network client operation performed (str: start, stop, connect, disconnect, process)

### networkClientSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientSerializationEvent`](../../../classes/events/networkClientEvents/networkClientSerializationEvents/networkClientSerializationEvent.py) | `ClassSerializationEvent`, `NetworkClientEvent` | network client serialization event |  | 0 |
| [`NetworkClientDeserialized`](../../../classes/events/networkClientEvents/networkClientSerializationEvents/networkClientDeserialized.py) | `NetworkClientSerializationEvent` | network client deserialized |  | 0 |
| [`NetworkClientSerialized`](../../../classes/events/networkClientEvents/networkClientSerializationEvents/networkClientSerialized.py) | `NetworkClientSerializationEvent` | network client serialized |  | 0 |

### networkClientStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientStateEvent`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientStateEvent.py) | `ClassStateEvent`, `NetworkClientEvent` | network client state event |  | 0 |
| [`NetworkClientModificationDenied`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientModificationDenied.py) | `NetworkClientStateEvent` | network client modification denied |  | 2 |
| [`NetworkClientStateChanged`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientStateChanged.py) | `NetworkClientStateEvent` | network client state changed |  | 0 |
| [`NetworkClientActivated`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientActivated.py) | `NetworkClientStateChanged` | network client activated |  | 0 |
| [`NetworkClientConformityChecked`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientConformityChecked.py) | `NetworkClientStateChanged` | network client conformity checked |  | 0 |
| [`NetworkClientDisabled`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientDisabled.py) | `NetworkClientStateChanged` | network client disabled |  | 0 |
| [`NetworkClientLocked`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientLocked.py) | `NetworkClientStateChanged` | network client locked |  | 0 |
| [`NetworkClientPriorityChanged`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientPriorityChanged.py) | `NetworkClientStateChanged` | network client priority changed |  | 0 |
| [`NetworkClientUnlocked`](../../../classes/events/networkClientEvents/networkClientStateEvents/networkClientUnlocked.py) | `NetworkClientStateChanged` | network client unlocked |  | 0 |

### networkClientStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientStorageEvent`](../../../classes/events/networkClientEvents/networkClientStorageEvents/networkClientStorageEvent.py) | `ClassStorageEvent`, `NetworkClientEvent` | network client storage event |  | 0 |
| [`NetworkClientLoaded`](../../../classes/events/networkClientEvents/networkClientStorageEvents/networkClientLoaded.py) | `NetworkClientStorageEvent` | network client loaded |  | 0 |
| [`NetworkClientRegistered`](../../../classes/events/networkClientEvents/networkClientStorageEvents/networkClientRegistered.py) | `NetworkClientStorageEvent` | network client registered |  | 0 |
| [`NetworkClientSaved`](../../../classes/events/networkClientEvents/networkClientStorageEvents/networkClientSaved.py) | `NetworkClientStorageEvent` | network client saved |  | 0 |
| [`NetworkClientUnregistered`](../../../classes/events/networkClientEvents/networkClientStorageEvents/networkClientUnregistered.py) | `NetworkClientStorageEvent` | network client unregistered |  | 0 |

### networkClientTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientTagsEvent`](../../../classes/events/networkClientEvents/networkClientTagsEvents/networkClientTagsEvent.py) | `ClassTagsEvent`, `NetworkClientEvent` | network client tags event |  | 0 |
| [`NetworkClientTagAdded`](../../../classes/events/networkClientEvents/networkClientTagsEvents/networkClientTagAdded.py) | `NetworkClientTagsEvent` | network client tag added |  | 0 |
| [`NetworkClientTagRemoved`](../../../classes/events/networkClientEvents/networkClientTagsEvents/networkClientTagRemoved.py) | `NetworkClientTagsEvent` | network client tag removed |  | 0 |
| [`NetworkClientTagsUpdated`](../../../classes/events/networkClientEvents/networkClientTagsEvents/networkClientTagsUpdated.py) | `NetworkClientTagsEvent` | network client tags updated |  | 0 |

## Erreurs

### networkClientErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientError`](../../../classes/events/errors/networkClientErrors/networkClientError.py) | `NetworkClientEvent`, `ClassError` | network client error |  | 0 |
| [`NetworkClientAttributeNotConform`](../../../classes/events/errors/networkClientErrors/networkClientAttributeNotConform.py) | `ClassAttributeNotConform`, `NetworkClientError` | network client attribute not conform | 422 | 2 |
| [`NetworkClientNotConform`](../../../classes/events/errors/networkClientErrors/networkClientNotConform.py) | `ClassNotConform`, `NetworkClientError` | network client not conform | 422 | 3 |

### networkClientAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientAccessError`](../../../classes/events/errors/networkClientErrors/networkClientAccessErrors/networkClientAccessError.py) | `ClassAccessError`, `NetworkClientError` | network client access error | 403 | 2 |
| [`FailedCheckNetworkClientChecksum`](../../../classes/events/errors/networkClientErrors/networkClientAccessErrors/failedCheckNetworkClientChecksum.py) | `NetworkClientAccessError` | failed check network client checksum | 500 | 2 |
| [`FailedInspectNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientAccessErrors/failedInspectNetworkClient.py) | `NetworkClientAccessError` | failed inspect network client | 500 | 2 |
| [`InvalidNetworkClientChecksum`](../../../classes/events/errors/networkClientErrors/networkClientAccessErrors/invalidNetworkClientChecksum.py) | `NetworkClientAccessError` | invalid network client checksum | 422 | 3 |
| [`NetworkClientAccessDenied`](../../../classes/events/errors/networkClientErrors/networkClientAccessErrors/networkClientAccessDenied.py) | `NetworkClientAccessError` | network client access denied | 403 | 3 |

Attributs ajoutés par `InvalidNetworkClientChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### networkClientComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientComparisonError`](../../../classes/events/errors/networkClientErrors/networkClientComparisonErrors/networkClientComparisonError.py) | `ClassComparisonError`, `NetworkClientError` | network client comparison error | 500 | 2 |
| [`FailedCheckNetworkClientDiff`](../../../classes/events/errors/networkClientErrors/networkClientComparisonErrors/failedCheckNetworkClientDiff.py) | `NetworkClientComparisonError` | failed check network client diff | 500 | 2 |
| [`FailedCheckNetworkClientEquality`](../../../classes/events/errors/networkClientErrors/networkClientComparisonErrors/failedCheckNetworkClientEquality.py) | `NetworkClientComparisonError` | failed check network client equality | 500 | 2 |
| [`IncompatibleNetworkClientComparison`](../../../classes/events/errors/networkClientErrors/networkClientComparisonErrors/incompatibleNetworkClientComparison.py) | `NetworkClientComparisonError` | incompatible network client comparison | 422 | 2 |

### networkClientLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientLifeCycleError`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/networkClientLifeCycleError.py) | `ClassLifeCycleError`, `NetworkClientError` | network client life cycle error | 500 | 2 |
| [`FailedCloneNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/failedCloneNetworkClient.py) | `NetworkClientLifeCycleError` | failed clone network client | 500 | 2 |
| [`FailedCreateNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/failedCreateNetworkClient.py) | `NetworkClientLifeCycleError` | failed create network client | 500 | 2 |
| [`FailedInitializeNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/failedInitializeNetworkClient.py) | `NetworkClientLifeCycleError` | failed initialize network client | 500 | 2 |
| [`FailedResetNetworkClientTimeToLive`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/failedResetNetworkClientTimeToLive.py) | `NetworkClientLifeCycleError` | failed reset network client time to live | 500 | 2 |
| [`FailedUpdateNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/failedUpdateNetworkClient.py) | `NetworkClientLifeCycleError` | failed update network client | 500 | 2 |
| [`FailedUpdateNetworkClientTimeToLive`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/failedUpdateNetworkClientTimeToLive.py) | `NetworkClientLifeCycleError` | failed update network client time to live | 500 | 2 |
| [`NetworkClientExpiredError`](../../../classes/events/errors/networkClientErrors/networkClientLifeCycleErrors/networkClientExpiredError.py) | `NetworkClientLifeCycleError` | network client expired error | 410 | 2 |

### networkClientMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientMetadataError`](../../../classes/events/errors/networkClientErrors/networkClientMetadataErrors/networkClientMetadataError.py) | `ClassMetadataError`, `NetworkClientError` | network client metadata error | 500 | 2 |
| [`FailedUpdateNetworkClientDescription`](../../../classes/events/errors/networkClientErrors/networkClientMetadataErrors/failedUpdateNetworkClientDescription.py) | `NetworkClientMetadataError` | failed update network client description | 500 | 2 |
| [`FailedUpdateNetworkClientExtraData`](../../../classes/events/errors/networkClientErrors/networkClientMetadataErrors/failedUpdateNetworkClientExtraData.py) | `NetworkClientMetadataError` | failed update network client extra data | 500 | 2 |
| [`FailedUpdateNetworkClientIdentity`](../../../classes/events/errors/networkClientErrors/networkClientMetadataErrors/failedUpdateNetworkClientIdentity.py) | `NetworkClientMetadataError` | failed update network client identity | 500 | 2 |
| [`FailedUpdateNetworkClientSourceName`](../../../classes/events/errors/networkClientErrors/networkClientMetadataErrors/failedUpdateNetworkClientSourceName.py) | `NetworkClientMetadataError` | failed update network client source name | 500 | 2 |

### networkClientOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientOperationError`](../../../classes/events/errors/networkClientErrors/networkClientOperationErrors/networkClientOperationError.py) | `NetworkClientOperationEvent`, `NetworkClientError` | network client operation error |  | 0 |
| [`FailedConnectNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientOperationErrors/failedConnectNetworkClient.py) | `NetworkClientOperationError` | failed connect network client | 500 | 2 |
| [`FailedProcessNetworkClientMessage`](../../../classes/events/errors/networkClientErrors/networkClientOperationErrors/failedProcessNetworkClientMessage.py) | `NetworkClientOperationError` | failed process network client message | 500 | 2 |
| [`FailedStartNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientOperationErrors/failedStartNetworkClient.py) | `NetworkClientOperationError` | failed start network client | 500 | 2 |
| [`FailedStopNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientOperationErrors/failedStopNetworkClient.py) | `NetworkClientOperationError` | failed stop network client | 500 | 2 |

### networkClientSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientSerializationError`](../../../classes/events/errors/networkClientErrors/networkClientSerializationErrors/networkClientSerializationError.py) | `ClassSerializationError`, `NetworkClientError` | network client serialization error | 500 | 2 |
| [`FailedDeserializeNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientSerializationErrors/failedDeserializeNetworkClient.py) | `NetworkClientSerializationError` | failed deserialize network client | 422 | 2 |
| [`FailedSerializeNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientSerializationErrors/failedSerializeNetworkClient.py) | `NetworkClientSerializationError` | failed serialize network client | 500 | 2 |

### networkClientStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientStateError`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/networkClientStateError.py) | `ClassStateError`, `NetworkClientError` | network client state error |  | 0 |
| [`FailedActivateNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/failedActivateNetworkClient.py) | `NetworkClientStateError` | failed activate network client | 500 | 2 |
| [`FailedChangeNetworkClientPriority`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/failedChangeNetworkClientPriority.py) | `NetworkClientStateError` | failed change network client priority | 500 | 2 |
| [`FailedChangeNetworkClientState`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/failedChangeNetworkClientState.py) | `NetworkClientStateError` | failed change network client state | 500 | 2 |
| [`FailedCheckNetworkClientConformity`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/failedCheckNetworkClientConformity.py) | `NetworkClientStateError` | failed check network client conformity | 500 | 2 |
| [`FailedDisableNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/failedDisableNetworkClient.py) | `NetworkClientStateError` | failed disable network client | 500 | 2 |
| [`FailedLockNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/failedLockNetworkClient.py) | `NetworkClientStateError` | failed lock network client | 500 | 2 |
| [`FailedUnlockNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/failedUnlockNetworkClient.py) | `NetworkClientStateError` | failed unlock network client | 500 | 2 |
| [`NetworkClientActiveError`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/networkClientActiveError.py) | `NetworkClientStateError` | network client active error | 409 | 2 |
| [`NetworkClientInactiveError`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/networkClientInactiveError.py) | `NetworkClientStateError` | network client inactive error | 409 | 2 |
| [`NetworkClientLockedError`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/networkClientLockedError.py) | `NetworkClientStateError` | network client locked error | 423 | 2 |
| [`NetworkClientPriorityError`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/networkClientPriorityError.py) | `NetworkClientStateError` | network client priority error | 403 | 2 |
| [`NetworkClientReadOnlyError`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/networkClientReadOnlyError.py) | `NetworkClientStateError` | network client read only error | 403 | 2 |
| [`NetworkClientUnlockedError`](../../../classes/events/errors/networkClientErrors/networkClientStateErrors/networkClientUnlockedError.py) | `NetworkClientStateError` | network client unlocked error | 409 | 2 |

### networkClientStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientStorageError`](../../../classes/events/errors/networkClientErrors/networkClientStorageErrors/networkClientStorageError.py) | `ClassStorageError`, `NetworkClientError` | network client storage error | 500 | 2 |
| [`FailedLoadNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStorageErrors/failedLoadNetworkClient.py) | `NetworkClientStorageError` | failed load network client | 500 | 2 |
| [`FailedRegisterNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStorageErrors/failedRegisterNetworkClient.py) | `NetworkClientStorageError` | failed register network client | 500 | 2 |
| [`FailedSaveNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStorageErrors/failedSaveNetworkClient.py) | `NetworkClientStorageError` | failed save network client | 500 | 2 |
| [`FailedUnregisterNetworkClient`](../../../classes/events/errors/networkClientErrors/networkClientStorageErrors/failedUnregisterNetworkClient.py) | `NetworkClientStorageError` | failed unregister network client | 500 | 2 |

### networkClientTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkClientTagsError`](../../../classes/events/errors/networkClientErrors/networkClientTagsErrors/networkClientTagsError.py) | `ClassTagsError`, `NetworkClientError` | network client tags error | 500 | 2 |
| [`FailedAddNetworkClientTag`](../../../classes/events/errors/networkClientErrors/networkClientTagsErrors/failedAddNetworkClientTag.py) | `NetworkClientTagsError` | failed add network client tag | 500 | 2 |
| [`FailedRemoveNetworkClientTag`](../../../classes/events/errors/networkClientErrors/networkClientTagsErrors/failedRemoveNetworkClientTag.py) | `NetworkClientTagsError` | failed remove network client tag | 500 | 2 |
| [`FailedUpdateNetworkClientTags`](../../../classes/events/errors/networkClientErrors/networkClientTagsErrors/failedUpdateNetworkClientTags.py) | `NetworkClientTagsError` | failed update network client tags | 500 | 2 |
