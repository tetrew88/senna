# Référence : events et erreurs, `class`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### classEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassEvent`](../../../classes/events/classEvents/classEvent.py) | `Event` | class event |  | 0 |

Attributs ajoutés par `ClassEvent` :

- `targetId` : id of the target element who raised the event (int)
- `targetClassUuid` : uuid of the element who raise the event (str)
- `targetClassName` : name of the class who raised the event (str)
- `targetClassId` : id of the class who raised the event (int)
- `targetClassCode` : code of the class who raised the event (int)

### classAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassAccessEvent`](../../../classes/events/classEvents/classAccessEvents/classAccessEvent.py) | `ClassEvent` | class access event |  | 0 |
| [`ClassChecksumVerified`](../../../classes/events/classEvents/classAccessEvents/classChecksumVerified.py) | `ClassAccessEvent` | class checksum verified |  | 0 |
| [`ClassInspected`](../../../classes/events/classEvents/classAccessEvents/classInspected.py) | `ClassAccessEvent` | class inspected |  | 0 |

Attributs ajoutés par `ClassAccessEvent` :

- `accessorName` : name or identifier of the entity accessing the class (str)
- `accessType` : type of access performed (str: read, inspect, verify)

Attributs ajoutés par `ClassChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### classComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassComparisonEvent`](../../../classes/events/classEvents/classComparisonEvents/classComparisonEvent.py) | `ClassEvent` | class comparison event |  | 0 |
| [`ClassDiffChecked`](../../../classes/events/classEvents/classComparisonEvents/classDiffChecked.py) | `ClassComparisonEvent` | class diff checked |  | 0 |
| [`ClassEqualityChecked`](../../../classes/events/classEvents/classComparisonEvents/classEqualityChecked.py) | `ClassComparisonEvent` | class equality checked |  | 0 |

Attributs ajoutés par `ClassComparisonEvent` :

- `comparedId` : id of the second element compared (int)
- `comparedClassUuid` : uuid of the second element compared (str)
- `comparedClassName` : name of the second class compared (str)
- `comparedClassId` : id of the second class compared (int)
- `comparedClassCode` : code of the second class compared (int)

Attributs ajoutés par `ClassDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ClassEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### classLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassLifeCycleEvent`](../../../classes/events/classEvents/classLifeCycleEvents/classLifeCycleEvent.py) | `ClassEvent` | class life cycle event |  | 0 |
| [`ClassCloned`](../../../classes/events/classEvents/classLifeCycleEvents/classCloned.py) | `ClassLifeCycleEvent` | class cloned |  | 0 |
| [`ClassCreated`](../../../classes/events/classEvents/classLifeCycleEvents/classCreated.py) | `ClassLifeCycleEvent` | class created |  | 0 |
| [`ClassDeleted`](../../../classes/events/classEvents/classLifeCycleEvents/classDeleted.py) | `ClassLifeCycleEvent` | class deleted |  | 0 |
| [`ClassExpired`](../../../classes/events/classEvents/classLifeCycleEvents/classExpired.py) | `ClassLifeCycleEvent` | class expired |  | 0 |
| [`ClassInitialized`](../../../classes/events/classEvents/classLifeCycleEvents/classInitialized.py) | `ClassLifeCycleEvent` | class initialized |  | 0 |
| [`ClassTimeToLiveUpdated`](../../../classes/events/classEvents/classLifeCycleEvents/classTimeToLiveUpdated.py) | `ClassLifeCycleEvent` | class time to live updated |  | 0 |
| [`ClassUpdated`](../../../classes/events/classEvents/classLifeCycleEvents/classUpdated.py) | `ClassLifeCycleEvent` | class updated |  | 0 |
| [`ClassTimeToLiveResetted`](../../../classes/events/classEvents/classLifeCycleEvents/classTimeToLiveResetted.py) | `ClassTimeToLiveUpdated` | class time to live resetted |  | 0 |

