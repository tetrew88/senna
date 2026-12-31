# Référence : events et erreurs, `protocol`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### protocolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolEvent`](../../../classes/events/protocolEvents/protocolEvent.py) | `ClassEvent` | protocol event |  | 0 |

Attributs ajoutés par `ProtocolEvent` :

- `targetProtocolName` : protocolName of the target protocol (str)
- `targetProtocolStatus` : protocolStatus of the target protocol (str)

### protocolAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolAccessEvent`](../../../classes/events/protocolEvents/protocolAccessEvents/protocolAccessEvent.py) | `ClassAccessEvent`, `ProtocolEvent` | protocol access event |  | 0 |
| [`ProtocolChecksumVerified`](../../../classes/events/protocolEvents/protocolAccessEvents/protocolChecksumVerified.py) | `ProtocolAccessEvent` | protocol checksum verified |  | 0 |
| [`ProtocolInspected`](../../../classes/events/protocolEvents/protocolAccessEvents/protocolInspected.py) | `ProtocolAccessEvent` | protocol inspected |  | 0 |

Attributs ajoutés par `ProtocolChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### protocolComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolComparisonEvent`](../../../classes/events/protocolEvents/protocolComparisonEvents/protocolComparisonEvent.py) | `ClassComparisonEvent`, `ProtocolEvent` | protocol comparison event |  | 0 |
| [`ProtocolDiffChecked`](../../../classes/events/protocolEvents/protocolComparisonEvents/protocolDiffChecked.py) | `ProtocolComparisonEvent` | protocol diff checked |  | 0 |
| [`ProtocolEqualityChecked`](../../../classes/events/protocolEvents/protocolComparisonEvents/protocolEqualityChecked.py) | `ProtocolComparisonEvent` | protocol equality checked |  | 0 |

Attributs ajoutés par `ProtocolDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ProtocolEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### protocolLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolLifeCycleEvent`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ProtocolEvent` | protocol life cycle event |  | 0 |
| [`ProtocolCloned`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolCloned.py) | `ProtocolLifeCycleEvent` | protocol cloned |  | 0 |
| [`ProtocolCreated`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolCreated.py) | `ProtocolLifeCycleEvent` | protocol created |  | 0 |
| [`ProtocolExpired`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolExpired.py) | `ProtocolLifeCycleEvent` | protocol expired |  | 0 |
| [`ProtocolInitialized`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolInitialized.py) | `ProtocolLifeCycleEvent` | protocol initialized |  | 0 |
| [`ProtocolTimeToLiveUpdated`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolTimeToLiveUpdated.py) | `ProtocolLifeCycleEvent` | protocol time to live updated |  | 0 |
| [`ProtocolUpdated`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolUpdated.py) | `ProtocolLifeCycleEvent` | protocol updated |  | 0 |
| [`ProtocolTimeToLiveResetted`](../../../classes/events/protocolEvents/protocolLifeCycleEvents/protocolTimeToLiveResetted.py) | `ProtocolTimeToLiveUpdated` | protocol time to live resetted |  | 0 |

Attributs ajoutés par `ProtocolCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ProtocolTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### protocolMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMetadataEvent`](../../../classes/events/protocolEvents/protocolMetadataEvents/protocolMetadataEvent.py) | `ClassMetadataEvent`, `ProtocolEvent` | protocol metadata event |  | 0 |
| [`ProtocolDescriptionUpdated`](../../../classes/events/protocolEvents/protocolMetadataEvents/protocolDescriptionUpdated.py) | `ProtocolMetadataEvent` | protocol description updated |  | 0 |
| [`ProtocolExtraDataUpdated`](../../../classes/events/protocolEvents/protocolMetadataEvents/protocolExtraDataUpdated.py) | `ProtocolMetadataEvent` | protocol extra data updated |  | 0 |
| [`ProtocolIdentityUpdated`](../../../classes/events/protocolEvents/protocolMetadataEvents/protocolIdentityUpdated.py) | `ProtocolMetadataEvent` | protocol identity updated |  | 0 |
| [`ProtocolSourceNameUpdated`](../../../classes/events/protocolEvents/protocolMetadataEvents/protocolSourceNameUpdated.py) | `ProtocolMetadataEvent` | protocol source name updated |  | 0 |

### protocolOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolOperationEvent`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolOperationEvent.py) | `ProtocolEvent` | protocol operation event |  | 0 |
| [`ProtocolInformationChanged`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolInformationChanged.py) | `ProtocolOperationEvent` | protocol information changed |  | 0 |
| [`ProtocolNewDeviceAccepted`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolNewDeviceAccepted.py) | `ProtocolOperationEvent` | protocol new device accepted |  | 0 |
| [`ProtocolNewDeviceFound`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolNewDeviceFound.py) | `ProtocolOperationEvent` | protocol new device found |  | 0 |
| [`ProtocolNewDeviceRefused`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolNewDeviceRefused.py) | `ProtocolOperationEvent` | protocol new device refused |  | 0 |
| [`ProtocolReconnected`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolReconnected.py) | `ProtocolOperationEvent` | protocol reconnected |  | 0 |
| [`ProtocolSearchStarted`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolSearchStarted.py) | `ProtocolOperationEvent` | protocol search started |  | 0 |
| [`ProtocolSearchStopped`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolSearchStopped.py) | `ProtocolOperationEvent` | protocol search stopped |  | 0 |
| [`ProtocolStarted`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolStarted.py) | `ProtocolOperationEvent` | protocol started |  | 0 |
| [`ProtocolStopped`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolStopped.py) | `ProtocolOperationEvent` | protocol stopped |  | 0 |
| [`ProtocolValueSent`](../../../classes/events/protocolEvents/protocolOperationEvents/protocolValueSent.py) | `ProtocolOperationEvent` | protocol value sent |  | 0 |

Attributs ajoutés par `ProtocolOperationEvent` :

- `protocolAction` : protocol operation performed (str: rename, changeType, changeDimensions)
- `protocolAttributeName` : name of the attribute of the protocol concerned by the operation (str("": no attribute))
- `protocolOldValue` : text of the value of the attribute before the operation (str)
- `protocolNewValue` : text of the value of the attribute after the operation (str)

### protocolSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolSerializationEvent`](../../../classes/events/protocolEvents/protocolSerializationEvents/protocolSerializationEvent.py) | `ClassSerializationEvent`, `ProtocolEvent` | protocol serialization event |  | 0 |
| [`ProtocolDeserialized`](../../../classes/events/protocolEvents/protocolSerializationEvents/protocolDeserialized.py) | `ProtocolSerializationEvent` | protocol deserialized |  | 0 |
| [`ProtocolSerialized`](../../../classes/events/protocolEvents/protocolSerializationEvents/protocolSerialized.py) | `ProtocolSerializationEvent` | protocol serialized |  | 0 |

### protocolStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolStateEvent`](../../../classes/events/protocolEvents/protocolStateEvents/protocolStateEvent.py) | `ClassStateEvent`, `ProtocolEvent` | protocol state event |  | 0 |
| [`ProtocolModificationDenied`](../../../classes/events/protocolEvents/protocolStateEvents/protocolModificationDenied.py) | `ProtocolStateEvent` | protocol modification denied |  | 2 |
| [`ProtocolStateChanged`](../../../classes/events/protocolEvents/protocolStateEvents/protocolStateChanged.py) | `ProtocolStateEvent` | protocol state changed |  | 0 |
| [`ProtocolActivated`](../../../classes/events/protocolEvents/protocolStateEvents/protocolActivated.py) | `ProtocolStateChanged` | protocol activated |  | 0 |
| [`ProtocolConformityChecked`](../../../classes/events/protocolEvents/protocolStateEvents/protocolConformityChecked.py) | `ProtocolStateChanged` | protocol conformity checked |  | 0 |
| [`ProtocolDisabled`](../../../classes/events/protocolEvents/protocolStateEvents/protocolDisabled.py) | `ProtocolStateChanged` | protocol disabled |  | 0 |
| [`ProtocolLocked`](../../../classes/events/protocolEvents/protocolStateEvents/protocolLocked.py) | `ProtocolStateChanged` | protocol locked |  | 0 |
| [`ProtocolPriorityChanged`](../../../classes/events/protocolEvents/protocolStateEvents/protocolPriorityChanged.py) | `ProtocolStateChanged` | protocol priority changed |  | 0 |
| [`ProtocolUnlocked`](../../../classes/events/protocolEvents/protocolStateEvents/protocolUnlocked.py) | `ProtocolStateChanged` | protocol unlocked |  | 0 |

### protocolStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolStorageEvent`](../../../classes/events/protocolEvents/protocolStorageEvents/protocolStorageEvent.py) | `ClassStorageEvent`, `ProtocolEvent` | protocol storage event |  | 0 |
| [`ProtocolLoaded`](../../../classes/events/protocolEvents/protocolStorageEvents/protocolLoaded.py) | `ProtocolStorageEvent` | protocol loaded |  | 0 |
| [`ProtocolRegistered`](../../../classes/events/protocolEvents/protocolStorageEvents/protocolRegistered.py) | `ProtocolStorageEvent` | protocol registered |  | 0 |
| [`ProtocolSaved`](../../../classes/events/protocolEvents/protocolStorageEvents/protocolSaved.py) | `ProtocolStorageEvent` | protocol saved |  | 0 |
| [`ProtocolUnregistered`](../../../classes/events/protocolEvents/protocolStorageEvents/protocolUnregistered.py) | `ProtocolStorageEvent` | protocol unregistered |  | 0 |

### protocolTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolTagsEvent`](../../../classes/events/protocolEvents/protocolTagsEvents/protocolTagsEvent.py) | `ClassTagsEvent`, `ProtocolEvent` | protocol tags event |  | 0 |
| [`ProtocolTagAdded`](../../../classes/events/protocolEvents/protocolTagsEvents/protocolTagAdded.py) | `ProtocolTagsEvent` | protocol tag added |  | 0 |
| [`ProtocolTagRemoved`](../../../classes/events/protocolEvents/protocolTagsEvents/protocolTagRemoved.py) | `ProtocolTagsEvent` | protocol tag removed |  | 0 |
| [`ProtocolTagsUpdated`](../../../classes/events/protocolEvents/protocolTagsEvents/protocolTagsUpdated.py) | `ProtocolTagsEvent` | protocol tags updated |  | 0 |

## Erreurs

### protocolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolError`](../../../classes/events/errors/protocolErrors/protocolError.py) | `ProtocolEvent`, `ClassError` | protocol error |  | 0 |
| [`ProtocolAttributeNotConform`](../../../classes/events/errors/protocolErrors/protocolAttributeNotConform.py) | `ClassAttributeNotConform`, `ProtocolError` | protocol attribute not conform | 422 | 2 |
| [`ProtocolNotConform`](../../../classes/events/errors/protocolErrors/protocolNotConform.py) | `ClassNotConform`, `ProtocolError` | protocol not conform | 422 | 3 |

### protocolAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolAccessError`](../../../classes/events/errors/protocolErrors/protocolAccessErrors/protocolAccessError.py) | `ClassAccessError`, `ProtocolError` | protocol access error | 403 | 2 |
| [`FailedCheckProtocolChecksum`](../../../classes/events/errors/protocolErrors/protocolAccessErrors/failedCheckProtocolChecksum.py) | `ProtocolAccessError` | failed check protocol checksum | 500 | 2 |
| [`FailedInspectProtocol`](../../../classes/events/errors/protocolErrors/protocolAccessErrors/failedInspectProtocol.py) | `ProtocolAccessError` | failed inspect protocol | 500 | 2 |
| [`InvalidProtocolChecksum`](../../../classes/events/errors/protocolErrors/protocolAccessErrors/invalidProtocolChecksum.py) | `ProtocolAccessError` | invalid protocol checksum | 422 | 3 |
| [`ProtocolAccessDenied`](../../../classes/events/errors/protocolErrors/protocolAccessErrors/protocolAccessDenied.py) | `ProtocolAccessError` | protocol access denied | 403 | 3 |

