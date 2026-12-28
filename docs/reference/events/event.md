# Référence : events et erreurs, `event`

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)

## Events

### eventEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventEvent`](../../../classes/events/eventEvents/eventEvent.py) | `ClassEvent` | event event |  | 0 |

Attributs ajoutés par `EventEvent` :

- `targetEventId` : eventId of the target event (int)
- `targetEventType` : eventType of the target event (str)
- `targetEventName` : event label of the target event (str)
- `targetEventCode` : eventCode of the target event (int)

### eventAccessEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventAccessEvent`](../../../classes/events/eventEvents/eventAccessEvents/eventAccessEvent.py) | `ClassAccessEvent`, `EventEvent` | event access event |  | 0 |
| [`EventChecksumVerified`](../../../classes/events/eventEvents/eventAccessEvents/eventChecksumVerified.py) | `EventAccessEvent` | event checksum verified |  | 0 |
| [`EventInspected`](../../../classes/events/eventEvents/eventAccessEvents/eventInspected.py) | `EventAccessEvent` | event inspected |  | 0 |

Attributs ajoutés par `EventChecksumVerified` :

- `isValid` : allow to know if the checksum verification succeeded (bool)

### eventComparisonEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventComparisonEvent`](../../../classes/events/eventEvents/eventComparisonEvents/eventComparisonEvent.py) | `ClassComparisonEvent`, `EventEvent` | event comparison event |  | 0 |
| [`EventDiffChecked`](../../../classes/events/eventEvents/eventComparisonEvents/eventDiffChecked.py) | `EventComparisonEvent` | event diff checked |  | 0 |
| [`EventEqualityChecked`](../../../classes/events/eventEvents/eventComparisonEvents/eventEqualityChecked.py) | `EventComparisonEvent` | event equality checked |  | 0 |

Attributs ajoutés par `EventDiffChecked` :

- `differences` : dictionary of detected differences between both instances (dict)
- `isEqual` : allow to know if both instances were equal (bool)

Attributs ajoutés par `EventEqualityChecked` :

- `isEqual` : allow to know if both instances were equal (bool)

### eventLifeCycleEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventLifeCycleEvent`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventLifeCycleEvent.py) | `ClassLifeCycleEvent`, `EventEvent` | event life cycle event |  | 0 |
| [`EventCloned`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventCloned.py) | `EventLifeCycleEvent` | event cloned |  | 0 |
| [`EventCreated`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventCreated.py) | `EventLifeCycleEvent` | event created |  | 0 |
| [`EventDeleted`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventDeleted.py) | `EventLifeCycleEvent` | event deleted |  | 0 |
| [`EventExpired`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventExpired.py) | `EventLifeCycleEvent` | event expired |  | 0 |
| [`EventInitialized`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventInitialized.py) | `EventLifeCycleEvent` | event initialized |  | 0 |
| [`EventTimeToLiveUpdated`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventTimeToLiveUpdated.py) | `EventLifeCycleEvent` | event time to live updated |  | 0 |
| [`EventUpdated`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventUpdated.py) | `EventLifeCycleEvent` | event updated |  | 0 |
| [`EventTimeToLiveResetted`](../../../classes/events/eventEvents/eventLifeCycleEvents/eventTimeToLiveResetted.py) | `EventTimeToLiveUpdated` | event time to live resetted |  | 0 |

Attributs ajoutés par `EventCloned` :

- `cloneId` : id of the newly created clone instance (int)
- `cloneUuid` : uuid of the newly created clone instance (str)

Attributs ajoutés par `EventTimeToLiveUpdated` :

- `oldTimeToLive` : previous timeToLive value of the target instance (int)
- `newTimeToLive` : new timeToLive value of the target instance (int)

### eventMetadataEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMetadataEvent`](../../../classes/events/eventEvents/eventMetadataEvents/eventMetadataEvent.py) | `ClassMetadataEvent`, `EventEvent` | event metadata event |  | 0 |
| [`EventDescriptionUpdated`](../../../classes/events/eventEvents/eventMetadataEvents/eventDescriptionUpdated.py) | `EventMetadataEvent` | event description updated |  | 0 |
| [`EventExtraDataUpdated`](../../../classes/events/eventEvents/eventMetadataEvents/eventExtraDataUpdated.py) | `EventMetadataEvent` | event extra data updated |  | 0 |
| [`EventIdentityUpdated`](../../../classes/events/eventEvents/eventMetadataEvents/eventIdentityUpdated.py) | `EventMetadataEvent` | event identity updated |  | 0 |
| [`EventSourceNameUpdated`](../../../classes/events/eventEvents/eventMetadataEvents/eventSourceNameUpdated.py) | `EventMetadataEvent` | event source name updated |  | 0 |

### eventRoutingEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventRoutingEvent`](../../../classes/events/eventEvents/eventRoutingEvents/eventRoutingEvent.py) | `EventEvent` | event routing event |  | 0 |
| [`EventDispatched`](../../../classes/events/eventEvents/eventRoutingEvents/eventDispatched.py) | `EventRoutingEvent` | event dispatched |  | 0 |
| [`EventFiltered`](../../../classes/events/eventEvents/eventRoutingEvents/eventFiltered.py) | `EventRoutingEvent` | event filtered |  | 0 |
| [`EventIgnored`](../../../classes/events/eventEvents/eventRoutingEvents/eventIgnored.py) | `EventRoutingEvent` | event ignored |  | 0 |
| [`EventRouted`](../../../classes/events/eventEvents/eventRoutingEvents/eventRouted.py) | `EventRoutingEvent` | event routed |  | 0 |

Attributs ajoutés par `EventRoutingEvent` :

- `busName` : name of the bus who carries the event (str)
- `handlerName` : name of the handler concerned by the routing (str)
- `routingAction` : routing operation performed (str: dispatch, route, filter, ignore, handle)
- `routingReason` : reason of the routing decision (str)

### eventSerializationEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventSerializationEvent`](../../../classes/events/eventEvents/eventSerializationEvents/eventSerializationEvent.py) | `ClassSerializationEvent`, `EventEvent` | event serialization event |  | 0 |
| [`EventDeserialized`](../../../classes/events/eventEvents/eventSerializationEvents/eventDeserialized.py) | `EventSerializationEvent` | event deserialized |  | 0 |
| [`EventSerialized`](../../../classes/events/eventEvents/eventSerializationEvents/eventSerialized.py) | `EventSerializationEvent` | event serialized |  | 0 |

### eventStateEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventStateEvent`](../../../classes/events/eventEvents/eventStateEvents/eventStateEvent.py) | `ClassStateEvent`, `EventEvent` | event state event |  | 0 |
| [`EventModificationDenied`](../../../classes/events/eventEvents/eventStateEvents/eventModificationDenied.py) | `EventStateEvent` | event modification denied |  | 2 |
| [`EventStateChanged`](../../../classes/events/eventEvents/eventStateEvents/eventStateChanged.py) | `EventStateEvent` | event state changed |  | 0 |
| [`EventActivated`](../../../classes/events/eventEvents/eventStateEvents/eventActivated.py) | `EventStateChanged` | event activated |  | 0 |
| [`EventConformityChecked`](../../../classes/events/eventEvents/eventStateEvents/eventConformityChecked.py) | `EventStateChanged` | event conformity checked |  | 0 |
| [`EventDisabled`](../../../classes/events/eventEvents/eventStateEvents/eventDisabled.py) | `EventStateChanged` | event disabled |  | 0 |
| [`EventLocked`](../../../classes/events/eventEvents/eventStateEvents/eventLocked.py) | `EventStateChanged` | event locked |  | 0 |
| [`EventPriorityChanged`](../../../classes/events/eventEvents/eventStateEvents/eventPriorityChanged.py) | `EventStateChanged` | event priority changed |  | 0 |
| [`EventTreated`](../../../classes/events/eventEvents/eventStateEvents/eventTreated.py) | `EventStateChanged` | event treated |  | 0 |
| [`EventUnlocked`](../../../classes/events/eventEvents/eventStateEvents/eventUnlocked.py) | `EventStateChanged` | event unlocked |  | 0 |
| [`EventUntreated`](../../../classes/events/eventEvents/eventStateEvents/eventUntreated.py) | `EventStateChanged` | event untreated |  | 0 |

### eventStorageEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventStorageEvent`](../../../classes/events/eventEvents/eventStorageEvents/eventStorageEvent.py) | `ClassStorageEvent`, `EventEvent` | event storage event |  | 0 |
| [`EventLoaded`](../../../classes/events/eventEvents/eventStorageEvents/eventLoaded.py) | `EventStorageEvent` | event loaded |  | 0 |
| [`EventRegistered`](../../../classes/events/eventEvents/eventStorageEvents/eventRegistered.py) | `EventStorageEvent` | event registered |  | 0 |
| [`EventSaved`](../../../classes/events/eventEvents/eventStorageEvents/eventSaved.py) | `EventStorageEvent` | event saved |  | 0 |
| [`EventUnregistered`](../../../classes/events/eventEvents/eventStorageEvents/eventUnregistered.py) | `EventStorageEvent` | event unregistered |  | 0 |

### eventTagsEvents

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventTagsEvent`](../../../classes/events/eventEvents/eventTagsEvents/eventTagsEvent.py) | `ClassTagsEvent`, `EventEvent` | event tags event |  | 0 |
| [`EventTagAdded`](../../../classes/events/eventEvents/eventTagsEvents/eventTagAdded.py) | `EventTagsEvent` | event tag added |  | 0 |
| [`EventTagRemoved`](../../../classes/events/eventEvents/eventTagsEvents/eventTagRemoved.py) | `EventTagsEvent` | event tag removed |  | 0 |
| [`EventTagsUpdated`](../../../classes/events/eventEvents/eventTagsEvents/eventTagsUpdated.py) | `EventTagsEvent` | event tags updated |  | 0 |

## Erreurs

### eventErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventError`](../../../classes/events/errors/eventErrors/eventError.py) | `EventEvent`, `ClassError` | event error |  | 0 |
| [`EventAttributeNotConform`](../../../classes/events/errors/eventErrors/eventAttributeNotConform.py) | `ClassAttributeNotConform`, `EventError` | event attribute not conform | 422 | 2 |
| [`EventNotConform`](../../../classes/events/errors/eventErrors/eventNotConform.py) | `ClassNotConform`, `EventError` | event not conform | 422 | 3 |

### eventAccessErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventAccessError`](../../../classes/events/errors/eventErrors/eventAccessErrors/eventAccessError.py) | `ClassAccessError`, `EventError` | event access error | 403 | 2 |
| [`EventAccessDenied`](../../../classes/events/errors/eventErrors/eventAccessErrors/eventAccessDenied.py) | `EventAccessError` | event access denied | 403 | 3 |
| [`FailedCheckEventChecksum`](../../../classes/events/errors/eventErrors/eventAccessErrors/failedCheckEventChecksum.py) | `EventAccessError` | failed check event checksum | 500 | 2 |
| [`FailedInspectEvent`](../../../classes/events/errors/eventErrors/eventAccessErrors/failedInspectEvent.py) | `EventAccessError` | failed inspect event | 500 | 2 |
| [`InvalidEventChecksum`](../../../classes/events/errors/eventErrors/eventAccessErrors/invalidEventChecksum.py) | `EventAccessError` | invalid event checksum | 422 | 3 |

Attributs ajoutés par `InvalidEventChecksum` :

- `expectedChecksum` : expected SHA-256 checksum value (str)
- `actualChecksum` : actual computed SHA-256 checksum value of the target instance (str)

### eventComparisonErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventComparisonError`](../../../classes/events/errors/eventErrors/eventComparisonErrors/eventComparisonError.py) | `ClassComparisonError`, `EventError` | event comparison error | 500 | 2 |
| [`FailedCheckEventDiff`](../../../classes/events/errors/eventErrors/eventComparisonErrors/failedCheckEventDiff.py) | `EventComparisonError` | failed check event diff | 500 | 2 |
| [`FailedCheckEventEquality`](../../../classes/events/errors/eventErrors/eventComparisonErrors/failedCheckEventEquality.py) | `EventComparisonError` | failed check event equality | 500 | 2 |
| [`IncompatibleEventComparison`](../../../classes/events/errors/eventErrors/eventComparisonErrors/incompatibleEventComparison.py) | `EventComparisonError` | incompatible event comparison | 422 | 2 |

### eventLifeCycleErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventLifeCycleError`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/eventLifeCycleError.py) | `ClassLifeCycleError`, `EventError` | event life cycle error | 500 | 2 |
| [`EventExpiredError`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/eventExpiredError.py) | `EventLifeCycleError` | event expired error | 410 | 2 |
| [`FailedCloneEvent`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/failedCloneEvent.py) | `EventLifeCycleError` | failed clone event | 500 | 2 |
| [`FailedCreateEvent`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/failedCreateEvent.py) | `EventLifeCycleError` | failed create event | 500 | 2 |
| [`FailedDeleteEvent`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/failedDeleteEvent.py) | `EventLifeCycleError` | failed delete event | 500 | 2 |
| [`FailedInitializeEvent`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/failedInitializeEvent.py) | `EventLifeCycleError` | failed initialize event | 500 | 2 |
| [`FailedResetEventTimeToLive`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/failedResetEventTimeToLive.py) | `EventLifeCycleError` | failed reset event time to live | 500 | 2 |
| [`FailedUpdateEvent`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/failedUpdateEvent.py) | `EventLifeCycleError` | failed update event | 500 | 2 |
| [`FailedUpdateEventTimeToLive`](../../../classes/events/errors/eventErrors/eventLifeCycleErrors/failedUpdateEventTimeToLive.py) | `EventLifeCycleError` | failed update event time to live | 500 | 2 |

### eventMetadataErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventMetadataError`](../../../classes/events/errors/eventErrors/eventMetadataErrors/eventMetadataError.py) | `ClassMetadataError`, `EventError` | event metadata error | 500 | 2 |
| [`FailedUpdateEventDescription`](../../../classes/events/errors/eventErrors/eventMetadataErrors/failedUpdateEventDescription.py) | `EventMetadataError` | failed update event description | 500 | 2 |
| [`FailedUpdateEventExtraData`](../../../classes/events/errors/eventErrors/eventMetadataErrors/failedUpdateEventExtraData.py) | `EventMetadataError` | failed update event extra data | 500 | 2 |
| [`FailedUpdateEventIdentity`](../../../classes/events/errors/eventErrors/eventMetadataErrors/failedUpdateEventIdentity.py) | `EventMetadataError` | failed update event identity | 500 | 2 |
| [`FailedUpdateEventSourceName`](../../../classes/events/errors/eventErrors/eventMetadataErrors/failedUpdateEventSourceName.py) | `EventMetadataError` | failed update event source name | 500 | 2 |

### eventRoutingErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventRoutingError`](../../../classes/events/errors/eventErrors/eventRoutingErrors/eventRoutingError.py) | `EventRoutingEvent`, `EventError` | event routing error | 500 | 2 |
| [`EventHandlerFailed`](../../../classes/events/errors/eventErrors/eventRoutingErrors/eventHandlerFailed.py) | `EventRoutingError` | event handler failed | 500 | 2 |
| [`EventRouteNotFound`](../../../classes/events/errors/eventErrors/eventRoutingErrors/eventRouteNotFound.py) | `EventRoutingError` | event route not found | 404 | 2 |
| [`FailedDispatchEvent`](../../../classes/events/errors/eventErrors/eventRoutingErrors/failedDispatchEvent.py) | `EventRoutingError` | failed dispatch event | 500 | 2 |
| [`FailedRouteEvent`](../../../classes/events/errors/eventErrors/eventRoutingErrors/failedRouteEvent.py) | `EventRoutingError` | failed route event | 500 | 2 |

### eventSerializationErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventSerializationError`](../../../classes/events/errors/eventErrors/eventSerializationErrors/eventSerializationError.py) | `ClassSerializationError`, `EventError` | event serialization error | 500 | 2 |
| [`FailedDeserializeEvent`](../../../classes/events/errors/eventErrors/eventSerializationErrors/failedDeserializeEvent.py) | `EventSerializationError` | failed deserialize event | 422 | 2 |
| [`FailedSerializeEvent`](../../../classes/events/errors/eventErrors/eventSerializationErrors/failedSerializeEvent.py) | `EventSerializationError` | failed serialize event | 500 | 2 |

### eventStateErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventStateError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventStateError.py) | `ClassStateError`, `EventError` | event state error |  | 0 |
| [`EventActiveError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventActiveError.py) | `EventStateError` | event active error | 409 | 2 |
| [`EventInactiveError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventInactiveError.py) | `EventStateError` | event inactive error | 409 | 2 |
| [`EventLockedError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventLockedError.py) | `EventStateError` | event locked error | 423 | 2 |
| [`EventPriorityError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventPriorityError.py) | `EventStateError` | event priority error | 403 | 2 |
| [`EventReadOnlyError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventReadOnlyError.py) | `EventStateError` | event read only error | 403 | 2 |
| [`EventTreatedError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventTreatedError.py) | `EventStateError` | event treated error | 409 | 2 |
| [`EventUnlockedError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventUnlockedError.py) | `EventStateError` | event unlocked error | 409 | 2 |
| [`EventUntreatedError`](../../../classes/events/errors/eventErrors/eventStateErrors/eventUntreatedError.py) | `EventStateError` | event untreated error | 409 | 2 |
| [`FailedActivateEvent`](../../../classes/events/errors/eventErrors/eventStateErrors/failedActivateEvent.py) | `EventStateError` | failed activate event | 500 | 2 |
| [`FailedChangeEventPriority`](../../../classes/events/errors/eventErrors/eventStateErrors/failedChangeEventPriority.py) | `EventStateError` | failed change event priority | 500 | 2 |
| [`FailedChangeEventState`](../../../classes/events/errors/eventErrors/eventStateErrors/failedChangeEventState.py) | `EventStateError` | failed change event state | 500 | 2 |
| [`FailedCheckEventConformity`](../../../classes/events/errors/eventErrors/eventStateErrors/failedCheckEventConformity.py) | `EventStateError` | failed check event conformity | 500 | 2 |
| [`FailedDisableEvent`](../../../classes/events/errors/eventErrors/eventStateErrors/failedDisableEvent.py) | `EventStateError` | failed disable event | 500 | 2 |
| [`FailedLockEvent`](../../../classes/events/errors/eventErrors/eventStateErrors/failedLockEvent.py) | `EventStateError` | failed lock event | 500 | 2 |
| [`FailedTreatEvent`](../../../classes/events/errors/eventErrors/eventStateErrors/failedTreatEvent.py) | `EventStateError` | failed treat event | 500 | 2 |
| [`FailedUnlockEvent`](../../../classes/events/errors/eventErrors/eventStateErrors/failedUnlockEvent.py) | `EventStateError` | failed unlock event | 500 | 2 |
| [`FailedUntreatEvent`](../../../classes/events/errors/eventErrors/eventStateErrors/failedUntreatEvent.py) | `EventStateError` | failed untreat event | 500 | 2 |

### eventStorageErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventStorageError`](../../../classes/events/errors/eventErrors/eventStorageErrors/eventStorageError.py) | `ClassStorageError`, `EventError` | event storage error | 500 | 2 |
| [`FailedLoadEvent`](../../../classes/events/errors/eventErrors/eventStorageErrors/failedLoadEvent.py) | `EventStorageError` | failed load event | 500 | 2 |
| [`FailedRegisterEvent`](../../../classes/events/errors/eventErrors/eventStorageErrors/failedRegisterEvent.py) | `EventStorageError` | failed register event | 500 | 2 |
| [`FailedSaveEvent`](../../../classes/events/errors/eventErrors/eventStorageErrors/failedSaveEvent.py) | `EventStorageError` | failed save event | 500 | 2 |
| [`FailedUnregisterEvent`](../../../classes/events/errors/eventErrors/eventStorageErrors/failedUnregisterEvent.py) | `EventStorageError` | failed unregister event | 500 | 2 |

### eventTagsErrors

| Classe | Mère | Texte (`event`) | Code | Niveau |
| --- | --- | --- | --- | --- |
| [`EventTagsError`](../../../classes/events/errors/eventErrors/eventTagsErrors/eventTagsError.py) | `ClassTagsError`, `EventError` | event tags error | 500 | 2 |
| [`FailedAddEventTag`](../../../classes/events/errors/eventErrors/eventTagsErrors/failedAddEventTag.py) | `EventTagsError` | failed add event tag | 500 | 2 |
| [`FailedRemoveEventTag`](../../../classes/events/errors/eventErrors/eventTagsErrors/failedRemoveEventTag.py) | `EventTagsError` | failed remove event tag | 500 | 2 |
| [`FailedUpdateEventTags`](../../../classes/events/errors/eventErrors/eventTagsErrors/failedUpdateEventTags.py) | `EventTagsError` | failed update event tags | 500 | 2 |