Attributs ajoutés par `ClassCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ClassTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### classMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassMetadataEvent`](../../../classes/events/classEvents/classMetadataEvents/classMetadataEvent.py) | `ClassEvent` | class metadata event |  | 0 |
| [`ClassDescriptionUpdated`](../../../classes/events/classEvents/classMetadataEvents/classDescriptionUpdated.py) | `ClassMetadataEvent` | class description updated |  | 0 |
| [`ClassExtraDataUpdated`](../../../classes/events/classEvents/classMetadataEvents/classExtraDataUpdated.py) | `ClassMetadataEvent` | class extra data updated |  | 0 |
| [`ClassIdentityUpdated`](../../../classes/events/classEvents/classMetadataEvents/classIdentityUpdated.py) | `ClassMetadataEvent` | class identity updated |  | 0 |
| [`ClassSourceNameUpdated`](../../../classes/events/classEvents/classMetadataEvents/classSourceNameUpdated.py) | `ClassMetadataEvent` | class source name updated |  | 0 |

Attributs ajoutés par `ClassMetadataEvent` :

- `metadataField` : name of the metadata field modified (str)
- `modifiedKeys` : list of modified keys for dict metadata such as extraData (list(str))

### classSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassSerializationEvent`](../../../classes/events/classEvents/classSerializationEvents/classSerializationEvent.py) | `ClassEvent` | class serialization event |  | 0 |
| [`ClassDeserialized`](../../../classes/events/classEvents/classSerializationEvents/classDeserialized.py) | `ClassSerializationEvent` | class deserialized |  | 0 |
| [`ClassSerialized`](../../../classes/events/classEvents/classSerializationEvents/classSerialized.py) | `ClassSerializationEvent` | class serialized |  | 0 |

Attributs ajoutés par `ClassSerializationEvent` :

- `serializationFormat` : format used for serialization/deserialization (str: dict, json, bytes)

### classStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassStateEvent`](../../../classes/events/classEvents/classStateEvents/classStateEvent.py) | `ClassEvent` | class state event |  | 0 |
| [`ClassModificationDenied`](../../../classes/events/classEvents/classStateEvents/classModificationDenied.py) | `ClassStateEvent` | class modification denied |  | 2 |
| [`ClassStateChanged`](../../../classes/events/classEvents/classStateEvents/classStateChanged.py) | `ClassStateEvent` | class state changed |  | 0 |
| [`ClassActivated`](../../../classes/events/classEvents/classStateEvents/classActivated.py) | `ClassStateChanged` | class activated |  | 0 |
| [`ClassConformityChecked`](../../../classes/events/classEvents/classStateEvents/classConformityChecked.py) | `ClassStateChanged` | class conformity checked |  | 0 |
| [`ClassDisabled`](../../../classes/events/classEvents/classStateEvents/classDisabled.py) | `ClassStateChanged` | class disabled |  | 0 |
| [`ClassLocked`](../../../classes/events/classEvents/classStateEvents/classLocked.py) | `ClassStateChanged` | class locked |  | 0 |
| [`ClassPriorityChanged`](../../../classes/events/classEvents/classStateEvents/classPriorityChanged.py) | `ClassStateChanged` | class priority changed |  | 0 |
| [`ClassUnlocked`](../../../classes/events/classEvents/classStateEvents/classUnlocked.py) | `ClassStateChanged` | class unlocked |  | 0 |

Attributs ajoutés par `ClassStateEvent` :

- `stateName` : name of the state that changed (str)
- `oldState` : previous state value (str)
- `newState` : new state value (str)

### classStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassStorageEvent`](../../../classes/events/classEvents/classStorageEvents/classStorageEvent.py) | `ClassEvent` | class storage event |  | 0 |
| [`ClassLoaded`](../../../classes/events/classEvents/classStorageEvents/classLoaded.py) | `ClassStorageEvent` | class loaded |  | 0 |
| [`ClassRegistered`](../../../classes/events/classEvents/classStorageEvents/classRegistered.py) | `ClassStorageEvent` | class registered |  | 0 |
| [`ClassSaved`](../../../classes/events/classEvents/classStorageEvents/classSaved.py) | `ClassStorageEvent` | class saved |  | 0 |
| [`ClassUnregistered`](../../../classes/events/classEvents/classStorageEvents/classUnregistered.py) | `ClassStorageEvent` | class unregistered |  | 0 |

