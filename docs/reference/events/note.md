# Référence : events et erreurs, `note`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### noteEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteEvent`](../../../classes/events/noteEvents/noteEvent.py) | `ClassEvent` | note event |  | 0 |

Attributs ajoutés par `NoteEvent` :

- `targetNoteCategory` : noteCategory of the target note (str: memo, shopping, calendar...)
- `targetNoteState` : noteState of the target note (str: toDo, done)

### noteAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteAccessEvent`](../../../classes/events/noteEvents/noteAccessEvents/noteAccessEvent.py) | `ClassAccessEvent`, `NoteEvent` | note access event |  | 0 |
| [`NoteChecksumVerified`](../../../classes/events/noteEvents/noteAccessEvents/noteChecksumVerified.py) | `NoteAccessEvent` | note checksum verified |  | 0 |
| [`NoteInspected`](../../../classes/events/noteEvents/noteAccessEvents/noteInspected.py) | `NoteAccessEvent` | note inspected |  | 0 |

Attributs ajoutés par `NoteChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### noteComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteComparisonEvent`](../../../classes/events/noteEvents/noteComparisonEvents/noteComparisonEvent.py) | `ClassComparisonEvent`, `NoteEvent` | note comparison event |  | 0 |
| [`NoteDiffChecked`](../../../classes/events/noteEvents/noteComparisonEvents/noteDiffChecked.py) | `NoteComparisonEvent` | note diff checked |  | 0 |
| [`NoteEqualityChecked`](../../../classes/events/noteEvents/noteComparisonEvents/noteEqualityChecked.py) | `NoteComparisonEvent` | note equality checked |  | 0 |

Attributs ajoutés par `NoteDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `NoteEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### noteLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteLifeCycleEvent`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteLifeCycleEvent.py) | `ClassLifeCycleEvent`, `NoteEvent` | note life cycle event |  | 0 |
| [`NoteCloned`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteCloned.py) | `NoteLifeCycleEvent` | note cloned |  | 0 |
| [`NoteCreated`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteCreated.py) | `NoteLifeCycleEvent` | note created |  | 0 |
| [`NoteExpired`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteExpired.py) | `NoteLifeCycleEvent` | note expired |  | 0 |
| [`NoteInitialized`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteInitialized.py) | `NoteLifeCycleEvent` | note initialized |  | 0 |
| [`NoteTimeToLiveUpdated`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteTimeToLiveUpdated.py) | `NoteLifeCycleEvent` | note time to live updated |  | 0 |
| [`NoteUpdated`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteUpdated.py) | `NoteLifeCycleEvent` | note updated |  | 0 |
| [`NoteTimeToLiveResetted`](../../../classes/events/noteEvents/noteLifeCycleEvents/noteTimeToLiveResetted.py) | `NoteTimeToLiveUpdated` | note time to live resetted |  | 0 |

Attributs ajoutés par `NoteCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `NoteTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### noteMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteMetadataEvent`](../../../classes/events/noteEvents/noteMetadataEvents/noteMetadataEvent.py) | `ClassMetadataEvent`, `NoteEvent` | note metadata event |  | 0 |
| [`NoteDescriptionUpdated`](../../../classes/events/noteEvents/noteMetadataEvents/noteDescriptionUpdated.py) | `NoteMetadataEvent` | note description updated |  | 0 |
| [`NoteExtraDataUpdated`](../../../classes/events/noteEvents/noteMetadataEvents/noteExtraDataUpdated.py) | `NoteMetadataEvent` | note extra data updated |  | 0 |
| [`NoteIdentityUpdated`](../../../classes/events/noteEvents/noteMetadataEvents/noteIdentityUpdated.py) | `NoteMetadataEvent` | note identity updated |  | 0 |
| [`NoteSourceNameUpdated`](../../../classes/events/noteEvents/noteMetadataEvents/noteSourceNameUpdated.py) | `NoteMetadataEvent` | note source name updated |  | 0 |

### noteOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteOperationEvent`](../../../classes/events/noteEvents/noteOperationEvents/noteOperationEvent.py) | `NoteEvent` | note operation event |  | 0 |
| [`NoteCompleted`](../../../classes/events/noteEvents/noteOperationEvents/noteCompleted.py) | `NoteOperationEvent` | note completed |  | 0 |
| [`NoteReopened`](../../../classes/events/noteEvents/noteOperationEvents/noteReopened.py) | `NoteOperationEvent` | note reopened |  | 0 |

Attributs ajoutés par `NoteOperationEvent` :

- `noteAction` : note operation performed (str: complete, reopen, search)

### noteSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteSerializationEvent`](../../../classes/events/noteEvents/noteSerializationEvents/noteSerializationEvent.py) | `ClassSerializationEvent`, `NoteEvent` | note serialization event |  | 0 |
| [`NoteDeserialized`](../../../classes/events/noteEvents/noteSerializationEvents/noteDeserialized.py) | `NoteSerializationEvent` | note deserialized |  | 0 |
| [`NoteSerialized`](../../../classes/events/noteEvents/noteSerializationEvents/noteSerialized.py) | `NoteSerializationEvent` | note serialized |  | 0 |

### noteStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteStateEvent`](../../../classes/events/noteEvents/noteStateEvents/noteStateEvent.py) | `ClassStateEvent`, `NoteEvent` | note state event |  | 0 |
| [`NoteModificationDenied`](../../../classes/events/noteEvents/noteStateEvents/noteModificationDenied.py) | `NoteStateEvent` | note modification denied |  | 2 |
| [`NoteStateChanged`](../../../classes/events/noteEvents/noteStateEvents/noteStateChanged.py) | `NoteStateEvent` | note state changed |  | 0 |
| [`NoteActivated`](../../../classes/events/noteEvents/noteStateEvents/noteActivated.py) | `NoteStateChanged` | note activated |  | 0 |
| [`NoteConformityChecked`](../../../classes/events/noteEvents/noteStateEvents/noteConformityChecked.py) | `NoteStateChanged` | note conformity checked |  | 0 |
| [`NoteDisabled`](../../../classes/events/noteEvents/noteStateEvents/noteDisabled.py) | `NoteStateChanged` | note disabled |  | 0 |
| [`NoteLocked`](../../../classes/events/noteEvents/noteStateEvents/noteLocked.py) | `NoteStateChanged` | note locked |  | 0 |
| [`NotePriorityChanged`](../../../classes/events/noteEvents/noteStateEvents/notePriorityChanged.py) | `NoteStateChanged` | note priority changed |  | 0 |
| [`NoteUnlocked`](../../../classes/events/noteEvents/noteStateEvents/noteUnlocked.py) | `NoteStateChanged` | note unlocked |  | 0 |

### noteStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteStorageEvent`](../../../classes/events/noteEvents/noteStorageEvents/noteStorageEvent.py) | `ClassStorageEvent`, `NoteEvent` | note storage event |  | 0 |
| [`NoteLoaded`](../../../classes/events/noteEvents/noteStorageEvents/noteLoaded.py) | `NoteStorageEvent` | note loaded |  | 0 |
| [`NoteRegistered`](../../../classes/events/noteEvents/noteStorageEvents/noteRegistered.py) | `NoteStorageEvent` | note registered |  | 0 |
| [`NoteSaved`](../../../classes/events/noteEvents/noteStorageEvents/noteSaved.py) | `NoteStorageEvent` | note saved |  | 0 |
| [`NoteUnregistered`](../../../classes/events/noteEvents/noteStorageEvents/noteUnregistered.py) | `NoteStorageEvent` | note unregistered |  | 0 |

### noteTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteTagsEvent`](../../../classes/events/noteEvents/noteTagsEvents/noteTagsEvent.py) | `ClassTagsEvent`, `NoteEvent` | note tags event |  | 0 |
| [`NoteTagAdded`](../../../classes/events/noteEvents/noteTagsEvents/noteTagAdded.py) | `NoteTagsEvent` | note tag added |  | 0 |
| [`NoteTagRemoved`](../../../classes/events/noteEvents/noteTagsEvents/noteTagRemoved.py) | `NoteTagsEvent` | note tag removed |  | 0 |
| [`NoteTagsUpdated`](../../../classes/events/noteEvents/noteTagsEvents/noteTagsUpdated.py) | `NoteTagsEvent` | note tags updated |  | 0 |

## Erreurs

### noteErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteError`](../../../classes/events/errors/noteErrors/noteError.py) | `NoteEvent`, `ClassError` | note error |  | 0 |
| [`NoteAttributeNotConform`](../../../classes/events/errors/noteErrors/noteAttributeNotConform.py) | `ClassAttributeNotConform`, `NoteError` | note attribute not conform | 422 | 2 |
| [`NoteNotConform`](../../../classes/events/errors/noteErrors/noteNotConform.py) | `ClassNotConform`, `NoteError` | note not conform | 422 | 3 |

### noteAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteAccessError`](../../../classes/events/errors/noteErrors/noteAccessErrors/noteAccessError.py) | `ClassAccessError`, `NoteError` | note access error | 403 | 2 |
| [`FailedCheckNoteChecksum`](../../../classes/events/errors/noteErrors/noteAccessErrors/failedCheckNoteChecksum.py) | `NoteAccessError` | failed check note checksum | 500 | 2 |
| [`FailedInspectNote`](../../../classes/events/errors/noteErrors/noteAccessErrors/failedInspectNote.py) | `NoteAccessError` | failed inspect note | 500 | 2 |
| [`InvalidNoteChecksum`](../../../classes/events/errors/noteErrors/noteAccessErrors/invalidNoteChecksum.py) | `NoteAccessError` | invalid note checksum | 422 | 3 |
| [`NoteAccessDenied`](../../../classes/events/errors/noteErrors/noteAccessErrors/noteAccessDenied.py) | `NoteAccessError` | note access denied | 403 | 3 |

Attributs ajoutés par `InvalidNoteChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### noteComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteComparisonError`](../../../classes/events/errors/noteErrors/noteComparisonErrors/noteComparisonError.py) | `ClassComparisonError`, `NoteError` | note comparison error | 500 | 2 |
| [`FailedCheckNoteDiff`](../../../classes/events/errors/noteErrors/noteComparisonErrors/failedCheckNoteDiff.py) | `NoteComparisonError` | failed check note diff | 500 | 2 |
| [`FailedCheckNoteEquality`](../../../classes/events/errors/noteErrors/noteComparisonErrors/failedCheckNoteEquality.py) | `NoteComparisonError` | failed check note equality | 500 | 2 |
| [`IncompatibleNoteComparison`](../../../classes/events/errors/noteErrors/noteComparisonErrors/incompatibleNoteComparison.py) | `NoteComparisonError` | incompatible note comparison | 422 | 2 |

### noteLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteLifeCycleError`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/noteLifeCycleError.py) | `ClassLifeCycleError`, `NoteError` | note life cycle error | 500 | 2 |
| [`FailedCloneNote`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/failedCloneNote.py) | `NoteLifeCycleError` | failed clone note | 500 | 2 |
| [`FailedCreateNote`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/failedCreateNote.py) | `NoteLifeCycleError` | failed create note | 500 | 2 |
| [`FailedInitializeNote`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/failedInitializeNote.py) | `NoteLifeCycleError` | failed initialize note | 500 | 2 |
| [`FailedResetNoteTimeToLive`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/failedResetNoteTimeToLive.py) | `NoteLifeCycleError` | failed reset note time to live | 500 | 2 |
| [`FailedUpdateNote`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/failedUpdateNote.py) | `NoteLifeCycleError` | failed update note | 500 | 2 |
| [`FailedUpdateNoteTimeToLive`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/failedUpdateNoteTimeToLive.py) | `NoteLifeCycleError` | failed update note time to live | 500 | 2 |
| [`NoteExpiredError`](../../../classes/events/errors/noteErrors/noteLifeCycleErrors/noteExpiredError.py) | `NoteLifeCycleError` | note expired error | 410 | 2 |

### noteMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteMetadataError`](../../../classes/events/errors/noteErrors/noteMetadataErrors/noteMetadataError.py) | `ClassMetadataError`, `NoteError` | note metadata error | 500 | 2 |
| [`FailedUpdateNoteDescription`](../../../classes/events/errors/noteErrors/noteMetadataErrors/failedUpdateNoteDescription.py) | `NoteMetadataError` | failed update note description | 500 | 2 |
| [`FailedUpdateNoteExtraData`](../../../classes/events/errors/noteErrors/noteMetadataErrors/failedUpdateNoteExtraData.py) | `NoteMetadataError` | failed update note extra data | 500 | 2 |
| [`FailedUpdateNoteIdentity`](../../../classes/events/errors/noteErrors/noteMetadataErrors/failedUpdateNoteIdentity.py) | `NoteMetadataError` | failed update note identity | 500 | 2 |
| [`FailedUpdateNoteSourceName`](../../../classes/events/errors/noteErrors/noteMetadataErrors/failedUpdateNoteSourceName.py) | `NoteMetadataError` | failed update note source name | 500 | 2 |

### noteOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteOperationError`](../../../classes/events/errors/noteErrors/noteOperationErrors/noteOperationError.py) | `NoteOperationEvent`, `NoteError` | note operation error |  | 0 |
| [`NoteNotFound`](../../../classes/events/errors/noteErrors/noteOperationErrors/noteNotFound.py) | `NoteOperationError` | note not found | 404 | 2 |

### noteSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteSerializationError`](../../../classes/events/errors/noteErrors/noteSerializationErrors/noteSerializationError.py) | `ClassSerializationError`, `NoteError` | note serialization error | 500 | 2 |
| [`FailedDeserializeNote`](../../../classes/events/errors/noteErrors/noteSerializationErrors/failedDeserializeNote.py) | `NoteSerializationError` | failed deserialize note | 422 | 2 |
| [`FailedSerializeNote`](../../../classes/events/errors/noteErrors/noteSerializationErrors/failedSerializeNote.py) | `NoteSerializationError` | failed serialize note | 500 | 2 |

### noteStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteStateError`](../../../classes/events/errors/noteErrors/noteStateErrors/noteStateError.py) | `ClassStateError`, `NoteError` | note state error |  | 0 |
| [`FailedActivateNote`](../../../classes/events/errors/noteErrors/noteStateErrors/failedActivateNote.py) | `NoteStateError` | failed activate note | 500 | 2 |
| [`FailedChangeNotePriority`](../../../classes/events/errors/noteErrors/noteStateErrors/failedChangeNotePriority.py) | `NoteStateError` | failed change note priority | 500 | 2 |
| [`FailedChangeNoteState`](../../../classes/events/errors/noteErrors/noteStateErrors/failedChangeNoteState.py) | `NoteStateError` | failed change note state | 500 | 2 |
| [`FailedCheckNoteConformity`](../../../classes/events/errors/noteErrors/noteStateErrors/failedCheckNoteConformity.py) | `NoteStateError` | failed check note conformity | 500 | 2 |
| [`FailedDisableNote`](../../../classes/events/errors/noteErrors/noteStateErrors/failedDisableNote.py) | `NoteStateError` | failed disable note | 500 | 2 |
| [`FailedLockNote`](../../../classes/events/errors/noteErrors/noteStateErrors/failedLockNote.py) | `NoteStateError` | failed lock note | 500 | 2 |
| [`FailedUnlockNote`](../../../classes/events/errors/noteErrors/noteStateErrors/failedUnlockNote.py) | `NoteStateError` | failed unlock note | 500 | 2 |
| [`NoteActiveError`](../../../classes/events/errors/noteErrors/noteStateErrors/noteActiveError.py) | `NoteStateError` | note active error | 409 | 2 |
| [`NoteInactiveError`](../../../classes/events/errors/noteErrors/noteStateErrors/noteInactiveError.py) | `NoteStateError` | note inactive error | 409 | 2 |
| [`NoteLockedError`](../../../classes/events/errors/noteErrors/noteStateErrors/noteLockedError.py) | `NoteStateError` | note locked error | 423 | 2 |
| [`NotePriorityError`](../../../classes/events/errors/noteErrors/noteStateErrors/notePriorityError.py) | `NoteStateError` | note priority error | 403 | 2 |
| [`NoteReadOnlyError`](../../../classes/events/errors/noteErrors/noteStateErrors/noteReadOnlyError.py) | `NoteStateError` | note read only error | 403 | 2 |
| [`NoteUnlockedError`](../../../classes/events/errors/noteErrors/noteStateErrors/noteUnlockedError.py) | `NoteStateError` | note unlocked error | 409 | 2 |

### noteStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteStorageError`](../../../classes/events/errors/noteErrors/noteStorageErrors/noteStorageError.py) | `ClassStorageError`, `NoteError` | note storage error | 500 | 2 |
| [`FailedLoadNote`](../../../classes/events/errors/noteErrors/noteStorageErrors/failedLoadNote.py) | `NoteStorageError` | failed load note | 500 | 2 |
| [`FailedRegisterNote`](../../../classes/events/errors/noteErrors/noteStorageErrors/failedRegisterNote.py) | `NoteStorageError` | failed register note | 500 | 2 |
| [`FailedSaveNote`](../../../classes/events/errors/noteErrors/noteStorageErrors/failedSaveNote.py) | `NoteStorageError` | failed save note | 500 | 2 |
| [`FailedUnregisterNote`](../../../classes/events/errors/noteErrors/noteStorageErrors/failedUnregisterNote.py) | `NoteStorageError` | failed unregister note | 500 | 2 |

### noteTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`NoteTagsError`](../../../classes/events/errors/noteErrors/noteTagsErrors/noteTagsError.py) | `ClassTagsError`, `NoteError` | note tags error | 500 | 2 |
| [`FailedAddNoteTag`](../../../classes/events/errors/noteErrors/noteTagsErrors/failedAddNoteTag.py) | `NoteTagsError` | failed add note tag | 500 | 2 |
| [`FailedRemoveNoteTag`](../../../classes/events/errors/noteErrors/noteTagsErrors/failedRemoveNoteTag.py) | `NoteTagsError` | failed remove note tag | 500 | 2 |
| [`FailedUpdateNoteTags`](../../../classes/events/errors/noteErrors/noteTagsErrors/failedUpdateNoteTags.py) | `NoteTagsError` | failed update note tags | 500 | 2 |
