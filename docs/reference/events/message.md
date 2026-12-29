# Référence : events et erreurs, `message`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### messageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageEvent`](../../../classes/events/messageEvents/messageEvent.py) | `ClassEvent` | message event |  | 0 |

Attributs ajoutés par `MessageEvent` :

- `targetMessageSender` : messageSender of the target message (str)
- `targetMessageRecipient` : messageRecipient of the target message (str)
- `targetMessageSubject` : messageSubject of the target message (str)
- `targetMessageContentName` : messageContentName of the target message (str)

### messageAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageAccessEvent`](../../../classes/events/messageEvents/messageAccessEvents/messageAccessEvent.py) | `ClassAccessEvent`, `MessageEvent` | message access event |  | 0 |
| [`MessageChecksumVerified`](../../../classes/events/messageEvents/messageAccessEvents/messageChecksumVerified.py) | `MessageAccessEvent` | message checksum verified |  | 0 |
| [`MessageInspected`](../../../classes/events/messageEvents/messageAccessEvents/messageInspected.py) | `MessageAccessEvent` | message inspected |  | 0 |

Attributs ajoutés par `MessageChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### messageComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageComparisonEvent`](../../../classes/events/messageEvents/messageComparisonEvents/messageComparisonEvent.py) | `ClassComparisonEvent`, `MessageEvent` | message comparison event |  | 0 |
| [`MessageDiffChecked`](../../../classes/events/messageEvents/messageComparisonEvents/messageDiffChecked.py) | `MessageComparisonEvent` | message diff checked |  | 0 |
| [`MessageEqualityChecked`](../../../classes/events/messageEvents/messageComparisonEvents/messageEqualityChecked.py) | `MessageComparisonEvent` | message equality checked |  | 0 |

Attributs ajoutés par `MessageDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `MessageEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### messageLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageLifeCycleEvent`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageLifeCycleEvent.py) | `ClassLifeCycleEvent`, `MessageEvent` | message life cycle event |  | 0 |
| [`MessageCloned`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageCloned.py) | `MessageLifeCycleEvent` | message cloned |  | 0 |
| [`MessageCreated`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageCreated.py) | `MessageLifeCycleEvent` | message created |  | 0 |
| [`MessageExpired`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageExpired.py) | `MessageLifeCycleEvent` | message expired |  | 0 |
| [`MessageInitialized`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageInitialized.py) | `MessageLifeCycleEvent` | message initialized |  | 0 |
| [`MessageTimeToLiveUpdated`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageTimeToLiveUpdated.py) | `MessageLifeCycleEvent` | message time to live updated |  | 0 |
| [`MessageUpdated`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageUpdated.py) | `MessageLifeCycleEvent` | message updated |  | 0 |
| [`MessageTimeToLiveResetted`](../../../classes/events/messageEvents/messageLifeCycleEvents/messageTimeToLiveResetted.py) | `MessageTimeToLiveUpdated` | message time to live resetted |  | 0 |

Attributs ajoutés par `MessageCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `MessageTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### messageMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageMetadataEvent`](../../../classes/events/messageEvents/messageMetadataEvents/messageMetadataEvent.py) | `ClassMetadataEvent`, `MessageEvent` | message metadata event |  | 0 |
| [`MessageDescriptionUpdated`](../../../classes/events/messageEvents/messageMetadataEvents/messageDescriptionUpdated.py) | `MessageMetadataEvent` | message description updated |  | 0 |
| [`MessageExtraDataUpdated`](../../../classes/events/messageEvents/messageMetadataEvents/messageExtraDataUpdated.py) | `MessageMetadataEvent` | message extra data updated |  | 0 |
| [`MessageIdentityUpdated`](../../../classes/events/messageEvents/messageMetadataEvents/messageIdentityUpdated.py) | `MessageMetadataEvent` | message identity updated |  | 0 |
| [`MessageSourceNameUpdated`](../../../classes/events/messageEvents/messageMetadataEvents/messageSourceNameUpdated.py) | `MessageMetadataEvent` | message source name updated |  | 0 |

### messageOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageOperationEvent`](../../../classes/events/messageEvents/messageOperationEvents/messageOperationEvent.py) | `MessageEvent` | message operation event |  | 0 |
| [`MessageReceived`](../../../classes/events/messageEvents/messageOperationEvents/messageReceived.py) | `MessageOperationEvent` | message received |  | 0 |
| [`MessageSent`](../../../classes/events/messageEvents/messageOperationEvents/messageSent.py) | `MessageOperationEvent` | message sent |  | 0 |
| [`MessageSignatureVerified`](../../../classes/events/messageEvents/messageOperationEvents/messageSignatureVerified.py) | `MessageOperationEvent` | message signature verified |  | 0 |
| [`MessageSigned`](../../../classes/events/messageEvents/messageOperationEvents/messageSigned.py) | `MessageOperationEvent` | message signed |  | 0 |

Attributs ajoutés par `MessageOperationEvent` :

- `messageAction` : message operation performed (str: sign, verify, send, receive, read)

### messageSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageSerializationEvent`](../../../classes/events/messageEvents/messageSerializationEvents/messageSerializationEvent.py) | `ClassSerializationEvent`, `MessageEvent` | message serialization event |  | 0 |
| [`MessageDeserialized`](../../../classes/events/messageEvents/messageSerializationEvents/messageDeserialized.py) | `MessageSerializationEvent` | message deserialized |  | 0 |
| [`MessageSerialized`](../../../classes/events/messageEvents/messageSerializationEvents/messageSerialized.py) | `MessageSerializationEvent` | message serialized |  | 0 |

### messageStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageStateEvent`](../../../classes/events/messageEvents/messageStateEvents/messageStateEvent.py) | `ClassStateEvent`, `MessageEvent` | message state event |  | 0 |
| [`MessageModificationDenied`](../../../classes/events/messageEvents/messageStateEvents/messageModificationDenied.py) | `MessageStateEvent` | message modification denied |  | 2 |
| [`MessageStateChanged`](../../../classes/events/messageEvents/messageStateEvents/messageStateChanged.py) | `MessageStateEvent` | message state changed |  | 0 |
| [`MessageActivated`](../../../classes/events/messageEvents/messageStateEvents/messageActivated.py) | `MessageStateChanged` | message activated |  | 0 |
| [`MessageConformityChecked`](../../../classes/events/messageEvents/messageStateEvents/messageConformityChecked.py) | `MessageStateChanged` | message conformity checked |  | 0 |
| [`MessageDisabled`](../../../classes/events/messageEvents/messageStateEvents/messageDisabled.py) | `MessageStateChanged` | message disabled |  | 0 |
| [`MessageLocked`](../../../classes/events/messageEvents/messageStateEvents/messageLocked.py) | `MessageStateChanged` | message locked |  | 0 |
| [`MessagePriorityChanged`](../../../classes/events/messageEvents/messageStateEvents/messagePriorityChanged.py) | `MessageStateChanged` | message priority changed |  | 0 |
| [`MessageUnlocked`](../../../classes/events/messageEvents/messageStateEvents/messageUnlocked.py) | `MessageStateChanged` | message unlocked |  | 0 |

### messageStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageStorageEvent`](../../../classes/events/messageEvents/messageStorageEvents/messageStorageEvent.py) | `ClassStorageEvent`, `MessageEvent` | message storage event |  | 0 |
| [`MessageLoaded`](../../../classes/events/messageEvents/messageStorageEvents/messageLoaded.py) | `MessageStorageEvent` | message loaded |  | 0 |
| [`MessageRegistered`](../../../classes/events/messageEvents/messageStorageEvents/messageRegistered.py) | `MessageStorageEvent` | message registered |  | 0 |
| [`MessageSaved`](../../../classes/events/messageEvents/messageStorageEvents/messageSaved.py) | `MessageStorageEvent` | message saved |  | 0 |
| [`MessageUnregistered`](../../../classes/events/messageEvents/messageStorageEvents/messageUnregistered.py) | `MessageStorageEvent` | message unregistered |  | 0 |

### messageTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageTagsEvent`](../../../classes/events/messageEvents/messageTagsEvents/messageTagsEvent.py) | `ClassTagsEvent`, `MessageEvent` | message tags event |  | 0 |
| [`MessageTagAdded`](../../../classes/events/messageEvents/messageTagsEvents/messageTagAdded.py) | `MessageTagsEvent` | message tag added |  | 0 |
| [`MessageTagRemoved`](../../../classes/events/messageEvents/messageTagsEvents/messageTagRemoved.py) | `MessageTagsEvent` | message tag removed |  | 0 |
| [`MessageTagsUpdated`](../../../classes/events/messageEvents/messageTagsEvents/messageTagsUpdated.py) | `MessageTagsEvent` | message tags updated |  | 0 |

## Erreurs

### messageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageError`](../../../classes/events/errors/messageErrors/messageError.py) | `MessageEvent`, `ClassError` | message error |  | 0 |
| [`MessageAttributeNotConform`](../../../classes/events/errors/messageErrors/messageAttributeNotConform.py) | `ClassAttributeNotConform`, `MessageError` | message attribute not conform | 422 | 2 |
| [`MessageNotConform`](../../../classes/events/errors/messageErrors/messageNotConform.py) | `ClassNotConform`, `MessageError` | message not conform | 422 | 3 |

### messageAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageAccessError`](../../../classes/events/errors/messageErrors/messageAccessErrors/messageAccessError.py) | `ClassAccessError`, `MessageError` | message access error | 403 | 2 |
| [`FailedCheckMessageChecksum`](../../../classes/events/errors/messageErrors/messageAccessErrors/failedCheckMessageChecksum.py) | `MessageAccessError` | failed check message checksum | 500 | 2 |
| [`FailedInspectMessage`](../../../classes/events/errors/messageErrors/messageAccessErrors/failedInspectMessage.py) | `MessageAccessError` | failed inspect message | 500 | 2 |
| [`InvalidMessageChecksum`](../../../classes/events/errors/messageErrors/messageAccessErrors/invalidMessageChecksum.py) | `MessageAccessError` | invalid message checksum | 422 | 3 |
| [`MessageAccessDenied`](../../../classes/events/errors/messageErrors/messageAccessErrors/messageAccessDenied.py) | `MessageAccessError` | message access denied | 403 | 3 |

Attributs ajoutés par `InvalidMessageChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### messageComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageComparisonError`](../../../classes/events/errors/messageErrors/messageComparisonErrors/messageComparisonError.py) | `ClassComparisonError`, `MessageError` | message comparison error | 500 | 2 |
| [`FailedCheckMessageDiff`](../../../classes/events/errors/messageErrors/messageComparisonErrors/failedCheckMessageDiff.py) | `MessageComparisonError` | failed check message diff | 500 | 2 |
| [`FailedCheckMessageEquality`](../../../classes/events/errors/messageErrors/messageComparisonErrors/failedCheckMessageEquality.py) | `MessageComparisonError` | failed check message equality | 500 | 2 |
| [`IncompatibleMessageComparison`](../../../classes/events/errors/messageErrors/messageComparisonErrors/incompatibleMessageComparison.py) | `MessageComparisonError` | incompatible message comparison | 422 | 2 |

### messageLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageLifeCycleError`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/messageLifeCycleError.py) | `ClassLifeCycleError`, `MessageError` | message life cycle error | 500 | 2 |
| [`FailedCloneMessage`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/failedCloneMessage.py) | `MessageLifeCycleError` | failed clone message | 500 | 2 |
| [`FailedCreateMessage`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/failedCreateMessage.py) | `MessageLifeCycleError` | failed create message | 500 | 2 |
| [`FailedInitializeMessage`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/failedInitializeMessage.py) | `MessageLifeCycleError` | failed initialize message | 500 | 2 |
| [`FailedResetMessageTimeToLive`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/failedResetMessageTimeToLive.py) | `MessageLifeCycleError` | failed reset message time to live | 500 | 2 |
| [`FailedUpdateMessage`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/failedUpdateMessage.py) | `MessageLifeCycleError` | failed update message | 500 | 2 |
| [`FailedUpdateMessageTimeToLive`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/failedUpdateMessageTimeToLive.py) | `MessageLifeCycleError` | failed update message time to live | 500 | 2 |
| [`MessageExpiredError`](../../../classes/events/errors/messageErrors/messageLifeCycleErrors/messageExpiredError.py) | `MessageLifeCycleError` | message expired error | 410 | 2 |

### messageMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageMetadataError`](../../../classes/events/errors/messageErrors/messageMetadataErrors/messageMetadataError.py) | `ClassMetadataError`, `MessageError` | message metadata error | 500 | 2 |
| [`FailedUpdateMessageDescription`](../../../classes/events/errors/messageErrors/messageMetadataErrors/failedUpdateMessageDescription.py) | `MessageMetadataError` | failed update message description | 500 | 2 |
| [`FailedUpdateMessageExtraData`](../../../classes/events/errors/messageErrors/messageMetadataErrors/failedUpdateMessageExtraData.py) | `MessageMetadataError` | failed update message extra data | 500 | 2 |
| [`FailedUpdateMessageIdentity`](../../../classes/events/errors/messageErrors/messageMetadataErrors/failedUpdateMessageIdentity.py) | `MessageMetadataError` | failed update message identity | 500 | 2 |
| [`FailedUpdateMessageSourceName`](../../../classes/events/errors/messageErrors/messageMetadataErrors/failedUpdateMessageSourceName.py) | `MessageMetadataError` | failed update message source name | 500 | 2 |

### messageOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageOperationError`](../../../classes/events/errors/messageErrors/messageOperationErrors/messageOperationError.py) | `MessageOperationEvent`, `MessageError` | message operation error |  | 0 |
| [`FailedReadMessageContent`](../../../classes/events/errors/messageErrors/messageOperationErrors/failedReadMessageContent.py) | `MessageOperationError` | failed read message content | 500 | 2 |
| [`FailedReceiveMessage`](../../../classes/events/errors/messageErrors/messageOperationErrors/failedReceiveMessage.py) | `MessageOperationError` | failed receive message | 500 | 2 |
| [`FailedSendMessage`](../../../classes/events/errors/messageErrors/messageOperationErrors/failedSendMessage.py) | `MessageOperationError` | failed send message | 500 | 2 |
| [`FailedSignMessage`](../../../classes/events/errors/messageErrors/messageOperationErrors/failedSignMessage.py) | `MessageOperationError` | failed sign message | 500 | 2 |
| [`InvalidMessageSignature`](../../../classes/events/errors/messageErrors/messageOperationErrors/invalidMessageSignature.py) | `MessageOperationError` | invalid message signature | 403 | 2 |
| [`MessageAlreadyReceived`](../../../classes/events/errors/messageErrors/messageOperationErrors/messageAlreadyReceived.py) | `MessageOperationError` | message already received | 409 | 2 |
| [`MessageRefused`](../../../classes/events/errors/messageErrors/messageOperationErrors/messageRefused.py) | `MessageOperationError` | message refused | 403 | 2 |
| [`MessageTooOld`](../../../classes/events/errors/messageErrors/messageOperationErrors/messageTooOld.py) | `MessageOperationError` | message too old | 410 | 2 |

### messageSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageSerializationError`](../../../classes/events/errors/messageErrors/messageSerializationErrors/messageSerializationError.py) | `ClassSerializationError`, `MessageError` | message serialization error | 500 | 2 |
| [`FailedDeserializeMessage`](../../../classes/events/errors/messageErrors/messageSerializationErrors/failedDeserializeMessage.py) | `MessageSerializationError` | failed deserialize message | 422 | 2 |
| [`FailedSerializeMessage`](../../../classes/events/errors/messageErrors/messageSerializationErrors/failedSerializeMessage.py) | `MessageSerializationError` | failed serialize message | 500 | 2 |

### messageStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageStateError`](../../../classes/events/errors/messageErrors/messageStateErrors/messageStateError.py) | `ClassStateError`, `MessageError` | message state error |  | 0 |
| [`FailedActivateMessage`](../../../classes/events/errors/messageErrors/messageStateErrors/failedActivateMessage.py) | `MessageStateError` | failed activate message | 500 | 2 |
| [`FailedChangeMessagePriority`](../../../classes/events/errors/messageErrors/messageStateErrors/failedChangeMessagePriority.py) | `MessageStateError` | failed change message priority | 500 | 2 |
| [`FailedChangeMessageState`](../../../classes/events/errors/messageErrors/messageStateErrors/failedChangeMessageState.py) | `MessageStateError` | failed change message state | 500 | 2 |
| [`FailedCheckMessageConformity`](../../../classes/events/errors/messageErrors/messageStateErrors/failedCheckMessageConformity.py) | `MessageStateError` | failed check message conformity | 500 | 2 |
| [`FailedDisableMessage`](../../../classes/events/errors/messageErrors/messageStateErrors/failedDisableMessage.py) | `MessageStateError` | failed disable message | 500 | 2 |
| [`FailedLockMessage`](../../../classes/events/errors/messageErrors/messageStateErrors/failedLockMessage.py) | `MessageStateError` | failed lock message | 500 | 2 |
| [`FailedUnlockMessage`](../../../classes/events/errors/messageErrors/messageStateErrors/failedUnlockMessage.py) | `MessageStateError` | failed unlock message | 500 | 2 |
| [`MessageActiveError`](../../../classes/events/errors/messageErrors/messageStateErrors/messageActiveError.py) | `MessageStateError` | message active error | 409 | 2 |
| [`MessageInactiveError`](../../../classes/events/errors/messageErrors/messageStateErrors/messageInactiveError.py) | `MessageStateError` | message inactive error | 409 | 2 |
| [`MessageLockedError`](../../../classes/events/errors/messageErrors/messageStateErrors/messageLockedError.py) | `MessageStateError` | message locked error | 423 | 2 |
| [`MessagePriorityError`](../../../classes/events/errors/messageErrors/messageStateErrors/messagePriorityError.py) | `MessageStateError` | message priority error | 403 | 2 |
| [`MessageReadOnlyError`](../../../classes/events/errors/messageErrors/messageStateErrors/messageReadOnlyError.py) | `MessageStateError` | message read only error | 403 | 2 |
| [`MessageUnlockedError`](../../../classes/events/errors/messageErrors/messageStateErrors/messageUnlockedError.py) | `MessageStateError` | message unlocked error | 409 | 2 |

### messageStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageStorageError`](../../../classes/events/errors/messageErrors/messageStorageErrors/messageStorageError.py) | `ClassStorageError`, `MessageError` | message storage error | 500 | 2 |
| [`FailedLoadMessage`](../../../classes/events/errors/messageErrors/messageStorageErrors/failedLoadMessage.py) | `MessageStorageError` | failed load message | 500 | 2 |
| [`FailedRegisterMessage`](../../../classes/events/errors/messageErrors/messageStorageErrors/failedRegisterMessage.py) | `MessageStorageError` | failed register message | 500 | 2 |
| [`FailedSaveMessage`](../../../classes/events/errors/messageErrors/messageStorageErrors/failedSaveMessage.py) | `MessageStorageError` | failed save message | 500 | 2 |
| [`FailedUnregisterMessage`](../../../classes/events/errors/messageErrors/messageStorageErrors/failedUnregisterMessage.py) | `MessageStorageError` | failed unregister message | 500 | 2 |

### messageTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`MessageTagsError`](../../../classes/events/errors/messageErrors/messageTagsErrors/messageTagsError.py) | `ClassTagsError`, `MessageError` | message tags error | 500 | 2 |
| [`FailedAddMessageTag`](../../../classes/events/errors/messageErrors/messageTagsErrors/failedAddMessageTag.py) | `MessageTagsError` | failed add message tag | 500 | 2 |
| [`FailedRemoveMessageTag`](../../../classes/events/errors/messageErrors/messageTagsErrors/failedRemoveMessageTag.py) | `MessageTagsError` | failed remove message tag | 500 | 2 |
| [`FailedUpdateMessageTags`](../../../classes/events/errors/messageErrors/messageTagsErrors/failedUpdateMessageTags.py) | `MessageTagsError` | failed update message tags | 500 | 2 |
