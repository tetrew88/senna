# Référence : events et erreurs, `graphicTheme`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### graphicThemeEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeEvent`](../../../classes/events/graphicThemeEvents/graphicThemeEvent.py) | `ClassEvent` | graphic theme event |  | 0 |

Attributs ajoutés par `GraphicThemeEvent` :

- `targetGraphicThemeName` : themeName of the target graphic theme (str)
- `targetGraphicThemeAccent` : main color of the target graphic theme (str: #rrggbb)

### graphicThemeAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeAccessEvent`](../../../classes/events/graphicThemeEvents/graphicThemeAccessEvents/graphicThemeAccessEvent.py) | `ClassAccessEvent`, `GraphicThemeEvent` | graphic theme access event |  | 0 |
| [`GraphicThemeChecksumVerified`](../../../classes/events/graphicThemeEvents/graphicThemeAccessEvents/graphicThemeChecksumVerified.py) | `GraphicThemeAccessEvent` | graphic theme checksum verified |  | 0 |
| [`GraphicThemeInspected`](../../../classes/events/graphicThemeEvents/graphicThemeAccessEvents/graphicThemeInspected.py) | `GraphicThemeAccessEvent` | graphic theme inspected |  | 0 |

Attributs ajoutés par `GraphicThemeChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### graphicThemeComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeComparisonEvent`](../../../classes/events/graphicThemeEvents/graphicThemeComparisonEvents/graphicThemeComparisonEvent.py) | `ClassComparisonEvent`, `GraphicThemeEvent` | graphic theme comparison event |  | 0 |
| [`GraphicThemeDiffChecked`](../../../classes/events/graphicThemeEvents/graphicThemeComparisonEvents/graphicThemeDiffChecked.py) | `GraphicThemeComparisonEvent` | graphic theme diff checked |  | 0 |
| [`GraphicThemeEqualityChecked`](../../../classes/events/graphicThemeEvents/graphicThemeComparisonEvents/graphicThemeEqualityChecked.py) | `GraphicThemeComparisonEvent` | graphic theme equality checked |  | 0 |

Attributs ajoutés par `GraphicThemeDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `GraphicThemeEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### graphicThemeLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeLifeCycleEvent`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeLifeCycleEvent.py) | `ClassLifeCycleEvent`, `GraphicThemeEvent` | graphic theme life cycle event |  | 0 |
| [`GraphicThemeCloned`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeCloned.py) | `GraphicThemeLifeCycleEvent` | graphic theme cloned |  | 0 |
| [`GraphicThemeCreated`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeCreated.py) | `GraphicThemeLifeCycleEvent` | graphic theme created |  | 0 |
| [`GraphicThemeExpired`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeExpired.py) | `GraphicThemeLifeCycleEvent` | graphic theme expired |  | 0 |
| [`GraphicThemeInitialized`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeInitialized.py) | `GraphicThemeLifeCycleEvent` | graphic theme initialized |  | 0 |
| [`GraphicThemeTimeToLiveUpdated`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeTimeToLiveUpdated.py) | `GraphicThemeLifeCycleEvent` | graphic theme time to live updated |  | 0 |
| [`GraphicThemeUpdated`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeUpdated.py) | `GraphicThemeLifeCycleEvent` | graphic theme updated |  | 0 |
| [`GraphicThemeTimeToLiveResetted`](../../../classes/events/graphicThemeEvents/graphicThemeLifeCycleEvents/graphicThemeTimeToLiveResetted.py) | `GraphicThemeTimeToLiveUpdated` | graphic theme time to live resetted |  | 0 |

