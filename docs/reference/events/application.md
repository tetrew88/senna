# Référence : events et erreurs, `application`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### applicationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationEvent`](../../../classes/events/applicationEvents/applicationEvent.py) | `ClassEvent` | application event |  | 0 |

Attributs ajoutés par `ApplicationEvent` :

- `targetApplicationName` : applicationName of the target application (str)
- `targetApplicationState` : applicationState of the target application (str: stopped, running, crashed)

### applicationAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationAccessEvent`](../../../classes/events/applicationEvents/applicationAccessEvents/applicationAccessEvent.py) | `ClassAccessEvent`, `ApplicationEvent` | application access event |  | 0 |
| [`ApplicationChecksumVerified`](../../../classes/events/applicationEvents/applicationAccessEvents/applicationChecksumVerified.py) | `ApplicationAccessEvent` | application checksum verified |  | 0 |
| [`ApplicationInspected`](../../../classes/events/applicationEvents/applicationAccessEvents/applicationInspected.py) | `ApplicationAccessEvent` | application inspected |  | 0 |

Attributs ajoutés par `ApplicationChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### applicationComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationComparisonEvent`](../../../classes/events/applicationEvents/applicationComparisonEvents/applicationComparisonEvent.py) | `ClassComparisonEvent`, `ApplicationEvent` | application comparison event |  | 0 |
| [`ApplicationDiffChecked`](../../../classes/events/applicationEvents/applicationComparisonEvents/applicationDiffChecked.py) | `ApplicationComparisonEvent` | application diff checked |  | 0 |
| [`ApplicationEqualityChecked`](../../../classes/events/applicationEvents/applicationComparisonEvents/applicationEqualityChecked.py) | `ApplicationComparisonEvent` | application equality checked |  | 0 |

Attributs ajoutés par `ApplicationDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `ApplicationEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### applicationLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationLifeCycleEvent`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationLifeCycleEvent.py) | `ClassLifeCycleEvent`, `ApplicationEvent` | application life cycle event |  | 0 |
| [`ApplicationCloned`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationCloned.py) | `ApplicationLifeCycleEvent` | application cloned |  | 0 |
| [`ApplicationCreated`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationCreated.py) | `ApplicationLifeCycleEvent` | application created |  | 0 |
| [`ApplicationExpired`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationExpired.py) | `ApplicationLifeCycleEvent` | application expired |  | 0 |
| [`ApplicationInitialized`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationInitialized.py) | `ApplicationLifeCycleEvent` | application initialized |  | 0 |
| [`ApplicationTimeToLiveUpdated`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationTimeToLiveUpdated.py) | `ApplicationLifeCycleEvent` | application time to live updated |  | 0 |
| [`ApplicationUpdated`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationUpdated.py) | `ApplicationLifeCycleEvent` | application updated |  | 0 |
| [`ApplicationTimeToLiveResetted`](../../../classes/events/applicationEvents/applicationLifeCycleEvents/applicationTimeToLiveResetted.py) | `ApplicationTimeToLiveUpdated` | application time to live resetted |  | 0 |

Attributs ajoutés par `ApplicationCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `ApplicationTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### applicationMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMetadataEvent`](../../../classes/events/applicationEvents/applicationMetadataEvents/applicationMetadataEvent.py) | `ClassMetadataEvent`, `ApplicationEvent` | application metadata event |  | 0 |
| [`ApplicationDescriptionUpdated`](../../../classes/events/applicationEvents/applicationMetadataEvents/applicationDescriptionUpdated.py) | `ApplicationMetadataEvent` | application description updated |  | 0 |
| [`ApplicationExtraDataUpdated`](../../../classes/events/applicationEvents/applicationMetadataEvents/applicationExtraDataUpdated.py) | `ApplicationMetadataEvent` | application extra data updated |  | 0 |
| [`ApplicationIdentityUpdated`](../../../classes/events/applicationEvents/applicationMetadataEvents/applicationIdentityUpdated.py) | `ApplicationMetadataEvent` | application identity updated |  | 0 |
| [`ApplicationSourceNameUpdated`](../../../classes/events/applicationEvents/applicationMetadataEvents/applicationSourceNameUpdated.py) | `ApplicationMetadataEvent` | application source name updated |  | 0 |

### applicationOperationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationOperationEvent`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationOperationEvent.py) | `ApplicationEvent` | application operation event |  | 0 |
| [`ApplicationAuthorizationRevoked`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationAuthorizationRevoked.py) | `ApplicationOperationEvent` | application authorization revoked |  | 0 |
| [`ApplicationAuthorized`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationAuthorized.py) | `ApplicationOperationEvent` | application authorized |  | 0 |
| [`ApplicationCrashed`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationCrashed.py) | `ApplicationOperationEvent` | application crashed |  | 0 |
| [`ApplicationDiscovered`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationDiscovered.py) | `ApplicationOperationEvent` | application discovered |  | 0 |
| [`ApplicationFilesChanged`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationFilesChanged.py) | `ApplicationOperationEvent` | application files changed |  | 0 |
| [`ApplicationRemoved`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationRemoved.py) | `ApplicationOperationEvent` | application removed |  | 0 |
| [`ApplicationRestarted`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationRestarted.py) | `ApplicationOperationEvent` | application restarted |  | 0 |
| [`ApplicationStarted`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationStarted.py) | `ApplicationOperationEvent` | application started |  | 0 |
| [`ApplicationStopped`](../../../classes/events/applicationEvents/applicationOperationEvents/applicationStopped.py) | `ApplicationOperationEvent` | application stopped |  | 0 |

Attributs ajoutés par `ApplicationOperationEvent` :

- `applicationAction` : application operation performed (str: start, stop, restart, authorize, revokeAuthorization, search)

Attributs ajoutés par `ApplicationCrashed` :

- `exitCode` : code given by the program of the application when it ended, see processExitCode of applicationProcess (int(0: code unknown))

### applicationSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationSerializationEvent`](../../../classes/events/applicationEvents/applicationSerializationEvents/applicationSerializationEvent.py) | `ClassSerializationEvent`, `ApplicationEvent` | application serialization event |  | 0 |
| [`ApplicationDeserialized`](../../../classes/events/applicationEvents/applicationSerializationEvents/applicationDeserialized.py) | `ApplicationSerializationEvent` | application deserialized |  | 0 |
| [`ApplicationSerialized`](../../../classes/events/applicationEvents/applicationSerializationEvents/applicationSerialized.py) | `ApplicationSerializationEvent` | application serialized |  | 0 |

### applicationStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationStateEvent`](../../../classes/events/applicationEvents/applicationStateEvents/applicationStateEvent.py) | `ClassStateEvent`, `ApplicationEvent` | application state event |  | 0 |
| [`ApplicationModificationDenied`](../../../classes/events/applicationEvents/applicationStateEvents/applicationModificationDenied.py) | `ApplicationStateEvent` | application modification denied |  | 2 |
| [`ApplicationStateChanged`](../../../classes/events/applicationEvents/applicationStateEvents/applicationStateChanged.py) | `ApplicationStateEvent` | application state changed |  | 0 |
| [`ApplicationActivated`](../../../classes/events/applicationEvents/applicationStateEvents/applicationActivated.py) | `ApplicationStateChanged` | application activated |  | 0 |
| [`ApplicationConformityChecked`](../../../classes/events/applicationEvents/applicationStateEvents/applicationConformityChecked.py) | `ApplicationStateChanged` | application conformity checked |  | 0 |
| [`ApplicationDisabled`](../../../classes/events/applicationEvents/applicationStateEvents/applicationDisabled.py) | `ApplicationStateChanged` | application disabled |  | 0 |
| [`ApplicationLocked`](../../../classes/events/applicationEvents/applicationStateEvents/applicationLocked.py) | `ApplicationStateChanged` | application locked |  | 0 |
| [`ApplicationPriorityChanged`](../../../classes/events/applicationEvents/applicationStateEvents/applicationPriorityChanged.py) | `ApplicationStateChanged` | application priority changed |  | 0 |
| [`ApplicationUnlocked`](../../../classes/events/applicationEvents/applicationStateEvents/applicationUnlocked.py) | `ApplicationStateChanged` | application unlocked |  | 0 |

### applicationStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationStorageEvent`](../../../classes/events/applicationEvents/applicationStorageEvents/applicationStorageEvent.py) | `ClassStorageEvent`, `ApplicationEvent` | application storage event |  | 0 |
| [`ApplicationLoaded`](../../../classes/events/applicationEvents/applicationStorageEvents/applicationLoaded.py) | `ApplicationStorageEvent` | application loaded |  | 0 |
| [`ApplicationRegistered`](../../../classes/events/applicationEvents/applicationStorageEvents/applicationRegistered.py) | `ApplicationStorageEvent` | application registered |  | 0 |
| [`ApplicationSaved`](../../../classes/events/applicationEvents/applicationStorageEvents/applicationSaved.py) | `ApplicationStorageEvent` | application saved |  | 0 |
| [`ApplicationUnregistered`](../../../classes/events/applicationEvents/applicationStorageEvents/applicationUnregistered.py) | `ApplicationStorageEvent` | application unregistered |  | 0 |

### applicationTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationTagsEvent`](../../../classes/events/applicationEvents/applicationTagsEvents/applicationTagsEvent.py) | `ClassTagsEvent`, `ApplicationEvent` | application tags event |  | 0 |
| [`ApplicationTagAdded`](../../../classes/events/applicationEvents/applicationTagsEvents/applicationTagAdded.py) | `ApplicationTagsEvent` | application tag added |  | 0 |
| [`ApplicationTagRemoved`](../../../classes/events/applicationEvents/applicationTagsEvents/applicationTagRemoved.py) | `ApplicationTagsEvent` | application tag removed |  | 0 |
| [`ApplicationTagsUpdated`](../../../classes/events/applicationEvents/applicationTagsEvents/applicationTagsUpdated.py) | `ApplicationTagsEvent` | application tags updated |  | 0 |

## Erreurs

### applicationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationError`](../../../classes/events/errors/applicationErrors/applicationError.py) | `ApplicationEvent`, `ClassError` | application error |  | 0 |
| [`ApplicationAttributeNotConform`](../../../classes/events/errors/applicationErrors/applicationAttributeNotConform.py) | `ClassAttributeNotConform`, `ApplicationError` | application attribute not conform | 422 | 2 |
| [`ApplicationNotConform`](../../../classes/events/errors/applicationErrors/applicationNotConform.py) | `ClassNotConform`, `ApplicationError` | application not conform | 422 | 3 |

### applicationAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationAccessError`](../../../classes/events/errors/applicationErrors/applicationAccessErrors/applicationAccessError.py) | `ClassAccessError`, `ApplicationError` | application access error | 403 | 2 |
| [`ApplicationAccessDenied`](../../../classes/events/errors/applicationErrors/applicationAccessErrors/applicationAccessDenied.py) | `ApplicationAccessError` | application access denied | 403 | 3 |
| [`FailedCheckApplicationChecksum`](../../../classes/events/errors/applicationErrors/applicationAccessErrors/failedCheckApplicationChecksum.py) | `ApplicationAccessError` | failed check application checksum | 500 | 2 |
| [`FailedInspectApplication`](../../../classes/events/errors/applicationErrors/applicationAccessErrors/failedInspectApplication.py) | `ApplicationAccessError` | failed inspect application | 500 | 2 |
| [`InvalidApplicationChecksum`](../../../classes/events/errors/applicationErrors/applicationAccessErrors/invalidApplicationChecksum.py) | `ApplicationAccessError` | invalid application checksum | 422 | 3 |

Attributs ajoutés par `InvalidApplicationChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### applicationComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationComparisonError`](../../../classes/events/errors/applicationErrors/applicationComparisonErrors/applicationComparisonError.py) | `ClassComparisonError`, `ApplicationError` | application comparison error | 500 | 2 |
| [`FailedCheckApplicationDiff`](../../../classes/events/errors/applicationErrors/applicationComparisonErrors/failedCheckApplicationDiff.py) | `ApplicationComparisonError` | failed check application diff | 500 | 2 |
| [`FailedCheckApplicationEquality`](../../../classes/events/errors/applicationErrors/applicationComparisonErrors/failedCheckApplicationEquality.py) | `ApplicationComparisonError` | failed check application equality | 500 | 2 |
| [`IncompatibleApplicationComparison`](../../../classes/events/errors/applicationErrors/applicationComparisonErrors/incompatibleApplicationComparison.py) | `ApplicationComparisonError` | incompatible application comparison | 422 | 2 |

### applicationLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationLifeCycleError`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/applicationLifeCycleError.py) | `ClassLifeCycleError`, `ApplicationError` | application life cycle error | 500 | 2 |
| [`ApplicationExpiredError`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/applicationExpiredError.py) | `ApplicationLifeCycleError` | application expired error | 410 | 2 |
| [`FailedCloneApplication`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/failedCloneApplication.py) | `ApplicationLifeCycleError` | failed clone application | 500 | 2 |
| [`FailedCreateApplication`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/failedCreateApplication.py) | `ApplicationLifeCycleError` | failed create application | 500 | 2 |
| [`FailedInitializeApplication`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/failedInitializeApplication.py) | `ApplicationLifeCycleError` | failed initialize application | 500 | 2 |
| [`FailedResetApplicationTimeToLive`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/failedResetApplicationTimeToLive.py) | `ApplicationLifeCycleError` | failed reset application time to live | 500 | 2 |
| [`FailedUpdateApplication`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/failedUpdateApplication.py) | `ApplicationLifeCycleError` | failed update application | 500 | 2 |
| [`FailedUpdateApplicationTimeToLive`](../../../classes/events/errors/applicationErrors/applicationLifeCycleErrors/failedUpdateApplicationTimeToLive.py) | `ApplicationLifeCycleError` | failed update application time to live | 500 | 2 |

### applicationMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationMetadataError`](../../../classes/events/errors/applicationErrors/applicationMetadataErrors/applicationMetadataError.py) | `ClassMetadataError`, `ApplicationError` | application metadata error | 500 | 2 |
| [`FailedUpdateApplicationDescription`](../../../classes/events/errors/applicationErrors/applicationMetadataErrors/failedUpdateApplicationDescription.py) | `ApplicationMetadataError` | failed update application description | 500 | 2 |
| [`FailedUpdateApplicationExtraData`](../../../classes/events/errors/applicationErrors/applicationMetadataErrors/failedUpdateApplicationExtraData.py) | `ApplicationMetadataError` | failed update application extra data | 500 | 2 |
| [`FailedUpdateApplicationIdentity`](../../../classes/events/errors/applicationErrors/applicationMetadataErrors/failedUpdateApplicationIdentity.py) | `ApplicationMetadataError` | failed update application identity | 500 | 2 |
| [`FailedUpdateApplicationSourceName`](../../../classes/events/errors/applicationErrors/applicationMetadataErrors/failedUpdateApplicationSourceName.py) | `ApplicationMetadataError` | failed update application source name | 500 | 2 |

### applicationOperationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationOperationError`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/applicationOperationError.py) | `ApplicationOperationEvent`, `ApplicationError` | application operation error |  | 0 |
| [`ApplicationNotAuthorized`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/applicationNotAuthorized.py) | `ApplicationOperationError` | application not authorized | 403 | 2 |
| [`ApplicationNotFound`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/applicationNotFound.py) | `ApplicationOperationError` | application not found | 404 | 2 |
| [`ApplicationRestartLimitReached`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/applicationRestartLimitReached.py) | `ApplicationOperationError` | application restart limit reached | 500 | 3 |
| [`FailedAuthorizeApplication`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/failedAuthorizeApplication.py) | `ApplicationOperationError` | failed authorize application | 500 | 2 |
| [`FailedRestartApplication`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/failedRestartApplication.py) | `ApplicationOperationError` | failed restart application | 500 | 2 |
| [`FailedStartApplication`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/failedStartApplication.py) | `ApplicationOperationError` | failed start application | 500 | 2 |
| [`FailedStopApplication`](../../../classes/events/errors/applicationErrors/applicationOperationErrors/failedStopApplication.py) | `ApplicationOperationError` | failed stop application | 500 | 2 |

Attributs ajoutés par `ApplicationRestartLimitReached` :

- `restartCount` : number of restarts done during the period (int)
- `restartPeriod` : duration of the period, in seconds (float)

### applicationSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationSerializationError`](../../../classes/events/errors/applicationErrors/applicationSerializationErrors/applicationSerializationError.py) | `ClassSerializationError`, `ApplicationError` | application serialization error | 500 | 2 |
| [`FailedDeserializeApplication`](../../../classes/events/errors/applicationErrors/applicationSerializationErrors/failedDeserializeApplication.py) | `ApplicationSerializationError` | failed deserialize application | 422 | 2 |
| [`FailedSerializeApplication`](../../../classes/events/errors/applicationErrors/applicationSerializationErrors/failedSerializeApplication.py) | `ApplicationSerializationError` | failed serialize application | 500 | 2 |

### applicationStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationStateError`](../../../classes/events/errors/applicationErrors/applicationStateErrors/applicationStateError.py) | `ClassStateError`, `ApplicationError` | application state error |  | 0 |
| [`ApplicationActiveError`](../../../classes/events/errors/applicationErrors/applicationStateErrors/applicationActiveError.py) | `ApplicationStateError` | application active error | 409 | 2 |
| [`ApplicationInactiveError`](../../../classes/events/errors/applicationErrors/applicationStateErrors/applicationInactiveError.py) | `ApplicationStateError` | application inactive error | 409 | 2 |
| [`ApplicationLockedError`](../../../classes/events/errors/applicationErrors/applicationStateErrors/applicationLockedError.py) | `ApplicationStateError` | application locked error | 423 | 2 |
| [`ApplicationPriorityError`](../../../classes/events/errors/applicationErrors/applicationStateErrors/applicationPriorityError.py) | `ApplicationStateError` | application priority error | 403 | 2 |
| [`ApplicationReadOnlyError`](../../../classes/events/errors/applicationErrors/applicationStateErrors/applicationReadOnlyError.py) | `ApplicationStateError` | application read only error | 403 | 2 |
| [`ApplicationUnlockedError`](../../../classes/events/errors/applicationErrors/applicationStateErrors/applicationUnlockedError.py) | `ApplicationStateError` | application unlocked error | 409 | 2 |
| [`FailedActivateApplication`](../../../classes/events/errors/applicationErrors/applicationStateErrors/failedActivateApplication.py) | `ApplicationStateError` | failed activate application | 500 | 2 |
| [`FailedChangeApplicationPriority`](../../../classes/events/errors/applicationErrors/applicationStateErrors/failedChangeApplicationPriority.py) | `ApplicationStateError` | failed change application priority | 500 | 2 |
| [`FailedChangeApplicationState`](../../../classes/events/errors/applicationErrors/applicationStateErrors/failedChangeApplicationState.py) | `ApplicationStateError` | failed change application state | 500 | 2 |
| [`FailedCheckApplicationConformity`](../../../classes/events/errors/applicationErrors/applicationStateErrors/failedCheckApplicationConformity.py) | `ApplicationStateError` | failed check application conformity | 500 | 2 |
| [`FailedDisableApplication`](../../../classes/events/errors/applicationErrors/applicationStateErrors/failedDisableApplication.py) | `ApplicationStateError` | failed disable application | 500 | 2 |
| [`FailedLockApplication`](../../../classes/events/errors/applicationErrors/applicationStateErrors/failedLockApplication.py) | `ApplicationStateError` | failed lock application | 500 | 2 |
| [`FailedUnlockApplication`](../../../classes/events/errors/applicationErrors/applicationStateErrors/failedUnlockApplication.py) | `ApplicationStateError` | failed unlock application | 500 | 2 |

### applicationStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationStorageError`](../../../classes/events/errors/applicationErrors/applicationStorageErrors/applicationStorageError.py) | `ClassStorageError`, `ApplicationError` | application storage error | 500 | 2 |
| [`FailedLoadApplication`](../../../classes/events/errors/applicationErrors/applicationStorageErrors/failedLoadApplication.py) | `ApplicationStorageError` | failed load application | 500 | 2 |
| [`FailedRegisterApplication`](../../../classes/events/errors/applicationErrors/applicationStorageErrors/failedRegisterApplication.py) | `ApplicationStorageError` | failed register application | 500 | 2 |
| [`FailedSaveApplication`](../../../classes/events/errors/applicationErrors/applicationStorageErrors/failedSaveApplication.py) | `ApplicationStorageError` | failed save application | 500 | 2 |
| [`FailedUnregisterApplication`](../../../classes/events/errors/applicationErrors/applicationStorageErrors/failedUnregisterApplication.py) | `ApplicationStorageError` | failed unregister application | 500 | 2 |

### applicationTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`ApplicationTagsError`](../../../classes/events/errors/applicationErrors/applicationTagsErrors/applicationTagsError.py) | `ClassTagsError`, `ApplicationError` | application tags error | 500 | 2 |
| [`FailedAddApplicationTag`](../../../classes/events/errors/applicationErrors/applicationTagsErrors/failedAddApplicationTag.py) | `ApplicationTagsError` | failed add application tag | 500 | 2 |
| [`FailedRemoveApplicationTag`](../../../classes/events/errors/applicationErrors/applicationTagsErrors/failedRemoveApplicationTag.py) | `ApplicationTagsError` | failed remove application tag | 500 | 2 |
| [`FailedUpdateApplicationTags`](../../../classes/events/errors/applicationErrors/applicationTagsErrors/failedUpdateApplicationTags.py) | `ApplicationTagsError` | failed update application tags | 500 | 2 |
