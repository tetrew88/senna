# Référence : events et erreurs, `userMonitor`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### userMonitorEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorEvent.py) | `MonitorEvent` | user monitor event |  | 0 |

Attributs ajoutés par `UserMonitorEvent` :

- `targetMonitorUserCount` : monitorUserCount of the target user monitor: number of accounts, seen at the last check (int)
- `targetMonitorConnectedUserCount` : monitorConnectedUserCount of the target user monitor: number of connected users, seen at the last check (int)

### userMonitorAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorAccessEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorAccessEvents/userMonitorAccessEvent.py) | `MonitorAccessEvent`, `UserMonitorEvent` | user monitor access event |  | 0 |
| [`UserMonitorChecksumVerified`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorAccessEvents/userMonitorChecksumVerified.py) | `MonitorChecksumVerified`, `UserMonitorAccessEvent` | user monitor checksum verified |  | 0 |
| [`UserMonitorInspected`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorAccessEvents/userMonitorInspected.py) | `MonitorInspected`, `UserMonitorAccessEvent` | user monitor inspected |  | 0 |

### userMonitorComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorComparisonEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorComparisonEvents/userMonitorComparisonEvent.py) | `MonitorComparisonEvent`, `UserMonitorEvent` | user monitor comparison event |  | 0 |
| [`UserMonitorDiffChecked`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorComparisonEvents/userMonitorDiffChecked.py) | `MonitorDiffChecked`, `UserMonitorComparisonEvent` | user monitor diff checked |  | 0 |
| [`UserMonitorEqualityChecked`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorComparisonEvents/userMonitorEqualityChecked.py) | `MonitorEqualityChecked`, `UserMonitorComparisonEvent` | user monitor equality checked |  | 0 |

### userMonitorLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorLifeCycleEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorLifeCycleEvent.py) | `MonitorLifeCycleEvent`, `UserMonitorEvent` | user monitor life cycle event |  | 0 |
| [`UserMonitorCloned`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorCloned.py) | `MonitorCloned`, `UserMonitorLifeCycleEvent` | user monitor cloned |  | 0 |
| [`UserMonitorCreated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorCreated.py) | `MonitorCreated`, `UserMonitorLifeCycleEvent` | user monitor created |  | 0 |
| [`UserMonitorExpired`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorExpired.py) | `MonitorExpired`, `UserMonitorLifeCycleEvent` | user monitor expired |  | 0 |
| [`UserMonitorInitialized`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorInitialized.py) | `MonitorInitialized`, `UserMonitorLifeCycleEvent` | user monitor initialized |  | 0 |
| [`UserMonitorTimeToLiveUpdated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorTimeToLiveUpdated.py) | `MonitorTimeToLiveUpdated`, `UserMonitorLifeCycleEvent` | user monitor time to live updated |  | 0 |
| [`UserMonitorUpdated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorUpdated.py) | `MonitorUpdated`, `UserMonitorLifeCycleEvent` | user monitor updated |  | 0 |
| [`UserMonitorTimeToLiveResetted`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorLifeCycleEvents/userMonitorTimeToLiveResetted.py) | `MonitorTimeToLiveResetted`, `UserMonitorTimeToLiveUpdated` | user monitor time to live resetted |  | 0 |

### userMonitorMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorMetadataEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorMetadataEvents/userMonitorMetadataEvent.py) | `MonitorMetadataEvent`, `UserMonitorEvent` | user monitor metadata event |  | 0 |
| [`UserMonitorDescriptionUpdated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorMetadataEvents/userMonitorDescriptionUpdated.py) | `MonitorDescriptionUpdated`, `UserMonitorMetadataEvent` | user monitor description updated |  | 0 |
| [`UserMonitorExtraDataUpdated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorMetadataEvents/userMonitorExtraDataUpdated.py) | `MonitorExtraDataUpdated`, `UserMonitorMetadataEvent` | user monitor extra data updated |  | 0 |
| [`UserMonitorIdentityUpdated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorMetadataEvents/userMonitorIdentityUpdated.py) | `MonitorIdentityUpdated`, `UserMonitorMetadataEvent` | user monitor identity updated |  | 0 |
| [`UserMonitorSourceNameUpdated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorMetadataEvents/userMonitorSourceNameUpdated.py) | `MonitorSourceNameUpdated`, `UserMonitorMetadataEvent` | user monitor source name updated |  | 0 |

### userMonitorOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorOperationEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorOperationEvents/userMonitorOperationEvent.py) | `MonitorOperationEvent`, `UserMonitorEvent` | user monitor operation event |  | 0 |
| [`UserMonitorStarted`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorOperationEvents/userMonitorStarted.py) | `MonitorStarted`, `UserMonitorOperationEvent` | user monitor started |  | 0 |
| [`UserMonitorStopped`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorOperationEvents/userMonitorStopped.py) | `MonitorStopped`, `UserMonitorOperationEvent` | user monitor stopped |  | 0 |

### userMonitorSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorSerializationEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorSerializationEvents/userMonitorSerializationEvent.py) | `MonitorSerializationEvent`, `UserMonitorEvent` | user monitor serialization event |  | 0 |
| [`UserMonitorDeserialized`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorSerializationEvents/userMonitorDeserialized.py) | `MonitorDeserialized`, `UserMonitorSerializationEvent` | user monitor deserialized |  | 0 |
| [`UserMonitorSerialized`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorSerializationEvents/userMonitorSerialized.py) | `MonitorSerialized`, `UserMonitorSerializationEvent` | user monitor serialized |  | 0 |

### userMonitorStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorStateEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorStateEvent.py) | `MonitorStateEvent`, `UserMonitorEvent` | user monitor state event |  | 0 |
| [`UserMonitorModificationDenied`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorModificationDenied.py) | `MonitorModificationDenied`, `UserMonitorStateEvent` | user monitor modification denied |  | 2 |
| [`UserMonitorStateChanged`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorStateChanged.py) | `MonitorStateChanged`, `UserMonitorStateEvent` | user monitor state changed |  | 0 |
| [`UserMonitorActivated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorActivated.py) | `MonitorActivated`, `UserMonitorStateChanged` | user monitor activated |  | 0 |
| [`UserMonitorConformityChecked`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorConformityChecked.py) | `MonitorConformityChecked`, `UserMonitorStateChanged` | user monitor conformity checked |  | 0 |
| [`UserMonitorDisabled`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorDisabled.py) | `MonitorDisabled`, `UserMonitorStateChanged` | user monitor disabled |  | 0 |
| [`UserMonitorLocked`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorLocked.py) | `MonitorLocked`, `UserMonitorStateChanged` | user monitor locked |  | 0 |
| [`UserMonitorPriorityChanged`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorPriorityChanged.py) | `MonitorPriorityChanged`, `UserMonitorStateChanged` | user monitor priority changed |  | 0 |
| [`UserMonitorUnlocked`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStateEvents/userMonitorUnlocked.py) | `MonitorUnlocked`, `UserMonitorStateChanged` | user monitor unlocked |  | 0 |

### userMonitorStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorStorageEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStorageEvents/userMonitorStorageEvent.py) | `MonitorStorageEvent`, `UserMonitorEvent` | user monitor storage event |  | 0 |
| [`UserMonitorLoaded`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStorageEvents/userMonitorLoaded.py) | `MonitorLoaded`, `UserMonitorStorageEvent` | user monitor loaded |  | 0 |
| [`UserMonitorRegistered`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStorageEvents/userMonitorRegistered.py) | `MonitorRegistered`, `UserMonitorStorageEvent` | user monitor registered |  | 0 |
| [`UserMonitorSaved`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStorageEvents/userMonitorSaved.py) | `MonitorSaved`, `UserMonitorStorageEvent` | user monitor saved |  | 0 |
| [`UserMonitorUnregistered`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorStorageEvents/userMonitorUnregistered.py) | `MonitorUnregistered`, `UserMonitorStorageEvent` | user monitor unregistered |  | 0 |

### userMonitorTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorTagsEvent`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorTagsEvents/userMonitorTagsEvent.py) | `MonitorTagsEvent`, `UserMonitorEvent` | user monitor tags event |  | 0 |
| [`UserMonitorTagAdded`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorTagsEvents/userMonitorTagAdded.py) | `MonitorTagAdded`, `UserMonitorTagsEvent` | user monitor tag added |  | 0 |
| [`UserMonitorTagRemoved`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorTagsEvents/userMonitorTagRemoved.py) | `MonitorTagRemoved`, `UserMonitorTagsEvent` | user monitor tag removed |  | 0 |
| [`UserMonitorTagsUpdated`](../../../classes/events/monitorEvents/userMonitorEvents/userMonitorTagsEvents/userMonitorTagsUpdated.py) | `MonitorTagsUpdated`, `UserMonitorTagsEvent` | user monitor tags updated |  | 0 |

## Erreurs

### userMonitorErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorError.py) | `UserMonitorEvent`, `MonitorError` | user monitor error |  | 0 |
| [`UserMonitorAttributeNotConform`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorAttributeNotConform.py) | `MonitorAttributeNotConform`, `UserMonitorError` | user monitor attribute not conform | 422 | 2 |
| [`UserMonitorNotConform`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorNotConform.py) | `MonitorNotConform`, `UserMonitorError` | user monitor not conform | 422 | 3 |

### userMonitorAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorAccessError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorAccessErrors/userMonitorAccessError.py) | `MonitorAccessError`, `UserMonitorError` | user monitor access error | 403 | 2 |
| [`FailedCheckUserMonitorChecksum`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorAccessErrors/failedCheckUserMonitorChecksum.py) | `FailedCheckMonitorChecksum`, `UserMonitorAccessError` | failed check user monitor checksum | 500 | 2 |
| [`FailedInspectUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorAccessErrors/failedInspectUserMonitor.py) | `FailedInspectMonitor`, `UserMonitorAccessError` | failed inspect user monitor | 500 | 2 |
| [`InvalidUserMonitorChecksum`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorAccessErrors/invalidUserMonitorChecksum.py) | `InvalidMonitorChecksum`, `UserMonitorAccessError` | invalid user monitor checksum | 422 | 3 |
| [`UserMonitorAccessDenied`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorAccessErrors/userMonitorAccessDenied.py) | `MonitorAccessDenied`, `UserMonitorAccessError` | user monitor access denied | 403 | 3 |

### userMonitorComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorComparisonError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorComparisonErrors/userMonitorComparisonError.py) | `MonitorComparisonError`, `UserMonitorError` | user monitor comparison error | 500 | 2 |
| [`FailedCheckUserMonitorDiff`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorComparisonErrors/failedCheckUserMonitorDiff.py) | `FailedCheckMonitorDiff`, `UserMonitorComparisonError` | failed check user monitor diff | 500 | 2 |
| [`FailedCheckUserMonitorEquality`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorComparisonErrors/failedCheckUserMonitorEquality.py) | `FailedCheckMonitorEquality`, `UserMonitorComparisonError` | failed check user monitor equality | 500 | 2 |
| [`IncompatibleUserMonitorComparison`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorComparisonErrors/incompatibleUserMonitorComparison.py) | `IncompatibleMonitorComparison`, `UserMonitorComparisonError` | incompatible user monitor comparison | 422 | 2 |

### userMonitorLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorLifeCycleError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/userMonitorLifeCycleError.py) | `MonitorLifeCycleError`, `UserMonitorError` | user monitor life cycle error | 500 | 2 |
| [`FailedCloneUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/failedCloneUserMonitor.py) | `FailedCloneMonitor`, `UserMonitorLifeCycleError` | failed clone user monitor | 500 | 2 |
| [`FailedCreateUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/failedCreateUserMonitor.py) | `FailedCreateMonitor`, `UserMonitorLifeCycleError` | failed create user monitor | 500 | 2 |
| [`FailedInitializeUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/failedInitializeUserMonitor.py) | `FailedInitializeMonitor`, `UserMonitorLifeCycleError` | failed initialize user monitor | 500 | 2 |
| [`FailedResetUserMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/failedResetUserMonitorTimeToLive.py) | `FailedResetMonitorTimeToLive`, `UserMonitorLifeCycleError` | failed reset user monitor time to live | 500 | 2 |
| [`FailedUpdateUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/failedUpdateUserMonitor.py) | `FailedUpdateMonitor`, `UserMonitorLifeCycleError` | failed update user monitor | 500 | 2 |
| [`FailedUpdateUserMonitorTimeToLive`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/failedUpdateUserMonitorTimeToLive.py) | `FailedUpdateMonitorTimeToLive`, `UserMonitorLifeCycleError` | failed update user monitor time to live | 500 | 2 |
| [`UserMonitorExpiredError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorLifeCycleErrors/userMonitorExpiredError.py) | `MonitorExpiredError`, `UserMonitorLifeCycleError` | user monitor expired error | 410 | 2 |

### userMonitorMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorMetadataError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorMetadataErrors/userMonitorMetadataError.py) | `MonitorMetadataError`, `UserMonitorError` | user monitor metadata error | 500 | 2 |
| [`FailedUpdateUserMonitorDescription`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorMetadataErrors/failedUpdateUserMonitorDescription.py) | `FailedUpdateMonitorDescription`, `UserMonitorMetadataError` | failed update user monitor description | 500 | 2 |
| [`FailedUpdateUserMonitorExtraData`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorMetadataErrors/failedUpdateUserMonitorExtraData.py) | `FailedUpdateMonitorExtraData`, `UserMonitorMetadataError` | failed update user monitor extra data | 500 | 2 |
| [`FailedUpdateUserMonitorIdentity`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorMetadataErrors/failedUpdateUserMonitorIdentity.py) | `FailedUpdateMonitorIdentity`, `UserMonitorMetadataError` | failed update user monitor identity | 500 | 2 |
| [`FailedUpdateUserMonitorSourceName`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorMetadataErrors/failedUpdateUserMonitorSourceName.py) | `FailedUpdateMonitorSourceName`, `UserMonitorMetadataError` | failed update user monitor source name | 500 | 2 |

### userMonitorOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorOperationError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorOperationErrors/userMonitorOperationError.py) | `MonitorOperationError`, `UserMonitorError` | user monitor operation error |  | 0 |
| [`FailedCheckUsers`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorOperationErrors/failedCheckUsers.py) | `FailedExecuteMonitorCheck`, `UserMonitorOperationError` | failed check users | 500 | 2 |
| [`FailedStartUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorOperationErrors/failedStartUserMonitor.py) | `FailedStartMonitor`, `UserMonitorOperationError` | failed start user monitor | 500 | 2 |
| [`FailedStopUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorOperationErrors/failedStopUserMonitor.py) | `FailedStopMonitor`, `UserMonitorOperationError` | failed stop user monitor | 500 | 2 |

### userMonitorSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorSerializationError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorSerializationErrors/userMonitorSerializationError.py) | `MonitorSerializationError`, `UserMonitorError` | user monitor serialization error | 500 | 2 |
| [`FailedDeserializeUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorSerializationErrors/failedDeserializeUserMonitor.py) | `FailedDeserializeMonitor`, `UserMonitorSerializationError` | failed deserialize user monitor | 422 | 2 |
| [`FailedSerializeUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorSerializationErrors/failedSerializeUserMonitor.py) | `FailedSerializeMonitor`, `UserMonitorSerializationError` | failed serialize user monitor | 500 | 2 |

### userMonitorStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorStateError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/userMonitorStateError.py) | `MonitorStateError`, `UserMonitorError` | user monitor state error |  | 0 |
| [`FailedActivateUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/failedActivateUserMonitor.py) | `FailedActivateMonitor`, `UserMonitorStateError` | failed activate user monitor | 500 | 2 |
| [`FailedChangeUserMonitorPriority`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/failedChangeUserMonitorPriority.py) | `FailedChangeMonitorPriority`, `UserMonitorStateError` | failed change user monitor priority | 500 | 2 |
| [`FailedChangeUserMonitorState`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/failedChangeUserMonitorState.py) | `FailedChangeMonitorState`, `UserMonitorStateError` | failed change user monitor state | 500 | 2 |
| [`FailedCheckUserMonitorConformity`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/failedCheckUserMonitorConformity.py) | `FailedCheckMonitorConformity`, `UserMonitorStateError` | failed check user monitor conformity | 500 | 2 |
| [`FailedDisableUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/failedDisableUserMonitor.py) | `FailedDisableMonitor`, `UserMonitorStateError` | failed disable user monitor | 500 | 2 |
| [`FailedLockUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/failedLockUserMonitor.py) | `FailedLockMonitor`, `UserMonitorStateError` | failed lock user monitor | 500 | 2 |
| [`FailedUnlockUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/failedUnlockUserMonitor.py) | `FailedUnlockMonitor`, `UserMonitorStateError` | failed unlock user monitor | 500 | 2 |
| [`UserMonitorActiveError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/userMonitorActiveError.py) | `MonitorActiveError`, `UserMonitorStateError` | user monitor active error | 409 | 2 |
| [`UserMonitorInactiveError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/userMonitorInactiveError.py) | `MonitorInactiveError`, `UserMonitorStateError` | user monitor inactive error | 409 | 2 |
| [`UserMonitorLockedError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/userMonitorLockedError.py) | `MonitorLockedError`, `UserMonitorStateError` | user monitor locked error | 423 | 2 |
| [`UserMonitorPriorityError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/userMonitorPriorityError.py) | `MonitorPriorityError`, `UserMonitorStateError` | user monitor priority error | 403 | 2 |
| [`UserMonitorReadOnlyError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/userMonitorReadOnlyError.py) | `MonitorReadOnlyError`, `UserMonitorStateError` | user monitor read only error | 403 | 2 |
| [`UserMonitorUnlockedError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStateErrors/userMonitorUnlockedError.py) | `MonitorUnlockedError`, `UserMonitorStateError` | user monitor unlocked error | 409 | 2 |

### userMonitorStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorStorageError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStorageErrors/userMonitorStorageError.py) | `MonitorStorageError`, `UserMonitorError` | user monitor storage error | 500 | 2 |
| [`FailedLoadUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStorageErrors/failedLoadUserMonitor.py) | `FailedLoadMonitor`, `UserMonitorStorageError` | failed load user monitor | 500 | 2 |
| [`FailedRegisterUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStorageErrors/failedRegisterUserMonitor.py) | `FailedRegisterMonitor`, `UserMonitorStorageError` | failed register user monitor | 500 | 2 |
| [`FailedSaveUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStorageErrors/failedSaveUserMonitor.py) | `FailedSaveMonitor`, `UserMonitorStorageError` | failed save user monitor | 500 | 2 |
| [`FailedUnregisterUserMonitor`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorStorageErrors/failedUnregisterUserMonitor.py) | `FailedUnregisterMonitor`, `UserMonitorStorageError` | failed unregister user monitor | 500 | 2 |

### userMonitorTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`UserMonitorTagsError`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorTagsErrors/userMonitorTagsError.py) | `MonitorTagsError`, `UserMonitorError` | user monitor tags error | 500 | 2 |
| [`FailedAddUserMonitorTag`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorTagsErrors/failedAddUserMonitorTag.py) | `FailedAddMonitorTag`, `UserMonitorTagsError` | failed add user monitor tag | 500 | 2 |
| [`FailedRemoveUserMonitorTag`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorTagsErrors/failedRemoveUserMonitorTag.py) | `FailedRemoveMonitorTag`, `UserMonitorTagsError` | failed remove user monitor tag | 500 | 2 |
| [`FailedUpdateUserMonitorTags`](../../../classes/events/errors/monitorErrors/userMonitorErrors/userMonitorTagsErrors/failedUpdateUserMonitorTags.py) | `FailedUpdateMonitorTags`, `UserMonitorTagsError` | failed update user monitor tags | 500 | 2 |
