# Référence : events et erreurs, `serverClient`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### serverClientEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientEvent`](../../../classes/events/serverClientEvents/serverClientEvent.py) | `ClassEvent` | server client event |  | 0 |

Attributs ajoutés par `ServerClientEvent` :

- `targetServerClientName` : serverClientName of the target server client (str)
- `targetServerClientIsConnected` : serverClientIsConnected of the target server client (bool)

### serverClientAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientAccessEvent`](../../../classes/events/serverClientEvents/serverClientAccessEvents/serverClientAccessEvent.py) | `ClassAccessEvent`, `ServerClientEvent` | server client access event |  | 0 |
| [`ServerClientChecksumVerified`](../../../classes/events/serverClientEvents/serverClientAccessEvents/serverClientChecksumVerified.py) | `ServerClientAccessEvent` | server client checksum verified |  | 0 |
| [`ServerClientInspected`](../../../classes/events/serverClientEvents/serverClientAccessEvents/serverClientInspected.py) | `ServerClientAccessEvent` | server client inspected |  | 0 |

Attributs ajoutés par `ServerClientChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### serverClientComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientComparisonEvent`](../../../classes/events/serverClientEvents/serverClientComparisonEvents/serverClientComparisonEvent.py) | `ClassComparisonEvent`, `ServerClientEvent` | server client comparison event |  | 0 |
| [`ServerClientDiffChecked`](../../../classes/events/serverClientEvents/serverClientComparisonEvents/serverClientDiffChecked.py) | `ServerClientComparisonEvent` | server client diff checked |  | 0 |
| [`ServerClientEqualityChecked`](../../../classes/events/serverClientEvents/serverClientComparisonEvents/serverClientEqualityChecked.py) | `ServerClientComparisonEvent` | server client equality checked |  | 0 |

Attributs ajoutés par `ServerClientDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ServerClientEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### serverClientLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientLifeCycleEvent`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ServerClientEvent` | server client life cycle event |  | 0 |
| [`ServerClientCloned`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientCloned.py) | `ServerClientLifeCycleEvent` | server client cloned |  | 0 |
| [`ServerClientCreated`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientCreated.py) | `ServerClientLifeCycleEvent` | server client created |  | 0 |
| [`ServerClientExpired`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientExpired.py) | `ServerClientLifeCycleEvent` | server client expired |  | 0 |
| [`ServerClientInitialized`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientInitialized.py) | `ServerClientLifeCycleEvent` | server client initialized |  | 0 |
| [`ServerClientTimeToLiveUpdated`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientTimeToLiveUpdated.py) | `ServerClientLifeCycleEvent` | server client time to live updated |  | 0 |
| [`ServerClientUpdated`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientUpdated.py) | `ServerClientLifeCycleEvent` | server client updated |  | 0 |
| [`ServerClientTimeToLiveResetted`](../../../classes/events/serverClientEvents/serverClientLifeCycleEvents/serverClientTimeToLiveResetted.py) | `ServerClientTimeToLiveUpdated` | server client time to live resetted |  | 0 |

Attributs ajoutés par `ServerClientCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ServerClientTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### serverClientMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientMetadataEvent`](../../../classes/events/serverClientEvents/serverClientMetadataEvents/serverClientMetadataEvent.py) | `ClassMetadataEvent`, `ServerClientEvent` | server client metadata event |  | 0 |
| [`ServerClientDescriptionUpdated`](../../../classes/events/serverClientEvents/serverClientMetadataEvents/serverClientDescriptionUpdated.py) | `ServerClientMetadataEvent` | server client description updated |  | 0 |
| [`ServerClientExtraDataUpdated`](../../../classes/events/serverClientEvents/serverClientMetadataEvents/serverClientExtraDataUpdated.py) | `ServerClientMetadataEvent` | server client extra data updated |  | 0 |
| [`ServerClientIdentityUpdated`](../../../classes/events/serverClientEvents/serverClientMetadataEvents/serverClientIdentityUpdated.py) | `ServerClientMetadataEvent` | server client identity updated |  | 0 |
| [`ServerClientSourceNameUpdated`](../../../classes/events/serverClientEvents/serverClientMetadataEvents/serverClientSourceNameUpdated.py) | `ServerClientMetadataEvent` | server client source name updated |  | 0 |

### serverClientOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientOperationEvent`](../../../classes/events/serverClientEvents/serverClientOperationEvents/serverClientOperationEvent.py) | `ServerClientEvent` | server client operation event |  | 0 |
| [`ServerClientConnected`](../../../classes/events/serverClientEvents/serverClientOperationEvents/serverClientConnected.py) | `ServerClientOperationEvent` | server client connected |  | 0 |
| [`ServerClientDisconnected`](../../../classes/events/serverClientEvents/serverClientOperationEvents/serverClientDisconnected.py) | `ServerClientOperationEvent` | server client disconnected |  | 0 |

Attributs ajoutés par `ServerClientOperationEvent` :

- `serverClientAction` : server client operation performed (str: connect, disconnect)

### serverClientSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientSerializationEvent`](../../../classes/events/serverClientEvents/serverClientSerializationEvents/serverClientSerializationEvent.py) | `ClassSerializationEvent`, `ServerClientEvent` | server client serialization event |  | 0 |
| [`ServerClientDeserialized`](../../../classes/events/serverClientEvents/serverClientSerializationEvents/serverClientDeserialized.py) | `ServerClientSerializationEvent` | server client deserialized |  | 0 |
| [`ServerClientSerialized`](../../../classes/events/serverClientEvents/serverClientSerializationEvents/serverClientSerialized.py) | `ServerClientSerializationEvent` | server client serialized |  | 0 |

### serverClientStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientStateEvent`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientStateEvent.py) | `ClassStateEvent`, `ServerClientEvent` | server client state event |  | 0 |
| [`ServerClientModificationDenied`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientModificationDenied.py) | `ServerClientStateEvent` | server client modification denied |  | 2 |
| [`ServerClientStateChanged`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientStateChanged.py) | `ServerClientStateEvent` | server client state changed |  | 0 |
| [`ServerClientActivated`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientActivated.py) | `ServerClientStateChanged` | server client activated |  | 0 |
| [`ServerClientConformityChecked`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientConformityChecked.py) | `ServerClientStateChanged` | server client conformity checked |  | 0 |
| [`ServerClientDisabled`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientDisabled.py) | `ServerClientStateChanged` | server client disabled |  | 0 |
| [`ServerClientLocked`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientLocked.py) | `ServerClientStateChanged` | server client locked |  | 0 |
| [`ServerClientPriorityChanged`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientPriorityChanged.py) | `ServerClientStateChanged` | server client priority changed |  | 0 |
| [`ServerClientUnlocked`](../../../classes/events/serverClientEvents/serverClientStateEvents/serverClientUnlocked.py) | `ServerClientStateChanged` | server client unlocked |  | 0 |

### serverClientStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientStorageEvent`](../../../classes/events/serverClientEvents/serverClientStorageEvents/serverClientStorageEvent.py) | `ClassStorageEvent`, `ServerClientEvent` | server client storage event |  | 0 |
| [`ServerClientLoaded`](../../../classes/events/serverClientEvents/serverClientStorageEvents/serverClientLoaded.py) | `ServerClientStorageEvent` | server client loaded |  | 0 |
| [`ServerClientRegistered`](../../../classes/events/serverClientEvents/serverClientStorageEvents/serverClientRegistered.py) | `ServerClientStorageEvent` | server client registered |  | 0 |
| [`ServerClientSaved`](../../../classes/events/serverClientEvents/serverClientStorageEvents/serverClientSaved.py) | `ServerClientStorageEvent` | server client saved |  | 0 |
| [`ServerClientUnregistered`](../../../classes/events/serverClientEvents/serverClientStorageEvents/serverClientUnregistered.py) | `ServerClientStorageEvent` | server client unregistered |  | 0 |

### serverClientTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientTagsEvent`](../../../classes/events/serverClientEvents/serverClientTagsEvents/serverClientTagsEvent.py) | `ClassTagsEvent`, `ServerClientEvent` | server client tags event |  | 0 |
| [`ServerClientTagAdded`](../../../classes/events/serverClientEvents/serverClientTagsEvents/serverClientTagAdded.py) | `ServerClientTagsEvent` | server client tag added |  | 0 |
| [`ServerClientTagRemoved`](../../../classes/events/serverClientEvents/serverClientTagsEvents/serverClientTagRemoved.py) | `ServerClientTagsEvent` | server client tag removed |  | 0 |
| [`ServerClientTagsUpdated`](../../../classes/events/serverClientEvents/serverClientTagsEvents/serverClientTagsUpdated.py) | `ServerClientTagsEvent` | server client tags updated |  | 0 |

## Erreurs

### serverClientErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientError`](../../../classes/events/errors/serverClientErrors/serverClientError.py) | `ServerClientEvent`, `ClassError` | server client error |  | 0 |
| [`ServerClientAttributeNotConform`](../../../classes/events/errors/serverClientErrors/serverClientAttributeNotConform.py) | `ClassAttributeNotConform`, `ServerClientError` | server client attribute not conform | 422 | 2 |
| [`ServerClientNotConform`](../../../classes/events/errors/serverClientErrors/serverClientNotConform.py) | `ClassNotConform`, `ServerClientError` | server client not conform | 422 | 3 |

### serverClientAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientAccessError`](../../../classes/events/errors/serverClientErrors/serverClientAccessErrors/serverClientAccessError.py) | `ClassAccessError`, `ServerClientError` | server client access error | 403 | 2 |
| [`FailedCheckServerClientChecksum`](../../../classes/events/errors/serverClientErrors/serverClientAccessErrors/failedCheckServerClientChecksum.py) | `ServerClientAccessError` | failed check server client checksum | 500 | 2 |
| [`FailedInspectServerClient`](../../../classes/events/errors/serverClientErrors/serverClientAccessErrors/failedInspectServerClient.py) | `ServerClientAccessError` | failed inspect server client | 500 | 2 |
| [`InvalidServerClientChecksum`](../../../classes/events/errors/serverClientErrors/serverClientAccessErrors/invalidServerClientChecksum.py) | `ServerClientAccessError` | invalid server client checksum | 422 | 3 |
| [`ServerClientAccessDenied`](../../../classes/events/errors/serverClientErrors/serverClientAccessErrors/serverClientAccessDenied.py) | `ServerClientAccessError` | server client access denied | 403 | 3 |

Attributs ajoutés par `InvalidServerClientChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### serverClientComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientComparisonError`](../../../classes/events/errors/serverClientErrors/serverClientComparisonErrors/serverClientComparisonError.py) | `ClassComparisonError`, `ServerClientError` | server client comparison error | 500 | 2 |
| [`FailedCheckServerClientDiff`](../../../classes/events/errors/serverClientErrors/serverClientComparisonErrors/failedCheckServerClientDiff.py) | `ServerClientComparisonError` | failed check server client diff | 500 | 2 |
| [`FailedCheckServerClientEquality`](../../../classes/events/errors/serverClientErrors/serverClientComparisonErrors/failedCheckServerClientEquality.py) | `ServerClientComparisonError` | failed check server client equality | 500 | 2 |
| [`IncompatibleServerClientComparison`](../../../classes/events/errors/serverClientErrors/serverClientComparisonErrors/incompatibleServerClientComparison.py) | `ServerClientComparisonError` | incompatible server client comparison | 422 | 2 |

### serverClientLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientLifeCycleError`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/serverClientLifeCycleError.py) | `ClassLifeCycleError`, `ServerClientError` | server client life cycle error | 500 | 2 |
| [`FailedCloneServerClient`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/failedCloneServerClient.py) | `ServerClientLifeCycleError` | failed clone server client | 500 | 2 |
| [`FailedCreateServerClient`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/failedCreateServerClient.py) | `ServerClientLifeCycleError` | failed create server client | 500 | 2 |
| [`FailedInitializeServerClient`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/failedInitializeServerClient.py) | `ServerClientLifeCycleError` | failed initialize server client | 500 | 2 |
| [`FailedResetServerClientTimeToLive`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/failedResetServerClientTimeToLive.py) | `ServerClientLifeCycleError` | failed reset server client time to live | 500 | 2 |
| [`FailedUpdateServerClient`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/failedUpdateServerClient.py) | `ServerClientLifeCycleError` | failed update server client | 500 | 2 |
| [`FailedUpdateServerClientTimeToLive`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/failedUpdateServerClientTimeToLive.py) | `ServerClientLifeCycleError` | failed update server client time to live | 500 | 2 |
| [`ServerClientExpiredError`](../../../classes/events/errors/serverClientErrors/serverClientLifeCycleErrors/serverClientExpiredError.py) | `ServerClientLifeCycleError` | server client expired error | 410 | 2 |

### serverClientMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientMetadataError`](../../../classes/events/errors/serverClientErrors/serverClientMetadataErrors/serverClientMetadataError.py) | `ClassMetadataError`, `ServerClientError` | server client metadata error | 500 | 2 |
| [`FailedUpdateServerClientDescription`](../../../classes/events/errors/serverClientErrors/serverClientMetadataErrors/failedUpdateServerClientDescription.py) | `ServerClientMetadataError` | failed update server client description | 500 | 2 |
| [`FailedUpdateServerClientExtraData`](../../../classes/events/errors/serverClientErrors/serverClientMetadataErrors/failedUpdateServerClientExtraData.py) | `ServerClientMetadataError` | failed update server client extra data | 500 | 2 |
| [`FailedUpdateServerClientIdentity`](../../../classes/events/errors/serverClientErrors/serverClientMetadataErrors/failedUpdateServerClientIdentity.py) | `ServerClientMetadataError` | failed update server client identity | 500 | 2 |
| [`FailedUpdateServerClientSourceName`](../../../classes/events/errors/serverClientErrors/serverClientMetadataErrors/failedUpdateServerClientSourceName.py) | `ServerClientMetadataError` | failed update server client source name | 500 | 2 |

### serverClientOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientOperationError`](../../../classes/events/errors/serverClientErrors/serverClientOperationErrors/serverClientOperationError.py) | `ServerClientOperationEvent`, `ServerClientError` | server client operation error |  | 0 |
| [`ServerClientNotFound`](../../../classes/events/errors/serverClientErrors/serverClientOperationErrors/serverClientNotFound.py) | `ServerClientOperationError` | server client not found | 404 | 2 |
| [`ServerClientRefused`](../../../classes/events/errors/serverClientErrors/serverClientOperationErrors/serverClientRefused.py) | `ServerClientOperationError` | server client refused | 403 | 2 |

### serverClientSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientSerializationError`](../../../classes/events/errors/serverClientErrors/serverClientSerializationErrors/serverClientSerializationError.py) | `ClassSerializationError`, `ServerClientError` | server client serialization error | 500 | 2 |
| [`FailedDeserializeServerClient`](../../../classes/events/errors/serverClientErrors/serverClientSerializationErrors/failedDeserializeServerClient.py) | `ServerClientSerializationError` | failed deserialize server client | 422 | 2 |
| [`FailedSerializeServerClient`](../../../classes/events/errors/serverClientErrors/serverClientSerializationErrors/failedSerializeServerClient.py) | `ServerClientSerializationError` | failed serialize server client | 500 | 2 |

### serverClientStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientStateError`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/serverClientStateError.py) | `ClassStateError`, `ServerClientError` | server client state error |  | 0 |
| [`FailedActivateServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/failedActivateServerClient.py) | `ServerClientStateError` | failed activate server client | 500 | 2 |
| [`FailedChangeServerClientPriority`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/failedChangeServerClientPriority.py) | `ServerClientStateError` | failed change server client priority | 500 | 2 |
| [`FailedChangeServerClientState`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/failedChangeServerClientState.py) | `ServerClientStateError` | failed change server client state | 500 | 2 |
| [`FailedCheckServerClientConformity`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/failedCheckServerClientConformity.py) | `ServerClientStateError` | failed check server client conformity | 500 | 2 |
| [`FailedDisableServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/failedDisableServerClient.py) | `ServerClientStateError` | failed disable server client | 500 | 2 |
| [`FailedLockServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/failedLockServerClient.py) | `ServerClientStateError` | failed lock server client | 500 | 2 |
| [`FailedUnlockServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/failedUnlockServerClient.py) | `ServerClientStateError` | failed unlock server client | 500 | 2 |
| [`ServerClientActiveError`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/serverClientActiveError.py) | `ServerClientStateError` | server client active error | 409 | 2 |
| [`ServerClientInactiveError`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/serverClientInactiveError.py) | `ServerClientStateError` | server client inactive error | 409 | 2 |
| [`ServerClientLockedError`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/serverClientLockedError.py) | `ServerClientStateError` | server client locked error | 423 | 2 |
| [`ServerClientPriorityError`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/serverClientPriorityError.py) | `ServerClientStateError` | server client priority error | 403 | 2 |
| [`ServerClientReadOnlyError`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/serverClientReadOnlyError.py) | `ServerClientStateError` | server client read only error | 403 | 2 |
| [`ServerClientUnlockedError`](../../../classes/events/errors/serverClientErrors/serverClientStateErrors/serverClientUnlockedError.py) | `ServerClientStateError` | server client unlocked error | 409 | 2 |

### serverClientStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientStorageError`](../../../classes/events/errors/serverClientErrors/serverClientStorageErrors/serverClientStorageError.py) | `ClassStorageError`, `ServerClientError` | server client storage error | 500 | 2 |
| [`FailedLoadServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStorageErrors/failedLoadServerClient.py) | `ServerClientStorageError` | failed load server client | 500 | 2 |
| [`FailedRegisterServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStorageErrors/failedRegisterServerClient.py) | `ServerClientStorageError` | failed register server client | 500 | 2 |
| [`FailedSaveServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStorageErrors/failedSaveServerClient.py) | `ServerClientStorageError` | failed save server client | 500 | 2 |
| [`FailedUnregisterServerClient`](../../../classes/events/errors/serverClientErrors/serverClientStorageErrors/failedUnregisterServerClient.py) | `ServerClientStorageError` | failed unregister server client | 500 | 2 |

### serverClientTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ServerClientTagsError`](../../../classes/events/errors/serverClientErrors/serverClientTagsErrors/serverClientTagsError.py) | `ClassTagsError`, `ServerClientError` | server client tags error | 500 | 2 |
| [`FailedAddServerClientTag`](../../../classes/events/errors/serverClientErrors/serverClientTagsErrors/failedAddServerClientTag.py) | `ServerClientTagsError` | failed add server client tag | 500 | 2 |
| [`FailedRemoveServerClientTag`](../../../classes/events/errors/serverClientErrors/serverClientTagsErrors/failedRemoveServerClientTag.py) | `ServerClientTagsError` | failed remove server client tag | 500 | 2 |
| [`FailedUpdateServerClientTags`](../../../classes/events/errors/serverClientErrors/serverClientTagsErrors/failedUpdateServerClientTags.py) | `ServerClientTagsError` | failed update server client tags | 500 | 2 |
