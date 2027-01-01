"""core imports"""
from globalValues import MAX_BUS_EVENT_UUIDS
from classes.buses.bus import *
from classes.events.busEvents.busEvent import BusEvent
from classes.events.eventEvents.eventRoutingEvents.eventRoutingEvent import EventRoutingEvent

"""basic values"""
BASIC_DESCRIPTION = "instance of event bus"
BASIC_CLASS_DESCRIPTION = "bus of the events and of the errors: a class publishes its events one time, all the interested classes receive them"

class EventBus(Bus):
    """
        bus of the events and of the errors: a class publishes its events one time, all the interested classes receive them

            heritage:
                MainClass
                Bus

            example:
                eventBus = EventBus(busName="events", readOnly=False)
                eventBus.subscribe("monitor", eventMonitor.receive_event)
                eventBus.subscribe("crashes", warn_user, [ProcessCrashed, ApplicationCrashed])
                eventBus.start()

                class MyProcessMonitor(ProcessMonitor):
                    def on_event(self, event):
                        # one line in the on_event of each class
                        eventBus.publish(event)

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                busName: str
                busClassesNames: list(str)

                eventBusIsTraced: bool

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                bus informations:
                    busName: name of the bus (str)
                    busClassesNames: names of the accepted classes of events, their daughters are accepted too ([] for all the events) (list(str))

                event bus informations:
                    eventBusIsTraced: True for give to on_event the way of each event, useful for find a problem but slow (bool)

                bus work informations (never saved: a bus loaded from a dict is not started and has no subscriber):
                    busIsRunning: allow to know if the bus is started, or if a subscriber still works after the stop (bool) (readonly)
                    busSubscribersNames: names of the subscribers, in alphabetical order (list(str)) (readonly)
                    busSubscribersCount: number of subscribers (int) (readonly)
                    busElementsCount: number of events accepted since the creation of the bus (int) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            refused events:
                - the events of routing and the events of the buses: a bus which carries its own events would never stop
                - an event already received: two classes can give the same one (the ModManager and its ModMonitor)

            events given to on_event (in addition to the ones of Bus):
                always: EventHandlerFailed (a subscriber failed), FailedDispatchEvent (a subscriber has too many waiting events), FailedRouteEvent (the choice of a subscriber failed)
                only if eventBusIsTraced is True: EventDispatched (given to the bus), EventRouted (treated by a subscriber), EventFiltered (not wanted by a subscriber), EventIgnored (wanted by nobody)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EventBus)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EventBus)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EventBus)

                check methods:
                    check_eventBusIsTraced_conformity: method used for check the conformity of the eventBusIsTraced attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                bus methods (in addition to the ones of Bus):
                    register_element: method used by publish for count an event and refuse the ones already received (return: bool)
                    distribute_element: method used by publish for give an event to each subscriber which wants it (return: int)
                    is_event_received: method used for know if an event was already received (return: bool)

                methods written again by the daughters and the mods:
                    is_element_accepted: method used for know if the bus carries an event (return: bool)
                    get_event_classes: method used for get the classes of the events of the bus (return: dict)

                event methods:
                    report_element: method called for tell what happened to an event (return: None)
                    emit_routing_event: method used for create an event about the way of an event and emit it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, eventBusIsTraced: bool = False, busName: str = "", busClassesNames: list = None, id: int = 0, readOnly: bool = True, classType: str = "EventBus", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EventBus", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Bus.__init__(self,
                         busName=busName,
                         busClassesNames=busClassesNames,
                         id=id,
                         readOnly=readOnly,
                         classType=classType,
                         description=description,
                         extraData=extraData,
                         classId=classId,
                         classLevel=classLevel,
                         classCode=classCode,
                         className=className,
                         isActive=isActive,
                         instanceVersion=instanceVersion,
                         classDescription=classDescription,
                         tags=tags,
                         sourceName=sourceName,
                         timeToLive=timeToLive,
                         priority=priority
                         )

            if self.check_attribute_type_conformity(eventBusIsTraced, bool):
                self._eventBusIsTraced = eventBusIsTraced

                # uuid of the last received events, the oldest one is the first: never saved
                self._receivedUuids = {}
            else:
                raise TypeError("eventBusIsTraced must be bool")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def eventBusIsTraced(self):
        return self._eventBusIsTraced

    @eventBusIsTraced.setter
    def eventBusIsTraced(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._eventBusIsTraced = value
                self.update_update_informations()
            else:
                raise TypeError("eventBusIsTraced must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_eventBusIsTraced_conformity(self):
        """
            method used for check the eventBusIsTraced attribute conformity

                return:
                    bool
        """
        eventBusIsTracedIsConform = False

        if self.check_attribute_type_conformity(self.eventBusIsTraced, bool):
            eventBusIsTracedIsConform = True

        return eventBusIsTracedIsConform

    def check_attributes_conformity(self):
        """
            method used for check all attributes conformity of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Bus.check_attributes_conformity(self):
            if (self.check_eventBusIsTraced_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """bus methods"""
    def register_element(self, element: Event):
        """
            method used by publish for count an accepted event, and refuse the ones already received
            (only the MAX_BUS_EVENT_UUIDS last ones are kept: the memory can not be full)

                return:
                    bool (False if the event was already received)
        """
        success = False

        with self._busLock:
            if self.is_event_received(element) == False:
                self._receivedUuids[element.uuid] = True
                success = Bus.register_element(self, element)

                if len(self._receivedUuids) > MAX_BUS_EVENT_UUIDS:
                    del self._receivedUuids[next(iter(self._receivedUuids))]

        return success

    def distribute_element(self, element: Event):
        """
            method used by publish for give an event to each subscriber which wants it

                return:
                    int (number of interested subscribers)
        """
        self.report_element("dispatched", None, element)

        return Bus.distribute_element(self, element)

    def is_event_received(self, event: Event):
        """
            method used for know if an event was already received

                return:
                    bool
        """
        return event.uuid in self._receivedUuids

    """methods written again by the daughters and the mods"""
    def is_element_accepted(self, element: MainClass):
        """
            method used for know if the bus carries an event
            (the events of routing and of the buses are always refused: the bus would create new ones for carry them, without end)

                return:
                    bool
        """
        isAccepted = False

        if self.check_attribute_type_conformity(element, Event) and self.check_attribute_type_conformity(element, (EventRoutingEvent, BusEvent)) == False:
            isAccepted = Bus.is_element_accepted(self, element)

        return isAccepted

    def get_event_classes(self):
        """
            method used for get the classes of the events of the bus: the ones of Bus and the events of routing

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.eventEvents.eventRoutingEvents.eventDispatched import EventDispatched
        from classes.events.eventEvents.eventRoutingEvents.eventFiltered import EventFiltered
        from classes.events.eventEvents.eventRoutingEvents.eventIgnored import EventIgnored
        from classes.events.eventEvents.eventRoutingEvents.eventRouted import EventRouted
        from classes.events.errors.eventErrors.eventRoutingErrors.eventHandlerFailed import EventHandlerFailed
        from classes.events.errors.eventErrors.eventRoutingErrors.failedDispatchEvent import FailedDispatchEvent
        from classes.events.errors.eventErrors.eventRoutingErrors.failedRouteEvent import FailedRouteEvent

        eventClasses = Bus.get_event_classes(self)
        eventClasses.update({
            "dispatched": EventDispatched,
            "handled": EventRouted,
            "filtered": EventFiltered,
            "ignored": EventIgnored,
            "failed": EventHandlerFailed,
            "lost": FailedDispatchEvent,
            "failedFilter": FailedRouteEvent
        })

        return eventClasses

    """event methods"""
    def report_element(self, operation: str, subscriber: BusSubscriber, element: Event, reason: str = ""):
        """
            method called for tell what happened to an event: the problems are always given, the other operations only if eventBusIsTraced is True
            (operation: "dispatched", "handled", "failed", "lost", "filtered", "failedFilter" or "ignored")

                return:
                    None
        """
        subscriberName = ""

        if subscriber is not None:
            subscriberName = subscriber.busSubscriberName

        if self.eventBusIsTraced or operation in ("failed", "lost", "failedFilter"):
            self.emit_routing_event(operation, element, subscriberName, reason)

    def emit_routing_event(self, operation: str, event: Event, subscriberName: str = "", reason: str = ""):
        """
            method used for create an event about the way of an event in the bus and emit it
            (operation: key of get_event_classes, example: "handled")

                return:
                    bool
        """
        routingEvent = self.get_event_classes()[operation](busName=self.busName, handlerName=subscriberName, routingReason=reason, sourceName=self.sourceName, readOnly=False)
        routingEvent.set_target_from_event(event)

        return self.emit_event(routingEvent)

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "eventBusIsTraced":
                        self.eventBusIsTraced = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Bus.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (only the settings are saved: the subscribers are functions, the program subscribes again at each start)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = Bus.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'eventBusIsTraced': self.eventBusIsTraced
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.eventBusIsTraced = data['eventBusIsTraced']

                    if Bus.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Bus.__str__(self)}\
                eventBusIsTraced: {self.eventBusIsTraced}\n")
        else:
            return NOT_CONFORM_TEXT
