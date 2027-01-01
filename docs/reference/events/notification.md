# Référence : events et erreurs, `notification`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### notificationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationEvent`](../../../classes/events/notificationEvents/notificationEvent.py) | `ClassEvent` | notification event |  | 0 |

Attributs ajoutés par `NotificationEvent` :

- `targetNotificationTitle` : notificationTitle of the target notification (str)
- `targetNotificationCount` : notificationCount of the target notification: number of times that it was sent (int)
- `targetNotificationLevel` : notificationLevel of the target notification (str: information, good, warning, error)
- `targetNotificationSender` : notificationSender of the target notification: program or notification which sent it (str)

### notificationAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationAccessEvent`](../../../classes/events/notificationEvents/notificationAccessEvents/notificationAccessEvent.py) | `ClassAccessEvent`, `NotificationEvent` | notification access event |  | 0 |
| [`NotificationChecksumVerified`](../../../classes/events/notificationEvents/notificationAccessEvents/notificationChecksumVerified.py) | `NotificationAccessEvent` | notification checksum verified |  | 0 |
| [`NotificationInspected`](../../../classes/events/notificationEvents/notificationAccessEvents/notificationInspected.py) | `NotificationAccessEvent` | notification inspected |  | 0 |

Attributs ajoutés par `NotificationChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### notificationComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationComparisonEvent`](../../../classes/events/notificationEvents/notificationComparisonEvents/notificationComparisonEvent.py) | `ClassComparisonEvent`, `NotificationEvent` | notification comparison event |  | 0 |
| [`NotificationDiffChecked`](../../../classes/events/notificationEvents/notificationComparisonEvents/notificationDiffChecked.py) | `NotificationComparisonEvent` | notification diff checked |  | 0 |
| [`NotificationEqualityChecked`](../../../classes/events/notificationEvents/notificationComparisonEvents/notificationEqualityChecked.py) | `NotificationComparisonEvent` | notification equality checked |  | 0 |

Attributs ajoutés par `NotificationDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `NotificationEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### notificationLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationLifeCycleEvent`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationLifeCycleEvent.py) | `ClassLifeCycleEvent`, `NotificationEvent` | notification life cycle event |  | 0 |
| [`NotificationCloned`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationCloned.py) | `NotificationLifeCycleEvent` | notification cloned |  | 0 |
| [`NotificationCreated`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationCreated.py) | `NotificationLifeCycleEvent` | notification created |  | 0 |
| [`NotificationExpired`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationExpired.py) | `NotificationLifeCycleEvent` | notification expired |  | 0 |
| [`NotificationInitialized`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationInitialized.py) | `NotificationLifeCycleEvent` | notification initialized |  | 0 |
| [`NotificationTimeToLiveUpdated`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationTimeToLiveUpdated.py) | `NotificationLifeCycleEvent` | notification time to live updated |  | 0 |
| [`NotificationUpdated`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationUpdated.py) | `NotificationLifeCycleEvent` | notification updated |  | 0 |
| [`NotificationTimeToLiveResetted`](../../../classes/events/notificationEvents/notificationLifeCycleEvents/notificationTimeToLiveResetted.py) | `NotificationTimeToLiveUpdated` | notification time to live resetted |  | 0 |

Attributs ajoutés par `NotificationCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `NotificationTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### notificationMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationMetadataEvent`](../../../classes/events/notificationEvents/notificationMetadataEvents/notificationMetadataEvent.py) | `ClassMetadataEvent`, `NotificationEvent` | notification metadata event |  | 0 |
| [`NotificationDescriptionUpdated`](../../../classes/events/notificationEvents/notificationMetadataEvents/notificationDescriptionUpdated.py) | `NotificationMetadataEvent` | notification description updated |  | 0 |
| [`NotificationExtraDataUpdated`](../../../classes/events/notificationEvents/notificationMetadataEvents/notificationExtraDataUpdated.py) | `NotificationMetadataEvent` | notification extra data updated |  | 0 |
| [`NotificationIdentityUpdated`](../../../classes/events/notificationEvents/notificationMetadataEvents/notificationIdentityUpdated.py) | `NotificationMetadataEvent` | notification identity updated |  | 0 |
| [`NotificationSourceNameUpdated`](../../../classes/events/notificationEvents/notificationMetadataEvents/notificationSourceNameUpdated.py) | `NotificationMetadataEvent` | notification source name updated |  | 0 |

### notificationOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationOperationEvent`](../../../classes/events/notificationEvents/notificationOperationEvents/notificationOperationEvent.py) | `NotificationEvent` | notification operation event |  | 0 |
| [`NotificationRead`](../../../classes/events/notificationEvents/notificationOperationEvents/notificationRead.py) | `NotificationOperationEvent` | notification read |  | 0 |
| [`NotificationRepeated`](../../../classes/events/notificationEvents/notificationOperationEvents/notificationRepeated.py) | `NotificationOperationEvent` | notification repeated |  | 0 |
| [`NotificationSent`](../../../classes/events/notificationEvents/notificationOperationEvents/notificationSent.py) | `NotificationOperationEvent` | notification sent |  | 0 |

Attributs ajoutés par `NotificationOperationEvent` :

- `notificationOperation` : operation performed on the notification (str: send, repeat, read)

Attributs ajoutés par `NotificationRead` :

- `notificationReader` : name of the user who has read the notification (str)

### notificationSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationSerializationEvent`](../../../classes/events/notificationEvents/notificationSerializationEvents/notificationSerializationEvent.py) | `ClassSerializationEvent`, `NotificationEvent` | notification serialization event |  | 0 |
| [`NotificationDeserialized`](../../../classes/events/notificationEvents/notificationSerializationEvents/notificationDeserialized.py) | `NotificationSerializationEvent` | notification deserialized |  | 0 |
| [`NotificationSerialized`](../../../classes/events/notificationEvents/notificationSerializationEvents/notificationSerialized.py) | `NotificationSerializationEvent` | notification serialized |  | 0 |

### notificationStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationStateEvent`](../../../classes/events/notificationEvents/notificationStateEvents/notificationStateEvent.py) | `ClassStateEvent`, `NotificationEvent` | notification state event |  | 0 |
| [`NotificationModificationDenied`](../../../classes/events/notificationEvents/notificationStateEvents/notificationModificationDenied.py) | `NotificationStateEvent` | notification modification denied |  | 2 |
| [`NotificationStateChanged`](../../../classes/events/notificationEvents/notificationStateEvents/notificationStateChanged.py) | `NotificationStateEvent` | notification state changed |  | 0 |
| [`NotificationActivated`](../../../classes/events/notificationEvents/notificationStateEvents/notificationActivated.py) | `NotificationStateChanged` | notification activated |  | 0 |
| [`NotificationConformityChecked`](../../../classes/events/notificationEvents/notificationStateEvents/notificationConformityChecked.py) | `NotificationStateChanged` | notification conformity checked |  | 0 |
| [`NotificationDisabled`](../../../classes/events/notificationEvents/notificationStateEvents/notificationDisabled.py) | `NotificationStateChanged` | notification disabled |  | 0 |
| [`NotificationLocked`](../../../classes/events/notificationEvents/notificationStateEvents/notificationLocked.py) | `NotificationStateChanged` | notification locked |  | 0 |
| [`NotificationPriorityChanged`](../../../classes/events/notificationEvents/notificationStateEvents/notificationPriorityChanged.py) | `NotificationStateChanged` | notification priority changed |  | 0 |
| [`NotificationUnlocked`](../../../classes/events/notificationEvents/notificationStateEvents/notificationUnlocked.py) | `NotificationStateChanged` | notification unlocked |  | 0 |

### notificationStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationStorageEvent`](../../../classes/events/notificationEvents/notificationStorageEvents/notificationStorageEvent.py) | `ClassStorageEvent`, `NotificationEvent` | notification storage event |  | 0 |
| [`NotificationLoaded`](../../../classes/events/notificationEvents/notificationStorageEvents/notificationLoaded.py) | `NotificationStorageEvent` | notification loaded |  | 0 |
| [`NotificationRegistered`](../../../classes/events/notificationEvents/notificationStorageEvents/notificationRegistered.py) | `NotificationStorageEvent` | notification registered |  | 0 |
| [`NotificationSaved`](../../../classes/events/notificationEvents/notificationStorageEvents/notificationSaved.py) | `NotificationStorageEvent` | notification saved |  | 0 |
| [`NotificationUnregistered`](../../../classes/events/notificationEvents/notificationStorageEvents/notificationUnregistered.py) | `NotificationStorageEvent` | notification unregistered |  | 0 |

### notificationTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationTagsEvent`](../../../classes/events/notificationEvents/notificationTagsEvents/notificationTagsEvent.py) | `ClassTagsEvent`, `NotificationEvent` | notification tags event |  | 0 |
| [`NotificationTagAdded`](../../../classes/events/notificationEvents/notificationTagsEvents/notificationTagAdded.py) | `NotificationTagsEvent` | notification tag added |  | 0 |
| [`NotificationTagRemoved`](../../../classes/events/notificationEvents/notificationTagsEvents/notificationTagRemoved.py) | `NotificationTagsEvent` | notification tag removed |  | 0 |
| [`NotificationTagsUpdated`](../../../classes/events/notificationEvents/notificationTagsEvents/notificationTagsUpdated.py) | `NotificationTagsEvent` | notification tags updated |  | 0 |

## Erreurs

### notificationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationError`](../../../classes/events/errors/notificationErrors/notificationError.py) | `NotificationEvent`, `ClassError` | notification error |  | 0 |
| [`NotificationAttributeNotConform`](../../../classes/events/errors/notificationErrors/notificationAttributeNotConform.py) | `ClassAttributeNotConform`, `NotificationError` | notification attribute not conform | 422 | 2 |
| [`NotificationNotConform`](../../../classes/events/errors/notificationErrors/notificationNotConform.py) | `ClassNotConform`, `NotificationError` | notification not conform | 422 | 3 |

### notificationAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationAccessError`](../../../classes/events/errors/notificationErrors/notificationAccessErrors/notificationAccessError.py) | `ClassAccessError`, `NotificationError` | notification access error | 403 | 2 |
| [`FailedCheckNotificationChecksum`](../../../classes/events/errors/notificationErrors/notificationAccessErrors/failedCheckNotificationChecksum.py) | `NotificationAccessError` | failed check notification checksum | 500 | 2 |
| [`FailedInspectNotification`](../../../classes/events/errors/notificationErrors/notificationAccessErrors/failedInspectNotification.py) | `NotificationAccessError` | failed inspect notification | 500 | 2 |
| [`InvalidNotificationChecksum`](../../../classes/events/errors/notificationErrors/notificationAccessErrors/invalidNotificationChecksum.py) | `NotificationAccessError` | invalid notification checksum | 422 | 3 |
| [`NotificationAccessDenied`](../../../classes/events/errors/notificationErrors/notificationAccessErrors/notificationAccessDenied.py) | `NotificationAccessError` | notification access denied | 403 | 3 |

Attributs ajoutés par `InvalidNotificationChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### notificationComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationComparisonError`](../../../classes/events/errors/notificationErrors/notificationComparisonErrors/notificationComparisonError.py) | `ClassComparisonError`, `NotificationError` | notification comparison error | 500 | 2 |
| [`FailedCheckNotificationDiff`](../../../classes/events/errors/notificationErrors/notificationComparisonErrors/failedCheckNotificationDiff.py) | `NotificationComparisonError` | failed check notification diff | 500 | 2 |
| [`FailedCheckNotificationEquality`](../../../classes/events/errors/notificationErrors/notificationComparisonErrors/failedCheckNotificationEquality.py) | `NotificationComparisonError` | failed check notification equality | 500 | 2 |
| [`IncompatibleNotificationComparison`](../../../classes/events/errors/notificationErrors/notificationComparisonErrors/incompatibleNotificationComparison.py) | `NotificationComparisonError` | incompatible notification comparison | 422 | 2 |

### notificationLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationLifeCycleError`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/notificationLifeCycleError.py) | `ClassLifeCycleError`, `NotificationError` | notification life cycle error | 500 | 2 |
| [`FailedCloneNotification`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/failedCloneNotification.py) | `NotificationLifeCycleError` | failed clone notification | 500 | 2 |
| [`FailedCreateNotification`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/failedCreateNotification.py) | `NotificationLifeCycleError` | failed create notification | 500 | 2 |
| [`FailedInitializeNotification`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/failedInitializeNotification.py) | `NotificationLifeCycleError` | failed initialize notification | 500 | 2 |
| [`FailedResetNotificationTimeToLive`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/failedResetNotificationTimeToLive.py) | `NotificationLifeCycleError` | failed reset notification time to live | 500 | 2 |
| [`FailedUpdateNotification`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/failedUpdateNotification.py) | `NotificationLifeCycleError` | failed update notification | 500 | 2 |
| [`FailedUpdateNotificationTimeToLive`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/failedUpdateNotificationTimeToLive.py) | `NotificationLifeCycleError` | failed update notification time to live | 500 | 2 |
| [`NotificationExpiredError`](../../../classes/events/errors/notificationErrors/notificationLifeCycleErrors/notificationExpiredError.py) | `NotificationLifeCycleError` | notification expired error | 410 | 2 |

### notificationMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationMetadataError`](../../../classes/events/errors/notificationErrors/notificationMetadataErrors/notificationMetadataError.py) | `ClassMetadataError`, `NotificationError` | notification metadata error | 500 | 2 |
| [`FailedUpdateNotificationDescription`](../../../classes/events/errors/notificationErrors/notificationMetadataErrors/failedUpdateNotificationDescription.py) | `NotificationMetadataError` | failed update notification description | 500 | 2 |
| [`FailedUpdateNotificationExtraData`](../../../classes/events/errors/notificationErrors/notificationMetadataErrors/failedUpdateNotificationExtraData.py) | `NotificationMetadataError` | failed update notification extra data | 500 | 2 |
| [`FailedUpdateNotificationIdentity`](../../../classes/events/errors/notificationErrors/notificationMetadataErrors/failedUpdateNotificationIdentity.py) | `NotificationMetadataError` | failed update notification identity | 500 | 2 |
| [`FailedUpdateNotificationSourceName`](../../../classes/events/errors/notificationErrors/notificationMetadataErrors/failedUpdateNotificationSourceName.py) | `NotificationMetadataError` | failed update notification source name | 500 | 2 |

### notificationOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationOperationError`](../../../classes/events/errors/notificationErrors/notificationOperationErrors/notificationOperationError.py) | `NotificationOperationEvent`, `NotificationError` | notification operation error |  | 0 |
| [`FailedReadNotification`](../../../classes/events/errors/notificationErrors/notificationOperationErrors/failedReadNotification.py) | `NotificationOperationError` | failed read notification | 500 | 2 |
| [`FailedSendNotification`](../../../classes/events/errors/notificationErrors/notificationOperationErrors/failedSendNotification.py) | `NotificationOperationError` | failed send notification | 500 | 2 |
| [`NotificationAlreadyExists`](../../../classes/events/errors/notificationErrors/notificationOperationErrors/notificationAlreadyExists.py) | `NotificationOperationError` | notification already exists | 409 | 2 |
| [`NotificationNotFound`](../../../classes/events/errors/notificationErrors/notificationOperationErrors/notificationNotFound.py) | `NotificationOperationError` | notification not found | 404 | 2 |

### notificationSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationSerializationError`](../../../classes/events/errors/notificationErrors/notificationSerializationErrors/notificationSerializationError.py) | `ClassSerializationError`, `NotificationError` | notification serialization error | 500 | 2 |
| [`FailedDeserializeNotification`](../../../classes/events/errors/notificationErrors/notificationSerializationErrors/failedDeserializeNotification.py) | `NotificationSerializationError` | failed deserialize notification | 422 | 2 |
| [`FailedSerializeNotification`](../../../classes/events/errors/notificationErrors/notificationSerializationErrors/failedSerializeNotification.py) | `NotificationSerializationError` | failed serialize notification | 500 | 2 |

### notificationStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationStateError`](../../../classes/events/errors/notificationErrors/notificationStateErrors/notificationStateError.py) | `ClassStateError`, `NotificationError` | notification state error |  | 0 |
| [`FailedActivateNotification`](../../../classes/events/errors/notificationErrors/notificationStateErrors/failedActivateNotification.py) | `NotificationStateError` | failed activate notification | 500 | 2 |
| [`FailedChangeNotificationPriority`](../../../classes/events/errors/notificationErrors/notificationStateErrors/failedChangeNotificationPriority.py) | `NotificationStateError` | failed change notification priority | 500 | 2 |
| [`FailedChangeNotificationState`](../../../classes/events/errors/notificationErrors/notificationStateErrors/failedChangeNotificationState.py) | `NotificationStateError` | failed change notification state | 500 | 2 |
| [`FailedCheckNotificationConformity`](../../../classes/events/errors/notificationErrors/notificationStateErrors/failedCheckNotificationConformity.py) | `NotificationStateError` | failed check notification conformity | 500 | 2 |
| [`FailedDisableNotification`](../../../classes/events/errors/notificationErrors/notificationStateErrors/failedDisableNotification.py) | `NotificationStateError` | failed disable notification | 500 | 2 |
| [`FailedLockNotification`](../../../classes/events/errors/notificationErrors/notificationStateErrors/failedLockNotification.py) | `NotificationStateError` | failed lock notification | 500 | 2 |
| [`FailedUnlockNotification`](../../../classes/events/errors/notificationErrors/notificationStateErrors/failedUnlockNotification.py) | `NotificationStateError` | failed unlock notification | 500 | 2 |
| [`NotificationActiveError`](../../../classes/events/errors/notificationErrors/notificationStateErrors/notificationActiveError.py) | `NotificationStateError` | notification active error | 409 | 2 |
| [`NotificationInactiveError`](../../../classes/events/errors/notificationErrors/notificationStateErrors/notificationInactiveError.py) | `NotificationStateError` | notification inactive error | 409 | 2 |
| [`NotificationLockedError`](../../../classes/events/errors/notificationErrors/notificationStateErrors/notificationLockedError.py) | `NotificationStateError` | notification locked error | 423 | 2 |
| [`NotificationPriorityError`](../../../classes/events/errors/notificationErrors/notificationStateErrors/notificationPriorityError.py) | `NotificationStateError` | notification priority error | 403 | 2 |
| [`NotificationReadOnlyError`](../../../classes/events/errors/notificationErrors/notificationStateErrors/notificationReadOnlyError.py) | `NotificationStateError` | notification read only error | 403 | 2 |
| [`NotificationUnlockedError`](../../../classes/events/errors/notificationErrors/notificationStateErrors/notificationUnlockedError.py) | `NotificationStateError` | notification unlocked error | 409 | 2 |

### notificationStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationStorageError`](../../../classes/events/errors/notificationErrors/notificationStorageErrors/notificationStorageError.py) | `ClassStorageError`, `NotificationError` | notification storage error | 500 | 2 |
| [`FailedLoadNotification`](../../../classes/events/errors/notificationErrors/notificationStorageErrors/failedLoadNotification.py) | `NotificationStorageError` | failed load notification | 500 | 2 |
| [`FailedRegisterNotification`](../../../classes/events/errors/notificationErrors/notificationStorageErrors/failedRegisterNotification.py) | `NotificationStorageError` | failed register notification | 500 | 2 |
| [`FailedSaveNotification`](../../../classes/events/errors/notificationErrors/notificationStorageErrors/failedSaveNotification.py) | `NotificationStorageError` | failed save notification | 500 | 2 |
| [`FailedUnregisterNotification`](../../../classes/events/errors/notificationErrors/notificationStorageErrors/failedUnregisterNotification.py) | `NotificationStorageError` | failed unregister notification | 500 | 2 |

### notificationTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NotificationTagsError`](../../../classes/events/errors/notificationErrors/notificationTagsErrors/notificationTagsError.py) | `ClassTagsError`, `NotificationError` | notification tags error | 500 | 2 |
| [`FailedAddNotificationTag`](../../../classes/events/errors/notificationErrors/notificationTagsErrors/failedAddNotificationTag.py) | `NotificationTagsError` | failed add notification tag | 500 | 2 |
| [`FailedRemoveNotificationTag`](../../../classes/events/errors/notificationErrors/notificationTagsErrors/failedRemoveNotificationTag.py) | `NotificationTagsError` | failed remove notification tag | 500 | 2 |
| [`FailedUpdateNotificationTags`](../../../classes/events/errors/notificationErrors/notificationTagsErrors/failedUpdateNotificationTags.py) | `NotificationTagsError` | failed update notification tags | 500 | 2 |
