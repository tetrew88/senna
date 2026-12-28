# Référence : events et erreurs, `tool`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### toolEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolEvent`](../../../classes/events/toolEvents/toolEvent.py) | `ClassEvent` | tool event |  | 0 |

Attributs ajoutés par `ToolEvent` :

- `targetToolId` : toolId of the target tool (int)
- `targetToolType` : toolType of the target tool (str)
- `targetToolName` : toolName of the target tool (str)
- `targetToolVersion` : toolVersion of the target tool (str)

### toolAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolAccessEvent`](../../../classes/events/toolEvents/toolAccessEvents/toolAccessEvent.py) | `ClassAccessEvent`, `ToolEvent` | tool access event |  | 0 |
| [`ToolChecksumVerified`](../../../classes/events/toolEvents/toolAccessEvents/toolChecksumVerified.py) | `ToolAccessEvent` | tool checksum verified |  | 0 |
| [`ToolInspected`](../../../classes/events/toolEvents/toolAccessEvents/toolInspected.py) | `ToolAccessEvent` | tool inspected |  | 0 |

Attributs ajoutés par `ToolChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### toolComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolComparisonEvent`](../../../classes/events/toolEvents/toolComparisonEvents/toolComparisonEvent.py) | `ClassComparisonEvent`, `ToolEvent` | tool comparison event |  | 0 |
| [`ToolDiffChecked`](../../../classes/events/toolEvents/toolComparisonEvents/toolDiffChecked.py) | `ToolComparisonEvent` | tool diff checked |  | 0 |
| [`ToolEqualityChecked`](../../../classes/events/toolEvents/toolComparisonEvents/toolEqualityChecked.py) | `ToolComparisonEvent` | tool equality checked |  | 0 |

Attributs ajoutés par `ToolDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ToolEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### toolLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolLifeCycleEvent`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ToolEvent` | tool life cycle event |  | 0 |
| [`ToolCloned`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolCloned.py) | `ToolLifeCycleEvent` | tool cloned |  | 0 |
| [`ToolCreated`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolCreated.py) | `ToolLifeCycleEvent` | tool created |  | 0 |
| [`ToolDeleted`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolDeleted.py) | `ToolLifeCycleEvent` | tool deleted |  | 0 |
| [`ToolExpired`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolExpired.py) | `ToolLifeCycleEvent` | tool expired |  | 0 |
| [`ToolInitialized`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolInitialized.py) | `ToolLifeCycleEvent` | tool initialized |  | 0 |
| [`ToolTimeToLiveUpdated`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolTimeToLiveUpdated.py) | `ToolLifeCycleEvent` | tool time to live updated |  | 0 |
| [`ToolUpdated`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolUpdated.py) | `ToolLifeCycleEvent` | tool updated |  | 0 |
| [`ToolTimeToLiveResetted`](../../../classes/events/toolEvents/toolLifeCycleEvents/toolTimeToLiveResetted.py) | `ToolTimeToLiveUpdated` | tool time to live resetted |  | 0 |

Attributs ajoutés par `ToolCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ToolTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### toolMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolMetadataEvent`](../../../classes/events/toolEvents/toolMetadataEvents/toolMetadataEvent.py) | `ClassMetadataEvent`, `ToolEvent` | tool metadata event |  | 0 |
| [`ToolConfigUpdated`](../../../classes/events/toolEvents/toolMetadataEvents/toolConfigUpdated.py) | `ToolMetadataEvent` | tool config updated |  | 0 |
| [`ToolDescriptionUpdated`](../../../classes/events/toolEvents/toolMetadataEvents/toolDescriptionUpdated.py) | `ToolMetadataEvent` | tool description updated |  | 0 |
| [`ToolExtraDataUpdated`](../../../classes/events/toolEvents/toolMetadataEvents/toolExtraDataUpdated.py) | `ToolMetadataEvent` | tool extra data updated |  | 0 |
| [`ToolIdentityUpdated`](../../../classes/events/toolEvents/toolMetadataEvents/toolIdentityUpdated.py) | `ToolMetadataEvent` | tool identity updated |  | 0 |
| [`ToolSourceNameUpdated`](../../../classes/events/toolEvents/toolMetadataEvents/toolSourceNameUpdated.py) | `ToolMetadataEvent` | tool source name updated |  | 0 |

### toolSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolSerializationEvent`](../../../classes/events/toolEvents/toolSerializationEvents/toolSerializationEvent.py) | `ClassSerializationEvent`, `ToolEvent` | tool serialization event |  | 0 |
| [`ToolDeserialized`](../../../classes/events/toolEvents/toolSerializationEvents/toolDeserialized.py) | `ToolSerializationEvent` | tool deserialized |  | 0 |
| [`ToolSerialized`](../../../classes/events/toolEvents/toolSerializationEvents/toolSerialized.py) | `ToolSerializationEvent` | tool serialized |  | 0 |

### toolStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolStateEvent`](../../../classes/events/toolEvents/toolStateEvents/toolStateEvent.py) | `ClassStateEvent`, `ToolEvent` | tool state event |  | 0 |
| [`ToolModificationDenied`](../../../classes/events/toolEvents/toolStateEvents/toolModificationDenied.py) | `ToolStateEvent` | tool modification denied |  | 2 |
| [`ToolStateChanged`](../../../classes/events/toolEvents/toolStateEvents/toolStateChanged.py) | `ToolStateEvent` | tool state changed |  | 0 |
| [`ToolActivated`](../../../classes/events/toolEvents/toolStateEvents/toolActivated.py) | `ToolStateChanged` | tool activated |  | 0 |
| [`ToolConformityChecked`](../../../classes/events/toolEvents/toolStateEvents/toolConformityChecked.py) | `ToolStateChanged` | tool conformity checked |  | 0 |
| [`ToolDisabled`](../../../classes/events/toolEvents/toolStateEvents/toolDisabled.py) | `ToolStateChanged` | tool disabled |  | 0 |
| [`ToolLocked`](../../../classes/events/toolEvents/toolStateEvents/toolLocked.py) | `ToolStateChanged` | tool locked |  | 0 |
| [`ToolPriorityChanged`](../../../classes/events/toolEvents/toolStateEvents/toolPriorityChanged.py) | `ToolStateChanged` | tool priority changed |  | 0 |
| [`ToolUnlocked`](../../../classes/events/toolEvents/toolStateEvents/toolUnlocked.py) | `ToolStateChanged` | tool unlocked |  | 0 |

### toolStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolStorageEvent`](../../../classes/events/toolEvents/toolStorageEvents/toolStorageEvent.py) | `ClassStorageEvent`, `ToolEvent` | tool storage event |  | 0 |
| [`ToolLoaded`](../../../classes/events/toolEvents/toolStorageEvents/toolLoaded.py) | `ToolStorageEvent` | tool loaded |  | 0 |
| [`ToolRegistered`](../../../classes/events/toolEvents/toolStorageEvents/toolRegistered.py) | `ToolStorageEvent` | tool registered |  | 0 |
| [`ToolSaved`](../../../classes/events/toolEvents/toolStorageEvents/toolSaved.py) | `ToolStorageEvent` | tool saved |  | 0 |
| [`ToolUnregistered`](../../../classes/events/toolEvents/toolStorageEvents/toolUnregistered.py) | `ToolStorageEvent` | tool unregistered |  | 0 |

### toolTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolTagsEvent`](../../../classes/events/toolEvents/toolTagsEvents/toolTagsEvent.py) | `ClassTagsEvent`, `ToolEvent` | tool tags event |  | 0 |
| [`ToolTagAdded`](../../../classes/events/toolEvents/toolTagsEvents/toolTagAdded.py) | `ToolTagsEvent` | tool tag added |  | 0 |
| [`ToolTagRemoved`](../../../classes/events/toolEvents/toolTagsEvents/toolTagRemoved.py) | `ToolTagsEvent` | tool tag removed |  | 0 |
| [`ToolTagsUpdated`](../../../classes/events/toolEvents/toolTagsEvents/toolTagsUpdated.py) | `ToolTagsEvent` | tool tags updated |  | 0 |

## Erreurs

### toolErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolError`](../../../classes/events/errors/toolErrors/toolError.py) | `ToolEvent`, `ClassError` | tool error |  | 0 |
| [`ToolAttributeNotConform`](../../../classes/events/errors/toolErrors/toolAttributeNotConform.py) | `ClassAttributeNotConform`, `ToolError` | tool attribute not conform | 422 | 2 |
| [`ToolNotConform`](../../../classes/events/errors/toolErrors/toolNotConform.py) | `ClassNotConform`, `ToolError` | tool not conform | 422 | 3 |

### toolAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolAccessError`](../../../classes/events/errors/toolErrors/toolAccessErrors/toolAccessError.py) | `ClassAccessError`, `ToolError` | tool access error | 403 | 2 |
| [`FailedCheckToolChecksum`](../../../classes/events/errors/toolErrors/toolAccessErrors/failedCheckToolChecksum.py) | `ToolAccessError` | failed check tool checksum | 500 | 2 |
| [`FailedInspectTool`](../../../classes/events/errors/toolErrors/toolAccessErrors/failedInspectTool.py) | `ToolAccessError` | failed inspect tool | 500 | 2 |
| [`InvalidToolChecksum`](../../../classes/events/errors/toolErrors/toolAccessErrors/invalidToolChecksum.py) | `ToolAccessError` | invalid tool checksum | 422 | 3 |
| [`ToolAccessDenied`](../../../classes/events/errors/toolErrors/toolAccessErrors/toolAccessDenied.py) | `ToolAccessError` | tool access denied | 403 | 3 |

Attributs ajoutés par `InvalidToolChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### toolComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolComparisonError`](../../../classes/events/errors/toolErrors/toolComparisonErrors/toolComparisonError.py) | `ClassComparisonError`, `ToolError` | tool comparison error | 500 | 2 |
| [`FailedCheckToolDiff`](../../../classes/events/errors/toolErrors/toolComparisonErrors/failedCheckToolDiff.py) | `ToolComparisonError` | failed check tool diff | 500 | 2 |
| [`FailedCheckToolEquality`](../../../classes/events/errors/toolErrors/toolComparisonErrors/failedCheckToolEquality.py) | `ToolComparisonError` | failed check tool equality | 500 | 2 |
| [`IncompatibleToolComparison`](../../../classes/events/errors/toolErrors/toolComparisonErrors/incompatibleToolComparison.py) | `ToolComparisonError` | incompatible tool comparison | 422 | 2 |

### toolLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolLifeCycleError`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/toolLifeCycleError.py) | `ClassLifeCycleError`, `ToolError` | tool life cycle error | 500 | 2 |
| [`FailedCloneTool`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/failedCloneTool.py) | `ToolLifeCycleError` | failed clone tool | 500 | 2 |
| [`FailedCreateTool`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/failedCreateTool.py) | `ToolLifeCycleError` | failed create tool | 500 | 2 |
| [`FailedDeleteTool`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/failedDeleteTool.py) | `ToolLifeCycleError` | failed delete tool | 500 | 2 |
| [`FailedInitializeTool`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/failedInitializeTool.py) | `ToolLifeCycleError` | failed initialize tool | 500 | 2 |
| [`FailedResetToolTimeToLive`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/failedResetToolTimeToLive.py) | `ToolLifeCycleError` | failed reset tool time to live | 500 | 2 |
| [`FailedUpdateTool`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/failedUpdateTool.py) | `ToolLifeCycleError` | failed update tool | 500 | 2 |
| [`FailedUpdateToolTimeToLive`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/failedUpdateToolTimeToLive.py) | `ToolLifeCycleError` | failed update tool time to live | 500 | 2 |
| [`ToolExpiredError`](../../../classes/events/errors/toolErrors/toolLifeCycleErrors/toolExpiredError.py) | `ToolLifeCycleError` | tool expired error | 410 | 2 |

### toolMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolMetadataError`](../../../classes/events/errors/toolErrors/toolMetadataErrors/toolMetadataError.py) | `ClassMetadataError`, `ToolError` | tool metadata error | 500 | 2 |
| [`FailedUpdateToolConfig`](../../../classes/events/errors/toolErrors/toolMetadataErrors/failedUpdateToolConfig.py) | `ToolMetadataError` | failed update tool config | 500 | 2 |
| [`FailedUpdateToolDescription`](../../../classes/events/errors/toolErrors/toolMetadataErrors/failedUpdateToolDescription.py) | `ToolMetadataError` | failed update tool description | 500 | 2 |
| [`FailedUpdateToolExtraData`](../../../classes/events/errors/toolErrors/toolMetadataErrors/failedUpdateToolExtraData.py) | `ToolMetadataError` | failed update tool extra data | 500 | 2 |
| [`FailedUpdateToolIdentity`](../../../classes/events/errors/toolErrors/toolMetadataErrors/failedUpdateToolIdentity.py) | `ToolMetadataError` | failed update tool identity | 500 | 2 |
| [`FailedUpdateToolSourceName`](../../../classes/events/errors/toolErrors/toolMetadataErrors/failedUpdateToolSourceName.py) | `ToolMetadataError` | failed update tool source name | 500 | 2 |

### toolSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolSerializationError`](../../../classes/events/errors/toolErrors/toolSerializationErrors/toolSerializationError.py) | `ClassSerializationError`, `ToolError` | tool serialization error | 500 | 2 |
| [`FailedDeserializeTool`](../../../classes/events/errors/toolErrors/toolSerializationErrors/failedDeserializeTool.py) | `ToolSerializationError` | failed deserialize tool | 422 | 2 |
| [`FailedSerializeTool`](../../../classes/events/errors/toolErrors/toolSerializationErrors/failedSerializeTool.py) | `ToolSerializationError` | failed serialize tool | 500 | 2 |

### toolStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolStateError`](../../../classes/events/errors/toolErrors/toolStateErrors/toolStateError.py) | `ClassStateError`, `ToolError` | tool state error |  | 0 |
| [`FailedActivateTool`](../../../classes/events/errors/toolErrors/toolStateErrors/failedActivateTool.py) | `ToolStateError` | failed activate tool | 500 | 2 |
| [`FailedChangeToolPriority`](../../../classes/events/errors/toolErrors/toolStateErrors/failedChangeToolPriority.py) | `ToolStateError` | failed change tool priority | 500 | 2 |
| [`FailedChangeToolState`](../../../classes/events/errors/toolErrors/toolStateErrors/failedChangeToolState.py) | `ToolStateError` | failed change tool state | 500 | 2 |
| [`FailedCheckToolConformity`](../../../classes/events/errors/toolErrors/toolStateErrors/failedCheckToolConformity.py) | `ToolStateError` | failed check tool conformity | 500 | 2 |
| [`FailedDisableTool`](../../../classes/events/errors/toolErrors/toolStateErrors/failedDisableTool.py) | `ToolStateError` | failed disable tool | 500 | 2 |
| [`FailedLockTool`](../../../classes/events/errors/toolErrors/toolStateErrors/failedLockTool.py) | `ToolStateError` | failed lock tool | 500 | 2 |
| [`FailedUnlockTool`](../../../classes/events/errors/toolErrors/toolStateErrors/failedUnlockTool.py) | `ToolStateError` | failed unlock tool | 500 | 2 |
| [`ToolActiveError`](../../../classes/events/errors/toolErrors/toolStateErrors/toolActiveError.py) | `ToolStateError` | tool active error | 409 | 2 |
| [`ToolInactiveError`](../../../classes/events/errors/toolErrors/toolStateErrors/toolInactiveError.py) | `ToolStateError` | tool inactive error | 409 | 2 |
| [`ToolLockedError`](../../../classes/events/errors/toolErrors/toolStateErrors/toolLockedError.py) | `ToolStateError` | tool locked error | 423 | 2 |
| [`ToolPriorityError`](../../../classes/events/errors/toolErrors/toolStateErrors/toolPriorityError.py) | `ToolStateError` | tool priority error | 403 | 2 |
| [`ToolReadOnlyError`](../../../classes/events/errors/toolErrors/toolStateErrors/toolReadOnlyError.py) | `ToolStateError` | tool read only error | 403 | 2 |
| [`ToolUnlockedError`](../../../classes/events/errors/toolErrors/toolStateErrors/toolUnlockedError.py) | `ToolStateError` | tool unlocked error | 409 | 2 |

### toolStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolStorageError`](../../../classes/events/errors/toolErrors/toolStorageErrors/toolStorageError.py) | `ClassStorageError`, `ToolError` | tool storage error | 500 | 2 |
| [`FailedLoadTool`](../../../classes/events/errors/toolErrors/toolStorageErrors/failedLoadTool.py) | `ToolStorageError` | failed load tool | 500 | 2 |
| [`FailedRegisterTool`](../../../classes/events/errors/toolErrors/toolStorageErrors/failedRegisterTool.py) | `ToolStorageError` | failed register tool | 500 | 2 |
| [`FailedSaveTool`](../../../classes/events/errors/toolErrors/toolStorageErrors/failedSaveTool.py) | `ToolStorageError` | failed save tool | 500 | 2 |
| [`FailedUnregisterTool`](../../../classes/events/errors/toolErrors/toolStorageErrors/failedUnregisterTool.py) | `ToolStorageError` | failed unregister tool | 500 | 2 |

### toolTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ToolTagsError`](../../../classes/events/errors/toolErrors/toolTagsErrors/toolTagsError.py) | `ClassTagsError`, `ToolError` | tool tags error | 500 | 2 |
| [`FailedAddToolTag`](../../../classes/events/errors/toolErrors/toolTagsErrors/failedAddToolTag.py) | `ToolTagsError` | failed add tool tag | 500 | 2 |
| [`FailedRemoveToolTag`](../../../classes/events/errors/toolErrors/toolTagsErrors/failedRemoveToolTag.py) | `ToolTagsError` | failed remove tool tag | 500 | 2 |
| [`FailedUpdateToolTags`](../../../classes/events/errors/toolErrors/toolTagsErrors/failedUpdateToolTags.py) | `ToolTagsError` | failed update tool tags | 500 | 2 |
