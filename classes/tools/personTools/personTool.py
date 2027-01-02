"""extra import"""
import re

"""core imports"""
from classes.persons.person import Person
from classes.tools.timeTools.timeTool import TimeTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of person tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a person tool"

class PersonTool(Tool):
    """
        class contained all basic information/functinality of a person tool

            (it saves and loads the persons, their preferences and the accesses of the programs, and reads the dates: it keeps nothing, see PersonManager)

            example:
                record = PersonTool.get_record(person)                     # dict to save
                person = PersonTool.build_instance(record, Person)         # the same person
                PersonTool.read_date("8/3/2019")                           # 2019-03-08

            heritage:
                MainClass
                Tool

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

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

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

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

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
                    get_class: method used for get a class from its name: a class, or one of its daughters (return: class (None if the name is unknown))
                    get_record: method used for get the dict to save for a person, a preference or an access: its data and the names of its classes (return: dict ({} if it is not conform))
                    build_instance: method used for build again an instance from its record, with the first of its classes which is known (return: instance (None if the record is damaged))
                    read_date: method used for change a date written by the user into a date like 2019-03-08 (return: str ("" if it is not a date))
                    get_date_text: method used for write a date for the user, like 08/03/2019 (return: str)
                    sort_persons: method used for sort persons, in the order of the alphabet (return: list(Person))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "personTool", toolName: str = "PersonTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "PersonTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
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

    ###static methods###
    """class methods"""
    @staticmethod
    def get_class(className: str, motherClass: type):
        """
            method used for get a class from its name: the mother, or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        foundClass = None
        classesToSearch = [motherClass]

        while classesToSearch != [] and foundClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == className:
                foundClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return foundClass

    """record methods"""
    @staticmethod
    def get_record(instance, motherClass: type = Person, recordUuid: str = "", lastRecord: dict = None):
        """
            method used for get the dict to save for a person, a preference or an access: its data and the names of its classes
                - recordUuid: name which identifies the record, "" for the uuid of the instance
                - lastRecord: record from which it was built. If its class was unknown (mod of another program), its name and its own informations are kept
                - the data is private: the record must be saved in an encrypted file

                return:
                    dict ({} if it is not conform)
        """
        record = {}

        try:
            data = instance.to_dict()
            # __mro__: the class, then its mother, then the mother of its mother...
            classesNames = [currentClass.__name__ for currentClass in type(instance).__mro__ if issubclass(currentClass, motherClass)]

            if classesNames != [] and data != {}:
                # class of a mod loaded with one of its mothers: nothing of the mod is lost
                if lastRecord is not None and classesNames[0] in lastRecord["classesNames"][1:]:
                    classesNames = lastRecord["classesNames"].copy()
                    data = {**lastRecord["data"], **data}

                record = {"uuid": recordUuid or instance.uuid, "classesNames": classesNames, "data": data}
        except Exception as error:
            # damaged lastRecord, or error in the to_dict of a mod
            record = {}

        return record

    @staticmethod
    def build_instance(record: dict, motherClass: type = Person):
        """
            method used for build again an instance from its record, with the first of its classes which is known
            (the class of a mod of another program is replaced by its mother)

                return:
                    instance of motherClass (None if the record is damaged)
        """
        instance = None

        try:
            for className in record["classesNames"]:
                foundClass = PersonTool.get_class(className, motherClass)

                if foundClass is not None and instance is None:
                    try:
                        instance = foundClass.__init_from_dict__({**record["data"]})
                    except Exception as error:
                        instance = None
        except Exception as error:
            instance = None

        return instance

    """date methods"""
    @staticmethod
    def read_date(text: str):
        """
            method used for change a date written by the user into a date like 2019-03-08
            (accepted: 8/3/2019, 08.03.2019, 08-03-2019 and 2019-03-08. The year has always 4 figures: nobody has to guess its century)

                return:
                    str ("" if it is not a date)
        """
        isoDate = ""

        if PersonTool.check_attribute_type_conformity(text, str):
            parts = re.split(r"[-/. ]", text.strip())

            if len(parts) == 3:
                if len(parts[0]) != 4:
                    parts.reverse()

                isoDate = f"{parts[0]}-{parts[1].rjust(2, '0')}-{parts[2].rjust(2, '0')}"

            if TimeTool.check_date_conformity(isoDate) == False:
                isoDate = ""

        return isoDate

    @staticmethod
    def get_date_text(isoDate: str):
        """
            method used for write a date for the user, like 08/03/2019

                return:
                    str ("" if the date is not conform)
        """
        text = ""

        if TimeTool.check_date_conformity(isoDate):
            text = "/".join(reversed(isoDate.split("-")))

        return text

    """sort methods"""
    @staticmethod
    def sort_persons(persons: list):
        """
            method used for sort persons in the order of the alphabet, for show them (the other values are ignored)

                return:
                    list(Person)
        """
        conformPersons = []

        if PersonTool.check_attribute_type_conformity(persons, list):
            conformPersons = [person for person in persons if PersonTool.check_attribute_type_conformity(person, Person)]

        return sorted(conformPersons, key=lambda person: person.personName.casefold())
