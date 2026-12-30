# Référence : events et erreurs, `protocolDevice`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### protocolDeviceEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceEvent.py) | `ClassEvent` | protocol device event |  | 0 |

Attributs ajoutés par `ProtocolDeviceEvent` :

- `targetProtocolDeviceProtocolName` : protocolDeviceProtocolName of the target protocol device (str)
- `targetProtocolDeviceFirmwareVersion` : protocolDeviceFirmwareVersion of the target protocol device (str)

### protocolDeviceAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceAccessEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceAccessEvents/protocolDeviceAccessEvent.py) | `ClassAccessEvent`, `ProtocolDeviceEvent` | protocol device access event |  | 0 |
| [`ProtocolDeviceChecksumVerified`](../../../classes/events/protocolDeviceEvents/protocolDeviceAccessEvents/protocolDeviceChecksumVerified.py) | `ProtocolDeviceAccessEvent` | protocol device checksum verified |  | 0 |
| [`ProtocolDeviceInspected`](../../../classes/events/protocolDeviceEvents/protocolDeviceAccessEvents/protocolDeviceInspected.py) | `ProtocolDeviceAccessEvent` | protocol device inspected |  | 0 |

Attributs ajoutés par `ProtocolDeviceChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### protocolDeviceComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceComparisonEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceComparisonEvents/protocolDeviceComparisonEvent.py) | `ClassComparisonEvent`, `ProtocolDeviceEvent` | protocol device comparison event |  | 0 |
| [`ProtocolDeviceDiffChecked`](../../../classes/events/protocolDeviceEvents/protocolDeviceComparisonEvents/protocolDeviceDiffChecked.py) | `ProtocolDeviceComparisonEvent` | protocol device diff checked |  | 0 |
| [`ProtocolDeviceEqualityChecked`](../../../classes/events/protocolDeviceEvents/protocolDeviceComparisonEvents/protocolDeviceEqualityChecked.py) | `ProtocolDeviceComparisonEvent` | protocol device equality checked |  | 0 |

Attributs ajoutés par `ProtocolDeviceDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ProtocolDeviceEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### protocolDeviceLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceLifeCycleEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ProtocolDeviceEvent` | protocol device life cycle event |  | 0 |
| [`ProtocolDeviceCloned`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceCloned.py) | `ProtocolDeviceLifeCycleEvent` | protocol device cloned |  | 0 |
| [`ProtocolDeviceCreated`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceCreated.py) | `ProtocolDeviceLifeCycleEvent` | protocol device created |  | 0 |
| [`ProtocolDeviceExpired`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceExpired.py) | `ProtocolDeviceLifeCycleEvent` | protocol device expired |  | 0 |
| [`ProtocolDeviceInitialized`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceInitialized.py) | `ProtocolDeviceLifeCycleEvent` | protocol device initialized |  | 0 |
| [`ProtocolDeviceTimeToLiveUpdated`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceTimeToLiveUpdated.py) | `ProtocolDeviceLifeCycleEvent` | protocol device time to live updated |  | 0 |
| [`ProtocolDeviceUpdated`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceUpdated.py) | `ProtocolDeviceLifeCycleEvent` | protocol device updated |  | 0 |
| [`ProtocolDeviceTimeToLiveResetted`](../../../classes/events/protocolDeviceEvents/protocolDeviceLifeCycleEvents/protocolDeviceTimeToLiveResetted.py) | `ProtocolDeviceTimeToLiveUpdated` | protocol device time to live resetted |  | 0 |

