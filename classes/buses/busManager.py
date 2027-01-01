"""extra import"""
import threading

"""core imports"""
from globalValues import BUS_DUPLICATED_NAME
from globalValues import BUS_LOCKED
from globalValues import BUS_STOP_TIMEOUT
from globalValues import BUS_UNKNOWN_NAME
from globalValues import CORE_BUSES_CLASSES
from globalValues import MAX_BUS_WAITING_ELEMENTS
from classes.buses.eventBus import *

"""basic values"""
BASIC_DESCRIPTION = "instance of bus manager"
BASIC_CLASS_DESCRIPTION = "class which holds all the buses of a program: an element published one time goes on each bus which accepts it"

class BusManager(MainClass):
    """
        class which holds all the buses of a program: an element published one time goes on each bus which accepts it

            heritage:
                MainClass

            example:
                busManager = BusManager.create_core_manager()
                busManager.subscribe(USER_BUS, "welcome", welcome_user, ["UserLoggedIn"])
                busManager.subscribe(ERROR_BUS, "monitor", eventMonitor.receive_event)
                busManager.start()

                class MyUserManager(UserManager):
                    def on_event(self, event):
                        # one line: the event goes on the buses "events" and "users", and "errors" if it is an error
                        busManager.publish(event)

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

                bus manager work informations (never saved: a manager loaded from a dict has no bus):
                    busesNames: names of the buses, in alphabetical order (list(str)) (readonly)
                    busesCount: number of buses (int) (readonly)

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

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    create_core_manager: method used for create a manager with the buses of CORE_BUSES_CLASSES, not started (return: BusManager)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: BusManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: BusManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: BusManager)

                bus methods:
                    add_bus: method used for add a bus (return: bool)
                    remove_bus: method used for stop a bus and remove it (return: bool)
                    get_bus: method used for get a bus from its name (return: Bus (None if it is unknown))
                    get_buses: method used for get all the buses (return: list(Bus))

                work methods:
                    start: method used for start all the buses which are not started (return: bool)
                    stop: method used for stop all the started buses (return: bool)
                    publish: method used for give an element to each bus which accepts it, it never waits and never fails (return: list(str))
                    subscribe: method used for call a function for each element of a bus (return: bool)
                    unsubscribe: method used for remove a subscriber of a bus (return: bool)

                methods written again by the daughters and the mods:
                    on_event: method called for each event of the manager and of its buses (return: None)
                    get_event_classes: method used for get the classes of the events of the manager (return: dict)

                event methods:
                    emit_event: method used for give an event to on_event (return: bool (False if on_event is not called or failed))
                    emit_manager_event: method used for create an event about a bus of the manager and emit it (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "BusManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BusManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # work of the manager: never saved
            self._buses = {}

            # lock of the buses: it is kept a very short time, never during the start or the stop of a bus
            self._busesLock = threading.RLock()

            # on_event in progress, one value by thread: a bus which has a problem never waits for the on_event of another one
            self._eventInProgress = threading.local()

        except Exception as error:
            raise error

    ###static methods###
    @classmethod
    def create_core_manager(cls):
        """
            method used for create a manager with the usual buses of a program: events, errors, users, devices...
            (see CORE_BUSES_CLASSES. A bus without subscriber costs almost nothing: no thread is started for it)

                return:
                    BusManager (not locked and not started)
        """
        manager = cls(readOnly=False)

        for busName, classesNames in CORE_BUSES_CLASSES.items():
            manager.add_bus(EventBus(busName=busName, busClassesNames=classesNames, readOnly=False))

        return manager

    ###Properties###
    @property
    def busesNames(self):
        return [bus.busName for bus in self.get_buses()]

    @busesNames.setter
    def busesNames(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busesCount(self):
        return len(self._buses)

    @busesCount.setter
    def busesCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """bus methods"""
    def add_bus(self, bus: Bus):
        """
            method used for add a bus: one of the core or one of a mod, started or not
            (its name must not change after: the manager knows it under this name)

                return:
                    bool (False if the manager is locked, if it is not a bus, or if its name is empty or already used)
        """
        success = False
        failure = ""

        if self.readOnly:
            failure = BUS_LOCKED

        elif self.check_attribute_type_conformity(bus, Bus) == False or bus.busName == "":
            failure = BUS_UNKNOWN_NAME

        else:
            with self._busesLock:
                if bus.busName in self._buses:
                    failure = BUS_DUPLICATED_NAME
                else:
                    self._buses[bus.busName] = bus
                    bus.set_event_receiver(self.emit_event)
                    success = True

        if success:
            self.emit_manager_event("registered", bus)
        else:
            self.emit_manager_event("failedRegister", bus, failure)

        return success

    def remove_bus(self, busName: str, timeout: float = BUS_STOP_TIMEOUT):
        """
            method used for stop a bus and remove it
            (timeout: maximum duration in seconds given to its subscribers. It is removed even if they are longer)

                return:
                    bool (False if the manager is locked or if the name is unknown)
        """
        success = False
        failure = ""
        bus = None

        if self.readOnly:
            failure = BUS_LOCKED
        else:
            with self._busesLock:
                bus = self.get_bus(busName)

                if bus is not None:
                    del self._buses[busName]
                else:
                    failure = BUS_UNKNOWN_NAME

        if bus is not None:
            if bus.busIsRunning:
                bus.stop(timeout)

            bus.set_event_receiver(None)
            success = True
            self.emit_manager_event("unregistered", bus)
        else:
            self.emit_manager_event("failedUnregister", None, failure)

        return success

    def get_bus(self, busName: str):
        """
            method used for get a bus from its name

                return:
                    Bus (None if the name is unknown)
        """
        bus = None

        if self.check_attribute_type_conformity(busName, str):
            bus = self._buses.get(busName)

        return bus

    def get_buses(self):
        """
            method used for get all the buses

                return:
                    list(Bus) (in the alphabetical order of their names)
        """
        with self._busesLock:
            buses = [self._buses[name] for name in sorted(self._buses)]

        return buses

    """work methods"""
    def start(self):
        """
            method used for start all the buses which are not started
            (a bus which can not start does not stop the other ones)

                return:
                    bool (True if all the buses are started)
        """
        success = self.readOnly == False

        if success:
            for bus in self.get_buses():
                if bus.busIsRunning == False and bus.start() == False:
                    success = False

        return success

    def stop(self, timeout: float = BUS_STOP_TIMEOUT):
        """
            method used for stop all the started buses, one after the other
            (timeout: maximum duration in seconds given to each bus for finish its waiting elements)

                return:
                    bool (True if all the buses are stopped)
        """
        success = self.readOnly == False

        if success:
            for bus in self.get_buses():
                if bus.busIsRunning and bus.stop(timeout) == False:
                    success = False

        return success

    def publish(self, element: MainClass):
        """
            method used for give an element to each bus which accepts it
            (it never waits for the subscribers and never raises an exception: it can be called by any on_event)

                example:
                    busManager.publish(UserLoggedIn()) -> ["events", "users"]

                return:
                    list(str) (names of the buses which carry the element)
        """
        busesNames = []

        for bus in self.get_buses():
            if bus.publish(element):
                busesNames.append(bus.busName)

        return busesNames

    def subscribe(self, busName: str, subscriberName: str, handler, classes: list = None, sourcesNames: list = None, maxWaitingElements: int = MAX_BUS_WAITING_ELEMENTS):
        """
            method used for call a function for each element of a bus, see subscribe of Bus

                example:
                    busManager.subscribe(DEVICE_BUS, "lights", print_event, ["HomeAutomationDeviceOperationEvent"])

                return:
                    bool (False if the bus is unknown, or if it refuses the subscriber)
        """
        success = False
        bus = self.get_bus(busName)

        if bus is not None:
            success = bus.subscribe(subscriberName, handler, classes, sourcesNames, maxWaitingElements)
        else:
            self.emit_manager_event("failedAddSubscriber", None, BUS_UNKNOWN_NAME, subscriberName)

        return success

    def unsubscribe(self, busName: str, subscriberName: str, timeout: float = BUS_STOP_TIMEOUT):
        """
            method used for remove a subscriber of a bus, see unsubscribe of Bus

                return:
                    bool (False if the bus or the subscriber is unknown)
        """
        success = False
        bus = self.get_bus(busName)

        if bus is not None:
            success = bus.unsubscribe(subscriberName, timeout)
        else:
            self.emit_manager_event("failedRemoveSubscriber", None, BUS_UNKNOWN_NAME, subscriberName)

        return success

    """methods written again by the daughters and the mods"""
    def on_event(self, event: Event):
        """
            method called for each event of the manager and of its buses: only one place to follow for all the buses
                - it can be called by several threads at the same time
                - an event created by the work of on_event is not given to on_event: they would follow each other without end

                example:
                    class MyBusManager(BusManager):
                        def on_event(self, event):
                            if isinstance(event, EventHandlerFailed):
                                print(event.handlerName, "failed:", event.routingReason)

                return:
                    None
        """
        pass

    def get_event_classes(self):
        """
            method used for get the classes of the events of the manager: written again by a manager which has its own events

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.busEvents.busStorageEvents.busRegistered import BusRegistered
        from classes.events.busEvents.busStorageEvents.busUnregistered import BusUnregistered
        from classes.events.errors.busErrors.busOperationErrors.failedAddBusSubscriber import FailedAddBusSubscriber
        from classes.events.errors.busErrors.busOperationErrors.failedRemoveBusSubscriber import FailedRemoveBusSubscriber
        from classes.events.errors.busErrors.busStorageErrors.failedRegisterBus import FailedRegisterBus
        from classes.events.errors.busErrors.busStorageErrors.failedUnregisterBus import FailedUnregisterBus

        return {
            "registered": BusRegistered,
            "unregistered": BusUnregistered,
            "failedRegister": FailedRegisterBus,
            "failedUnregister": FailedUnregisterBus,
            "failedAddSubscriber": FailedAddBusSubscriber,
            "failedRemoveSubscriber": FailedRemoveBusSubscriber
        }

    """event methods"""
    def emit_event(self, event: Event):
        """
            method used for give an event to on_event, the buses of the manager call it for their own events
                - an error in the on_event of a mod never stops the manager or the buses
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

            self._eventInProgress.value = False

        return success

    def emit_manager_event(self, operation: str, bus: Bus = None, subEvent: str = "", subscriberName: str = ""):
        """
            method used for create an event about a bus of the manager and emit it
                - operation: key of get_event_classes, example: "registered"
                - bus: None if the bus is not known

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        if bus is not None:
            event.set_target_from_instance(bus)

        if operation in ("failedAddSubscriber", "failedRemoveSubscriber") and self.check_attribute_type_conformity(subscriberName, str):
            event.busSubscriberName = subscriberName

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                busesNames: {self.busesNames}\n")
        else:
            return NOT_CONFORM_TEXT
