# Référence : events et erreurs, `homeAutomationDeviceValue`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### homeAutomationDeviceValueEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueEvent.py) | `ClassEvent` | home automation device value event |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceValueEvent` :

- `targetHomeAutomationDeviceValueKey` : key of the target value, unique in its device, example: brightness (str)
- `targetHomeAutomationDeviceValueName` : name of the target value, shown to the user (str)
- `targetHomeAutomationDeviceValueConfirmed` : last content given by the device (bool, int, float or str (None: unknown, or secret))
- `targetHomeAutomationDeviceValueRequested` : content asked by the user, waiting for the answer of the device (bool, int, float or str (None: nothing is asked, or secret))
- `targetHomeAutomationDeviceValueIsSecret` : allow to know if the content of the target value is secret, it is then never in the event (bool)
- `targetHomeAutomationDeviceUuid` : uuid of the device which has the value, given by set\_device (str)
- `targetHomeAutomationDeviceName` : name of the device which has the value, given by set\_device (str)

### homeAutomationDeviceValueAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueAccessEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueAccessEvents/homeAutomationDeviceValueAccessEvent.py) | `ClassAccessEvent`, `HomeAutomationDeviceValueEvent` | home automation device value access event |  | 0 |
| [`HomeAutomationDeviceValueChecksumVerified`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueAccessEvents/homeAutomationDeviceValueChecksumVerified.py) | `HomeAutomationDeviceValueAccessEvent` | home automation device value checksum verified |  | 0 |
| [`HomeAutomationDeviceValueInspected`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueAccessEvents/homeAutomationDeviceValueInspected.py) | `HomeAutomationDeviceValueAccessEvent` | home automation device value inspected |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceValueChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### homeAutomationDeviceValueComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueComparisonEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueComparisonEvents/homeAutomationDeviceValueComparisonEvent.py) | `ClassComparisonEvent`, `HomeAutomationDeviceValueEvent` | home automation device value comparison event |  | 0 |
| [`HomeAutomationDeviceValueDiffChecked`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueComparisonEvents/homeAutomationDeviceValueDiffChecked.py) | `HomeAutomationDeviceValueComparisonEvent` | home automation device value diff checked |  | 0 |
| [`HomeAutomationDeviceValueEqualityChecked`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueComparisonEvents/homeAutomationDeviceValueEqualityChecked.py) | `HomeAutomationDeviceValueComparisonEvent` | home automation device value equality checked |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceValueDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `HomeAutomationDeviceValueEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### homeAutomationDeviceValueLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueLifeCycleEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueLifeCycleEvent.py) | `ClassLifeCycleEvent`, `HomeAutomationDeviceValueEvent` | home automation device value life cycle event |  | 0 |
| [`HomeAutomationDeviceValueCloned`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueCloned.py) | `HomeAutomationDeviceValueLifeCycleEvent` | home automation device value cloned |  | 0 |
| [`HomeAutomationDeviceValueCreated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueCreated.py) | `HomeAutomationDeviceValueLifeCycleEvent` | home automation device value created |  | 0 |
| [`HomeAutomationDeviceValueExpired`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueExpired.py) | `HomeAutomationDeviceValueLifeCycleEvent` | home automation device value expired |  | 0 |
| [`HomeAutomationDeviceValueInitialized`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueInitialized.py) | `HomeAutomationDeviceValueLifeCycleEvent` | home automation device value initialized |  | 0 |
| [`HomeAutomationDeviceValueTimeToLiveUpdated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueTimeToLiveUpdated.py) | `HomeAutomationDeviceValueLifeCycleEvent` | home automation device value time to live updated |  | 0 |
| [`HomeAutomationDeviceValueUpdated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueUpdated.py) | `HomeAutomationDeviceValueLifeCycleEvent` | home automation device value updated |  | 0 |
| [`HomeAutomationDeviceValueTimeToLiveResetted`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueLifeCycleEvents/homeAutomationDeviceValueTimeToLiveResetted.py) | `HomeAutomationDeviceValueTimeToLiveUpdated` | home automation device value time to live resetted |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceValueCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `HomeAutomationDeviceValueTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### homeAutomationDeviceValueMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueMetadataEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueMetadataEvents/homeAutomationDeviceValueMetadataEvent.py) | `ClassMetadataEvent`, `HomeAutomationDeviceValueEvent` | home automation device value metadata event |  | 0 |
| [`HomeAutomationDeviceValueDescriptionUpdated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueMetadataEvents/homeAutomationDeviceValueDescriptionUpdated.py) | `HomeAutomationDeviceValueMetadataEvent` | home automation device value description updated |  | 0 |
| [`HomeAutomationDeviceValueExtraDataUpdated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueMetadataEvents/homeAutomationDeviceValueExtraDataUpdated.py) | `HomeAutomationDeviceValueMetadataEvent` | home automation device value extra data updated |  | 0 |
| [`HomeAutomationDeviceValueIdentityUpdated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueMetadataEvents/homeAutomationDeviceValueIdentityUpdated.py) | `HomeAutomationDeviceValueMetadataEvent` | home automation device value identity updated |  | 0 |
| [`HomeAutomationDeviceValueSourceNameUpdated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueMetadataEvents/homeAutomationDeviceValueSourceNameUpdated.py) | `HomeAutomationDeviceValueMetadataEvent` | home automation device value source name updated |  | 0 |

### homeAutomationDeviceValueOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueOperationEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueOperationEvents/homeAutomationDeviceValueOperationEvent.py) | `HomeAutomationDeviceValueEvent` | home automation device value operation event |  | 0 |
| [`HomeAutomationDeviceValueChanged`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueOperationEvents/homeAutomationDeviceValueChanged.py) | `HomeAutomationDeviceValueOperationEvent` | home automation device value changed |  | 0 |
| [`HomeAutomationDeviceValueConfirmed`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueOperationEvents/homeAutomationDeviceValueConfirmed.py) | `HomeAutomationDeviceValueOperationEvent` | home automation device value confirmed |  | 0 |
| [`HomeAutomationDeviceValueRequestCancelled`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueOperationEvents/homeAutomationDeviceValueRequestCancelled.py) | `HomeAutomationDeviceValueOperationEvent` | home automation device value request cancelled |  | 0 |
| [`HomeAutomationDeviceValueRequested`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueOperationEvents/homeAutomationDeviceValueRequested.py) | `HomeAutomationDeviceValueOperationEvent` | home automation device value requested |  | 0 |

Attributs ajoutés par `HomeAutomationDeviceValueOperationEvent` :

- `homeAutomationDeviceValueAction` : operation performed (str: request, cancelRequest, confirm, change)
- `oldValue` : content before the operation (bool, int, float or str (None: unknown, or secret))
- `newValue` : content after the operation, or content asked (bool, int, float or str (None: unknown, or secret))

### homeAutomationDeviceValueSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueSerializationEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueSerializationEvents/homeAutomationDeviceValueSerializationEvent.py) | `ClassSerializationEvent`, `HomeAutomationDeviceValueEvent` | home automation device value serialization event |  | 0 |
| [`HomeAutomationDeviceValueDeserialized`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueSerializationEvents/homeAutomationDeviceValueDeserialized.py) | `HomeAutomationDeviceValueSerializationEvent` | home automation device value deserialized |  | 0 |
| [`HomeAutomationDeviceValueSerialized`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueSerializationEvents/homeAutomationDeviceValueSerialized.py) | `HomeAutomationDeviceValueSerializationEvent` | home automation device value serialized |  | 0 |

### homeAutomationDeviceValueStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueStateEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueStateEvent.py) | `ClassStateEvent`, `HomeAutomationDeviceValueEvent` | home automation device value state event |  | 0 |
| [`HomeAutomationDeviceValueModificationDenied`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueModificationDenied.py) | `HomeAutomationDeviceValueStateEvent` | home automation device value modification denied |  | 2 |
| [`HomeAutomationDeviceValueStateChanged`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueStateChanged.py) | `HomeAutomationDeviceValueStateEvent` | home automation device value state changed |  | 0 |
| [`HomeAutomationDeviceValueActivated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueActivated.py) | `HomeAutomationDeviceValueStateChanged` | home automation device value activated |  | 0 |
| [`HomeAutomationDeviceValueConformityChecked`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueConformityChecked.py) | `HomeAutomationDeviceValueStateChanged` | home automation device value conformity checked |  | 0 |
| [`HomeAutomationDeviceValueDisabled`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueDisabled.py) | `HomeAutomationDeviceValueStateChanged` | home automation device value disabled |  | 0 |
| [`HomeAutomationDeviceValueLocked`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueLocked.py) | `HomeAutomationDeviceValueStateChanged` | home automation device value locked |  | 0 |
| [`HomeAutomationDeviceValuePriorityChanged`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValuePriorityChanged.py) | `HomeAutomationDeviceValueStateChanged` | home automation device value priority changed |  | 0 |
| [`HomeAutomationDeviceValueUnlocked`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStateEvents/homeAutomationDeviceValueUnlocked.py) | `HomeAutomationDeviceValueStateChanged` | home automation device value unlocked |  | 0 |

### homeAutomationDeviceValueStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueStorageEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStorageEvents/homeAutomationDeviceValueStorageEvent.py) | `ClassStorageEvent`, `HomeAutomationDeviceValueEvent` | home automation device value storage event |  | 0 |
| [`HomeAutomationDeviceValueLoaded`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStorageEvents/homeAutomationDeviceValueLoaded.py) | `HomeAutomationDeviceValueStorageEvent` | home automation device value loaded |  | 0 |
| [`HomeAutomationDeviceValueRegistered`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStorageEvents/homeAutomationDeviceValueRegistered.py) | `HomeAutomationDeviceValueStorageEvent` | home automation device value registered |  | 0 |
| [`HomeAutomationDeviceValueSaved`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStorageEvents/homeAutomationDeviceValueSaved.py) | `HomeAutomationDeviceValueStorageEvent` | home automation device value saved |  | 0 |
| [`HomeAutomationDeviceValueUnregistered`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueStorageEvents/homeAutomationDeviceValueUnregistered.py) | `HomeAutomationDeviceValueStorageEvent` | home automation device value unregistered |  | 0 |

### homeAutomationDeviceValueTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueTagsEvent`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueTagsEvents/homeAutomationDeviceValueTagsEvent.py) | `ClassTagsEvent`, `HomeAutomationDeviceValueEvent` | home automation device value tags event |  | 0 |
| [`HomeAutomationDeviceValueTagAdded`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueTagsEvents/homeAutomationDeviceValueTagAdded.py) | `HomeAutomationDeviceValueTagsEvent` | home automation device value tag added |  | 0 |
| [`HomeAutomationDeviceValueTagRemoved`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueTagsEvents/homeAutomationDeviceValueTagRemoved.py) | `HomeAutomationDeviceValueTagsEvent` | home automation device value tag removed |  | 0 |
| [`HomeAutomationDeviceValueTagsUpdated`](../../../classes/events/homeAutomationDeviceValueEvents/homeAutomationDeviceValueTagsEvents/homeAutomationDeviceValueTagsUpdated.py) | `HomeAutomationDeviceValueTagsEvent` | home automation device value tags updated |  | 0 |