Attributs ajoutés par `ProtocolDeviceCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ProtocolDeviceTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### protocolDeviceMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceMetadataEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceMetadataEvents/protocolDeviceMetadataEvent.py) | `ClassMetadataEvent`, `ProtocolDeviceEvent` | protocol device metadata event |  | 0 |
| [`ProtocolDeviceDescriptionUpdated`](../../../classes/events/protocolDeviceEvents/protocolDeviceMetadataEvents/protocolDeviceDescriptionUpdated.py) | `ProtocolDeviceMetadataEvent` | protocol device description updated |  | 0 |
| [`ProtocolDeviceExtraDataUpdated`](../../../classes/events/protocolDeviceEvents/protocolDeviceMetadataEvents/protocolDeviceExtraDataUpdated.py) | `ProtocolDeviceMetadataEvent` | protocol device extra data updated |  | 0 |
| [`ProtocolDeviceIdentityUpdated`](../../../classes/events/protocolDeviceEvents/protocolDeviceMetadataEvents/protocolDeviceIdentityUpdated.py) | `ProtocolDeviceMetadataEvent` | protocol device identity updated |  | 0 |
| [`ProtocolDeviceSourceNameUpdated`](../../../classes/events/protocolDeviceEvents/protocolDeviceMetadataEvents/protocolDeviceSourceNameUpdated.py) | `ProtocolDeviceMetadataEvent` | protocol device source name updated |  | 0 |

### protocolDeviceOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceOperationEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceOperationEvents/protocolDeviceOperationEvent.py) | `ProtocolDeviceEvent` | protocol device operation event |  | 0 |
| [`ProtocolDeviceInformationChanged`](../../../classes/events/protocolDeviceEvents/protocolDeviceOperationEvents/protocolDeviceInformationChanged.py) | `ProtocolDeviceOperationEvent` | protocol device information changed |  | 0 |
| [`ProtocolDeviceLinked`](../../../classes/events/protocolDeviceEvents/protocolDeviceOperationEvents/protocolDeviceLinked.py) | `ProtocolDeviceOperationEvent` | protocol device linked |  | 0 |
| [`ProtocolDeviceUnlinked`](../../../classes/events/protocolDeviceEvents/protocolDeviceOperationEvents/protocolDeviceUnlinked.py) | `ProtocolDeviceOperationEvent` | protocol device unlinked |  | 0 |

Attributs ajoutés par `ProtocolDeviceOperationEvent` :

- `protocolDeviceAction` : protocol device operation performed (str: rename, changeType, changeDimensions)
- `protocolDeviceAttributeName` : name of the attribute of the protocol device concerned by the operation (str("": no attribute))
- `protocolDeviceOldValue` : text of the value of the attribute before the operation (str)
- `protocolDeviceNewValue` : text of the value of the attribute after the operation (str)

### protocolDeviceSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceSerializationEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceSerializationEvents/protocolDeviceSerializationEvent.py) | `ClassSerializationEvent`, `ProtocolDeviceEvent` | protocol device serialization event |  | 0 |
| [`ProtocolDeviceDeserialized`](../../../classes/events/protocolDeviceEvents/protocolDeviceSerializationEvents/protocolDeviceDeserialized.py) | `ProtocolDeviceSerializationEvent` | protocol device deserialized |  | 0 |
| [`ProtocolDeviceSerialized`](../../../classes/events/protocolDeviceEvents/protocolDeviceSerializationEvents/protocolDeviceSerialized.py) | `ProtocolDeviceSerializationEvent` | protocol device serialized |  | 0 |

### protocolDeviceStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceStateEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceStateEvent.py) | `ClassStateEvent`, `ProtocolDeviceEvent` | protocol device state event |  | 0 |
| [`ProtocolDeviceModificationDenied`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceModificationDenied.py) | `ProtocolDeviceStateEvent` | protocol device modification denied |  | 2 |
| [`ProtocolDeviceStateChanged`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceStateChanged.py) | `ProtocolDeviceStateEvent` | protocol device state changed |  | 0 |
| [`ProtocolDeviceActivated`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceActivated.py) | `ProtocolDeviceStateChanged` | protocol device activated |  | 0 |
| [`ProtocolDeviceConformityChecked`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceConformityChecked.py) | `ProtocolDeviceStateChanged` | protocol device conformity checked |  | 0 |
| [`ProtocolDeviceDisabled`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceDisabled.py) | `ProtocolDeviceStateChanged` | protocol device disabled |  | 0 |
| [`ProtocolDeviceLocked`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceLocked.py) | `ProtocolDeviceStateChanged` | protocol device locked |  | 0 |
| [`ProtocolDevicePriorityChanged`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDevicePriorityChanged.py) | `ProtocolDeviceStateChanged` | protocol device priority changed |  | 0 |
| [`ProtocolDeviceUnlocked`](../../../classes/events/protocolDeviceEvents/protocolDeviceStateEvents/protocolDeviceUnlocked.py) | `ProtocolDeviceStateChanged` | protocol device unlocked |  | 0 |

### protocolDeviceTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceTagsEvent`](../../../classes/events/protocolDeviceEvents/protocolDeviceTagsEvents/protocolDeviceTagsEvent.py) | `ClassTagsEvent`, `ProtocolDeviceEvent` | protocol device tags event |  | 0 |
| [`ProtocolDeviceTagAdded`](../../../classes/events/protocolDeviceEvents/protocolDeviceTagsEvents/protocolDeviceTagAdded.py) | `ProtocolDeviceTagsEvent` | protocol device tag added |  | 0 |
| [`ProtocolDeviceTagRemoved`](../../../classes/events/protocolDeviceEvents/protocolDeviceTagsEvents/protocolDeviceTagRemoved.py) | `ProtocolDeviceTagsEvent` | protocol device tag removed |  | 0 |
| [`ProtocolDeviceTagsUpdated`](../../../classes/events/protocolDeviceEvents/protocolDeviceTagsEvents/protocolDeviceTagsUpdated.py) | `ProtocolDeviceTagsEvent` | protocol device tags updated |  | 0 |

