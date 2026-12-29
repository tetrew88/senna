# Référence : events et erreurs, `networkServer`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### networkServerEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerEvent`](../../../classes/events/networkServerEvents/networkServerEvent.py) | `ClassEvent` | network server event |  | 0 |

Attributs ajoutés par `NetworkServerEvent` :

- `targetNetworkServerName` : networkServerName of the target network server (str)
- `targetNetworkServerPort` : networkServerPort of the target network server (int)
- `targetNetworkServerClientsCount` : networkServerClientsCount of the target network server (int)
- `targetNetworkServerIsRunning` : networkServerIsRunning of the target network server (bool)

### networkServerAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerAccessEvent`](../../../classes/events/networkServerEvents/networkServerAccessEvents/networkServerAccessEvent.py) | `ClassAccessEvent`, `NetworkServerEvent` | network server access event |  | 0 |
| [`NetworkServerChecksumVerified`](../../../classes/events/networkServerEvents/networkServerAccessEvents/networkServerChecksumVerified.py) | `NetworkServerAccessEvent` | network server checksum verified |  | 0 |
| [`NetworkServerInspected`](../../../classes/events/networkServerEvents/networkServerAccessEvents/networkServerInspected.py) | `NetworkServerAccessEvent` | network server inspected |  | 0 |

Attributs ajoutés par `NetworkServerChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### networkServerComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerComparisonEvent`](../../../classes/events/networkServerEvents/networkServerComparisonEvents/networkServerComparisonEvent.py) | `ClassComparisonEvent`, `NetworkServerEvent` | network server comparison event |  | 0 |
| [`NetworkServerDiffChecked`](../../../classes/events/networkServerEvents/networkServerComparisonEvents/networkServerDiffChecked.py) | `NetworkServerComparisonEvent` | network server diff checked |  | 0 |
| [`NetworkServerEqualityChecked`](../../../classes/events/networkServerEvents/networkServerComparisonEvents/networkServerEqualityChecked.py) | `NetworkServerComparisonEvent` | network server equality checked |  | 0 |

Attributs ajoutés par `NetworkServerDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `NetworkServerEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### networkServerLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerLifeCycleEvent`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerLifeCycleEvent.py) | `ClassLifeCycleEvent`, `NetworkServerEvent` | network server life cycle event |  | 0 |
| [`NetworkServerCloned`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerCloned.py) | `NetworkServerLifeCycleEvent` | network server cloned |  | 0 |
| [`NetworkServerCreated`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerCreated.py) | `NetworkServerLifeCycleEvent` | network server created |  | 0 |
| [`NetworkServerExpired`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerExpired.py) | `NetworkServerLifeCycleEvent` | network server expired |  | 0 |
| [`NetworkServerInitialized`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerInitialized.py) | `NetworkServerLifeCycleEvent` | network server initialized |  | 0 |
| [`NetworkServerTimeToLiveUpdated`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerTimeToLiveUpdated.py) | `NetworkServerLifeCycleEvent` | network server time to live updated |  | 0 |
| [`NetworkServerUpdated`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerUpdated.py) | `NetworkServerLifeCycleEvent` | network server updated |  | 0 |
| [`NetworkServerTimeToLiveResetted`](../../../classes/events/networkServerEvents/networkServerLifeCycleEvents/networkServerTimeToLiveResetted.py) | `NetworkServerTimeToLiveUpdated` | network server time to live resetted |  | 0 |

Attributs ajoutés par `NetworkServerCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `NetworkServerTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### networkServerMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerMetadataEvent`](../../../classes/events/networkServerEvents/networkServerMetadataEvents/networkServerMetadataEvent.py) | `ClassMetadataEvent`, `NetworkServerEvent` | network server metadata event |  | 0 |
| [`NetworkServerDescriptionUpdated`](../../../classes/events/networkServerEvents/networkServerMetadataEvents/networkServerDescriptionUpdated.py) | `NetworkServerMetadataEvent` | network server description updated |  | 0 |
| [`NetworkServerExtraDataUpdated`](../../../classes/events/networkServerEvents/networkServerMetadataEvents/networkServerExtraDataUpdated.py) | `NetworkServerMetadataEvent` | network server extra data updated |  | 0 |
| [`NetworkServerIdentityUpdated`](../../../classes/events/networkServerEvents/networkServerMetadataEvents/networkServerIdentityUpdated.py) | `NetworkServerMetadataEvent` | network server identity updated |  | 0 |
| [`NetworkServerSourceNameUpdated`](../../../classes/events/networkServerEvents/networkServerMetadataEvents/networkServerSourceNameUpdated.py) | `NetworkServerMetadataEvent` | network server source name updated |  | 0 |

### networkServerOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerOperationEvent`](../../../classes/events/networkServerEvents/networkServerOperationEvents/networkServerOperationEvent.py) | `NetworkServerEvent` | network server operation event |  | 0 |
| [`NetworkServerClientConnected`](../../../classes/events/networkServerEvents/networkServerOperationEvents/networkServerClientConnected.py) | `NetworkServerOperationEvent` | network server client connected |  | 0 |
| [`NetworkServerClientDisconnected`](../../../classes/events/networkServerEvents/networkServerOperationEvents/networkServerClientDisconnected.py) | `NetworkServerOperationEvent` | network server client disconnected |  | 0 |
| [`NetworkServerStarted`](../../../classes/events/networkServerEvents/networkServerOperationEvents/networkServerStarted.py) | `NetworkServerOperationEvent` | network server started |  | 0 |
| [`NetworkServerStopped`](../../../classes/events/networkServerEvents/networkServerOperationEvents/networkServerStopped.py) | `NetworkServerOperationEvent` | network server stopped |  | 0 |

Attributs ajoutés par `NetworkServerOperationEvent` :

- `networkServerAction` : network server operation performed (str: start, stop, connect, disconnect, process)
- `networkServerClientName` : name of the client concerned by the operation (str ("" if no client is concerned))

### networkServerSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerSerializationEvent`](../../../classes/events/networkServerEvents/networkServerSerializationEvents/networkServerSerializationEvent.py) | `ClassSerializationEvent`, `NetworkServerEvent` | network server serialization event |  | 0 |
| [`NetworkServerDeserialized`](../../../classes/events/networkServerEvents/networkServerSerializationEvents/networkServerDeserialized.py) | `NetworkServerSerializationEvent` | network server deserialized |  | 0 |
| [`NetworkServerSerialized`](../../../classes/events/networkServerEvents/networkServerSerializationEvents/networkServerSerialized.py) | `NetworkServerSerializationEvent` | network server serialized |  | 0 |

### networkServerStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerStateEvent`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerStateEvent.py) | `ClassStateEvent`, `NetworkServerEvent` | network server state event |  | 0 |
| [`NetworkServerModificationDenied`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerModificationDenied.py) | `NetworkServerStateEvent` | network server modification denied |  | 2 |
| [`NetworkServerStateChanged`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerStateChanged.py) | `NetworkServerStateEvent` | network server state changed |  | 0 |
| [`NetworkServerActivated`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerActivated.py) | `NetworkServerStateChanged` | network server activated |  | 0 |
| [`NetworkServerConformityChecked`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerConformityChecked.py) | `NetworkServerStateChanged` | network server conformity checked |  | 0 |
| [`NetworkServerDisabled`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerDisabled.py) | `NetworkServerStateChanged` | network server disabled |  | 0 |
| [`NetworkServerLocked`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerLocked.py) | `NetworkServerStateChanged` | network server locked |  | 0 |
| [`NetworkServerPriorityChanged`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerPriorityChanged.py) | `NetworkServerStateChanged` | network server priority changed |  | 0 |
| [`NetworkServerUnlocked`](../../../classes/events/networkServerEvents/networkServerStateEvents/networkServerUnlocked.py) | `NetworkServerStateChanged` | network server unlocked |  | 0 |

### networkServerStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerStorageEvent`](../../../classes/events/networkServerEvents/networkServerStorageEvents/networkServerStorageEvent.py) | `ClassStorageEvent`, `NetworkServerEvent` | network server storage event |  | 0 |
| [`NetworkServerLoaded`](../../../classes/events/networkServerEvents/networkServerStorageEvents/networkServerLoaded.py) | `NetworkServerStorageEvent` | network server loaded |  | 0 |
| [`NetworkServerRegistered`](../../../classes/events/networkServerEvents/networkServerStorageEvents/networkServerRegistered.py) | `NetworkServerStorageEvent` | network server registered |  | 0 |
| [`NetworkServerSaved`](../../../classes/events/networkServerEvents/networkServerStorageEvents/networkServerSaved.py) | `NetworkServerStorageEvent` | network server saved |  | 0 |
| [`NetworkServerUnregistered`](../../../classes/events/networkServerEvents/networkServerStorageEvents/networkServerUnregistered.py) | `NetworkServerStorageEvent` | network server unregistered |  | 0 |

### networkServerTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerTagsEvent`](../../../classes/events/networkServerEvents/networkServerTagsEvents/networkServerTagsEvent.py) | `ClassTagsEvent`, `NetworkServerEvent` | network server tags event |  | 0 |
| [`NetworkServerTagAdded`](../../../classes/events/networkServerEvents/networkServerTagsEvents/networkServerTagAdded.py) | `NetworkServerTagsEvent` | network server tag added |  | 0 |
| [`NetworkServerTagRemoved`](../../../classes/events/networkServerEvents/networkServerTagsEvents/networkServerTagRemoved.py) | `NetworkServerTagsEvent` | network server tag removed |  | 0 |
| [`NetworkServerTagsUpdated`](../../../classes/events/networkServerEvents/networkServerTagsEvents/networkServerTagsUpdated.py) | `NetworkServerTagsEvent` | network server tags updated |  | 0 |

## Erreurs

### networkServerErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerError`](../../../classes/events/errors/networkServerErrors/networkServerError.py) | `NetworkServerEvent`, `ClassError` | network server error |  | 0 |
| [`NetworkServerAttributeNotConform`](../../../classes/events/errors/networkServerErrors/networkServerAttributeNotConform.py) | `ClassAttributeNotConform`, `NetworkServerError` | network server attribute not conform | 422 | 2 |
| [`NetworkServerNotConform`](../../../classes/events/errors/networkServerErrors/networkServerNotConform.py) | `ClassNotConform`, `NetworkServerError` | network server not conform | 422 | 3 |

### networkServerAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerAccessError`](../../../classes/events/errors/networkServerErrors/networkServerAccessErrors/networkServerAccessError.py) | `ClassAccessError`, `NetworkServerError` | network server access error | 403 | 2 |
| [`FailedCheckNetworkServerChecksum`](../../../classes/events/errors/networkServerErrors/networkServerAccessErrors/failedCheckNetworkServerChecksum.py) | `NetworkServerAccessError` | failed check network server checksum | 500 | 2 |
| [`FailedInspectNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerAccessErrors/failedInspectNetworkServer.py) | `NetworkServerAccessError` | failed inspect network server | 500 | 2 |
| [`InvalidNetworkServerChecksum`](../../../classes/events/errors/networkServerErrors/networkServerAccessErrors/invalidNetworkServerChecksum.py) | `NetworkServerAccessError` | invalid network server checksum | 422 | 3 |
| [`NetworkServerAccessDenied`](../../../classes/events/errors/networkServerErrors/networkServerAccessErrors/networkServerAccessDenied.py) | `NetworkServerAccessError` | network server access denied | 403 | 3 |

Attributs ajoutés par `InvalidNetworkServerChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### networkServerComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerComparisonError`](../../../classes/events/errors/networkServerErrors/networkServerComparisonErrors/networkServerComparisonError.py) | `ClassComparisonError`, `NetworkServerError` | network server comparison error | 500 | 2 |
| [`FailedCheckNetworkServerDiff`](../../../classes/events/errors/networkServerErrors/networkServerComparisonErrors/failedCheckNetworkServerDiff.py) | `NetworkServerComparisonError` | failed check network server diff | 500 | 2 |
| [`FailedCheckNetworkServerEquality`](../../../classes/events/errors/networkServerErrors/networkServerComparisonErrors/failedCheckNetworkServerEquality.py) | `NetworkServerComparisonError` | failed check network server equality | 500 | 2 |
| [`IncompatibleNetworkServerComparison`](../../../classes/events/errors/networkServerErrors/networkServerComparisonErrors/incompatibleNetworkServerComparison.py) | `NetworkServerComparisonError` | incompatible network server comparison | 422 | 2 |

### networkServerLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerLifeCycleError`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/networkServerLifeCycleError.py) | `ClassLifeCycleError`, `NetworkServerError` | network server life cycle error | 500 | 2 |
| [`FailedCloneNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/failedCloneNetworkServer.py) | `NetworkServerLifeCycleError` | failed clone network server | 500 | 2 |
| [`FailedCreateNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/failedCreateNetworkServer.py) | `NetworkServerLifeCycleError` | failed create network server | 500 | 2 |
| [`FailedInitializeNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/failedInitializeNetworkServer.py) | `NetworkServerLifeCycleError` | failed initialize network server | 500 | 2 |
| [`FailedResetNetworkServerTimeToLive`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/failedResetNetworkServerTimeToLive.py) | `NetworkServerLifeCycleError` | failed reset network server time to live | 500 | 2 |
| [`FailedUpdateNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/failedUpdateNetworkServer.py) | `NetworkServerLifeCycleError` | failed update network server | 500 | 2 |
| [`FailedUpdateNetworkServerTimeToLive`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/failedUpdateNetworkServerTimeToLive.py) | `NetworkServerLifeCycleError` | failed update network server time to live | 500 | 2 |
| [`NetworkServerExpiredError`](../../../classes/events/errors/networkServerErrors/networkServerLifeCycleErrors/networkServerExpiredError.py) | `NetworkServerLifeCycleError` | network server expired error | 410 | 2 |

### networkServerMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerMetadataError`](../../../classes/events/errors/networkServerErrors/networkServerMetadataErrors/networkServerMetadataError.py) | `ClassMetadataError`, `NetworkServerError` | network server metadata error | 500 | 2 |
| [`FailedUpdateNetworkServerDescription`](../../../classes/events/errors/networkServerErrors/networkServerMetadataErrors/failedUpdateNetworkServerDescription.py) | `NetworkServerMetadataError` | failed update network server description | 500 | 2 |
| [`FailedUpdateNetworkServerExtraData`](../../../classes/events/errors/networkServerErrors/networkServerMetadataErrors/failedUpdateNetworkServerExtraData.py) | `NetworkServerMetadataError` | failed update network server extra data | 500 | 2 |
| [`FailedUpdateNetworkServerIdentity`](../../../classes/events/errors/networkServerErrors/networkServerMetadataErrors/failedUpdateNetworkServerIdentity.py) | `NetworkServerMetadataError` | failed update network server identity | 500 | 2 |
| [`FailedUpdateNetworkServerSourceName`](../../../classes/events/errors/networkServerErrors/networkServerMetadataErrors/failedUpdateNetworkServerSourceName.py) | `NetworkServerMetadataError` | failed update network server source name | 500 | 2 |

### networkServerOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerOperationError`](../../../classes/events/errors/networkServerErrors/networkServerOperationErrors/networkServerOperationError.py) | `NetworkServerOperationEvent`, `NetworkServerError` | network server operation error |  | 0 |
| [`FailedAcceptNetworkServerClient`](../../../classes/events/errors/networkServerErrors/networkServerOperationErrors/failedAcceptNetworkServerClient.py) | `NetworkServerOperationError` | failed accept network server client | 500 | 2 |
| [`FailedProcessNetworkServerMessage`](../../../classes/events/errors/networkServerErrors/networkServerOperationErrors/failedProcessNetworkServerMessage.py) | `NetworkServerOperationError` | failed process network server message | 500 | 2 |
| [`FailedStartNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerOperationErrors/failedStartNetworkServer.py) | `NetworkServerOperationError` | failed start network server | 500 | 2 |
| [`FailedStopNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerOperationErrors/failedStopNetworkServer.py) | `NetworkServerOperationError` | failed stop network server | 500 | 2 |
| [`NetworkServerClientRefused`](../../../classes/events/errors/networkServerErrors/networkServerOperationErrors/networkServerClientRefused.py) | `NetworkServerOperationError` | network server client refused | 403 | 2 |

### networkServerSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerSerializationError`](../../../classes/events/errors/networkServerErrors/networkServerSerializationErrors/networkServerSerializationError.py) | `ClassSerializationError`, `NetworkServerError` | network server serialization error | 500 | 2 |
| [`FailedDeserializeNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerSerializationErrors/failedDeserializeNetworkServer.py) | `NetworkServerSerializationError` | failed deserialize network server | 422 | 2 |
| [`FailedSerializeNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerSerializationErrors/failedSerializeNetworkServer.py) | `NetworkServerSerializationError` | failed serialize network server | 500 | 2 |

### networkServerStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerStateError`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/networkServerStateError.py) | `ClassStateError`, `NetworkServerError` | network server state error |  | 0 |
| [`FailedActivateNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/failedActivateNetworkServer.py) | `NetworkServerStateError` | failed activate network server | 500 | 2 |
| [`FailedChangeNetworkServerPriority`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/failedChangeNetworkServerPriority.py) | `NetworkServerStateError` | failed change network server priority | 500 | 2 |
| [`FailedChangeNetworkServerState`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/failedChangeNetworkServerState.py) | `NetworkServerStateError` | failed change network server state | 500 | 2 |
| [`FailedCheckNetworkServerConformity`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/failedCheckNetworkServerConformity.py) | `NetworkServerStateError` | failed check network server conformity | 500 | 2 |
| [`FailedDisableNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/failedDisableNetworkServer.py) | `NetworkServerStateError` | failed disable network server | 500 | 2 |
| [`FailedLockNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/failedLockNetworkServer.py) | `NetworkServerStateError` | failed lock network server | 500 | 2 |
| [`FailedUnlockNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/failedUnlockNetworkServer.py) | `NetworkServerStateError` | failed unlock network server | 500 | 2 |
| [`NetworkServerActiveError`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/networkServerActiveError.py) | `NetworkServerStateError` | network server active error | 409 | 2 |
| [`NetworkServerInactiveError`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/networkServerInactiveError.py) | `NetworkServerStateError` | network server inactive error | 409 | 2 |
| [`NetworkServerLockedError`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/networkServerLockedError.py) | `NetworkServerStateError` | network server locked error | 423 | 2 |
| [`NetworkServerPriorityError`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/networkServerPriorityError.py) | `NetworkServerStateError` | network server priority error | 403 | 2 |
| [`NetworkServerReadOnlyError`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/networkServerReadOnlyError.py) | `NetworkServerStateError` | network server read only error | 403 | 2 |
| [`NetworkServerUnlockedError`](../../../classes/events/errors/networkServerErrors/networkServerStateErrors/networkServerUnlockedError.py) | `NetworkServerStateError` | network server unlocked error | 409 | 2 |

### networkServerStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerStorageError`](../../../classes/events/errors/networkServerErrors/networkServerStorageErrors/networkServerStorageError.py) | `ClassStorageError`, `NetworkServerError` | network server storage error | 500 | 2 |
| [`FailedLoadNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStorageErrors/failedLoadNetworkServer.py) | `NetworkServerStorageError` | failed load network server | 500 | 2 |
| [`FailedRegisterNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStorageErrors/failedRegisterNetworkServer.py) | `NetworkServerStorageError` | failed register network server | 500 | 2 |
| [`FailedSaveNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStorageErrors/failedSaveNetworkServer.py) | `NetworkServerStorageError` | failed save network server | 500 | 2 |
| [`FailedUnregisterNetworkServer`](../../../classes/events/errors/networkServerErrors/networkServerStorageErrors/failedUnregisterNetworkServer.py) | `NetworkServerStorageError` | failed unregister network server | 500 | 2 |

### networkServerTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NetworkServerTagsError`](../../../classes/events/errors/networkServerErrors/networkServerTagsErrors/networkServerTagsError.py) | `ClassTagsError`, `NetworkServerError` | network server tags error | 500 | 2 |
| [`FailedAddNetworkServerTag`](../../../classes/events/errors/networkServerErrors/networkServerTagsErrors/failedAddNetworkServerTag.py) | `NetworkServerTagsError` | failed add network server tag | 500 | 2 |
| [`FailedRemoveNetworkServerTag`](../../../classes/events/errors/networkServerErrors/networkServerTagsErrors/failedRemoveNetworkServerTag.py) | `NetworkServerTagsError` | failed remove network server tag | 500 | 2 |
| [`FailedUpdateNetworkServerTags`](../../../classes/events/errors/networkServerErrors/networkServerTagsErrors/failedUpdateNetworkServerTags.py) | `NetworkServerTagsError` | failed update network server tags | 500 | 2 |