Attributs ajoutés par `ClassStorageEvent` :

- `storageName` : name of the storage backend or registry (str)
- `storageAction` : storage operation performed (str: register, unregister, save, load)

### classTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassTagsEvent`](../../../classes/events/classEvents/classTagsEvents/classTagsEvent.py) | `ClassEvent` | class tags event |  | 0 |
| [`ClassTagAdded`](../../../classes/events/classEvents/classTagsEvents/classTagAdded.py) | `ClassTagsEvent` | class tag added |  | 0 |
| [`ClassTagRemoved`](../../../classes/events/classEvents/classTagsEvents/classTagRemoved.py) | `ClassTagsEvent` | class tag removed |  | 0 |
| [`ClassTagsUpdated`](../../../classes/events/classEvents/classTagsEvents/classTagsUpdated.py) | `ClassTagsEvent` | class tags updated |  | 0 |

Attributs ajoutés par `ClassTagsEvent` :

- `tagAction` : action performed on tags (str: added, removed, updated)
- `targetTag` : specific tag involved in the operation (str)

## Erreurs

### classErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassError`](../../../classes/events/errors/classErrors/classError.py) | `ClassEvent`, `Error` | class error |  | 0 |
| [`ClassAttributeNotConform`](../../../classes/events/errors/classErrors/classAttributeNotConform.py) | `ClassError` | class attribute not conform | 422 | 2 |
| [`ClassNotConform`](../../../classes/events/errors/classErrors/classNotConform.py) | `ClassError` | class not conform | 422 | 3 |

Attributs ajoutés par `ClassAttributeNotConform` :

- `attributeName` : name of the non-conform attribute (str)
- `expectedType` : expected type name of the non-conform attribute (str)

### classAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassAccessError`](../../../classes/events/errors/classErrors/classAccessErrors/classAccessError.py) | `ClassAccessEvent`, `ClassError` | class access error | 403 | 2 |
| [`ClassAccessDenied`](../../../classes/events/errors/classErrors/classAccessErrors/classAccessDenied.py) | `ClassAccessError` | class access denied | 403 | 3 |
| [`FailedCheckClassChecksum`](../../../classes/events/errors/classErrors/classAccessErrors/failedCheckClassChecksum.py) | `ClassAccessError` | failed check class checksum | 500 | 2 |
| [`FailedInspectClass`](../../../classes/events/errors/classErrors/classAccessErrors/failedInspectClass.py) | `ClassAccessError` | failed inspect class | 500 | 2 |
| [`InvalidClassChecksum`](../../../classes/events/errors/classErrors/classAccessErrors/invalidClassChecksum.py) | `ClassAccessError` | invalid class checksum | 422 | 3 |

Attributs ajoutés par `InvalidClassChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### classComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassComparisonError`](../../../classes/events/errors/classErrors/classComparisonErrors/classComparisonError.py) | `ClassComparisonEvent`, `ClassError` | class comparison error | 500 | 2 |
| [`FailedCheckClassDiff`](../../../classes/events/errors/classErrors/classComparisonErrors/failedCheckClassDiff.py) | `ClassComparisonError` | failed check class diff | 500 | 2 |
| [`FailedCheckClassEquality`](../../../classes/events/errors/classErrors/classComparisonErrors/failedCheckClassEquality.py) | `ClassComparisonError` | failed check class equality | 500 | 2 |
| [`IncompatibleClassComparison`](../../../classes/events/errors/classErrors/classComparisonErrors/incompatibleClassComparison.py) | `ClassComparisonError` | incompatible class comparison | 422 | 2 |

### classLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassLifeCycleError`](../../../classes/events/errors/classErrors/classLifeCycleErrors/classLifeCycleError.py) | `ClassLifeCycleEvent`, `ClassError` | class life cycle error | 500 | 2 |
| [`ClassExpiredError`](../../../classes/events/errors/classErrors/classLifeCycleErrors/classExpiredError.py) | `ClassLifeCycleError` | class expired error | 410 | 2 |
| [`FailedCloneClass`](../../../classes/events/errors/classErrors/classLifeCycleErrors/failedCloneClass.py) | `ClassLifeCycleError` | failed clone class | 500 | 2 |
| [`FailedCreateClass`](../../../classes/events/errors/classErrors/classLifeCycleErrors/failedCreateClass.py) | `ClassLifeCycleError` | failed create class | 500 | 2 |
| [`FailedDeleteClass`](../../../classes/events/errors/classErrors/classLifeCycleErrors/failedDeleteClass.py) | `ClassLifeCycleError` | failed delete class | 500 | 2 |
| [`FailedInitializeClass`](../../../classes/events/errors/classErrors/classLifeCycleErrors/failedInitializeClass.py) | `ClassLifeCycleError` | failed initialize class | 500 | 2 |
| [`FailedResetClassTimeToLive`](../../../classes/events/errors/classErrors/classLifeCycleErrors/failedResetClassTimeToLive.py) | `ClassLifeCycleError` | failed reset class time to live | 500 | 2 |
| [`FailedUpdateClass`](../../../classes/events/errors/classErrors/classLifeCycleErrors/failedUpdateClass.py) | `ClassLifeCycleError` | failed update class | 500 | 2 |
| [`FailedUpdateClassTimeToLive`](../../../classes/events/errors/classErrors/classLifeCycleErrors/failedUpdateClassTimeToLive.py) | `ClassLifeCycleError` | failed update class time to live | 500 | 2 |

### classMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassMetadataError`](../../../classes/events/errors/classErrors/classMetadataErrors/classMetadataError.py) | `ClassMetadataEvent`, `ClassError` | class metadata error | 500 | 2 |
| [`FailedUpdateClassDescription`](../../../classes/events/errors/classErrors/classMetadataErrors/failedUpdateClassDescription.py) | `ClassMetadataError` | failed update class description | 500 | 2 |
| [`FailedUpdateClassExtraData`](../../../classes/events/errors/classErrors/classMetadataErrors/failedUpdateClassExtraData.py) | `ClassMetadataError` | failed update class extra data | 500 | 2 |
| [`FailedUpdateClassIdentity`](../../../classes/events/errors/classErrors/classMetadataErrors/failedUpdateClassIdentity.py) | `ClassMetadataError` | failed update class identity | 500 | 2 |
| [`FailedUpdateClassSourceName`](../../../classes/events/errors/classErrors/classMetadataErrors/failedUpdateClassSourceName.py) | `ClassMetadataError` | failed update class source name | 500 | 2 |

### classSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassSerializationError`](../../../classes/events/errors/classErrors/classSerializationErrors/classSerializationError.py) | `ClassSerializationEvent`, `ClassError` | class serialization error | 500 | 2 |
| [`FailedDeserializeClass`](../../../classes/events/errors/classErrors/classSerializationErrors/failedDeserializeClass.py) | `ClassSerializationError` | failed deserialize class | 422 | 2 |
| [`FailedSerializeClass`](../../../classes/events/errors/classErrors/classSerializationErrors/failedSerializeClass.py) | `ClassSerializationError` | failed serialize class | 500 | 2 |

### classStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassStateError`](../../../classes/events/errors/classErrors/classStateErrors/classStateError.py) | `ClassStateEvent`, `ClassError` | class state error |  | 0 |
| [`ClassActiveError`](../../../classes/events/errors/classErrors/classStateErrors/classActiveError.py) | `ClassStateError` | class active error | 409 | 2 |
| [`ClassInactiveError`](../../../classes/events/errors/classErrors/classStateErrors/classInactiveError.py) | `ClassStateError` | class inactive error | 409 | 2 |
| [`ClassLockedError`](../../../classes/events/errors/classErrors/classStateErrors/classLockedError.py) | `ClassStateError` | class locked error | 423 | 2 |
| [`ClassPriorityError`](../../../classes/events/errors/classErrors/classStateErrors/classPriorityError.py) | `ClassStateError` | class priority error | 403 | 2 |
| [`ClassReadOnlyError`](../../../classes/events/errors/classErrors/classStateErrors/classReadOnlyError.py) | `ClassStateError` | class read only error | 403 | 2 |
| [`ClassUnlockedError`](../../../classes/events/errors/classErrors/classStateErrors/classUnlockedError.py) | `ClassStateError` | class unlocked error | 409 | 2 |
| [`FailedActivateClass`](../../../classes/events/errors/classErrors/classStateErrors/failedActivateClass.py) | `ClassStateError` | failed activate class | 500 | 2 |
| [`FailedChangeClassPriority`](../../../classes/events/errors/classErrors/classStateErrors/failedChangeClassPriority.py) | `ClassStateError` | failed change class priority | 500 | 2 |
| [`FailedChangeClassState`](../../../classes/events/errors/classErrors/classStateErrors/failedChangeClassState.py) | `ClassStateError` | failed change class state | 500 | 2 |
| [`FailedCheckClassConformity`](../../../classes/events/errors/classErrors/classStateErrors/failedCheckClassConformity.py) | `ClassStateError` | failed check class conformity | 500 | 2 |
| [`FailedDisableClass`](../../../classes/events/errors/classErrors/classStateErrors/failedDisableClass.py) | `ClassStateError` | failed disable class | 500 | 2 |
| [`FailedLockClass`](../../../classes/events/errors/classErrors/classStateErrors/failedLockClass.py) | `ClassStateError` | failed lock class | 500 | 2 |
| [`FailedUnlockClass`](../../../classes/events/errors/classErrors/classStateErrors/failedUnlockClass.py) | `ClassStateError` | failed unlock class | 500 | 2 |

### classStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassStorageError`](../../../classes/events/errors/classErrors/classStorageErrors/classStorageError.py) | `ClassStorageEvent`, `ClassError` | class storage error | 500 | 2 |
| [`FailedLoadClass`](../../../classes/events/errors/classErrors/classStorageErrors/failedLoadClass.py) | `ClassStorageError` | failed load class | 500 | 2 |
| [`FailedRegisterClass`](../../../classes/events/errors/classErrors/classStorageErrors/failedRegisterClass.py) | `ClassStorageError` | failed register class | 500 | 2 |
| [`FailedSaveClass`](../../../classes/events/errors/classErrors/classStorageErrors/failedSaveClass.py) | `ClassStorageError` | failed save class | 500 | 2 |
| [`FailedUnregisterClass`](../../../classes/events/errors/classErrors/classStorageErrors/failedUnregisterClass.py) | `ClassStorageError` | failed unregister class | 500 | 2 |

### classTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ClassTagsError`](../../../classes/events/errors/classErrors/classTagsErrors/classTagsError.py) | `ClassTagsEvent`, `ClassError` | class tags error | 500 | 2 |
| [`FailedAddClassTag`](../../../classes/events/errors/classErrors/classTagsErrors/failedAddClassTag.py) | `ClassTagsError` | failed add class tag | 500 | 2 |
| [`FailedRemoveClassTag`](../../../classes/events/errors/classErrors/classTagsErrors/failedRemoveClassTag.py) | `ClassTagsError` | failed remove class tag | 500 | 2 |
| [`FailedUpdateClassTags`](../../../classes/events/errors/classErrors/classTagsErrors/failedUpdateClassTags.py) | `ClassTagsError` | failed update class tags | 500 | 2 |
