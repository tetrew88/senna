"""core imports"""
from classes.storages.elementManager import *
from classes.tools.personTools.personTool import PersonTool

"""basic values"""
BASIC_DESCRIPTION = "instance of person element manager"
BASIC_CLASS_DESCRIPTION = "mother of the managers of the persons, of their preferences and of the accesses of the programs"

class PersonElementManager(ElementManager):
    """
        mother of the managers of the persons, of their preferences and of the accesses of the programs

            it reads the elements of a storage shared by several programs, and creates the events
            a daughter gives the class of its elements with get_element_class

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

                notifications informations:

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonElementManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonElementManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonElementManager)

                elements methods:
                    get_element_class: method written again by the daughters: class of the elements kept by the manager (return: type)
                    get_element_key: method used for get the name which identifies an element in the storage: its uuid, a daughter can choose another value (return: str)
                    read_instances: method used for read the elements, also the ones written by the other programs (return: dict ({key: element}) ({} if they can not be read, see is_available))
                    get_elements: method used for get a copy of all the elements, in the order of their creation (return: list)
                    get_element: method used for get a copy of an element (return: element (None if it is unknown))
                    copy_element: method used for copy an element, with its uuid (clone gives another one): the copy can be modified (return: element)

                storage methods:
                    put_record: method used in a method given to change_data of the storage: it adds an element, or replaces the one with the same key (return: bool (False if the element is not conform: nothing must be written))
                    find_record: method used in a method given to change_data of the storage: it gives the record of an element (return: dict (None if it is unknown))

                event methods:
                    get_event_text: method used for get the text of an event written in the log, with the name of its element (return: str)
                    emit_element_event: method used for create an event about an element and emit it: it is written in the log and given to on_event (return: bool (False if on_event failed))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "PersonElementManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonElementManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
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

            # last reading of the storage: (version of its data, {key: element}). Never saved
            self._lastReading = (None, {})

        except Exception as error:
            raise error

    ###Properties###
    ###methods###
    """elements methods"""
    def get_element_class(self):
        """
            method written again by the daughters: class of the elements kept by the manager

                return:
                    type
        """
        return MainClass

    def get_element_key(self, element):
        """
            method used for get the name which identifies an element in the storage: its uuid, a daughter can choose another value

                return:
                    str
        """
        return element.uuid

    def read_instances(self):
        """
            method used for read the elements, also the ones written by the other programs
            (the storage is only read again if it changed: it can be called often. Never give these instances: see get_elements)

                return:
                    dict ({key: element}) ({} if they can not be read, see is_available)
        """
        instances = {}

        if self.managerIsOpen:
            # before the reading: if another program writes at the same time, the next call reads again
            version = self._elementStorage.get_data_version()
            lastVersion, instances = self._lastReading

            if version is None or version != lastVersion:
                records = self._elementStorage.read_elements()
                instances = {}

                for record in records or []:
                    instance = PersonTool.build_instance(record, self.get_element_class())

                    # another key: the record is mixed with another one
                    if instance is not None and self.get_element_key(instance) == record["uuid"]:
                        instances[record["uuid"]] = instance

                if records is not None:
                    self._lastReading = (version, instances)

        return instances

    def get_elements(self):
        """
            method used for get a copy of all the elements, in the order of their creation

                return:
                    list
        """
        return [self.copy_element(instance) for instance in self.read_instances().values()]

    def get_element(self, elementKey: str):
        """
            method used for get a copy of an element

                return:
                    element (None if it is unknown)
        """
        element = None

        if self.check_attribute_type_conformity(elementKey, str):
            element = self.read_instances().get(elementKey)

        if element is not None:
            element = self.copy_element(element)

        return element

    def copy_element(self, element):
        """
            method used for copy an element, with its uuid (clone gives another one): the copy can be modified

                return:
                    element
        """
        return type(element).__init_from_dict__({**element.to_dict(), "readOnly": False})

    """storage methods"""
    def put_record(self, data: dict, element, lastRecord: dict = None):
        """
            method used in a method given to change_data of the storage: it adds an element, or replaces the one with the same key

                return:
                    bool (False if the element is not conform: nothing must be written)
        """
        success = False
        record = PersonTool.get_record(element, self.get_element_class(), self.get_element_key(element), lastRecord)

        if record != {}:
            for index, savedRecord in enumerate(data["elements"]):
                if savedRecord["uuid"] == record["uuid"]:
                    data["elements"][index] = record
                    success = True

            if success == False:
                data["elements"].append(record)
                success = True

        return success

    def find_record(self, data: dict, elementKey: str):
        """
            method used in a method given to change_data of the storage: it gives the record of an element

                return:
                    dict (None if it is unknown)
        """
        foundRecord = None

        for record in data["elements"]:
            if record["uuid"] == elementKey:
                foundRecord = record

        return foundRecord

    """event methods"""
    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of its element
            (never the value of an information: it is private)

                return:
                    str
        """
        names = [getattr(event, name, "") for name in ["targetPersonName", "targetPersonPreferenceName", "targetPersonAuthorizationReader", "changedPersonInformation", "changedPersonInformationState", "changedPersonAuthorizationInformation", "changedPersonAuthorizationState", "refusedPersonAuthorizationInformation"]]
        text = ", ".join(name for name in names if name != "")

        if text == "":
            text = ElementManager.get_event_text(self, event)
        else:
            text = f"{event.event}: {text}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def emit_element_event(self, operation: str, element=None, subEvent: str = "", **values):
        """
            method used for create an event about an element and emit it: it is written in the log and given to on_event
                - element: None if it is unknown
                - values: attributes which only exist in this event, for example changedPersonInformation

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)

        if element is not None:
            event.set_target_from_instance(element)

        return self.emit_event(event)
