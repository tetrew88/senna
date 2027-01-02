# Référence : events et erreurs, `person`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### personEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonEvent`](../../../classes/events/personEvents/personEvent.py) | `ClassEvent` | person event |  | 0 |

Attributs ajoutés par `PersonEvent` :

- `targetPersonName` : personName of the target person (str)
- `targetPersonStatus` : personStatus of the target person (str)

### personAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAccessEvent`](../../../classes/events/personEvents/personAccessEvents/personAccessEvent.py) | `ClassAccessEvent`, `PersonEvent` | person access event |  | 0 |
| [`PersonChecksumVerified`](../../../classes/events/personEvents/personAccessEvents/personChecksumVerified.py) | `PersonAccessEvent` | person checksum verified |  | 0 |
| [`PersonInspected`](../../../classes/events/personEvents/personAccessEvents/personInspected.py) | `PersonAccessEvent` | person inspected |  | 0 |

Attributs ajoutés par `PersonChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### personComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonComparisonEvent`](../../../classes/events/personEvents/personComparisonEvents/personComparisonEvent.py) | `ClassComparisonEvent`, `PersonEvent` | person comparison event |  | 0 |
| [`PersonDiffChecked`](../../../classes/events/personEvents/personComparisonEvents/personDiffChecked.py) | `PersonComparisonEvent` | person diff checked |  | 0 |
| [`PersonEqualityChecked`](../../../classes/events/personEvents/personComparisonEvents/personEqualityChecked.py) | `PersonComparisonEvent` | person equality checked |  | 0 |

Attributs ajoutés par `PersonDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `PersonEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### personLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonLifeCycleEvent`](../../../classes/events/personEvents/personLifeCycleEvents/personLifeCycleEvent.py) | `ClassLifeCycleEvent`, `PersonEvent` | person life cycle event |  | 0 |
| [`PersonCloned`](../../../classes/events/personEvents/personLifeCycleEvents/personCloned.py) | `PersonLifeCycleEvent` | person cloned |  | 0 |
| [`PersonCreated`](../../../classes/events/personEvents/personLifeCycleEvents/personCreated.py) | `PersonLifeCycleEvent` | person created |  | 0 |
| [`PersonExpired`](../../../classes/events/personEvents/personLifeCycleEvents/personExpired.py) | `PersonLifeCycleEvent` | person expired |  | 0 |
| [`PersonInitialized`](../../../classes/events/personEvents/personLifeCycleEvents/personInitialized.py) | `PersonLifeCycleEvent` | person initialized |  | 0 |
| [`PersonTimeToLiveUpdated`](../../../classes/events/personEvents/personLifeCycleEvents/personTimeToLiveUpdated.py) | `PersonLifeCycleEvent` | person time to live updated |  | 0 |
| [`PersonUpdated`](../../../classes/events/personEvents/personLifeCycleEvents/personUpdated.py) | `PersonLifeCycleEvent` | person updated |  | 0 |
| [`PersonTimeToLiveResetted`](../../../classes/events/personEvents/personLifeCycleEvents/personTimeToLiveResetted.py) | `PersonTimeToLiveUpdated` | person time to live resetted |  | 0 |

Attributs ajoutés par `PersonCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `PersonTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### personMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonMetadataEvent`](../../../classes/events/personEvents/personMetadataEvents/personMetadataEvent.py) | `ClassMetadataEvent`, `PersonEvent` | person metadata event |  | 0 |
| [`PersonDescriptionUpdated`](../../../classes/events/personEvents/personMetadataEvents/personDescriptionUpdated.py) | `PersonMetadataEvent` | person description updated |  | 0 |
| [`PersonExtraDataUpdated`](../../../classes/events/personEvents/personMetadataEvents/personExtraDataUpdated.py) | `PersonMetadataEvent` | person extra data updated |  | 0 |
| [`PersonIdentityUpdated`](../../../classes/events/personEvents/personMetadataEvents/personIdentityUpdated.py) | `PersonMetadataEvent` | person identity updated |  | 0 |
| [`PersonSourceNameUpdated`](../../../classes/events/personEvents/personMetadataEvents/personSourceNameUpdated.py) | `PersonMetadataEvent` | person source name updated |  | 0 |

### personOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonOperationEvent`](../../../classes/events/personEvents/personOperationEvents/personOperationEvent.py) | `PersonEvent` | person operation event |  | 0 |
| [`PersonInformationChanged`](../../../classes/events/personEvents/personOperationEvents/personInformationChanged.py) | `PersonOperationEvent` | person information changed |  | 0 |

Attributs ajoutés par `PersonOperationEvent` :

- `personAction` : person operation performed (str: replace, compare)

Attributs ajoutés par `PersonInformationChanged` :

- `changedPersonInformation` : name of the information which was changed, never its value (str)
- `changedPersonInformationState` : what was done: defined, or erased (str)

### personSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonSerializationEvent`](../../../classes/events/personEvents/personSerializationEvents/personSerializationEvent.py) | `ClassSerializationEvent`, `PersonEvent` | person serialization event |  | 0 |
| [`PersonDeserialized`](../../../classes/events/personEvents/personSerializationEvents/personDeserialized.py) | `PersonSerializationEvent` | person deserialized |  | 0 |
| [`PersonSerialized`](../../../classes/events/personEvents/personSerializationEvents/personSerialized.py) | `PersonSerializationEvent` | person serialized |  | 0 |

### personStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonStateEvent`](../../../classes/events/personEvents/personStateEvents/personStateEvent.py) | `ClassStateEvent`, `PersonEvent` | person state event |  | 0 |
| [`PersonModificationDenied`](../../../classes/events/personEvents/personStateEvents/personModificationDenied.py) | `PersonStateEvent` | person modification denied |  | 2 |
| [`PersonStateChanged`](../../../classes/events/personEvents/personStateEvents/personStateChanged.py) | `PersonStateEvent` | person state changed |  | 0 |
| [`PersonActivated`](../../../classes/events/personEvents/personStateEvents/personActivated.py) | `PersonStateChanged` | person activated |  | 0 |
| [`PersonConformityChecked`](../../../classes/events/personEvents/personStateEvents/personConformityChecked.py) | `PersonStateChanged` | person conformity checked |  | 0 |
| [`PersonDisabled`](../../../classes/events/personEvents/personStateEvents/personDisabled.py) | `PersonStateChanged` | person disabled |  | 0 |
| [`PersonLocked`](../../../classes/events/personEvents/personStateEvents/personLocked.py) | `PersonStateChanged` | person locked |  | 0 |
| [`PersonPriorityChanged`](../../../classes/events/personEvents/personStateEvents/personPriorityChanged.py) | `PersonStateChanged` | person priority changed |  | 0 |
| [`PersonUnlocked`](../../../classes/events/personEvents/personStateEvents/personUnlocked.py) | `PersonStateChanged` | person unlocked |  | 0 |

### personStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonStorageEvent`](../../../classes/events/personEvents/personStorageEvents/personStorageEvent.py) | `ClassStorageEvent`, `PersonEvent` | person storage event |  | 0 |
| [`PersonLoaded`](../../../classes/events/personEvents/personStorageEvents/personLoaded.py) | `PersonStorageEvent` | person loaded |  | 0 |
| [`PersonRegistered`](../../../classes/events/personEvents/personStorageEvents/personRegistered.py) | `PersonStorageEvent` | person registered |  | 0 |
| [`PersonSaved`](../../../classes/events/personEvents/personStorageEvents/personSaved.py) | `PersonStorageEvent` | person saved |  | 0 |
| [`PersonUnregistered`](../../../classes/events/personEvents/personStorageEvents/personUnregistered.py) | `PersonStorageEvent` | person unregistered |  | 0 |

### personTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonTagsEvent`](../../../classes/events/personEvents/personTagsEvents/personTagsEvent.py) | `ClassTagsEvent`, `PersonEvent` | person tags event |  | 0 |
| [`PersonTagAdded`](../../../classes/events/personEvents/personTagsEvents/personTagAdded.py) | `PersonTagsEvent` | person tag added |  | 0 |
| [`PersonTagRemoved`](../../../classes/events/personEvents/personTagsEvents/personTagRemoved.py) | `PersonTagsEvent` | person tag removed |  | 0 |
| [`PersonTagsUpdated`](../../../classes/events/personEvents/personTagsEvents/personTagsUpdated.py) | `PersonTagsEvent` | person tags updated |  | 0 |

## Erreurs

### personErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonError`](../../../classes/events/errors/personErrors/personError.py) | `PersonEvent`, `ClassError` | person error |  | 0 |
| [`PersonAttributeNotConform`](../../../classes/events/errors/personErrors/personAttributeNotConform.py) | `ClassAttributeNotConform`, `PersonError` | person attribute not conform | 422 | 2 |
| [`PersonNotConform`](../../../classes/events/errors/personErrors/personNotConform.py) | `ClassNotConform`, `PersonError` | person not conform | 422 | 3 |

### personAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonAccessError`](../../../classes/events/errors/personErrors/personAccessErrors/personAccessError.py) | `ClassAccessError`, `PersonError` | person access error | 403 | 2 |
| [`FailedCheckPersonChecksum`](../../../classes/events/errors/personErrors/personAccessErrors/failedCheckPersonChecksum.py) | `PersonAccessError` | failed check person checksum | 500 | 2 |
| [`FailedInspectPerson`](../../../classes/events/errors/personErrors/personAccessErrors/failedInspectPerson.py) | `PersonAccessError` | failed inspect person | 500 | 2 |
| [`InvalidPersonChecksum`](../../../classes/events/errors/personErrors/personAccessErrors/invalidPersonChecksum.py) | `PersonAccessError` | invalid person checksum | 422 | 3 |
| [`PersonAccessDenied`](../../../classes/events/errors/personErrors/personAccessErrors/personAccessDenied.py) | `PersonAccessError` | person access denied | 403 | 3 |

Attributs ajoutés par `InvalidPersonChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### personComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonComparisonError`](../../../classes/events/errors/personErrors/personComparisonErrors/personComparisonError.py) | `ClassComparisonError`, `PersonError` | person comparison error | 500 | 2 |
| [`FailedCheckPersonDiff`](../../../classes/events/errors/personErrors/personComparisonErrors/failedCheckPersonDiff.py) | `PersonComparisonError` | failed check person diff | 500 | 2 |
| [`FailedCheckPersonEquality`](../../../classes/events/errors/personErrors/personComparisonErrors/failedCheckPersonEquality.py) | `PersonComparisonError` | failed check person equality | 500 | 2 |
| [`IncompatiblePersonComparison`](../../../classes/events/errors/personErrors/personComparisonErrors/incompatiblePersonComparison.py) | `PersonComparisonError` | incompatible person comparison | 422 | 2 |

### personLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonLifeCycleError`](../../../classes/events/errors/personErrors/personLifeCycleErrors/personLifeCycleError.py) | `ClassLifeCycleError`, `PersonError` | person life cycle error | 500 | 2 |
| [`FailedClonePerson`](../../../classes/events/errors/personErrors/personLifeCycleErrors/failedClonePerson.py) | `PersonLifeCycleError` | failed clone person | 500 | 2 |
| [`FailedCreatePerson`](../../../classes/events/errors/personErrors/personLifeCycleErrors/failedCreatePerson.py) | `PersonLifeCycleError` | failed create person | 500 | 2 |
| [`FailedInitializePerson`](../../../classes/events/errors/personErrors/personLifeCycleErrors/failedInitializePerson.py) | `PersonLifeCycleError` | failed initialize person | 500 | 2 |
| [`FailedResetPersonTimeToLive`](../../../classes/events/errors/personErrors/personLifeCycleErrors/failedResetPersonTimeToLive.py) | `PersonLifeCycleError` | failed reset person time to live | 500 | 2 |
| [`FailedUpdatePerson`](../../../classes/events/errors/personErrors/personLifeCycleErrors/failedUpdatePerson.py) | `PersonLifeCycleError` | failed update person | 500 | 2 |
| [`FailedUpdatePersonTimeToLive`](../../../classes/events/errors/personErrors/personLifeCycleErrors/failedUpdatePersonTimeToLive.py) | `PersonLifeCycleError` | failed update person time to live | 500 | 2 |
| [`PersonExpiredError`](../../../classes/events/errors/personErrors/personLifeCycleErrors/personExpiredError.py) | `PersonLifeCycleError` | person expired error | 410 | 2 |

### personMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonMetadataError`](../../../classes/events/errors/personErrors/personMetadataErrors/personMetadataError.py) | `ClassMetadataError`, `PersonError` | person metadata error | 500 | 2 |
| [`FailedUpdatePersonDescription`](../../../classes/events/errors/personErrors/personMetadataErrors/failedUpdatePersonDescription.py) | `PersonMetadataError` | failed update person description | 500 | 2 |
| [`FailedUpdatePersonExtraData`](../../../classes/events/errors/personErrors/personMetadataErrors/failedUpdatePersonExtraData.py) | `PersonMetadataError` | failed update person extra data | 500 | 2 |
| [`FailedUpdatePersonIdentity`](../../../classes/events/errors/personErrors/personMetadataErrors/failedUpdatePersonIdentity.py) | `PersonMetadataError` | failed update person identity | 500 | 2 |
| [`FailedUpdatePersonSourceName`](../../../classes/events/errors/personErrors/personMetadataErrors/failedUpdatePersonSourceName.py) | `PersonMetadataError` | failed update person source name | 500 | 2 |

### personOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonOperationError`](../../../classes/events/errors/personErrors/personOperationErrors/personOperationError.py) | `PersonOperationEvent`, `PersonError` | person operation error |  | 0 |
| [`FailedChangePersonInformation`](../../../classes/events/errors/personErrors/personOperationErrors/failedChangePersonInformation.py) | `PersonOperationError` | failed change person information | 500 | 2 |
| [`PersonAlreadyExists`](../../../classes/events/errors/personErrors/personOperationErrors/personAlreadyExists.py) | `PersonOperationError` | person already exists | 409 | 2 |
| [`PersonNotFound`](../../../classes/events/errors/personErrors/personOperationErrors/personNotFound.py) | `PersonOperationError` | person not found | 404 | 2 |

Attributs ajoutés par `FailedChangePersonInformation` :

- `changedPersonInformation` : name of the right which could not be changed (str)
- `changedPersonInformationState` : state asked: allowed, refused, or default (the one of its category) (str)

### personSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonSerializationError`](../../../classes/events/errors/personErrors/personSerializationErrors/personSerializationError.py) | `ClassSerializationError`, `PersonError` | person serialization error | 500 | 2 |
| [`FailedDeserializePerson`](../../../classes/events/errors/personErrors/personSerializationErrors/failedDeserializePerson.py) | `PersonSerializationError` | failed deserialize person | 422 | 2 |
| [`FailedSerializePerson`](../../../classes/events/errors/personErrors/personSerializationErrors/failedSerializePerson.py) | `PersonSerializationError` | failed serialize person | 500 | 2 |

### personStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonStateError`](../../../classes/events/errors/personErrors/personStateErrors/personStateError.py) | `ClassStateError`, `PersonError` | person state error |  | 0 |
| [`FailedActivatePerson`](../../../classes/events/errors/personErrors/personStateErrors/failedActivatePerson.py) | `PersonStateError` | failed activate person | 500 | 2 |
| [`FailedChangePersonPriority`](../../../classes/events/errors/personErrors/personStateErrors/failedChangePersonPriority.py) | `PersonStateError` | failed change person priority | 500 | 2 |
| [`FailedChangePersonState`](../../../classes/events/errors/personErrors/personStateErrors/failedChangePersonState.py) | `PersonStateError` | failed change person state | 500 | 2 |
| [`FailedCheckPersonConformity`](../../../classes/events/errors/personErrors/personStateErrors/failedCheckPersonConformity.py) | `PersonStateError` | failed check person conformity | 500 | 2 |
| [`FailedDisablePerson`](../../../classes/events/errors/personErrors/personStateErrors/failedDisablePerson.py) | `PersonStateError` | failed disable person | 500 | 2 |
| [`FailedLockPerson`](../../../classes/events/errors/personErrors/personStateErrors/failedLockPerson.py) | `PersonStateError` | failed lock person | 500 | 2 |
| [`FailedUnlockPerson`](../../../classes/events/errors/personErrors/personStateErrors/failedUnlockPerson.py) | `PersonStateError` | failed unlock person | 500 | 2 |
| [`PersonActiveError`](../../../classes/events/errors/personErrors/personStateErrors/personActiveError.py) | `PersonStateError` | person active error | 409 | 2 |
| [`PersonInactiveError`](../../../classes/events/errors/personErrors/personStateErrors/personInactiveError.py) | `PersonStateError` | person inactive error | 409 | 2 |
| [`PersonLockedError`](../../../classes/events/errors/personErrors/personStateErrors/personLockedError.py) | `PersonStateError` | person locked error | 423 | 2 |
| [`PersonPriorityError`](../../../classes/events/errors/personErrors/personStateErrors/personPriorityError.py) | `PersonStateError` | person priority error | 403 | 2 |
| [`PersonReadOnlyError`](../../../classes/events/errors/personErrors/personStateErrors/personReadOnlyError.py) | `PersonStateError` | person read only error | 403 | 2 |
| [`PersonUnlockedError`](../../../classes/events/errors/personErrors/personStateErrors/personUnlockedError.py) | `PersonStateError` | person unlocked error | 409 | 2 |

### personStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonStorageError`](../../../classes/events/errors/personErrors/personStorageErrors/personStorageError.py) | `ClassStorageError`, `PersonError` | person storage error | 500 | 2 |
| [`FailedLoadPerson`](../../../classes/events/errors/personErrors/personStorageErrors/failedLoadPerson.py) | `PersonStorageError` | failed load person | 500 | 2 |
| [`FailedRegisterPerson`](../../../classes/events/errors/personErrors/personStorageErrors/failedRegisterPerson.py) | `PersonStorageError` | failed register person | 500 | 2 |
| [`FailedSavePerson`](../../../classes/events/errors/personErrors/personStorageErrors/failedSavePerson.py) | `PersonStorageError` | failed save person | 500 | 2 |
| [`FailedUnregisterPerson`](../../../classes/events/errors/personErrors/personStorageErrors/failedUnregisterPerson.py) | `PersonStorageError` | failed unregister person | 500 | 2 |

### personTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`PersonTagsError`](../../../classes/events/errors/personErrors/personTagsErrors/personTagsError.py) | `ClassTagsError`, `PersonError` | person tags error | 500 | 2 |
| [`FailedAddPersonTag`](../../../classes/events/errors/personErrors/personTagsErrors/failedAddPersonTag.py) | `PersonTagsError` | failed add person tag | 500 | 2 |
| [`FailedRemovePersonTag`](../../../classes/events/errors/personErrors/personTagsErrors/failedRemovePersonTag.py) | `PersonTagsError` | failed remove person tag | 500 | 2 |
| [`FailedUpdatePersonTags`](../../../classes/events/errors/personErrors/personTagsErrors/failedUpdatePersonTags.py) | `PersonTagsError` | failed update person tags | 500 | 2 |