## Erreurs

### protocolDeviceErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceError.py) | `ProtocolDeviceEvent`, `ClassError` | protocol device error |  | 0 |
| [`ProtocolDeviceAttributeNotConform`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceAttributeNotConform.py) | `ClassAttributeNotConform`, `ProtocolDeviceError` | protocol device attribute not conform | 422 | 2 |
| [`ProtocolDeviceNotConform`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceNotConform.py) | `ClassNotConform`, `ProtocolDeviceError` | protocol device not conform | 422 | 3 |

### protocolDeviceAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceAccessError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceAccessErrors/protocolDeviceAccessError.py) | `ClassAccessError`, `ProtocolDeviceError` | protocol device access error | 403 | 2 |
| [`FailedCheckProtocolDeviceChecksum`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceAccessErrors/failedCheckProtocolDeviceChecksum.py) | `ProtocolDeviceAccessError` | failed check protocol device checksum | 500 | 2 |
| [`FailedInspectProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceAccessErrors/failedInspectProtocolDevice.py) | `ProtocolDeviceAccessError` | failed inspect protocol device | 500 | 2 |
| [`InvalidProtocolDeviceChecksum`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceAccessErrors/invalidProtocolDeviceChecksum.py) | `ProtocolDeviceAccessError` | invalid protocol device checksum | 422 | 3 |
| [`ProtocolDeviceAccessDenied`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceAccessErrors/protocolDeviceAccessDenied.py) | `ProtocolDeviceAccessError` | protocol device access denied | 403 | 3 |

Attributs ajoutés par `InvalidProtocolDeviceChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### protocolDeviceComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceComparisonError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceComparisonErrors/protocolDeviceComparisonError.py) | `ClassComparisonError`, `ProtocolDeviceError` | protocol device comparison error | 500 | 2 |
| [`FailedCheckProtocolDeviceDiff`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceComparisonErrors/failedCheckProtocolDeviceDiff.py) | `ProtocolDeviceComparisonError` | failed check protocol device diff | 500 | 2 |
| [`FailedCheckProtocolDeviceEquality`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceComparisonErrors/failedCheckProtocolDeviceEquality.py) | `ProtocolDeviceComparisonError` | failed check protocol device equality | 500 | 2 |
| [`IncompatibleProtocolDeviceComparison`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceComparisonErrors/incompatibleProtocolDeviceComparison.py) | `ProtocolDeviceComparisonError` | incompatible protocol device comparison | 422 | 2 |

### protocolDeviceLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceLifeCycleError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/protocolDeviceLifeCycleError.py) | `ClassLifeCycleError`, `ProtocolDeviceError` | protocol device life cycle error | 500 | 2 |
| [`FailedCloneProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/failedCloneProtocolDevice.py) | `ProtocolDeviceLifeCycleError` | failed clone protocol device | 500 | 2 |
| [`FailedCreateProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/failedCreateProtocolDevice.py) | `ProtocolDeviceLifeCycleError` | failed create protocol device | 500 | 2 |
| [`FailedInitializeProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/failedInitializeProtocolDevice.py) | `ProtocolDeviceLifeCycleError` | failed initialize protocol device | 500 | 2 |
| [`FailedResetProtocolDeviceTimeToLive`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/failedResetProtocolDeviceTimeToLive.py) | `ProtocolDeviceLifeCycleError` | failed reset protocol device time to live | 500 | 2 |
| [`FailedUpdateProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/failedUpdateProtocolDevice.py) | `ProtocolDeviceLifeCycleError` | failed update protocol device | 500 | 2 |
| [`FailedUpdateProtocolDeviceTimeToLive`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/failedUpdateProtocolDeviceTimeToLive.py) | `ProtocolDeviceLifeCycleError` | failed update protocol device time to live | 500 | 2 |
| [`ProtocolDeviceExpiredError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceLifeCycleErrors/protocolDeviceExpiredError.py) | `ProtocolDeviceLifeCycleError` | protocol device expired error | 410 | 2 |

### protocolDeviceMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceMetadataError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceMetadataErrors/protocolDeviceMetadataError.py) | `ClassMetadataError`, `ProtocolDeviceError` | protocol device metadata error | 500 | 2 |
| [`FailedUpdateProtocolDeviceDescription`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceMetadataErrors/failedUpdateProtocolDeviceDescription.py) | `ProtocolDeviceMetadataError` | failed update protocol device description | 500 | 2 |
| [`FailedUpdateProtocolDeviceExtraData`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceMetadataErrors/failedUpdateProtocolDeviceExtraData.py) | `ProtocolDeviceMetadataError` | failed update protocol device extra data | 500 | 2 |
| [`FailedUpdateProtocolDeviceIdentity`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceMetadataErrors/failedUpdateProtocolDeviceIdentity.py) | `ProtocolDeviceMetadataError` | failed update protocol device identity | 500 | 2 |
| [`FailedUpdateProtocolDeviceSourceName`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceMetadataErrors/failedUpdateProtocolDeviceSourceName.py) | `ProtocolDeviceMetadataError` | failed update protocol device source name | 500 | 2 |

### protocolDeviceOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceOperationError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceOperationErrors/protocolDeviceOperationError.py) | `ProtocolDeviceOperationEvent`, `ProtocolDeviceError` | protocol device operation error |  | 0 |
| [`FailedChangeProtocolDeviceInformation`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceOperationErrors/failedChangeProtocolDeviceInformation.py) | `ProtocolDeviceOperationError` | failed change protocol device information | 500 | 2 |
| [`FailedLinkProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceOperationErrors/failedLinkProtocolDevice.py) | `ProtocolDeviceOperationError` | failed link protocol device | 500 | 2 |
| [`FailedUnlinkProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceOperationErrors/failedUnlinkProtocolDevice.py) | `ProtocolDeviceOperationError` | failed unlink protocol device | 500 | 2 |
| [`ProtocolDeviceNotFound`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceOperationErrors/protocolDeviceNotFound.py) | `ProtocolDeviceOperationError` | protocol device not found | 404 | 2 |

### protocolDeviceSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceSerializationError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceSerializationErrors/protocolDeviceSerializationError.py) | `ClassSerializationError`, `ProtocolDeviceError` | protocol device serialization error | 500 | 2 |
| [`FailedDeserializeProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceSerializationErrors/failedDeserializeProtocolDevice.py) | `ProtocolDeviceSerializationError` | failed deserialize protocol device | 422 | 2 |
| [`FailedSerializeProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceSerializationErrors/failedSerializeProtocolDevice.py) | `ProtocolDeviceSerializationError` | failed serialize protocol device | 500 | 2 |

### protocolDeviceStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceStateError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/protocolDeviceStateError.py) | `ClassStateError`, `ProtocolDeviceError` | protocol device state error |  | 0 |
| [`FailedActivateProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/failedActivateProtocolDevice.py) | `ProtocolDeviceStateError` | failed activate protocol device | 500 | 2 |
| [`FailedChangeProtocolDevicePriority`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/failedChangeProtocolDevicePriority.py) | `ProtocolDeviceStateError` | failed change protocol device priority | 500 | 2 |
| [`FailedChangeProtocolDeviceState`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/failedChangeProtocolDeviceState.py) | `ProtocolDeviceStateError` | failed change protocol device state | 500 | 2 |
| [`FailedCheckProtocolDeviceConformity`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/failedCheckProtocolDeviceConformity.py) | `ProtocolDeviceStateError` | failed check protocol device conformity | 500 | 2 |
| [`FailedDisableProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/failedDisableProtocolDevice.py) | `ProtocolDeviceStateError` | failed disable protocol device | 500 | 2 |
| [`FailedLockProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/failedLockProtocolDevice.py) | `ProtocolDeviceStateError` | failed lock protocol device | 500 | 2 |
| [`FailedUnlockProtocolDevice`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/failedUnlockProtocolDevice.py) | `ProtocolDeviceStateError` | failed unlock protocol device | 500 | 2 |
| [`ProtocolDeviceActiveError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/protocolDeviceActiveError.py) | `ProtocolDeviceStateError` | protocol device active error | 409 | 2 |
| [`ProtocolDeviceInactiveError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/protocolDeviceInactiveError.py) | `ProtocolDeviceStateError` | protocol device inactive error | 409 | 2 |
| [`ProtocolDeviceLockedError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/protocolDeviceLockedError.py) | `ProtocolDeviceStateError` | protocol device locked error | 423 | 2 |
| [`ProtocolDevicePriorityError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/protocolDevicePriorityError.py) | `ProtocolDeviceStateError` | protocol device priority error | 403 | 2 |
| [`ProtocolDeviceReadOnlyError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/protocolDeviceReadOnlyError.py) | `ProtocolDeviceStateError` | protocol device read only error | 403 | 2 |
| [`ProtocolDeviceUnlockedError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceStateErrors/protocolDeviceUnlockedError.py) | `ProtocolDeviceStateError` | protocol device unlocked error | 409 | 2 |

### protocolDeviceTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ProtocolDeviceTagsError`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceTagsErrors/protocolDeviceTagsError.py) | `ClassTagsError`, `ProtocolDeviceError` | protocol device tags error | 500 | 2 |
| [`FailedAddProtocolDeviceTag`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceTagsErrors/failedAddProtocolDeviceTag.py) | `ProtocolDeviceTagsError` | failed add protocol device tag | 500 | 2 |
| [`FailedRemoveProtocolDeviceTag`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceTagsErrors/failedRemoveProtocolDeviceTag.py) | `ProtocolDeviceTagsError` | failed remove protocol device tag | 500 | 2 |
| [`FailedUpdateProtocolDeviceTags`](../../../classes/events/errors/protocolDeviceErrors/protocolDeviceTagsErrors/failedUpdateProtocolDeviceTags.py) | `ProtocolDeviceTagsError` | failed update protocol device tags | 500 | 2 |
