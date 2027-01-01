"""extra import"""
import heapq
import threading

"""core imports"""
from globalValues import BUS_OVERLOAD_END_PART
from globalValues import BUS_STOP_TIMEOUT
from globalValues import BUS_TOO_MANY_ELEMENTS
from globalValues import BUS_WAITING_ELEMENTS_LIMIT
from globalValues import MAX_BUS_WAITING_ELEMENTS
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of bus subscriber"
BASIC_CLASS_DESCRIPTION = "class which receives the elements of a bus: it chooses the ones it wants, and it treats them one after the other"

class BusSubscriber(MainClass):
    """
        class which receives the elements of a bus: it chooses the ones it wants, and it treats them one after the other
            - each subscriber works in its own thread: a slow or broken subscriber never delays the bus or the other subscribers
            - the elements with the highest priority are treated first, the other ones in the order of their arrival

            heritage:
                MainClass

            example:
                class LightSubscriber(BusSubscriber):
                    def on_element(self, element):
                        print(element.event)

                bus.add_subscriber(LightSubscriber(busSubscriberName="lights", busSubscriberClassesNames=["HomeAutomationDeviceEvent"], readOnly=False))

                # without a new class: a function is enough
                bus.subscribe("lights", print_event, [HomeAutomationDeviceEvent])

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

                busSubscriberName: str
                busSubscriberClassesNames: list(str)
                busSubscriberSourcesNames: list(str)
                busSubscriberMaxWaitingElements: int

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

                bus subscriber informations:
                    busSubscriberName: name of the subscriber, unique in its bus (str)
                    busSubscriberClassesNames: names of the wanted classes, their daughters are wanted too ([] for all the classes) (list(str))
                    busSubscriberSourcesNames: wanted sourceName of the elements ([] for all the sources) (list(str))
                    busSubscriberMaxWaitingElements: maximum number of elements which wait, over it the new ones are lost (int)

                bus subscriber work informations (never saved: a subscriber loaded from a dict has no function and is not started):
                    busSubscriberHandler: function called by on_element for each element (function (None if there is no function)) (readonly, see set_handler)
                    busSubscriberIsRunning: allow to know if the subscriber can receive elements or still works (bool) (readonly)
                    busSubscriberIsOverloaded: allow to know if elements are lost because too many of them wait (bool) (readonly)
                    busSubscriberWaitingCount: number of elements which wait (int) (readonly)
                    busSubscriberHandledCount: number of elements treated without problem (int) (readonly)
                    busSubscriberFailedCount: number of elements whose treatment failed (int) (readonly)
                    busSubscriberLostCount: number of elements lost: too many waiting elements, or end of the subscriber (int) (readonly)
                    busSubscriberLastFailure: name of the class of the last exception (str ("" if there is none)) (readonly)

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
                    check_names_conformity: method used for check if a value can be a list of names (return: bool)
                    check_max_waiting_conformity: method used for check if a value can be a maximum number of waiting elements (return: bool)
                    have_class: method used for know if an element is of one of the classes of a list, or of one of their daughters (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: BusSubscriber)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: BusSubscriber)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: BusSubscriber)

                check methods:
                    check_busSubscriberName_conformity: method used for check the conformity of the busSubscriberName attribute (return: bool)
                    check_busSubscriberClassesNames_conformity: method used for check the conformity of the busSubscriberClassesNames attribute (return: bool)
                    check_busSubscriberSourcesNames_conformity: method used for check the conformity of the busSubscriberSourcesNames attribute (return: bool)
                    check_busSubscriberMaxWaitingElements_conformity: method used for check the conformity of the busSubscriberMaxWaitingElements attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                methods written again by the daughters and the mods:
                    is_element_wanted: method used for know if the subscriber wants an element (return: bool)
                    on_element: method called for each element, it calls the function of the subscriber (return: None)

                set methods:
                    set_handler: method used for choose the function called for each element (return: bool)

                methods used by the bus:
                    start: method used for start the thread of the subscriber (return: bool)
                    receive_element: method used for add an element to the waiting ones, it never waits (return: bool)
                    request_stop: method used for ask the end of the subscriber without waiting for it (return: None)
                    stop: method used for stop the subscriber (return: bool)
                    forget_elements: method used for lose all the waiting elements (return: int)

                work methods (in the thread of the subscriber):
                    work: method used for treat the elements until the end of the subscriber (return: None)
                    wait_element: method used for wait for the next element (return: the element (None at the end of the subscriber))
                    treat_element: method used for give an element to on_element, an error never stops the subscriber (return: bool)
                    report: method used for tell to the bus what happened to an element (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, busSubscriberName: str = "", busSubscriberClassesNames: list = None, busSubscriberSourcesNames: list = None, busSubscriberMaxWaitingElements: int = MAX_BUS_WAITING_ELEMENTS, id: int = 0, readOnly: bool = True, classType: str = "BusSubscriber", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BusSubscriber", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if busSubscriberClassesNames is None:
                busSubscriberClassesNames = []

            if busSubscriberSourcesNames is None:
                busSubscriberSourcesNames = []

            if self.check_attribute_type_conformity(busSubscriberName, str) == False:
                raise TypeError("busSubscriberName must be str")

            if self.check_names_conformity(busSubscriberClassesNames) == False:
                raise TypeError("busSubscriberClassesNames must be a list of names")

            if self.check_names_conformity(busSubscriberSourcesNames) == False:
                raise TypeError("busSubscriberSourcesNames must be a list of names")

            if self.check_max_waiting_conformity(busSubscriberMaxWaitingElements) == False:
                raise TypeError("busSubscriberMaxWaitingElements must be an int between 1 and BUS_WAITING_ELEMENTS_LIMIT")

            self._busSubscriberName = busSubscriberName
            self._busSubscriberClassesNames = list(busSubscriberClassesNames)
            self._busSubscriberSourcesNames = list(busSubscriberSourcesNames)
            self._busSubscriberMaxWaitingElements = busSubscriberMaxWaitingElements

            # work of the subscriber: never saved
            self._busSubscriberHandler = None
            self._busSubscriberIsOverloaded = False
            self._busSubscriberHandledCount = 0
            self._busSubscriberFailedCount = 0
            self._busSubscriberLostCount = 0
            self._busSubscriberLastFailure = ""

            # waiting elements: (priority, arrival number, element), the smallest one is always the next one
            self._waitingElements = []
            self._arrivalNumber = 0

            # lock of the waiting elements, it also wakes up the thread: it is kept a very short time, never during on_element
            self._condition = threading.Condition()
            self._stopIsRequested = True
            self._thread = None

            # function of the bus which receives what happened to the elements
            self._reportFunction = None

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_names_conformity(names):
        """
            method used for check if a value can be a list of names: a list of texts which are not empty, the list can be empty

                return:
                    bool
        """
        namesAreConform = False

        if MainClass.check_attribute_type_conformity(names, list):
            namesAreConform = True

            for name in names:
                if MainClass.check_attribute_type_conformity(name, str) == False or name == "":
                    namesAreConform = False

        return namesAreConform

    @staticmethod
    def check_max_waiting_conformity(maxWaiting):
        """
            method used for check if a value can be a maximum number of waiting elements: between 1 and BUS_WAITING_ELEMENTS_LIMIT
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        maxWaitingIsConform = False

        if MainClass.check_attribute_type_conformity(maxWaiting, int) and MainClass.check_attribute_type_conformity(maxWaiting, bool) == False:
            if 1 <= maxWaiting <= BUS_WAITING_ELEMENTS_LIMIT:
                maxWaitingIsConform = True

        return maxWaitingIsConform

    @staticmethod
    def have_class(element, classesNames: list):
        """
            method used for know if an element is of one of the classes of a list, or of one of their daughters
            (names and not classes: a program can name the class of a mod or of the home automation without importing it)

                example:
                    BusSubscriber.have_class(ProcessCrashed(), ["ProcessEvent"]) -> True

                return:
                    bool
        """
        haveClass = False

        for elementClass in type(element).__mro__:
            if elementClass.__name__ in classesNames:
                haveClass = True

        return haveClass

    ###Properties###
    @property
    def busSubscriberName(self):
        return self._busSubscriberName

    @busSubscriberName.setter
    def busSubscriberName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._busSubscriberName = value
                self.update_update_informations()
            else:
                raise TypeError("busSubscriberName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def busSubscriberClassesNames(self):
        # a copy: the list of the class is never modified from outside
        return list(self._busSubscriberClassesNames)

    @busSubscriberClassesNames.setter
    def busSubscriberClassesNames(self, value):
        if self.readOnly == False:
            if self.check_names_conformity(value):
                self._busSubscriberClassesNames = list(value)
                self.update_update_informations()
            else:
                raise TypeError("busSubscriberClassesNames must be a list of names")
        else:
            raise PermissionError("readOnly class")

    @property
    def busSubscriberSourcesNames(self):
        return list(self._busSubscriberSourcesNames)

    @busSubscriberSourcesNames.setter
    def busSubscriberSourcesNames(self, value):
        if self.readOnly == False:
            if self.check_names_conformity(value):
                self._busSubscriberSourcesNames = list(value)
                self.update_update_informations()
            else:
                raise TypeError("busSubscriberSourcesNames must be a list of names")
        else:
            raise PermissionError("readOnly class")

    @property
    def busSubscriberMaxWaitingElements(self):
        return self._busSubscriberMaxWaitingElements

    @busSubscriberMaxWaitingElements.setter
    def busSubscriberMaxWaitingElements(self, value):
        if self.readOnly == False:
            if self.check_max_waiting_conformity(value):
                self._busSubscriberMaxWaitingElements = value
                self.update_update_informations()
            else:
                raise TypeError("busSubscriberMaxWaitingElements must be an int between 1 and BUS_WAITING_ELEMENTS_LIMIT")
        else:
            raise PermissionError("readOnly class")

    @property
    def busSubscriberHandler(self):
        return self._busSubscriberHandler

    @busSubscriberHandler.setter
    def busSubscriberHandler(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscriberIsRunning(self):
        return self._thread is not None and self._thread.is_alive()

    @busSubscriberIsRunning.setter
    def busSubscriberIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscriberIsOverloaded(self):
        return self._busSubscriberIsOverloaded

    @busSubscriberIsOverloaded.setter
    def busSubscriberIsOverloaded(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscriberWaitingCount(self):
        return len(self._waitingElements)

    @busSubscriberWaitingCount.setter
    def busSubscriberWaitingCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscriberHandledCount(self):
        return self._busSubscriberHandledCount

    @busSubscriberHandledCount.setter
    def busSubscriberHandledCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscriberFailedCount(self):
        return self._busSubscriberFailedCount

    @busSubscriberFailedCount.setter
    def busSubscriberFailedCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscriberLostCount(self):
        return self._busSubscriberLostCount

    @busSubscriberLostCount.setter
    def busSubscriberLostCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def busSubscriberLastFailure(self):
        return self._busSubscriberLastFailure

    @busSubscriberLastFailure.setter
    def busSubscriberLastFailure(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_busSubscriberName_conformity(self):
        """
            method used for check the busSubscriberName attribute conformity

                return:
                    bool
        """
        busSubscriberNameIsConform = False

        if self.check_attribute_type_conformity(self.busSubscriberName, str):
            busSubscriberNameIsConform = True

        return busSubscriberNameIsConform

    def check_busSubscriberClassesNames_conformity(self):
        """
            method used for check the busSubscriberClassesNames attribute conformity

                return:
                    bool
        """
        busSubscriberClassesNamesIsConform = False

        if self.check_names_conformity(self._busSubscriberClassesNames):
            busSubscriberClassesNamesIsConform = True

        return busSubscriberClassesNamesIsConform

    def check_busSubscriberSourcesNames_conformity(self):
        """
            method used for check the busSubscriberSourcesNames attribute conformity

                return:
                    bool
        """
        busSubscriberSourcesNamesIsConform = False

        if self.check_names_conformity(self._busSubscriberSourcesNames):
            busSubscriberSourcesNamesIsConform = True

        return busSubscriberSourcesNamesIsConform

    def check_busSubscriberMaxWaitingElements_conformity(self):
        """
            method used for check the busSubscriberMaxWaitingElements attribute conformity

                return:
                    bool
        """
        busSubscriberMaxWaitingElementsIsConform = False

        if self.check_max_waiting_conformity(self.busSubscriberMaxWaitingElements):
            busSubscriberMaxWaitingElementsIsConform = True

        return busSubscriberMaxWaitingElementsIsConform

    def check_attributes_conformity(self):
        """
            method used for check all attributes conformity of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_busSubscriberName_conformity()
                    and self.check_busSubscriberClassesNames_conformity()
                    and self.check_busSubscriberSourcesNames_conformity()
                    and self.check_busSubscriberMaxWaitingElements_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """methods written again by the daughters and the mods"""
    def is_element_wanted(self, element: MainClass):
        """
            method used for know if the subscriber wants an element: by default, from its class and its sourceName
            (called by the program which publishes: it must be fast)

                example:
                    class HotSubscriber(BusSubscriber):
                        def is_element_wanted(self, element):
                            return BusSubscriber.is_element_wanted(self, element) and element.eventLevel >= 2

                return:
                    bool
        """
        isWanted = True

        if self._busSubscriberClassesNames != [] and self.have_class(element, self._busSubscriberClassesNames) == False:
            isWanted = False

        if self._busSubscriberSourcesNames != [] and element.sourceName not in self._busSubscriberSourcesNames:
            isWanted = False

        return isWanted

    def on_element(self, element: MainClass):
        """
            method called for each element, in the thread of the subscriber: by default, it calls the function given to set_handler
            (all the subscribers receive the same element, not a copy: read it, do not change it)

                return:
                    None
        """
        if self._busSubscriberHandler is not None:
            self._busSubscriberHandler(element)

    """set methods"""
    def set_handler(self, handler):
        """
            method used for choose the function called for each element, it receives the element

                return:
                    bool (False if the class is locked or if it is not a function)
        """
        success = False

        if self.readOnly == False and callable(handler):
            self._busSubscriberHandler = handler
            success = True

        return success

    """methods used by the bus"""
    def start(self, reportFunction=None):
        """
            method used for start the thread of the subscriber
            (reportFunction: function of the bus, called with (operation, subscriber, element, reason) when an element is handled, failed or lost)

                return:
                    bool (False if the class is locked, or if its last work is not finished)
        """
        success = False

        with self._condition:
            if self.readOnly == False and self.busSubscriberIsRunning == False:
                self._reportFunction = reportFunction
                self._busSubscriberIsOverloaded = False

                try:
                    # daemon: the program can end without waiting for the subscriber
                    thread = threading.Thread(target=self.work, daemon=True)
                    self._stopIsRequested = False
                    thread.start()
                    self._thread = thread
                    success = True
                except Exception as error:
                    self._stopIsRequested = True

        return success

    def receive_element(self, element: MainClass):
        """
            method used for add an element to the waiting ones: the program which publishes never waits for the work of the subscriber
            (the beginning of an overload is reported only one time, then the lost elements are only counted)

                return:
                    bool (False if the element is lost)
        """
        success = False
        overloadBegins = False

        with self._condition:
            if self._stopIsRequested == False:
                if len(self._waitingElements) < self._busSubscriberMaxWaitingElements:
                    # the smallest one goes out first: the priority 3 becomes -3
                    heapq.heappush(self._waitingElements, (-element.priority, self._arrivalNumber, element))
                    self._arrivalNumber += 1
                    self._condition.notify()
                    success = True
                else:
                    self._busSubscriberLostCount += 1
                    overloadBegins = self._busSubscriberIsOverloaded == False
                    self._busSubscriberIsOverloaded = True

        if overloadBegins:
            self.report("lost", element, BUS_TOO_MANY_ELEMENTS)

        return success

    def request_stop(self):
        """
            method used for ask the end of the subscriber without waiting for it: it finishes its waiting elements, and it refuses the new ones

                return:
                    None
        """
        with self._condition:
            self._stopIsRequested = True
            self._condition.notify_all()

    def stop(self, timeout: float = BUS_STOP_TIMEOUT, finishElements: bool = True):
        """
            method used for stop the subscriber
                - timeout: maximum duration in seconds given to it for finish, after it the waiting elements are lost
                - finishElements: False for lose the waiting elements immediately
                - called by on_element itself: the subscriber can not wait for its own end, it ends just after

                return:
                    bool (False if on_element is still working after the timeout: the subscriber ends when it finishes)
        """
        success = True
        self.request_stop()

        if finishElements == False:
            self.forget_elements()

        thread = self._thread

        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout)

            if thread.is_alive():
                self.forget_elements()
                success = False

        return success

    def forget_elements(self):
        """
            method used for lose all the waiting elements

                return:
                    int (number of lost elements)
        """
        with self._condition:
            lostCount = len(self._waitingElements)
            self._waitingElements = []
            self._busSubscriberLostCount += lostCount

        return lostCount

    """work methods"""
    def work(self):
        """
            method used for treat the elements one after the other until the end of the subscriber

                return:
                    None
        """
        element = self.wait_element()

        while element is not None:
            self.treat_element(element)
            element = self.wait_element()

    def wait_element(self):
        """
            method used for wait for the next element: the thread sleeps during this time, it does not use the processor

                return:
                    MainClass (None at the end of the subscriber)
        """
        element = None

        with self._condition:
            while self._waitingElements == [] and self._stopIsRequested == False:
                self._condition.wait()

            if self._waitingElements != []:
                element = heapq.heappop(self._waitingElements)[2]

                if len(self._waitingElements) <= self._busSubscriberMaxWaitingElements * BUS_OVERLOAD_END_PART:
                    self._busSubscriberIsOverloaded = False

        return element

    def treat_element(self, element: MainClass):
        """
            method used for give an element to on_element: an error is counted and reported, it never stops the subscriber

                return:
                    bool
        """
        success = False

        try:
            self.on_element(element)
            self._busSubscriberHandledCount += 1
            success = True
        except Exception as error:
            self._busSubscriberFailedCount += 1
            self._busSubscriberLastFailure = type(error).__name__

        if success:
            self.report("handled", element)
        else:
            self.report("failed", element, self._busSubscriberLastFailure)

        return success

    def report(self, operation: str, element: MainClass, reason: str = ""):
        """
            method used for tell to the bus what happened to an element
            (operation: "handled", "failed" or "lost")

                return:
                    None
        """
        if self._reportFunction is not None:
            try:
                self._reportFunction(operation, self, element, reason)
            except Exception as error:
                # a mod can write the method of the bus again: its error never stops the subscriber
                pass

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
                    if key == "busSubscriberName":
                        self.busSubscriberName = updateData[key]
                        success = True

                    elif key == "busSubscriberClassesNames":
                        self.busSubscriberClassesNames = updateData[key]
                        success = True

                    elif key == "busSubscriberSourcesNames":
                        self.busSubscriberSourcesNames = updateData[key]
                        success = True

                    elif key == "busSubscriberMaxWaitingElements":
                        self.busSubscriberMaxWaitingElements = updateData[key]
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
            (only the settings are saved: the work in progress is not)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'busSubscriberName': self.busSubscriberName,
                    'busSubscriberClassesNames': self.busSubscriberClassesNames,
                    'busSubscriberSourcesNames': self.busSubscriberSourcesNames,
                    'busSubscriberMaxWaitingElements': self.busSubscriberMaxWaitingElements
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
                    self.busSubscriberName = data['busSubscriberName']
                    self.busSubscriberClassesNames = data['busSubscriberClassesNames']
                    self.busSubscriberSourcesNames = data['busSubscriberSourcesNames']
                    self.busSubscriberMaxWaitingElements = data['busSubscriberMaxWaitingElements']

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
                busSubscriberName: {self.busSubscriberName}\n\
                busSubscriberClassesNames: {self.busSubscriberClassesNames}\n\
                busSubscriberSourcesNames: {self.busSubscriberSourcesNames}\n\
                busSubscriberMaxWaitingElements: {self.busSubscriberMaxWaitingElements}\n\
                busSubscriberIsRunning: {self.busSubscriberIsRunning}\n")
        else:
            return NOT_CONFORM_TEXT
