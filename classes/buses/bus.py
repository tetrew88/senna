"""extra import"""
import threading
import time

"""core imports"""
from globalValues import BUS_ALREADY_STARTED
from globalValues import BUS_BAD_SUBSCRIBER
from globalValues import BUS_BAD_TIMEOUT
from globalValues import BUS_DUPLICATED_NAME
from globalValues import BUS_LOCKED
from globalValues import BUS_NO_SUBSCRIBER
from globalValues import BUS_NOT_STARTED
from globalValues import BUS_NOT_WANTED
from globalValues import BUS_STOP_TIMEOUT
from globalValues import BUS_TOO_LONG
from globalValues import BUS_UNKNOWN_NAME
from globalValues import BUS_WORK_IN_PROGRESS
from globalValues import MAX_BUS_WAITING_ELEMENTS
from classes.buses.busSubscriber import *
from classes.events.event import Event

"""basic values"""
BASIC_DESCRIPTION = "instance of bus"
BASIC_CLASS_DESCRIPTION = "class which carries the elements of the core from the classes which publish them to the classes which subscribe to them"

class Bus(MainClass):
    """
        class which carries the elements of the core from the classes which publish them to the classes which subscribe to them
            - the two sides do not know each other: a mod can subscribe without changing the class which publishes
            - an element can be any class of the core (a user, a message...), see EventBus for the events and the errors

            heritage:
                MainClass

            example:
                bus = Bus(busName="users", busClassesNames=["User"], readOnly=False)
                bus.subscribe("welcome", welcome_user)
                bus.start()
                bus.publish(user)
                bus.stop()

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
                    busClassesNames: names of the accepted classes, their daughters are accepted too ([] for all the classes) (list(str))

                bus work informations (never saved: a bus loaded from a dict is not started and has no subscriber):
                    busIsRunning: allow to know if the bus is started, or if a subscriber still works after the stop (bool) (readonly)
                    busSubscribersNames: names of the subscribers, in alphabetical order (list(str)) (readonly)
                    busSubscribersCount: number of subscribers (int) (readonly)
                    busElementsCount: number of elements accepted since the creation of the bus (int) (readonly)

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

            limits:
                - the elements are not saved: the ones which wait are lost if the program ends without stop
                - an element published before start is refused
                - all the subscribers receive the same element, not a copy

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    get_classes_names: method used for get the names of a list of classes, the names are accepted too (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Bus)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Bus)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Bus)

                check methods:
                    check_busName_conformity: method used for check the conformity of the busName attribute (return: bool)
                    check_busClassesNames_conformity: method used for check the conformity of the busClassesNames attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                bus methods:
                    start: method used for start the bus and its subscribers (return: bool)
                    stop: method used for stop the bus, the subscribers finish their waiting elements before (return: bool)
                    publish: method used for give an element to the interested subscribers, it never waits for them and never fails (return: bool)

                subscriber methods:
                    subscribe: method used for call a function for each element of some classes (return: bool)
                    unsubscribe: method used for remove a subscriber (return: bool)
                    add_subscriber: method used for add a BusSubscriber (return: bool)
                    get_subscriber: method used for get a subscriber from its name (return: BusSubscriber (None if it is unknown))
                    get_subscribers: method used for get all the subscribers (return: list(BusSubscriber))

                methods written again by the daughters and the mods:
                    is_element_accepted: method used for know if the bus carries an element (return: bool)
                    create_subscriber: method used by subscribe for create the subscriber (return: BusSubscriber)
                    on_event: method called for each event of the bus itself (return: None)
                    get_event_classes: method used for get the classes of the events of the bus (return: dict)

                event methods:
                    set_event_receiver: method used by the BusManager for receive the events of the bus too (return: bool)
                    emit_event: method used for give an event to on_event (return: bool (False if on_event is not called or failed))
                    emit_bus_event: method used for create an event about the bus and emit it (return: bool)
                    report_element: method called for tell what happened to an element (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, busName: str = "", busClassesNames: list = None, id: int = 0, readOnly: bool = True, classType: str = "Bus", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Bus", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            if busClassesNames is None:
                busClassesNames = []

            if self.check_attribute_type_conformity(busName, str) == False:
                raise TypeError("busName must be str")

            if BusSubscriber.check_names_conformity(busClassesNames) == False:
                raise TypeError("busClassesNames must be a list of names")

            self._busName = busName
            self._busClassesNames = list(busClassesNames)

            # work of the bus: never saved
            self._subscribers = {}
            self._busElementsCount = 0
            self._busIsOpen = False

            # lock of the subscribers and of the count: it is kept a very short time, never during the work of a subscriber
            self._busLock = threading.RLock()

            # on_event in progress, one value by thread: a subscriber which has a problem never waits for the on_event of another one
            self._eventInProgress = threading.local()
            self._eventReceiver = None

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_classes_names(classes):
        """
            method used for get the names of a list of classes, the names are accepted too: they avoid to import the classes

                example:
                    Bus.get_classes_names([UserEvent, "ProcessEvent"]) -> ["UserEvent", "ProcessEvent"]

                return:
                    list(str) ([] if classes is None)
        """
        names = []

        if classes is not None:
            for element in classes:
                if isinstance(element, type):
                    names.append(element.__name__)
                else:
                    names.append(element)

        return names

    ###Properties###
    @property
    def busName(self):
        return self._busName

    @busName.setter
    def busName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._busName = value
                self.update_update_informations()
            else:
                raise TypeError("busName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def busClassesNames(self):
        # a copy: the list of the class is never modified from outside
        return list(self._busClassesNames)

    @busClassesNames.setter
    def busClassesNames(self, value):
        if self.readOnly == False:
            if BusSubscriber.check_names_conformity(value):
                self._busClassesNames = list(value)
                self.update_update_informations()
            else:
                raise TypeError("busClassesNames must be a list of names")
        else:
            raise PermissionError("readOnly class")

    @property
    def busIsRunning(self):
        return self._busIsOpen or any(subscriber.busSubscriberIsRunning for subscriber in self.get_subscribers())

    @busIsRunning.setter
    def busIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscribersNames(self):
        return [subscriber.busSubscriberName for subscriber in self.get_subscribers()]

    @busSubscribersNames.setter
    def busSubscribersNames(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscribersCount(self):
        return len(self._subscribers)

    @busSubscribersCount.setter
    def busSubscribersCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busElementsCount(self):
        return self._busElementsCount

    @busElementsCount.setter
    def busElementsCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_busName_conformity(self):
        """
            method used for check the busName attribute conformity

                return:
                    bool
        """
        busNameIsConform = False

        if self.check_attribute_type_conformity(self.busName, str):
            busNameIsConform = True

        return busNameIsConform

    def check_busClassesNames_conformity(self):
        """
            method used for check the busClassesNames attribute conformity

                return:
                    bool
        """
        busClassesNamesIsConform = False

        if BusSubscriber.check_names_conformity(self._busClassesNames):
            busClassesNamesIsConform = True

        return busClassesNamesIsConform

    def check_attributes_conformity(self):
        """
            method used for check all attributes conformity of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_busName_conformity()
                    and self.check_busClassesNames_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """bus methods"""
    def start(self):
        """
            method used for start the bus and its subscribers

                return:
                    bool (False if the bus is locked, already started, or if a subscriber is still finishing its last work)
        """
        success = False
        failure = ""

        if self.readOnly:
            failure = BUS_LOCKED
        else:
            with self._busLock:
                if self._busIsOpen:
                    failure = BUS_ALREADY_STARTED

                elif self.busIsRunning:
                    failure = BUS_WORK_IN_PROGRESS

                else:
                    for subscriber in self.get_subscribers():
                        if failure == "" and subscriber.start(self.report_element) == False:
                            failure = BUS_BAD_SUBSCRIBER

                    if failure == "":
                        self._busIsOpen = True
                        success = True
                    else:
                        # all or nothing: the subscribers already started end
                        for subscriber in self.get_subscribers():
                            subscriber.request_stop()

        if success:
            self.emit_bus_event("started")
        else:
            self.emit_bus_event("failedStart", failure)

        return success

    def stop(self, timeout: float = BUS_STOP_TIMEOUT):
        """
            method used for stop the bus: it refuses the new elements, and the subscribers finish the ones which wait
                - timeout: maximum duration in seconds given to all the subscribers, after it the waiting elements are lost
                - a subscriber can call stop: the bus does not wait for it, it ends just after

                return:
                    bool (False if the bus is locked, not started, or if a subscriber is still working after the timeout)
        """
        success = False
        failure = ""

        if self.readOnly:
            failure = BUS_LOCKED

        elif self.busIsRunning == False:
            failure = BUS_NOT_STARTED

        elif self.check_attribute_type_conformity(timeout, (int, float)) == False or timeout < 0:
            failure = BUS_BAD_TIMEOUT

        else:
            with self._busLock:
                self._busIsOpen = False
                subscribers = self.get_subscribers()

            # all of them finish at the same time
            for subscriber in subscribers:
                subscriber.request_stop()

            limit = time.monotonic() + timeout
            success = True

            # without the lock: a subscriber can use the bus until its end
            for subscriber in subscribers:
                if subscriber.stop(max(0, limit - time.monotonic())) == False:
                    success = False
                    failure = BUS_TOO_LONG

        if success:
            self.emit_bus_event("stopped")
        else:
            self.emit_bus_event("failedStop", failure)

        return success

    def publish(self, element: MainClass):
        """
            method used for give an element to the interested subscribers
            (it never waits for their work and never raises an exception: it can be called by any on_event)

                example:
                    bus.publish(user)

                return:
                    bool (True if the bus carries the element, even if nobody wants it)
        """
        success = False

        try:
            if self._busIsOpen and self.check_attribute_type_conformity(element, MainClass):
                if self.is_element_accepted(element) and self.register_element(element):
                    success = True
        except Exception as error:
            # is_element_accepted of a mod failed: the element is refused
            success = False

        if success:
            self.distribute_element(element)

        return success

    def register_element(self, element: MainClass):
        """
            method used by publish for count an accepted element

                return:
                    bool (False if the element must not be carried)
        """
        with self._busLock:
            self._busElementsCount += 1

        return True

    def distribute_element(self, element: MainClass):
        """
            method used by publish for give an element to each subscriber which wants it

                return:
                    int (number of interested subscribers)
        """
        interestedCount = 0

        for subscriber in self.get_subscribers():
            isWanted = False
            failure = ""

            try:
                isWanted = subscriber.is_element_wanted(element)
            except Exception as error:
                failure = type(error).__name__

            if failure != "":
                self.report_element("failedFilter", subscriber, element, failure)

            elif isWanted:
                interestedCount += 1
                subscriber.receive_element(element)

            else:
                self.report_element("filtered", subscriber, element, BUS_NOT_WANTED)

        if interestedCount == 0:
            self.report_element("ignored", None, element, BUS_NO_SUBSCRIBER)

        return interestedCount

    """subscriber methods"""
    def subscribe(self, subscriberName: str, handler, classes: list = None, sourcesNames: list = None, maxWaitingElements: int = MAX_BUS_WAITING_ELEMENTS):
        """
            method used for call a function for each element of some classes
                - handler: function called with the element, in the thread of the subscriber and never in the one of the program
                - classes: wanted classes or their names, with their daughters (None for all the elements of the bus)
                - sourcesNames: wanted sourceName (None for all the sources)

                example:
                    bus.subscribe("lights", print_event, [HomeAutomationDeviceEvent], ["kitchen"])

                return:
                    bool (False if the bus is locked, if the name is already used, or if a value is not conform)
        """
        success = False
        subscriber = None

        if callable(handler):
            try:
                subscriber = self.create_subscriber(subscriberName, self.get_classes_names(classes), self.get_classes_names(sourcesNames), maxWaitingElements)
                subscriber.set_handler(handler)
            except Exception as error:
                subscriber = None

        if subscriber is not None:
            success = self.add_subscriber(subscriber)
        else:
            self.emit_bus_event("failedAddSubscriber", BUS_BAD_SUBSCRIBER, subscriberName)

        return success

    def unsubscribe(self, subscriberName: str, timeout: float = BUS_STOP_TIMEOUT):
        """
            method used for remove a subscriber: the elements which wait for it are lost
            (timeout: maximum duration in seconds of the wait of its work in progress. It is removed even if it is longer)

                return:
                    bool (False if the bus is locked or if the name is unknown)
        """
        success = False
        failure = ""
        subscriber = None

        if self.readOnly:
            failure = BUS_LOCKED
        else:
            with self._busLock:
                if self.get_subscriber(subscriberName) is not None:
                    subscriber = self._subscribers.pop(subscriberName)
                else:
                    failure = BUS_UNKNOWN_NAME

        if subscriber is not None:
            subscriber.stop(timeout, finishElements=False)
            success = True
            self.emit_bus_event("subscriberRemoved", "", subscriberName)
        else:
            self.emit_bus_event("failedRemoveSubscriber", failure, subscriberName)

        return success

    def add_subscriber(self, subscriber: BusSubscriber):
        """
            method used for add a BusSubscriber or one of its daughters, it is started if the bus is started
            (a subscriber belongs to only one bus)

                return:
                    bool (False if the bus or the subscriber is locked, if its name is empty or already used, or if it already works)
        """
        success = False
        failure = ""
        name = ""

        if self.check_attribute_type_conformity(subscriber, BusSubscriber):
            name = subscriber.busSubscriberName

        if self.readOnly:
            failure = BUS_LOCKED

        elif name == "" or subscriber.readOnly or subscriber.busSubscriberIsRunning:
            failure = BUS_BAD_SUBSCRIBER

        else:
            with self._busLock:
                if name in self._subscribers:
                    failure = BUS_DUPLICATED_NAME

                elif self._busIsOpen and subscriber.start(self.report_element) == False:
                    failure = BUS_BAD_SUBSCRIBER

                else:
                    self._subscribers[name] = subscriber
                    success = True

        if success:
            self.emit_bus_event("subscriberAdded", "", name)
        else:
            self.emit_bus_event("failedAddSubscriber", failure, name)

        return success

    def get_subscriber(self, subscriberName: str):
        """
            method used for get a subscriber from its name

                return:
                    BusSubscriber (None if the name is unknown)
        """
        subscriber = None

        if self.check_attribute_type_conformity(subscriberName, str):
            subscriber = self._subscribers.get(subscriberName)

        return subscriber

    def get_subscribers(self):
        """
            method used for get all the subscribers

                return:
                    list(BusSubscriber) (in the alphabetical order of their names)
        """
        with self._busLock:
            subscribers = [self._subscribers[name] for name in sorted(self._subscribers)]

        return subscribers

    """methods written again by the daughters and the mods"""
    def is_element_accepted(self, element: MainClass):
        """
            method used for know if the bus carries an element: by default, from busClassesNames

                return:
                    bool
        """
        return self._busClassesNames == [] or BusSubscriber.have_class(element, self._busClassesNames)

    def create_subscriber(self, subscriberName: str, classesNames: list, sourcesNames: list, maxWaitingElements: int):
        """
            method used by subscribe for create the subscriber: written again for use a daughter of BusSubscriber

                return:
                    BusSubscriber (not locked)
        """
        return BusSubscriber(busSubscriberName=subscriberName, busSubscriberClassesNames=classesNames, busSubscriberSourcesNames=sourcesNames, busSubscriberMaxWaitingElements=maxWaitingElements, readOnly=False)

    def on_event(self, event: Event):
        """
            method called for each event of the bus itself (started, subscriber failed...), not for the elements that it carries
                - it can be called by several threads at the same time
                - an event created by the work of on_event is not given to on_event: they would follow each other without end

                example:
                    class MyBus(EventBus):
                        def on_event(self, event):
                            print(event.event, event.subEvent)

                return:
                    None
        """
        pass

    def get_event_classes(self):
        """
            method used for get the classes of the events of the bus: written again by a bus which has its own events
            (imported here and not at the beginning of the file: these events import the class Bus)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.busEvents.busOperationEvents.busStarted import BusStarted
        from classes.events.busEvents.busOperationEvents.busStopped import BusStopped
        from classes.events.busEvents.busOperationEvents.busSubscriberAdded import BusSubscriberAdded
        from classes.events.busEvents.busOperationEvents.busSubscriberRemoved import BusSubscriberRemoved
        from classes.events.errors.busErrors.busOperationErrors.busSubscriberFailed import BusSubscriberFailed
        from classes.events.errors.busErrors.busOperationErrors.busSubscriberOverloaded import BusSubscriberOverloaded
        from classes.events.errors.busErrors.busOperationErrors.failedAddBusSubscriber import FailedAddBusSubscriber
        from classes.events.errors.busErrors.busOperationErrors.failedRemoveBusSubscriber import FailedRemoveBusSubscriber
        from classes.events.errors.busErrors.busOperationErrors.failedStartBus import FailedStartBus
        from classes.events.errors.busErrors.busOperationErrors.failedStopBus import FailedStopBus

        return {
            "started": BusStarted,
            "stopped": BusStopped,
            "subscriberAdded": BusSubscriberAdded,
            "subscriberRemoved": BusSubscriberRemoved,
            "failedStart": FailedStartBus,
            "failedStop": FailedStopBus,
            "failedAddSubscriber": FailedAddBusSubscriber,
            "failedRemoveSubscriber": FailedRemoveBusSubscriber,
            "subscriberFailed": BusSubscriberFailed,
            "subscriberOverloaded": BusSubscriberOverloaded
        }

    """event methods"""
    def set_event_receiver(self, receiver):
        """
            method used by the BusManager for receive the events of the bus too, after on_event
            (receiver: function called with the event, None for remove it)

                return:
                    bool (False if it is not a function)
        """
        success = False

        if receiver is None or callable(receiver):
            self._eventReceiver = receiver
            success = True

        return success

    def emit_event(self, event: Event):
        """
            method used for give an event to on_event, then to the manager of the bus
                - an error in the on_event of a mod never stops the bus
                - an event created by the work of on_event is not given: on_event would call itself without end

                return:
                    bool (False if on_event is not called or failed)
        """
        success = False

        if getattr(self._eventInProgress, "value", False) == False:
            self._eventInProgress.value = True

            try:
                self.on_event(event)
                success = True
            except Exception as error:
                success = False

            try:
                if self._eventReceiver is not None:
                    self._eventReceiver(event)
            except Exception as error:
                success = False

            self._eventInProgress.value = False

        return success

    def emit_bus_event(self, operation: str, subEvent: str = "", subscriberName: str = ""):
        """
            method used for create an event about the bus and emit it
                - operation: key of get_event_classes, example: "started"
                - subscriberName: name of the subscriber, "" if no subscriber is concerned

                return:
                    bool
        """
        if self.check_attribute_type_conformity(subscriberName, str) == False:
            subscriberName = ""

        event = self.get_event_classes()[operation](busSubscriberName=subscriberName, subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_bus(self)

        return self.emit_event(event)

    def report_element(self, operation: str, subscriber: BusSubscriber, element: MainClass, reason: str = ""):
        """
            method called for tell what happened to an element: only the problems give an event
            (operation: "handled", "failed", "lost", "filtered", "failedFilter" or "ignored". subscriber: None if nobody is concerned)

                return:
                    None
        """
        if operation in ("failed", "failedFilter"):
            self.emit_bus_event("subscriberFailed", reason, subscriber.busSubscriberName)

        elif operation == "lost":
            self.emit_bus_event("subscriberOverloaded", reason, subscriber.busSubscriberName)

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
                    if key == "busName":
                        self.busName = updateData[key]
                        success = True

                    elif key == "busClassesNames":
                        self.busClassesNames = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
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
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'busName': self.busName,
                    'busClassesNames': self.busClassesNames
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
                    self.busName = data['busName']
                    self.busClassesNames = data['busClassesNames']

                    if MainClass.from_dict(self, data):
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
            return (f"{MainClass.__str__(self)}\
                busName: {self.busName}\n\
                busClassesNames: {self.busClassesNames}\n\
                busIsRunning: {self.busIsRunning}\n\
                busSubscribersNames: {self.busSubscribersNames}\n\
                busElementsCount: {self.busElementsCount}\n")
        else:
            return NOT_CONFORM_TEXT
