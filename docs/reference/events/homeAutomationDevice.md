# Référence : events et erreurs, `homeAutomationDevice`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### homeAutomationDeviceEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceEvent.py) | `ClassEvent` | home automation device event |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceEvent` :

- `targetHomeAutomationDeviceName` : name of the target device, chosen by the user (str)
- `targetHomeAutomationDeviceRole` : what the target device does in the domicile, example: lighting (str)
- `targetHomeAutomationDeviceDomicileId` : identifier of the domicile of the target device (str)
- `targetHomeAutomationDevicePlaceId` : identifier of the place of the target device, a room or an exterior (str)
- `targetHomeAutomationDeviceProtocolName` : protocol of the target device, its address is never in an event (str)
- `targetHomeAutomationDeviceEngineName` : program which controls the target device (str)
- `targetHomeAutomationDeviceIsReachable` : allow to know if the target device answers (bool)

### homeAutomationDeviceAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceAccessEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceAccessEvents/homeAutomationDeviceAccessEvent.py) | `ClassAccessEvent`, `HomeAutomationDeviceEvent` | home automation device access event |  | 0 |
| [`HomeAutomationDeviceChecksumVerified`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceAccessEvents/homeAutomationDeviceChecksumVerified.py) | `HomeAutomationDeviceAccessEvent` | home automation device checksum verified |  | 0 |
| [`HomeAutomationDeviceInspected`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceAccessEvents/homeAutomationDeviceInspected.py) | `HomeAutomationDeviceAccessEvent` | home automation device inspected |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### homeAutomationDeviceComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceComparisonEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceComparisonEvents/homeAutomationDeviceComparisonEvent.py) | `ClassComparisonEvent`, `HomeAutomationDeviceEvent` | home automation device comparison event |  | 0 |
| [`HomeAutomationDeviceDiffChecked`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceComparisonEvents/homeAutomationDeviceDiffChecked.py) | `HomeAutomationDeviceComparisonEvent` | home automation device diff checked |  | 0 |
| [`HomeAutomationDeviceEqualityChecked`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceComparisonEvents/homeAutomationDeviceEqualityChecked.py) | `HomeAutomationDeviceComparisonEvent` | home automation device equality checked |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `HomeAutomationDeviceEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### homeAutomationDeviceLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceLifeCycleEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceLifeCycleEvent.py) | `ClassLifeCycleEvent`, `HomeAutomationDeviceEvent` | home automation device life cycle event |  | 0 |
| [`HomeAutomationDeviceCloned`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceCloned.py) | `HomeAutomationDeviceLifeCycleEvent` | home automation device cloned |  | 0 |
| [`HomeAutomationDeviceCreated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceCreated.py) | `HomeAutomationDeviceLifeCycleEvent` | home automation device created |  | 0 |
| [`HomeAutomationDeviceExpired`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceExpired.py) | `HomeAutomationDeviceLifeCycleEvent` | home automation device expired |  | 0 |
| [`HomeAutomationDeviceInitialized`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceInitialized.py) | `HomeAutomationDeviceLifeCycleEvent` | home automation device initialized |  | 0 |
| [`HomeAutomationDeviceTimeToLiveUpdated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceTimeToLiveUpdated.py) | `HomeAutomationDeviceLifeCycleEvent` | home automation device time to live updated |  | 0 |
| [`HomeAutomationDeviceUpdated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceUpdated.py) | `HomeAutomationDeviceLifeCycleEvent` | home automation device updated |  | 0 |
| [`HomeAutomationDeviceTimeToLiveResetted`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceLifeCycleEvents/homeAutomationDeviceTimeToLiveResetted.py) | `HomeAutomationDeviceTimeToLiveUpdated` | home automation device time to live resetted |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `HomeAutomationDeviceTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### homeAutomationDeviceMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMetadataEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceMetadataEvents/homeAutomationDeviceMetadataEvent.py) | `ClassMetadataEvent`, `HomeAutomationDeviceEvent` | home automation device metadata event |  | 0 |
| [`HomeAutomationDeviceDescriptionUpdated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceMetadataEvents/homeAutomationDeviceDescriptionUpdated.py) | `HomeAutomationDeviceMetadataEvent` | home automation device description updated |  | 0 |
| [`HomeAutomationDeviceExtraDataUpdated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceMetadataEvents/homeAutomationDeviceExtraDataUpdated.py) | `HomeAutomationDeviceMetadataEvent` | home automation device extra data updated |  | 0 |
| [`HomeAutomationDeviceIdentityUpdated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceMetadataEvents/homeAutomationDeviceIdentityUpdated.py) | `HomeAutomationDeviceMetadataEvent` | home automation device identity updated |  | 0 |
| [`HomeAutomationDeviceSourceNameUpdated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceMetadataEvents/homeAutomationDeviceSourceNameUpdated.py) | `HomeAutomationDeviceMetadataEvent` | home automation device source name updated |  | 0 |

### homeAutomationDeviceOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceOperationEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceOperationEvent.py) | `HomeAutomationDeviceEvent` | home automation device operation event |  | 0 |
| [`HomeAutomationDeviceButtonPressed`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceButtonPressed.py) | `HomeAutomationDeviceOperationEvent` | home automation device button pressed |  | 0 |
| [`HomeAutomationDeviceClosed`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceClosed.py) | `HomeAutomationDeviceOperationEvent` | home automation device closed |  | 0 |
| [`HomeAutomationDeviceDetectionEnded`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceDetectionEnded.py) | `HomeAutomationDeviceOperationEvent` | home automation device detection ended |  | 0 |
| [`HomeAutomationDeviceDetectionStarted`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceDetectionStarted.py) | `HomeAutomationDeviceOperationEvent` | home automation device detection started |  | 0 |
| [`HomeAutomationDeviceDoorLocked`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceDoorLocked.py) | `HomeAutomationDeviceOperationEvent` | home automation device door locked |  | 0 |
| [`HomeAutomationDeviceDoorUnlocked`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceDoorUnlocked.py) | `HomeAutomationDeviceOperationEvent` | home automation device door unlocked |  | 0 |
| [`HomeAutomationDeviceHeatingEnded`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceHeatingEnded.py) | `HomeAutomationDeviceOperationEvent` | home automation device heating ended |  | 0 |
| [`HomeAutomationDeviceHeatingStarted`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceHeatingStarted.py) | `HomeAutomationDeviceOperationEvent` | home automation device heating started |  | 0 |
| [`HomeAutomationDeviceLockJammed`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceLockJammed.py) | `HomeAutomationDeviceOperationEvent` | home automation device lock jammed |  | 0 |
| [`HomeAutomationDeviceOpened`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceOpened.py) | `HomeAutomationDeviceOperationEvent` | home automation device opened |  | 0 |
| [`HomeAutomationDevicePartAdded`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDevicePartAdded.py) | `HomeAutomationDeviceOperationEvent` | home automation device part added |  | 0 |
| [`HomeAutomationDevicePartRemoved`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDevicePartRemoved.py) | `HomeAutomationDeviceOperationEvent` | home automation device part removed |  | 0 |
| [`HomeAutomationDeviceTurnedOff`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceTurnedOff.py) | `HomeAutomationDeviceOperationEvent` | home automation device turned off |  | 0 |
| [`HomeAutomationDeviceTurnedOn`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceTurnedOn.py) | `HomeAutomationDeviceOperationEvent` | home automation device turned on |  | 0 |
| [`HomeAutomationDeviceValueAdded`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceValueAdded.py) | `HomeAutomationDeviceOperationEvent` | home automation device value added |  | 0 |
| [`HomeAutomationDeviceValueRemoved`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceOperationEvents/homeAutomationDeviceValueRemoved.py) | `HomeAutomationDeviceOperationEvent` | home automation device value removed |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceOperationEvent` :

- `homeAutomationDeviceAction` : operation performed (str: addValue, removeValue)
- `homeAutomationDeviceValueKey` : key of the value of the device concerned by the operation, example: brightness (str)

### homeAutomationDeviceSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceSerializationEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceSerializationEvents/homeAutomationDeviceSerializationEvent.py) | `ClassSerializationEvent`, `HomeAutomationDeviceEvent` | home automation device serialization event |  | 0 |
| [`HomeAutomationDeviceDeserialized`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceSerializationEvents/homeAutomationDeviceDeserialized.py) | `HomeAutomationDeviceSerializationEvent` | home automation device deserialized |  | 0 |
| [`HomeAutomationDeviceSerialized`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceSerializationEvents/homeAutomationDeviceSerialized.py) | `HomeAutomationDeviceSerializationEvent` | home automation device serialized |  | 0 |

### homeAutomationDeviceStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceStateEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceStateEvent.py) | `ClassStateEvent`, `HomeAutomationDeviceEvent` | home automation device state event |  | 0 |
| [`HomeAutomationDeviceModificationDenied`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceModificationDenied.py) | `HomeAutomationDeviceStateEvent` | home automation device modification denied |  | 2 |
| [`HomeAutomationDeviceReachable`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceReachable.py) | `HomeAutomationDeviceStateEvent` | home automation device reachable |  | 0 |
| [`HomeAutomationDeviceStateChanged`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceStateChanged.py) | `HomeAutomationDeviceStateEvent` | home automation device state changed |  | 0 |
| [`HomeAutomationDeviceUnreachable`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceUnreachable.py) | `HomeAutomationDeviceStateEvent` | home automation device unreachable |  | 2 |
| [`HomeAutomationDeviceActivated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceActivated.py) | `HomeAutomationDeviceStateChanged` | home automation device activated |  | 0 |
| [`HomeAutomationDeviceConformityChecked`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceConformityChecked.py) | `HomeAutomationDeviceStateChanged` | home automation device conformity checked |  | 0 |
| [`HomeAutomationDeviceDisabled`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceDisabled.py) | `HomeAutomationDeviceStateChanged` | home automation device disabled |  | 0 |
| [`HomeAutomationDeviceLocked`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceLocked.py) | `HomeAutomationDeviceStateChanged` | home automation device locked |  | 0 |
| [`HomeAutomationDevicePriorityChanged`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDevicePriorityChanged.py) | `HomeAutomationDeviceStateChanged` | home automation device priority changed |  | 0 |
| [`HomeAutomationDeviceUnlocked`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStateEvents/homeAutomationDeviceUnlocked.py) | `HomeAutomationDeviceStateChanged` | home automation device unlocked |  | 0 |

### homeAutomationDeviceStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceStorageEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStorageEvents/homeAutomationDeviceStorageEvent.py) | `ClassStorageEvent`, `HomeAutomationDeviceEvent` | home automation device storage event |  | 0 |
| [`HomeAutomationDeviceLoaded`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStorageEvents/homeAutomationDeviceLoaded.py) | `HomeAutomationDeviceStorageEvent` | home automation device loaded |  | 0 |
| [`HomeAutomationDeviceRegistered`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStorageEvents/homeAutomationDeviceRegistered.py) | `HomeAutomationDeviceStorageEvent` | home automation device registered |  | 0 |
| [`HomeAutomationDeviceSaved`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStorageEvents/homeAutomationDeviceSaved.py) | `HomeAutomationDeviceStorageEvent` | home automation device saved |  | 0 |
| [`HomeAutomationDeviceUnregistered`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceStorageEvents/homeAutomationDeviceUnregistered.py) | `HomeAutomationDeviceStorageEvent` | home automation device unregistered |  | 0 |

### homeAutomationDeviceTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceTagsEvent`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceTagsEvents/homeAutomationDeviceTagsEvent.py) | `ClassTagsEvent`, `HomeAutomationDeviceEvent` | home automation device tags event |  | 0 |
| [`HomeAutomationDeviceTagAdded`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceTagsEvents/homeAutomationDeviceTagAdded.py) | `HomeAutomationDeviceTagsEvent` | home automation device tag added |  | 0 |
| [`HomeAutomationDeviceTagRemoved`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceTagsEvents/homeAutomationDeviceTagRemoved.py) | `HomeAutomationDeviceTagsEvent` | home automation device tag removed |  | 0 |
| [`HomeAutomationDeviceTagsUpdated`](../../../classes/events/homeAutomationDeviceEvents/homeAutomationDeviceTagsEvents/homeAutomationDeviceTagsUpdated.py) | `HomeAutomationDeviceTagsEvent` | home automation device tags updated |  | 0 |

## Erreurs

### homeAutomationDeviceErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceError.py) | `HomeAutomationDeviceEvent`, `ClassError` | home automation device error |  | 0 |
| [`HomeAutomationDeviceAttributeNotConform`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceAttributeNotConform.py) | `ClassAttributeNotConform`, `HomeAutomationDeviceError` | home automation device attribute not conform | 422 | 2 |
| [`HomeAutomationDeviceNotConform`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceNotConform.py) | `ClassNotConform`, `HomeAutomationDeviceError` | home automation device not conform | 422 | 3 |

### homeAutomationDeviceAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceAccessError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceAccessErrors/homeAutomationDeviceAccessError.py) | `ClassAccessError`, `HomeAutomationDeviceError` | home automation device access error | 403 | 2 |
| [`FailedCheckHomeAutomationDeviceChecksum`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceAccessErrors/failedCheckHomeAutomationDeviceChecksum.py) | `HomeAutomationDeviceAccessError` | failed check home automation device checksum | 500 | 2 |
| [`FailedInspectHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceAccessErrors/failedInspectHomeAutomationDevice.py) | `HomeAutomationDeviceAccessError` | failed inspect home automation device | 500 | 2 |
| [`HomeAutomationDeviceAccessDenied`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceAccessErrors/homeAutomationDeviceAccessDenied.py) | `HomeAutomationDeviceAccessError` | home automation device access denied | 403 | 3 |
| [`InvalidHomeAutomationDeviceChecksum`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceAccessErrors/invalidHomeAutomationDeviceChecksum.py) | `HomeAutomationDeviceAccessError` | invalid home automation device checksum | 422 | 3 |

Attributs ajoutés par `InvalidHomeAutomationDeviceChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### homeAutomationDeviceComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceComparisonError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceComparisonErrors/homeAutomationDeviceComparisonError.py) | `ClassComparisonError`, `HomeAutomationDeviceError` | home automation device comparison error | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceDiff`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceComparisonErrors/failedCheckHomeAutomationDeviceDiff.py) | `HomeAutomationDeviceComparisonError` | failed check home automation device diff | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceEquality`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceComparisonErrors/failedCheckHomeAutomationDeviceEquality.py) | `HomeAutomationDeviceComparisonError` | failed check home automation device equality | 500 | 2 |
| [`IncompatibleHomeAutomationDeviceComparison`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceComparisonErrors/incompatibleHomeAutomationDeviceComparison.py) | `HomeAutomationDeviceComparisonError` | incompatible home automation device comparison | 422 | 2 |

### homeAutomationDeviceLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceLifeCycleError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/homeAutomationDeviceLifeCycleError.py) | `ClassLifeCycleError`, `HomeAutomationDeviceError` | home automation device life cycle error | 500 | 2 |
| [`FailedCloneHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/failedCloneHomeAutomationDevice.py) | `HomeAutomationDeviceLifeCycleError` | failed clone home automation device | 500 | 2 |
| [`FailedCreateHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/failedCreateHomeAutomationDevice.py) | `HomeAutomationDeviceLifeCycleError` | failed create home automation device | 500 | 2 |
| [`FailedInitializeHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/failedInitializeHomeAutomationDevice.py) | `HomeAutomationDeviceLifeCycleError` | failed initialize home automation device | 500 | 2 |
| [`FailedResetHomeAutomationDeviceTimeToLive`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/failedResetHomeAutomationDeviceTimeToLive.py) | `HomeAutomationDeviceLifeCycleError` | failed reset home automation device time to live | 500 | 2 |
| [`FailedUpdateHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/failedUpdateHomeAutomationDevice.py) | `HomeAutomationDeviceLifeCycleError` | failed update home automation device | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceTimeToLive`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/failedUpdateHomeAutomationDeviceTimeToLive.py) | `HomeAutomationDeviceLifeCycleError` | failed update home automation device time to live | 500 | 2 |
| [`HomeAutomationDeviceExpiredError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceLifeCycleErrors/homeAutomationDeviceExpiredError.py) | `HomeAutomationDeviceLifeCycleError` | home automation device expired error | 410 | 2 |

### homeAutomationDeviceMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceMetadataError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceMetadataErrors/homeAutomationDeviceMetadataError.py) | `ClassMetadataError`, `HomeAutomationDeviceError` | home automation device metadata error | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceDescription`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceMetadataErrors/failedUpdateHomeAutomationDeviceDescription.py) | `HomeAutomationDeviceMetadataError` | failed update home automation device description | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceExtraData`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceMetadataErrors/failedUpdateHomeAutomationDeviceExtraData.py) | `HomeAutomationDeviceMetadataError` | failed update home automation device extra data | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceIdentity`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceMetadataErrors/failedUpdateHomeAutomationDeviceIdentity.py) | `HomeAutomationDeviceMetadataError` | failed update home automation device identity | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceSourceName`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceMetadataErrors/failedUpdateHomeAutomationDeviceSourceName.py) | `HomeAutomationDeviceMetadataError` | failed update home automation device source name | 500 | 2 |

### homeAutomationDeviceOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceOperationError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/homeAutomationDeviceOperationError.py) | `HomeAutomationDeviceOperationEvent`, `HomeAutomationDeviceError` | home automation device operation error |  | 0 |
| [`FailedAddHomeAutomationDevicePart`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/failedAddHomeAutomationDevicePart.py) | `HomeAutomationDeviceOperationError` | failed add home automation device part | 500 | 2 |
| [`FailedAddHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/failedAddHomeAutomationDeviceValue.py) | `HomeAutomationDeviceOperationError` | failed add home automation device value | 500 | 2 |
| [`FailedRemoveHomeAutomationDevicePart`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/failedRemoveHomeAutomationDevicePart.py) | `HomeAutomationDeviceOperationError` | failed remove home automation device part | 500 | 2 |
| [`FailedRemoveHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/failedRemoveHomeAutomationDeviceValue.py) | `HomeAutomationDeviceOperationError` | failed remove home automation device value | 500 | 2 |
| [`HomeAutomationDeviceAlreadyExists`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/homeAutomationDeviceAlreadyExists.py) | `HomeAutomationDeviceOperationError` | home automation device already exists | 409 | 2 |
| [`HomeAutomationDeviceNotFound`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/homeAutomationDeviceNotFound.py) | `HomeAutomationDeviceOperationError` | home automation device not found | 404 | 2 |
| [`HomeAutomationDeviceNotReachable`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/homeAutomationDeviceNotReachable.py) | `HomeAutomationDeviceOperationError` | home automation device not reachable | 408 | 2 |
| [`HomeAutomationDeviceValueNotFound`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceOperationErrors/homeAutomationDeviceValueNotFound.py) | `HomeAutomationDeviceOperationError` | home automation device value not found | 404 | 2 |

### homeAutomationDeviceSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceSerializationError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceSerializationErrors/homeAutomationDeviceSerializationError.py) | `ClassSerializationError`, `HomeAutomationDeviceError` | home automation device serialization error | 500 | 2 |
| [`FailedDeserializeHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceSerializationErrors/failedDeserializeHomeAutomationDevice.py) | `HomeAutomationDeviceSerializationError` | failed deserialize home automation device | 422 | 2 |
| [`FailedSerializeHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceSerializationErrors/failedSerializeHomeAutomationDevice.py) | `HomeAutomationDeviceSerializationError` | failed serialize home automation device | 500 | 2 |

### homeAutomationDeviceStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceStateError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/homeAutomationDeviceStateError.py) | `ClassStateError`, `HomeAutomationDeviceError` | home automation device state error |  | 0 |
| [`FailedActivateHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/failedActivateHomeAutomationDevice.py) | `HomeAutomationDeviceStateError` | failed activate home automation device | 500 | 2 |
| [`FailedChangeHomeAutomationDevicePriority`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/failedChangeHomeAutomationDevicePriority.py) | `HomeAutomationDeviceStateError` | failed change home automation device priority | 500 | 2 |
| [`FailedChangeHomeAutomationDeviceState`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/failedChangeHomeAutomationDeviceState.py) | `HomeAutomationDeviceStateError` | failed change home automation device state | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceConformity`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/failedCheckHomeAutomationDeviceConformity.py) | `HomeAutomationDeviceStateError` | failed check home automation device conformity | 500 | 2 |
| [`FailedDisableHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/failedDisableHomeAutomationDevice.py) | `HomeAutomationDeviceStateError` | failed disable home automation device | 500 | 2 |
| [`FailedLockHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/failedLockHomeAutomationDevice.py) | `HomeAutomationDeviceStateError` | failed lock home automation device | 500 | 2 |
| [`FailedUnlockHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/failedUnlockHomeAutomationDevice.py) | `HomeAutomationDeviceStateError` | failed unlock home automation device | 500 | 2 |
| [`HomeAutomationDeviceActiveError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/homeAutomationDeviceActiveError.py) | `HomeAutomationDeviceStateError` | home automation device active error | 409 | 2 |
| [`HomeAutomationDeviceInactiveError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/homeAutomationDeviceInactiveError.py) | `HomeAutomationDeviceStateError` | home automation device inactive error | 409 | 2 |
| [`HomeAutomationDeviceLockedError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/homeAutomationDeviceLockedError.py) | `HomeAutomationDeviceStateError` | home automation device locked error | 423 | 2 |
| [`HomeAutomationDevicePriorityError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/homeAutomationDevicePriorityError.py) | `HomeAutomationDeviceStateError` | home automation device priority error | 403 | 2 |
| [`HomeAutomationDeviceReadOnlyError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/homeAutomationDeviceReadOnlyError.py) | `HomeAutomationDeviceStateError` | home automation device read only error | 403 | 2 |
| [`HomeAutomationDeviceUnlockedError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStateErrors/homeAutomationDeviceUnlockedError.py) | `HomeAutomationDeviceStateError` | home automation device unlocked error | 409 | 2 |

### homeAutomationDeviceStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceStorageError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStorageErrors/homeAutomationDeviceStorageError.py) | `ClassStorageError`, `HomeAutomationDeviceError` | home automation device storage error | 500 | 2 |
| [`FailedLoadHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStorageErrors/failedLoadHomeAutomationDevice.py) | `HomeAutomationDeviceStorageError` | failed load home automation device | 500 | 2 |
| [`FailedRegisterHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStorageErrors/failedRegisterHomeAutomationDevice.py) | `HomeAutomationDeviceStorageError` | failed register home automation device | 500 | 2 |
| [`FailedSaveHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStorageErrors/failedSaveHomeAutomationDevice.py) | `HomeAutomationDeviceStorageError` | failed save home automation device | 500 | 2 |
| [`FailedUnregisterHomeAutomationDevice`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceStorageErrors/failedUnregisterHomeAutomationDevice.py) | `HomeAutomationDeviceStorageError` | failed unregister home automation device | 500 | 2 |

### homeAutomationDeviceTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceTagsError`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceTagsErrors/homeAutomationDeviceTagsError.py) | `ClassTagsError`, `HomeAutomationDeviceError` | home automation device tags error | 500 | 2 |
| [`FailedAddHomeAutomationDeviceTag`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceTagsErrors/failedAddHomeAutomationDeviceTag.py) | `HomeAutomationDeviceTagsError` | failed add home automation device tag | 500 | 2 |
| [`FailedRemoveHomeAutomationDeviceTag`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceTagsErrors/failedRemoveHomeAutomationDeviceTag.py) | `HomeAutomationDeviceTagsError` | failed remove home automation device tag | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceTags`](../../../classes/events/errors/homeAutomationDeviceErrors/homeAutomationDeviceTagsErrors/failedUpdateHomeAutomationDeviceTags.py) | `HomeAutomationDeviceTagsError` | failed update home automation device tags | 500 | 2 |
