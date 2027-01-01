"""extra import"""
import copy
import threading

"""core imports"""
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of element storage"
BASIC_CLASS_DESCRIPTION = "class which keeps elements (domiciles, devices...), in the memory of the program"

class ElementStorage(MainClass):
    """
        class which keeps elements (domiciles, devices...), in the memory of the program

            an element is a dict with a key "uuid" (str): the storage does not look at the other keys, the manager which uses it builds its instances

            everything is lost at the end of the program: for keep the elements, a daughter writes them somewhere (see EncryptedElementStorage)

            for write a daughter, two ways:
                one file or one text: write again read_data, write_data and is_ready
                a database: write again is_ready, read_elements, read_element, save_element, change_element and remove_element

            no method raises an exception, they return None or False if the elements can not be read or written

            heritage:
                MainClass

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

                storageName: str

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

                storage informations:
                    storageName: name of the storage, written in its events, example: "domiciles" (str)
                    storageIsOpen: allow to know if the storage was opened (bool) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ElementStorage)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ElementStorage)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ElementStorage)

                check methods:
                    check_storageName_conformity: method used for check the storageName attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                methods written again by the daughters:
                    is_ready: method used for know if the elements can be read and written now (return: bool)
                    read_data: method used for read all the elements (return: dict ({"elements": list(dict)}, None if they can not be read))
                    write_data: method used for write all the elements (return: bool)
                    get_data_version: method used for know if the elements changed since the last reading (return: str (None if the elements must be read again))
                    change_data: method used for read the data, change it and write it, without another change at the same time (return: bool (False if nothing is written))

                elements methods:
                    check_element_conformity: method used for check if a value can be kept: a dict with a uuid (return: bool)
                    read_elements: method used for read the elements, in the order of their creation (return: list(dict) (None if they can not be read: it does not mean that there is no element))
                    read_element: method used for read one element (return: dict (None if it does not exist or if it can not be read))
                    save_element: method used for add an element, or replace the one with the same uuid (return: bool)
                    change_element: method used for read an element, change it and write it, without another change at the same time (return: bool (False if the element does not exist or if nothing is written))
                    remove_element: method used for remove an element (return: bool (False if the element does not exist))
                    put_element: method used by save_element for change the data (return: bool)
                    modify_element: method used by change_element for change the data (return: bool)
                    take_element: method used by remove_element for change the data (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, storageName: str = "", id: int = 0, readOnly: bool = True, classType: str = "ElementStorage", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ElementStorage", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(storageName, str):
                self._storageName = storageName
                # values which only exist in the current program, never saved
                self._storedData = {"elements": []}
                self._storageLock = threading.RLock()
            else:
                raise TypeError("storageName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def storageName(self):
        return self._storageName

    @storageName.setter
    def storageName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._storageName = value
                self.update_update_informations()
            else:
                raise TypeError("storageName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def storageIsOpen(self):
        # the memory of the program is always open
        return True

    @storageIsOpen.setter
    def storageIsOpen(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_storageName_conformity(self):
        """
            method used for check the storageName attribute conformity

                return:
                    bool
        """
        storageNameIsConform = False

        if self.check_attribute_type_conformity(self.storageName, str):
            storageNameIsConform = True

        return storageNameIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_storageName_conformity():
                attributesAreConform = True

        return attributesAreConform

    """methods written again by the daughters"""
    def is_ready(self):
        """
            method used for know if the elements can be read and written now

                return:
                    bool
        """
        return True

    def read_data(self):
        """
            method used for read all the elements

                return:
                    dict ({"elements": list(dict)}, None if they can not be read)
        """
        return self._storedData

    def write_data(self, data: dict):
        """
            method used for write all the elements

                return:
                    bool
        """
        self._storedData = data

        return True

    def get_data_version(self):
        """
            method used for know if the elements changed since the last reading, without reading them again
            (a daughter can write it again: the version must be different after each change, even by another program)

                return:
                    str (None if the storage can not know it: the elements must be read again)
        """
        return None

    def change_data(self, method, *values):
        """
            method used for read the data, change it and write it, without another change at the same time
            (method: it receives the data then the values, and returns True if the data must be written)

                return:
                    bool (False if nothing is written)
        """
        success = False

        with self._storageLock:
            data = self.read_data()

            if data is not None:
                # a copy: if the writing fails, the previous data did not change
                data = copy.deepcopy(data)

                if method(data, *values):
                    success = self.write_data(data)

        return success

    """elements methods"""
    def check_element_conformity(self, element: dict):
        """
            method used for check if a value can be kept: a dict with a uuid

                return:
                    bool
        """
        return self.check_attribute_type_conformity(element, dict) and self.check_attribute_type_conformity(element.get("uuid"), str) and element["uuid"] != ""

    def read_elements(self):
        """
            method used for read the elements, in the order of their creation

                return:
                    list(dict) (None if they can not be read: it does not mean that there is no element)
        """
        elements = None
        data = self.read_data()

        if data is not None:
            elements = copy.deepcopy(data["elements"])

        return elements

    def read_element(self, elementUuid: str):
        """
            method used for read one element

                return:
                    dict (None if it does not exist or if it can not be read)
        """
        foundElement = None

        for element in self.read_elements() or []:
            if element["uuid"] == elementUuid:
                foundElement = element

        return foundElement

    def save_element(self, element: dict):
        """
            method used for add an element, or replace the one with the same uuid

                return:
                    bool
        """
        success = False

        if self.check_element_conformity(element):
            success = self.change_data(self.put_element, copy.deepcopy(element))

        return success

    def change_element(self, elementUuid: str, method):
        """
            method used for read an element, change it and write it, without another change at the same time
            (method: it receives a copy of the element and returns the element to write, None for write nothing)

                return:
                    bool (False if the element does not exist or if nothing is written)
        """
        return self.change_data(self.modify_element, elementUuid, method)

    def remove_element(self, elementUuid: str):
        """
            method used for remove an element

                return:
                    bool (False if the element does not exist)
        """
        return self.change_data(self.take_element, elementUuid)

    def put_element(self, data: dict, element: dict):
        """
            method used by save_element for change the data

                return:
                    bool
        """
        uuids = [savedElement["uuid"] for savedElement in data["elements"]]

        if element["uuid"] in uuids:
            data["elements"][uuids.index(element["uuid"])] = element
        else:
            data["elements"].append(element)

        return True

    def modify_element(self, data: dict, elementUuid: str, method):
        """
            method used by change_element for change the data

                return:
                    bool
        """
        success = False

        for element in data["elements"]:
            if element["uuid"] == elementUuid and success == False:
                try:
                    newElement = method(copy.deepcopy(element))
                except Exception as error:
                    # the text of the error can contain the element: it is not kept
                    newElement = None

                # an element never takes the place of another one
                if self.check_element_conformity(newElement) and newElement["uuid"] == elementUuid:
                    success = self.put_element(data, newElement)

        return success

    def take_element(self, data: dict, elementUuid: str):
        """
            method used by remove_element for change the data

                return:
                    bool
        """
        elementsCount = len(data["elements"])
        data["elements"] = [element for element in data["elements"] if element["uuid"] != elementUuid]

        return len(data["elements"]) < elementsCount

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
                    if key == "storageName":
                        self.storageName = updateData[key]
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'storageName': self.storageName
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
                    self.storageName = data['storageName']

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
                storageName: {self.storageName}\n")
        else:
            return NOT_CONFORM_TEXT