## Erreurs

### homeAutomationDeviceValueErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueError.py) | `HomeAutomationDeviceValueEvent`, `ClassError` | home automation device value error |  | 0 |
| [`HomeAutomationDeviceValueAttributeNotConform`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueAttributeNotConform.py) | `ClassAttributeNotConform`, `HomeAutomationDeviceValueError` | home automation device value attribute not conform | 422 | 2 |
| [`HomeAutomationDeviceValueNotConform`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueNotConform.py) | `ClassNotConform`, `HomeAutomationDeviceValueError` | home automation device value not conform | 422 | 3 |

### homeAutomationDeviceValueAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueAccessError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueAccessErrors/homeAutomationDeviceValueAccessError.py) | `ClassAccessError`, `HomeAutomationDeviceValueError` | home automation device value access error | 403 | 2 |
| [`FailedCheckHomeAutomationDeviceValueChecksum`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueAccessErrors/failedCheckHomeAutomationDeviceValueChecksum.py) | `HomeAutomationDeviceValueAccessError` | failed check home automation device value checksum | 500 | 2 |
| [`FailedInspectHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueAccessErrors/failedInspectHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueAccessError` | failed inspect home automation device value | 500 | 2 |
| [`HomeAutomationDeviceValueAccessDenied`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueAccessErrors/homeAutomationDeviceValueAccessDenied.py) | `HomeAutomationDeviceValueAccessError` | home automation device value access denied | 403 | 3 |
| [`InvalidHomeAutomationDeviceValueChecksum`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueAccessErrors/invalidHomeAutomationDeviceValueChecksum.py) | `HomeAutomationDeviceValueAccessError` | invalid home automation device value checksum | 422 | 3 |

Attributs ajoutés par `InvalidHomeAutomationDeviceValueChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### homeAutomationDeviceValueComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueComparisonError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueComparisonErrors/homeAutomationDeviceValueComparisonError.py) | `ClassComparisonError`, `HomeAutomationDeviceValueError` | home automation device value comparison error | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceValueDiff`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueComparisonErrors/failedCheckHomeAutomationDeviceValueDiff.py) | `HomeAutomationDeviceValueComparisonError` | failed check home automation device value diff | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceValueEquality`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueComparisonErrors/failedCheckHomeAutomationDeviceValueEquality.py) | `HomeAutomationDeviceValueComparisonError` | failed check home automation device value equality | 500 | 2 |
| [`IncompatibleHomeAutomationDeviceValueComparison`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueComparisonErrors/incompatibleHomeAutomationDeviceValueComparison.py) | `HomeAutomationDeviceValueComparisonError` | incompatible home automation device value comparison | 422 | 2 |

### homeAutomationDeviceValueLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueLifeCycleError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/homeAutomationDeviceValueLifeCycleError.py) | `ClassLifeCycleError`, `HomeAutomationDeviceValueError` | home automation device value life cycle error | 500 | 2 |
| [`FailedCloneHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/failedCloneHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueLifeCycleError` | failed clone home automation device value | 500 | 2 |
| [`FailedCreateHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/failedCreateHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueLifeCycleError` | failed create home automation device value | 500 | 2 |
| [`FailedInitializeHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/failedInitializeHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueLifeCycleError` | failed initialize home automation device value | 500 | 2 |
| [`FailedResetHomeAutomationDeviceValueTimeToLive`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/failedResetHomeAutomationDeviceValueTimeToLive.py) | `HomeAutomationDeviceValueLifeCycleError` | failed reset home automation device value time to live | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/failedUpdateHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueLifeCycleError` | failed update home automation device value | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceValueTimeToLive`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/failedUpdateHomeAutomationDeviceValueTimeToLive.py) | `HomeAutomationDeviceValueLifeCycleError` | failed update home automation device value time to live | 500 | 2 |
| [`HomeAutomationDeviceValueExpiredError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueLifeCycleErrors/homeAutomationDeviceValueExpiredError.py) | `HomeAutomationDeviceValueLifeCycleError` | home automation device value expired error | 410 | 2 |

### homeAutomationDeviceValueMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueMetadataError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueMetadataErrors/homeAutomationDeviceValueMetadataError.py) | `ClassMetadataError`, `HomeAutomationDeviceValueError` | home automation device value metadata error | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceValueDescription`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueMetadataErrors/failedUpdateHomeAutomationDeviceValueDescription.py) | `HomeAutomationDeviceValueMetadataError` | failed update home automation device value description | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceValueExtraData`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueMetadataErrors/failedUpdateHomeAutomationDeviceValueExtraData.py) | `HomeAutomationDeviceValueMetadataError` | failed update home automation device value extra data | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceValueIdentity`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueMetadataErrors/failedUpdateHomeAutomationDeviceValueIdentity.py) | `HomeAutomationDeviceValueMetadataError` | failed update home automation device value identity | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceValueSourceName`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueMetadataErrors/failedUpdateHomeAutomationDeviceValueSourceName.py) | `HomeAutomationDeviceValueMetadataError` | failed update home automation device value source name | 500 | 2 |

### homeAutomationDeviceValueOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueOperationError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueOperationErrors/homeAutomationDeviceValueOperationError.py) | `HomeAutomationDeviceValueOperationEvent`, `HomeAutomationDeviceValueError` | home automation device value operation error |  | 0 |
| [`FailedConfirmHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueOperationErrors/failedConfirmHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueOperationError` | failed confirm home automation device value | 500 | 2 |
| [`FailedRequestHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueOperationErrors/failedRequestHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueOperationError` | failed request home automation device value | 500 | 2 |
| [`HomeAutomationDeviceValueNotWritable`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueOperationErrors/homeAutomationDeviceValueNotWritable.py) | `HomeAutomationDeviceValueOperationError` | home automation device value not writable | 403 | 2 |
| [`HomeAutomationDeviceValueRequestExpired`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueOperationErrors/homeAutomationDeviceValueRequestExpired.py) | `HomeAutomationDeviceValueOperationError` | home automation device value request expired | 408 | 2 |
| [`HomeAutomationDeviceValueRequestNotConform`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueOperationErrors/homeAutomationDeviceValueRequestNotConform.py) | `HomeAutomationDeviceValueOperationError` | home automation device value request not conform | 422 | 2 |

### homeAutomationDeviceValueSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueSerializationError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueSerializationErrors/homeAutomationDeviceValueSerializationError.py) | `ClassSerializationError`, `HomeAutomationDeviceValueError` | home automation device value serialization error | 500 | 2 |
| [`FailedDeserializeHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueSerializationErrors/failedDeserializeHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueSerializationError` | failed deserialize home automation device value | 422 | 2 |
| [`FailedSerializeHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueSerializationErrors/failedSerializeHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueSerializationError` | failed serialize home automation device value | 500 | 2 |

### homeAutomationDeviceValueStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueStateError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/homeAutomationDeviceValueStateError.py) | `ClassStateError`, `HomeAutomationDeviceValueError` | home automation device value state error |  | 0 |
| [`FailedActivateHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/failedActivateHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStateError` | failed activate home automation device value | 500 | 2 |
| [`FailedChangeHomeAutomationDeviceValuePriority`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/failedChangeHomeAutomationDeviceValuePriority.py) | `HomeAutomationDeviceValueStateError` | failed change home automation device value priority | 500 | 2 |
| [`FailedChangeHomeAutomationDeviceValueState`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/failedChangeHomeAutomationDeviceValueState.py) | `HomeAutomationDeviceValueStateError` | failed change home automation device value state | 500 | 2 |
| [`FailedCheckHomeAutomationDeviceValueConformity`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/failedCheckHomeAutomationDeviceValueConformity.py) | `HomeAutomationDeviceValueStateError` | failed check home automation device value conformity | 500 | 2 |
| [`FailedDisableHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/failedDisableHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStateError` | failed disable home automation device value | 500 | 2 |
| [`FailedLockHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/failedLockHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStateError` | failed lock home automation device value | 500 | 2 |
| [`FailedUnlockHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/failedUnlockHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStateError` | failed unlock home automation device value | 500 | 2 |
| [`HomeAutomationDeviceValueActiveError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/homeAutomationDeviceValueActiveError.py) | `HomeAutomationDeviceValueStateError` | home automation device value active error | 409 | 2 |
| [`HomeAutomationDeviceValueInactiveError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/homeAutomationDeviceValueInactiveError.py) | `HomeAutomationDeviceValueStateError` | home automation device value inactive error | 409 | 2 |
| [`HomeAutomationDeviceValueLockedError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/homeAutomationDeviceValueLockedError.py) | `HomeAutomationDeviceValueStateError` | home automation device value locked error | 423 | 2 |
| [`HomeAutomationDeviceValuePriorityError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/homeAutomationDeviceValuePriorityError.py) | `HomeAutomationDeviceValueStateError` | home automation device value priority error | 403 | 2 |
| [`HomeAutomationDeviceValueReadOnlyError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/homeAutomationDeviceValueReadOnlyError.py) | `HomeAutomationDeviceValueStateError` | home automation device value read only error | 403 | 2 |
| [`HomeAutomationDeviceValueUnlockedError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStateErrors/homeAutomationDeviceValueUnlockedError.py) | `HomeAutomationDeviceValueStateError` | home automation device value unlocked error | 409 | 2 |

### homeAutomationDeviceValueStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueStorageError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStorageErrors/homeAutomationDeviceValueStorageError.py) | `ClassStorageError`, `HomeAutomationDeviceValueError` | home automation device value storage error | 500 | 2 |
| [`FailedLoadHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStorageErrors/failedLoadHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStorageError` | failed load home automation device value | 500 | 2 |
| [`FailedRegisterHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStorageErrors/failedRegisterHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStorageError` | failed register home automation device value | 500 | 2 |
| [`FailedSaveHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStorageErrors/failedSaveHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStorageError` | failed save home automation device value | 500 | 2 |
| [`FailedUnregisterHomeAutomationDeviceValue`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueStorageErrors/failedUnregisterHomeAutomationDeviceValue.py) | `HomeAutomationDeviceValueStorageError` | failed unregister home automation device value | 500 | 2 |

### homeAutomationDeviceValueTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`HomeAutomationDeviceValueTagsError`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueTagsErrors/homeAutomationDeviceValueTagsError.py) | `ClassTagsError`, `HomeAutomationDeviceValueError` | home automation device value tags error | 500 | 2 |
| [`FailedAddHomeAutomationDeviceValueTag`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueTagsErrors/failedAddHomeAutomationDeviceValueTag.py) | `HomeAutomationDeviceValueTagsError` | failed add home automation device value tag | 500 | 2 |
| [`FailedRemoveHomeAutomationDeviceValueTag`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueTagsErrors/failedRemoveHomeAutomationDeviceValueTag.py) | `HomeAutomationDeviceValueTagsError` | failed remove home automation device value tag | 500 | 2 |
| [`FailedUpdateHomeAutomationDeviceValueTags`](../../../classes/events/errors/homeAutomationDeviceValueErrors/homeAutomationDeviceValueTagsErrors/failedUpdateHomeAutomationDeviceValueTags.py) | `HomeAutomationDeviceValueTagsError` | failed update home automation device value tags | 500 | 2 |