Attributs ajoutés par `InvalidProtocolChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### protocolComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolComparisonError`](../../../classes/events/errors/protocolErrors/protocolComparisonErrors/protocolComparisonError.py) | `ClassComparisonError`, `ProtocolError` | protocol comparison error | 500 | 2 |
| [`FailedCheckProtocolDiff`](../../../classes/events/errors/protocolErrors/protocolComparisonErrors/failedCheckProtocolDiff.py) | `ProtocolComparisonError` | failed check protocol diff | 500 | 2 |
| [`FailedCheckProtocolEquality`](../../../classes/events/errors/protocolErrors/protocolComparisonErrors/failedCheckProtocolEquality.py) | `ProtocolComparisonError` | failed check protocol equality | 500 | 2 |
| [`IncompatibleProtocolComparison`](../../../classes/events/errors/protocolErrors/protocolComparisonErrors/incompatibleProtocolComparison.py) | `ProtocolComparisonError` | incompatible protocol comparison | 422 | 2 |

### protocolLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolLifeCycleError`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/protocolLifeCycleError.py) | `ClassLifeCycleError`, `ProtocolError` | protocol life cycle error | 500 | 2 |
| [`FailedCloneProtocol`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/failedCloneProtocol.py) | `ProtocolLifeCycleError` | failed clone protocol | 500 | 2 |
| [`FailedCreateProtocol`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/failedCreateProtocol.py) | `ProtocolLifeCycleError` | failed create protocol | 500 | 2 |
| [`FailedInitializeProtocol`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/failedInitializeProtocol.py) | `ProtocolLifeCycleError` | failed initialize protocol | 500 | 2 |
| [`FailedResetProtocolTimeToLive`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/failedResetProtocolTimeToLive.py) | `ProtocolLifeCycleError` | failed reset protocol time to live | 500 | 2 |
| [`FailedUpdateProtocol`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/failedUpdateProtocol.py) | `ProtocolLifeCycleError` | failed update protocol | 500 | 2 |
| [`FailedUpdateProtocolTimeToLive`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/failedUpdateProtocolTimeToLive.py) | `ProtocolLifeCycleError` | failed update protocol time to live | 500 | 2 |
| [`ProtocolExpiredError`](../../../classes/events/errors/protocolErrors/protocolLifeCycleErrors/protocolExpiredError.py) | `ProtocolLifeCycleError` | protocol expired error | 410 | 2 |

### protocolMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolMetadataError`](../../../classes/events/errors/protocolErrors/protocolMetadataErrors/protocolMetadataError.py) | `ClassMetadataError`, `ProtocolError` | protocol metadata error | 500 | 2 |
| [`FailedUpdateProtocolDescription`](../../../classes/events/errors/protocolErrors/protocolMetadataErrors/failedUpdateProtocolDescription.py) | `ProtocolMetadataError` | failed update protocol description | 500 | 2 |
| [`FailedUpdateProtocolExtraData`](../../../classes/events/errors/protocolErrors/protocolMetadataErrors/failedUpdateProtocolExtraData.py) | `ProtocolMetadataError` | failed update protocol extra data | 500 | 2 |
| [`FailedUpdateProtocolIdentity`](../../../classes/events/errors/protocolErrors/protocolMetadataErrors/failedUpdateProtocolIdentity.py) | `ProtocolMetadataError` | failed update protocol identity | 500 | 2 |
| [`FailedUpdateProtocolSourceName`](../../../classes/events/errors/protocolErrors/protocolMetadataErrors/failedUpdateProtocolSourceName.py) | `ProtocolMetadataError` | failed update protocol source name | 500 | 2 |

### protocolOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolOperationError`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/protocolOperationError.py) | `ProtocolOperationEvent`, `ProtocolError` | protocol operation error |  | 0 |
| [`FailedAcceptProtocolNewDevice`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedAcceptProtocolNewDevice.py) | `ProtocolOperationError` | failed accept protocol new device | 500 | 2 |
| [`FailedChangeProtocolInformation`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedChangeProtocolInformation.py) | `ProtocolOperationError` | failed change protocol information | 500 | 2 |
| [`FailedReconnectProtocol`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedReconnectProtocol.py) | `ProtocolOperationError` | failed reconnect protocol | 500 | 2 |
| [`FailedRefuseProtocolNewDevice`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedRefuseProtocolNewDevice.py) | `ProtocolOperationError` | failed refuse protocol new device | 500 | 2 |
| [`FailedSendProtocolValue`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedSendProtocolValue.py) | `ProtocolOperationError` | failed send protocol value | 500 | 2 |
| [`FailedStartProtocol`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedStartProtocol.py) | `ProtocolOperationError` | failed start protocol | 500 | 2 |
| [`FailedStartProtocolSearch`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedStartProtocolSearch.py) | `ProtocolOperationError` | failed start protocol search | 500 | 2 |
| [`FailedStopProtocol`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedStopProtocol.py) | `ProtocolOperationError` | failed stop protocol | 500 | 2 |
| [`FailedStopProtocolSearch`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/failedStopProtocolSearch.py) | `ProtocolOperationError` | failed stop protocol search | 500 | 2 |
| [`ProtocolAlreadyExists`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/protocolAlreadyExists.py) | `ProtocolOperationError` | protocol already exists | 409 | 2 |
| [`ProtocolConnectionLost`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/protocolConnectionLost.py) | `ProtocolOperationError` | protocol connection lost | 500 | 2 |
| [`ProtocolNotFound`](../../../classes/events/errors/protocolErrors/protocolOperationErrors/protocolNotFound.py) | `ProtocolOperationError` | protocol not found | 404 | 2 |

### protocolSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolSerializationError`](../../../classes/events/errors/protocolErrors/protocolSerializationErrors/protocolSerializationError.py) | `ClassSerializationError`, `ProtocolError` | protocol serialization error | 500 | 2 |
| [`FailedDeserializeProtocol`](../../../classes/events/errors/protocolErrors/protocolSerializationErrors/failedDeserializeProtocol.py) | `ProtocolSerializationError` | failed deserialize protocol | 422 | 2 |
| [`FailedSerializeProtocol`](../../../classes/events/errors/protocolErrors/protocolSerializationErrors/failedSerializeProtocol.py) | `ProtocolSerializationError` | failed serialize protocol | 500 | 2 |

### protocolStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolStateError`](../../../classes/events/errors/protocolErrors/protocolStateErrors/protocolStateError.py) | `ClassStateError`, `ProtocolError` | protocol state error |  | 0 |
| [`FailedActivateProtocol`](../../../classes/events/errors/protocolErrors/protocolStateErrors/failedActivateProtocol.py) | `ProtocolStateError` | failed activate protocol | 500 | 2 |
| [`FailedChangeProtocolPriority`](../../../classes/events/errors/protocolErrors/protocolStateErrors/failedChangeProtocolPriority.py) | `ProtocolStateError` | failed change protocol priority | 500 | 2 |
| [`FailedChangeProtocolState`](../../../classes/events/errors/protocolErrors/protocolStateErrors/failedChangeProtocolState.py) | `ProtocolStateError` | failed change protocol state | 500 | 2 |
| [`FailedCheckProtocolConformity`](../../../classes/events/errors/protocolErrors/protocolStateErrors/failedCheckProtocolConformity.py) | `ProtocolStateError` | failed check protocol conformity | 500 | 2 |
| [`FailedDisableProtocol`](../../../classes/events/errors/protocolErrors/protocolStateErrors/failedDisableProtocol.py) | `ProtocolStateError` | failed disable protocol | 500 | 2 |
| [`FailedLockProtocol`](../../../classes/events/errors/protocolErrors/protocolStateErrors/failedLockProtocol.py) | `ProtocolStateError` | failed lock protocol | 500 | 2 |
| [`FailedUnlockProtocol`](../../../classes/events/errors/protocolErrors/protocolStateErrors/failedUnlockProtocol.py) | `ProtocolStateError` | failed unlock protocol | 500 | 2 |
| [`ProtocolActiveError`](../../../classes/events/errors/protocolErrors/protocolStateErrors/protocolActiveError.py) | `ProtocolStateError` | protocol active error | 409 | 2 |
| [`ProtocolInactiveError`](../../../classes/events/errors/protocolErrors/protocolStateErrors/protocolInactiveError.py) | `ProtocolStateError` | protocol inactive error | 409 | 2 |
| [`ProtocolLockedError`](../../../classes/events/errors/protocolErrors/protocolStateErrors/protocolLockedError.py) | `ProtocolStateError` | protocol locked error | 423 | 2 |
| [`ProtocolPriorityError`](../../../classes/events/errors/protocolErrors/protocolStateErrors/protocolPriorityError.py) | `ProtocolStateError` | protocol priority error | 403 | 2 |
| [`ProtocolReadOnlyError`](../../../classes/events/errors/protocolErrors/protocolStateErrors/protocolReadOnlyError.py) | `ProtocolStateError` | protocol read only error | 403 | 2 |
| [`ProtocolUnlockedError`](../../../classes/events/errors/protocolErrors/protocolStateErrors/protocolUnlockedError.py) | `ProtocolStateError` | protocol unlocked error | 409 | 2 |

### protocolStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolStorageError`](../../../classes/events/errors/protocolErrors/protocolStorageErrors/protocolStorageError.py) | `ClassStorageError`, `ProtocolError` | protocol storage error | 500 | 2 |
| [`FailedLoadProtocol`](../../../classes/events/errors/protocolErrors/protocolStorageErrors/failedLoadProtocol.py) | `ProtocolStorageError` | failed load protocol | 500 | 2 |
| [`FailedRegisterProtocol`](../../../classes/events/errors/protocolErrors/protocolStorageErrors/failedRegisterProtocol.py) | `ProtocolStorageError` | failed register protocol | 500 | 2 |
| [`FailedSaveProtocol`](../../../classes/events/errors/protocolErrors/protocolStorageErrors/failedSaveProtocol.py) | `ProtocolStorageError` | failed save protocol | 500 | 2 |
| [`FailedUnregisterProtocol`](../../../classes/events/errors/protocolErrors/protocolStorageErrors/failedUnregisterProtocol.py) | `ProtocolStorageError` | failed unregister protocol | 500 | 2 |

### protocolTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolTagsError`](../../../classes/events/errors/protocolErrors/protocolTagsErrors/protocolTagsError.py) | `ClassTagsError`, `ProtocolError` | protocol tags error | 500 | 2 |
| [`FailedAddProtocolTag`](../../../classes/events/errors/protocolErrors/protocolTagsErrors/failedAddProtocolTag.py) | `ProtocolTagsError` | failed add protocol tag | 500 | 2 |
| [`FailedRemoveProtocolTag`](../../../classes/events/errors/protocolErrors/protocolTagsErrors/failedRemoveProtocolTag.py) | `ProtocolTagsError` | failed remove protocol tag | 500 | 2 |
| [`FailedUpdateProtocolTags`](../../../classes/events/errors/protocolErrors/protocolTagsErrors/failedUpdateProtocolTags.py) | `ProtocolTagsError` | failed update protocol tags | 500 | 2 |
