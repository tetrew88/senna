"""core imports"""
from globalValues import SHARED_ELEMENT_NOT_CHANGED
from globalValues import SHARED_ELEMENT_NOT_CONFORM
from globalValues import SHARED_ELEMENT_NOT_SAVED
from globalValues import SHARED_ELEMENT_STORAGE_NOT_READY
from globalValues import SHARED_ELEMENT_TOO_MANY
from classes.mainClass import MainClass
from classes.storages.elementManager import *
from classes.storages.encryptedElementStorage import EncryptedElementStorage

"""basic values"""
BASIC_DESCRIPTION = "instance of shared element manager"
BASIC_CLASS_DESCRIPTION = "class mother of the managers which share small elements between the programs of the computer: notes, timers..."

class SharedElementManager(ElementManager):
    """
        class mother of the managers which share small elements between the programs of the computer: notes, timers...:

            the storage is the meeting point of the programs of the computer: each one has its own manager, and sees at once the changes of the others
            a daughter only says which class it keeps (get_element_class) and gives its events (get_event_classes)

            an element written by the mod of another program is kept complete: here it is shown as its mother

            heritage:
                MainClass
                ElementManager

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

                managerName: str
                logFilePath: str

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

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: SharedElementManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: SharedElementManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: SharedElementManager)

                methods written again by the daughters:
                    get_element_class: method used for get the class of the elements kept by the manager (its daughters are accepted with it) (return: class)
                    get_max_elements_count: method used for get the maximum number of elements kept: a new one is refused after it (return: int (0: no limit))
                    check_element_before_adding: method used for check if an element is complete enough to be kept (example: a note without text is refused) (return: bool)

                opening methods:
                    open_encrypted_storage: method used for keep the elements in an encrypted file, shared with the other programs of the user (return: bool)

                get methods:
                    get_elements: method used for get the elements, in the order of their creation (the expired ones are not given) (return: list ([] if they can not be read))
                    get_element: method used for get an element (return: the element (None if it is unknown))

                changing methods:
                    add_element: method used for keep a new element (return: bool (False if it is not conform, already kept, if there are too many elements, or if it can not be saved))
                    change_element: method used for change an element and save it, without another change at the same time: no event is sent, see update_element (return: the changed element (None if it is unknown, if the method refused, or if it can not be saved))
                    execute_element_change: method used for change an element, save it and send its event (return: bool)
                    update_element: method used for change attributes of an element: the keys are the names of the attributes (return: bool)
                    write_attributes: method used by update_element for change the element (return: bool)

                removing methods:
                    remove_element: method used for remove an element for everybody (return: bool (False if it is unknown or if the storage can not be written))
                    erase_elements: method used for erase several elements with only one writing (return: int (number of removed elements, 0 if the storage can not be written))

                storage methods:
                    put_element: method used by add_element for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written))
                    take_elements: method used by erase_elements for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written: another program has already removed them))

                record methods:
                    get_class_from_name: method used for get a class from its name: the class of the elements, or one of its daughters (return: class (None if the name is unknown))
                    get_element_record: method used for get the dict to save for an element: its data and the names of its classes (return: dict (None if it is not conform))
                    build_element: method used for build again an element from its record, with the first of its classes which is known (return: the element (None if the record is damaged))
                    is_record_expired: method used for know if the element of a record is expired (a damaged record is kept: nothing is erased alone) (return: bool)

                event methods:
                    emit_element_event: method used for create an event about an element and emit it: it is written in the log and given to on_event (return: bool (False if there is no event or if on_event failed))
    """

    # last reading of the storage: (version of its data, records), a screen asks the elements each second. Never saved
    _lastReading = (None, [])

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "SharedElementManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SharedElementManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            ElementManager.__init__(self,
                                    managerName=managerName,
                                    logFilePath=logFilePath,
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
        except Exception as error:
            raise error

    ###methods###
    """methods written again by the daughters"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager (its daughters are accepted with it)

                return:
                    class
        """
        return MainClass

    def get_max_elements_count(self):
        """
            method used for get the maximum number of elements kept: a new one is refused after it

                return:
                    int (0: no limit)
        """
        return 0

    def check_element_before_adding(self, element: MainClass):
        """
            method used for check if an element is complete enough to be kept (example: a note without text is refused)

                return:
                    bool
        """
        return True

    """opening methods"""
    def open_encrypted_storage(self, storagePath: str):
        """
            method used for keep the elements in an encrypted file, shared with the other programs of the user
            (if it can not be read, nothing is kept: see is_available)

                return:
                    bool
        """
        storage = EncryptedElementStorage(storageName=self.managerName, storagePath=storagePath)
        storage.open()

        return self.open(storage)

    """get methods"""
    def get_elements(self):
        """
            method used for get the elements, in the order of their creation (the expired ones are not given)

                return:
                    list ([] if they can not be read)
        """
        elements = []

        if self.managerIsOpen:
            # before the reading: if another program writes at the same time, the next call reads again
            version = self._elementStorage.get_data_version()
            lastVersion, records = self._lastReading

            if version is None or version != lastVersion:
                records = self._elementStorage.read_elements()

                if records is None:
                    records = []
                else:
                    self._lastReading = (version, records)

            for record in records:
                element = self.build_element(record)

                if element is not None and element.isExpired == False:
                    elements.append(element)

        return elements

    def get_element(self, elementUuid: str):
        """
            method used for get an element

                return:
                    the element (None if it is unknown)
        """
        foundElement = None

        for element in self.get_elements():
            if element.uuid == elementUuid:
                foundElement = element

        return foundElement

    """changing methods"""
    def add_element(self, element: MainClass):
        """
            method used for keep a new element

                return:
                    bool (False if it is not conform, already kept, if there are too many elements, or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(element, self.get_element_class()) == False or element.check_conformity() == False:
                self.emit_element_event("failedRegister", None, SHARED_ELEMENT_NOT_CONFORM)
            elif self.check_element_before_adding(element) == False:
                self.emit_element_event("failedRegister", element, SHARED_ELEMENT_NOT_CONFORM)
            elif self.managerIsOpen == False:
                self.emit_element_event("failedRegister", element, SHARED_ELEMENT_STORAGE_NOT_READY)
            else:
                # filled by put_element
                answer = {"reason": SHARED_ELEMENT_NOT_SAVED}
                success = self._elementStorage.change_data(self.put_element, element, answer)

                if success:
                    self.emit_element_event("registered", element)
                else:
                    self.emit_element_event("failedRegister", element, answer["reason"])

        return success

    def change_element(self, elementUuid: str, method, *values):
        """
            method used for change an element and save it, without another change at the same time: no event is sent, see update_element
            (method: it receives the element, unlocked, then the values, and returns True if the element must be written)

                return:
                    the changed element (None if it is unknown, if the method refused, or if it can not be saved)
        """
        changedElements = []

        def change_record(record: dict):
            newRecord = None
            element = self.build_element(record)

            if element is not None:
                element.unlock()

                if method(element, *values):
                    newRecord = self.get_element_record(element, record)

                    if newRecord is not None:
                        changedElements.append(element)

            return newRecord

        changedElement = None

        if self.readOnly == False and self.managerIsOpen:
            if self._elementStorage.change_element(elementUuid, change_record):
                changedElement = changedElements[0]

        return changedElement

    def execute_element_change(self, elementUuid: str, operation: str, failedOperation: str, method, *values):
        """
            method used for change an element, save it and send its event
            (operation and failedOperation: keys of get_event_classes, method: see change_element)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            element = self.get_element(elementUuid)

            if element is None:
                self.emit_element_event("notFound")
            else:
                changedElement = self.change_element(elementUuid, method, *values)

                if changedElement is None:
                    self.emit_element_event(failedOperation, element, SHARED_ELEMENT_NOT_CHANGED)
                else:
                    self.emit_element_event(operation, changedElement)
                    success = True

        return success

    def update_element(self, elementUuid: str, updateData: dict):
        """
            method used for change attributes of an element: the keys are the names of the attributes
            (if one value is refused, nothing changes)

                return:
                    bool
        """
        return self.execute_element_change(elementUuid, "updated", "failedUpdate", self.write_attributes, updateData)

    def write_attributes(self, element: MainClass, updateData: dict):
        """
            method used by update_element for change the element

                return:
                    bool
        """
        return element.update(updateData) and self.check_element_before_adding(element)

    """removing methods"""
    def remove_element(self, elementUuid: str):
        """
            method used for remove an element for everybody

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        success = False

        if self.readOnly == False:
            element = self.get_element(elementUuid)

            if element is None:
                self.emit_element_event("notFound")
            else:
                success = self.erase_elements([element]) == 1

        return success

    def erase_elements(self, elements: list):
        """
            method used for erase several elements with only one writing

                return:
                    int (number of removed elements, 0 if the storage can not be written)
        """
        removedCount = 0

        if self.readOnly == False and elements != []:
            success = self._elementStorage.change_data(self.take_elements, [element.uuid for element in elements])

            for element in elements:
                if success:
                    self.emit_element_event("unregistered", element)
                    removedCount = removedCount + 1
                else:
                    self.emit_element_event("failedUnregister", element, SHARED_ELEMENT_NOT_SAVED)

        return removedCount

    """storage methods"""
    def put_element(self, data: dict, element: MainClass, answer: dict):
        """
            method used by add_element for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written)
        """
        success = False
        # the expired elements leave their place
        data["elements"] = [record for record in data["elements"] if self.is_record_expired(record) == False]
        record = self.get_element_record(element)

        if record is None or element.uuid in [savedRecord["uuid"] for savedRecord in data["elements"]]:
            answer["reason"] = SHARED_ELEMENT_NOT_CONFORM
        elif 0 < self.get_max_elements_count() <= len(data["elements"]):
            answer["reason"] = SHARED_ELEMENT_TOO_MANY
        else:
            data["elements"].append(record)
            success = True

        return success

    def take_elements(self, data: dict, elementsUuids: list):
        """
            method used by erase_elements for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written: another program has already removed them)
        """
        elementsCount = len(data["elements"])
        data["elements"] = [record for record in data["elements"] if record["uuid"] not in elementsUuids]

        return len(data["elements"]) < elementsCount

    """record methods"""
    def get_class_from_name(self, className: str):
        """
            method used for get a class from its name: the class of the elements, or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        foundClass = None
        classesToSearch = [self.get_element_class()]

        while classesToSearch != [] and foundClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == className:
                foundClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return foundClass

    def get_element_record(self, element: MainClass, lastRecord: dict = None):
        """
            method used for get the dict to save for an element: its data and the names of its classes
            (lastRecord: record from which it was built. If its class was unknown, its name and its own informations are kept)

                return:
                    dict (None if it is not conform)
        """
        record = None

        try:
            elementData = element.to_dict()
            # __mro__: the class, then its mother, then the mother of its mother...
            classesNames = [currentClass.__name__ for currentClass in type(element).__mro__ if issubclass(currentClass, self.get_element_class())]

            if elementData != {}:
                # class of a mod loaded with one of its mothers: nothing of the mod is lost
                if lastRecord is not None and classesNames[0] in lastRecord["elementClassesNames"][1:]:
                    classesNames = lastRecord["elementClassesNames"].copy()
                    elementData = {**lastRecord["elementData"], **elementData}

                record = {"uuid": element.uuid, "elementClassesNames": classesNames, "elementData": elementData}
        except Exception as error:
            # damaged lastRecord, or error in the to_dict of a mod
            record = None

        return record

    def build_element(self, record: dict):
        """
            method used for build again an element from its record, with the first of its classes which is known

                return:
                    the element (None if the record is damaged)
        """
        element = None

        try:
            # copy: the record of the caller does not change
            elementData = {**record["elementData"]}

            for className in record["elementClassesNames"]:
                foundClass = self.get_class_from_name(className)

                if foundClass is not None and element is None:
                    try:
                        element = foundClass.__init_from_dict__(elementData)
                    except Exception as error:
                        element = None

            # another uuid: the record is mixed with another one
            if element is not None and element.uuid != record["uuid"]:
                element = None
        except Exception as error:
            element = None

        return element

    def is_record_expired(self, record: dict):
        """
            method used for know if the element of a record is expired (a damaged record is kept: nothing is erased alone)

                return:
                    bool
        """
        element = self.build_element(record)

        return element is not None and element.isExpired

    """event methods"""
    def emit_element_event(self, operation: str, element: MainClass = None, subEvent: str = "", **values):
        """
            method used for create an event about an element and emit it: it is written in the log and given to on_event
                - operation: key of get_event_classes: registered, updated, unregistered, failedRegister, failedUpdate, failedUnregister, notFound... (nothing is sent if the daughter does not give it)
                - element: None if it is unknown
                - values: attributes which only exist in this event

                return:
                    bool (False if there is no event or if on_event failed)
        """
        success = False
        eventClass = self.get_event_classes().get(operation)

        if eventClass is not None:
            event = eventClass(subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)

            if element is not None:
                event.set_target_from_instance(element)

            success = self.emit_event(event)

        return success