Attributs ajoutés par `GraphicThemeCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `GraphicThemeTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### graphicThemeMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeMetadataEvent`](../../../classes/events/graphicThemeEvents/graphicThemeMetadataEvents/graphicThemeMetadataEvent.py) | `ClassMetadataEvent`, `GraphicThemeEvent` | graphic theme metadata event |  | 0 |
| [`GraphicThemeDescriptionUpdated`](../../../classes/events/graphicThemeEvents/graphicThemeMetadataEvents/graphicThemeDescriptionUpdated.py) | `GraphicThemeMetadataEvent` | graphic theme description updated |  | 0 |
| [`GraphicThemeExtraDataUpdated`](../../../classes/events/graphicThemeEvents/graphicThemeMetadataEvents/graphicThemeExtraDataUpdated.py) | `GraphicThemeMetadataEvent` | graphic theme extra data updated |  | 0 |
| [`GraphicThemeIdentityUpdated`](../../../classes/events/graphicThemeEvents/graphicThemeMetadataEvents/graphicThemeIdentityUpdated.py) | `GraphicThemeMetadataEvent` | graphic theme identity updated |  | 0 |
| [`GraphicThemeSourceNameUpdated`](../../../classes/events/graphicThemeEvents/graphicThemeMetadataEvents/graphicThemeSourceNameUpdated.py) | `GraphicThemeMetadataEvent` | graphic theme source name updated |  | 0 |

### graphicThemeOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeOperationEvent`](../../../classes/events/graphicThemeEvents/graphicThemeOperationEvents/graphicThemeOperationEvent.py) | `GraphicThemeEvent` | graphic theme operation event |  | 0 |
| [`GraphicThemeApplied`](../../../classes/events/graphicThemeEvents/graphicThemeOperationEvents/graphicThemeApplied.py) | `GraphicThemeOperationEvent` | graphic theme applied |  | 0 |

Attributs ajoutés par `GraphicThemeOperationEvent` :

- `graphicThemeAction` : graphic theme operation performed (str: apply, search)

### graphicThemeSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeSerializationEvent`](../../../classes/events/graphicThemeEvents/graphicThemeSerializationEvents/graphicThemeSerializationEvent.py) | `ClassSerializationEvent`, `GraphicThemeEvent` | graphic theme serialization event |  | 0 |
| [`GraphicThemeDeserialized`](../../../classes/events/graphicThemeEvents/graphicThemeSerializationEvents/graphicThemeDeserialized.py) | `GraphicThemeSerializationEvent` | graphic theme deserialized |  | 0 |
| [`GraphicThemeSerialized`](../../../classes/events/graphicThemeEvents/graphicThemeSerializationEvents/graphicThemeSerialized.py) | `GraphicThemeSerializationEvent` | graphic theme serialized |  | 0 |

### graphicThemeStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeStateEvent`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeStateEvent.py) | `ClassStateEvent`, `GraphicThemeEvent` | graphic theme state event |  | 0 |
| [`GraphicThemeModificationDenied`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeModificationDenied.py) | `GraphicThemeStateEvent` | graphic theme modification denied |  | 2 |
| [`GraphicThemeStateChanged`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeStateChanged.py) | `GraphicThemeStateEvent` | graphic theme state changed |  | 0 |
| [`GraphicThemeActivated`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeActivated.py) | `GraphicThemeStateChanged` | graphic theme activated |  | 0 |
| [`GraphicThemeConformityChecked`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeConformityChecked.py) | `GraphicThemeStateChanged` | graphic theme conformity checked |  | 0 |
| [`GraphicThemeDisabled`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeDisabled.py) | `GraphicThemeStateChanged` | graphic theme disabled |  | 0 |
| [`GraphicThemeLocked`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeLocked.py) | `GraphicThemeStateChanged` | graphic theme locked |  | 0 |
| [`GraphicThemePriorityChanged`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemePriorityChanged.py) | `GraphicThemeStateChanged` | graphic theme priority changed |  | 0 |
| [`GraphicThemeUnlocked`](../../../classes/events/graphicThemeEvents/graphicThemeStateEvents/graphicThemeUnlocked.py) | `GraphicThemeStateChanged` | graphic theme unlocked |  | 0 |

### graphicThemeStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeStorageEvent`](../../../classes/events/graphicThemeEvents/graphicThemeStorageEvents/graphicThemeStorageEvent.py) | `ClassStorageEvent`, `GraphicThemeEvent` | graphic theme storage event |  | 0 |
| [`GraphicThemeLoaded`](../../../classes/events/graphicThemeEvents/graphicThemeStorageEvents/graphicThemeLoaded.py) | `GraphicThemeStorageEvent` | graphic theme loaded |  | 0 |
| [`GraphicThemeRegistered`](../../../classes/events/graphicThemeEvents/graphicThemeStorageEvents/graphicThemeRegistered.py) | `GraphicThemeStorageEvent` | graphic theme registered |  | 0 |
| [`GraphicThemeSaved`](../../../classes/events/graphicThemeEvents/graphicThemeStorageEvents/graphicThemeSaved.py) | `GraphicThemeStorageEvent` | graphic theme saved |  | 0 |
| [`GraphicThemeUnregistered`](../../../classes/events/graphicThemeEvents/graphicThemeStorageEvents/graphicThemeUnregistered.py) | `GraphicThemeStorageEvent` | graphic theme unregistered |  | 0 |

### graphicThemeTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeTagsEvent`](../../../classes/events/graphicThemeEvents/graphicThemeTagsEvents/graphicThemeTagsEvent.py) | `ClassTagsEvent`, `GraphicThemeEvent` | graphic theme tags event |  | 0 |
| [`GraphicThemeTagAdded`](../../../classes/events/graphicThemeEvents/graphicThemeTagsEvents/graphicThemeTagAdded.py) | `GraphicThemeTagsEvent` | graphic theme tag added |  | 0 |
| [`GraphicThemeTagRemoved`](../../../classes/events/graphicThemeEvents/graphicThemeTagsEvents/graphicThemeTagRemoved.py) | `GraphicThemeTagsEvent` | graphic theme tag removed |  | 0 |
| [`GraphicThemeTagsUpdated`](../../../classes/events/graphicThemeEvents/graphicThemeTagsEvents/graphicThemeTagsUpdated.py) | `GraphicThemeTagsEvent` | graphic theme tags updated |  | 0 |

## Erreurs

### graphicThemeErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeError.py) | `GraphicThemeEvent`, `ClassError` | graphic theme error |  | 0 |
| [`GraphicThemeAttributeNotConform`](../../../classes/events/errors/graphicThemeErrors/graphicThemeAttributeNotConform.py) | `ClassAttributeNotConform`, `GraphicThemeError` | graphic theme attribute not conform | 422 | 2 |
| [`GraphicThemeNotConform`](../../../classes/events/errors/graphicThemeErrors/graphicThemeNotConform.py) | `ClassNotConform`, `GraphicThemeError` | graphic theme not conform | 422 | 3 |

### graphicThemeAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeAccessError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeAccessErrors/graphicThemeAccessError.py) | `ClassAccessError`, `GraphicThemeError` | graphic theme access error | 403 | 2 |
| [`FailedCheckGraphicThemeChecksum`](../../../classes/events/errors/graphicThemeErrors/graphicThemeAccessErrors/failedCheckGraphicThemeChecksum.py) | `GraphicThemeAccessError` | failed check graphic theme checksum | 500 | 2 |
| [`FailedInspectGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeAccessErrors/failedInspectGraphicTheme.py) | `GraphicThemeAccessError` | failed inspect graphic theme | 500 | 2 |
| [`GraphicThemeAccessDenied`](../../../classes/events/errors/graphicThemeErrors/graphicThemeAccessErrors/graphicThemeAccessDenied.py) | `GraphicThemeAccessError` | graphic theme access denied | 403 | 3 |
| [`InvalidGraphicThemeChecksum`](../../../classes/events/errors/graphicThemeErrors/graphicThemeAccessErrors/invalidGraphicThemeChecksum.py) | `GraphicThemeAccessError` | invalid graphic theme checksum | 422 | 3 |

Attributs ajoutés par `InvalidGraphicThemeChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### graphicThemeComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeComparisonError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeComparisonErrors/graphicThemeComparisonError.py) | `ClassComparisonError`, `GraphicThemeError` | graphic theme comparison error | 500 | 2 |
| [`FailedCheckGraphicThemeDiff`](../../../classes/events/errors/graphicThemeErrors/graphicThemeComparisonErrors/failedCheckGraphicThemeDiff.py) | `GraphicThemeComparisonError` | failed check graphic theme diff | 500 | 2 |
| [`FailedCheckGraphicThemeEquality`](../../../classes/events/errors/graphicThemeErrors/graphicThemeComparisonErrors/failedCheckGraphicThemeEquality.py) | `GraphicThemeComparisonError` | failed check graphic theme equality | 500 | 2 |
| [`IncompatibleGraphicThemeComparison`](../../../classes/events/errors/graphicThemeErrors/graphicThemeComparisonErrors/incompatibleGraphicThemeComparison.py) | `GraphicThemeComparisonError` | incompatible graphic theme comparison | 422 | 2 |

### graphicThemeLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeLifeCycleError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/graphicThemeLifeCycleError.py) | `ClassLifeCycleError`, `GraphicThemeError` | graphic theme life cycle error | 500 | 2 |
| [`FailedCloneGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/failedCloneGraphicTheme.py) | `GraphicThemeLifeCycleError` | failed clone graphic theme | 500 | 2 |
| [`FailedCreateGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/failedCreateGraphicTheme.py) | `GraphicThemeLifeCycleError` | failed create graphic theme | 500 | 2 |
| [`FailedInitializeGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/failedInitializeGraphicTheme.py) | `GraphicThemeLifeCycleError` | failed initialize graphic theme | 500 | 2 |
| [`FailedResetGraphicThemeTimeToLive`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/failedResetGraphicThemeTimeToLive.py) | `GraphicThemeLifeCycleError` | failed reset graphic theme time to live | 500 | 2 |
| [`FailedUpdateGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/failedUpdateGraphicTheme.py) | `GraphicThemeLifeCycleError` | failed update graphic theme | 500 | 2 |
| [`FailedUpdateGraphicThemeTimeToLive`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/failedUpdateGraphicThemeTimeToLive.py) | `GraphicThemeLifeCycleError` | failed update graphic theme time to live | 500 | 2 |
| [`GraphicThemeExpiredError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeLifeCycleErrors/graphicThemeExpiredError.py) | `GraphicThemeLifeCycleError` | graphic theme expired error | 410 | 2 |

### graphicThemeMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeMetadataError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeMetadataErrors/graphicThemeMetadataError.py) | `ClassMetadataError`, `GraphicThemeError` | graphic theme metadata error | 500 | 2 |
| [`FailedUpdateGraphicThemeDescription`](../../../classes/events/errors/graphicThemeErrors/graphicThemeMetadataErrors/failedUpdateGraphicThemeDescription.py) | `GraphicThemeMetadataError` | failed update graphic theme description | 500 | 2 |
| [`FailedUpdateGraphicThemeExtraData`](../../../classes/events/errors/graphicThemeErrors/graphicThemeMetadataErrors/failedUpdateGraphicThemeExtraData.py) | `GraphicThemeMetadataError` | failed update graphic theme extra data | 500 | 2 |
| [`FailedUpdateGraphicThemeIdentity`](../../../classes/events/errors/graphicThemeErrors/graphicThemeMetadataErrors/failedUpdateGraphicThemeIdentity.py) | `GraphicThemeMetadataError` | failed update graphic theme identity | 500 | 2 |
| [`FailedUpdateGraphicThemeSourceName`](../../../classes/events/errors/graphicThemeErrors/graphicThemeMetadataErrors/failedUpdateGraphicThemeSourceName.py) | `GraphicThemeMetadataError` | failed update graphic theme source name | 500 | 2 |

### graphicThemeOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeOperationError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeOperationErrors/graphicThemeOperationError.py) | `GraphicThemeOperationEvent`, `GraphicThemeError` | graphic theme operation error |  | 0 |
| [`FailedApplyGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeOperationErrors/failedApplyGraphicTheme.py) | `GraphicThemeOperationError` | failed apply graphic theme | 500 | 2 |
| [`GraphicThemeNotFound`](../../../classes/events/errors/graphicThemeErrors/graphicThemeOperationErrors/graphicThemeNotFound.py) | `GraphicThemeOperationError` | graphic theme not found | 404 | 2 |

### graphicThemeSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeSerializationError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeSerializationErrors/graphicThemeSerializationError.py) | `ClassSerializationError`, `GraphicThemeError` | graphic theme serialization error | 500 | 2 |
| [`FailedDeserializeGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeSerializationErrors/failedDeserializeGraphicTheme.py) | `GraphicThemeSerializationError` | failed deserialize graphic theme | 422 | 2 |
| [`FailedSerializeGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeSerializationErrors/failedSerializeGraphicTheme.py) | `GraphicThemeSerializationError` | failed serialize graphic theme | 500 | 2 |

### graphicThemeStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeStateError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/graphicThemeStateError.py) | `ClassStateError`, `GraphicThemeError` | graphic theme state error |  | 0 |
| [`FailedActivateGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/failedActivateGraphicTheme.py) | `GraphicThemeStateError` | failed activate graphic theme | 500 | 2 |
| [`FailedChangeGraphicThemePriority`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/failedChangeGraphicThemePriority.py) | `GraphicThemeStateError` | failed change graphic theme priority | 500 | 2 |
| [`FailedChangeGraphicThemeState`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/failedChangeGraphicThemeState.py) | `GraphicThemeStateError` | failed change graphic theme state | 500 | 2 |
| [`FailedCheckGraphicThemeConformity`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/failedCheckGraphicThemeConformity.py) | `GraphicThemeStateError` | failed check graphic theme conformity | 500 | 2 |
| [`FailedDisableGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/failedDisableGraphicTheme.py) | `GraphicThemeStateError` | failed disable graphic theme | 500 | 2 |
| [`FailedLockGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/failedLockGraphicTheme.py) | `GraphicThemeStateError` | failed lock graphic theme | 500 | 2 |
| [`FailedUnlockGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/failedUnlockGraphicTheme.py) | `GraphicThemeStateError` | failed unlock graphic theme | 500 | 2 |
| [`GraphicThemeActiveError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/graphicThemeActiveError.py) | `GraphicThemeStateError` | graphic theme active error | 409 | 2 |
| [`GraphicThemeInactiveError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/graphicThemeInactiveError.py) | `GraphicThemeStateError` | graphic theme inactive error | 409 | 2 |
| [`GraphicThemeLockedError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/graphicThemeLockedError.py) | `GraphicThemeStateError` | graphic theme locked error | 423 | 2 |
| [`GraphicThemePriorityError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/graphicThemePriorityError.py) | `GraphicThemeStateError` | graphic theme priority error | 403 | 2 |
| [`GraphicThemeReadOnlyError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/graphicThemeReadOnlyError.py) | `GraphicThemeStateError` | graphic theme read only error | 403 | 2 |
| [`GraphicThemeUnlockedError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStateErrors/graphicThemeUnlockedError.py) | `GraphicThemeStateError` | graphic theme unlocked error | 409 | 2 |

### graphicThemeStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeStorageError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStorageErrors/graphicThemeStorageError.py) | `ClassStorageError`, `GraphicThemeError` | graphic theme storage error | 500 | 2 |
| [`FailedLoadGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStorageErrors/failedLoadGraphicTheme.py) | `GraphicThemeStorageError` | failed load graphic theme | 500 | 2 |
| [`FailedRegisterGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStorageErrors/failedRegisterGraphicTheme.py) | `GraphicThemeStorageError` | failed register graphic theme | 500 | 2 |
| [`FailedSaveGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStorageErrors/failedSaveGraphicTheme.py) | `GraphicThemeStorageError` | failed save graphic theme | 500 | 2 |
| [`FailedUnregisterGraphicTheme`](../../../classes/events/errors/graphicThemeErrors/graphicThemeStorageErrors/failedUnregisterGraphicTheme.py) | `GraphicThemeStorageError` | failed unregister graphic theme | 500 | 2 |

### graphicThemeTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`GraphicThemeTagsError`](../../../classes/events/errors/graphicThemeErrors/graphicThemeTagsErrors/graphicThemeTagsError.py) | `ClassTagsError`, `GraphicThemeError` | graphic theme tags error | 500 | 2 |
| [`FailedAddGraphicThemeTag`](../../../classes/events/errors/graphicThemeErrors/graphicThemeTagsErrors/failedAddGraphicThemeTag.py) | `GraphicThemeTagsError` | failed add graphic theme tag | 500 | 2 |
| [`FailedRemoveGraphicThemeTag`](../../../classes/events/errors/graphicThemeErrors/graphicThemeTagsErrors/failedRemoveGraphicThemeTag.py) | `GraphicThemeTagsError` | failed remove graphic theme tag | 500 | 2 |
| [`FailedUpdateGraphicThemeTags`](../../../classes/events/errors/graphicThemeErrors/graphicThemeTagsErrors/failedUpdateGraphicThemeTags.py) | `GraphicThemeTagsError` | failed update graphic theme tags | 500 | 2 |
