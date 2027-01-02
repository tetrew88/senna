"""extra import"""
import copy

"""core imports"""
from globalValues import PERSON_ACCESS_ALLOWED
from globalValues import PERSON_ACCESS_ASKED
from globalValues import PERSON_ACCESS_KINDS
from globalValues import PERSON_ACCESS_KIND_APPLICATION
from globalValues import PERSON_ACCESS_REFUSED
from classes.persons.person import Person
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of person access"
BASIC_CLASS_DESCRIPTION = "class which describes what a program can read about the persons: an application, a mod or another system"

class PersonAccess(MainClass):
    """
        class which describes what a program can read about the persons: an application, a mod or another system

            everything is refused before the choice of the administrator: see PersonAccessManager, which keeps and checks the accesses

            example:
                access = PersonAccess(personAccessReader="meteo", personAccessKind="application", personAccessAllowedInformations=["language"])
                access.get_state("language")       -> "allowed"
                access.get_state("age")            -> "refused"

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

                personAccessReader: str
                personAccessKind: str
                personAccessAllowedInformations: list
                personAccessAskedInformations: list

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

                access informations:
                    personAccessReader: name of the program which reads (str)
                    personAccessKind: kind of program: application, mod or system (str)
                    personAccessAllowedInformations: informations and preferences that the program can read (list)
                    personAccessAskedInformations: informations and preferences that the program asks, without answer of the administrator (list)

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
                    check_informations_conformity: method used for check if a value can be a list of names of informations (return: bool)
                    get_access_name: method used for get the name which identifies a program (return: str)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonAccess)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonAccess)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonAccess)

                check methods:
                    check_personAccessReader_conformity: method used for check the conformity of the personAccessReader attribute (return: bool)
                    check_personAccessKind_conformity: method used for check the conformity of the personAccessKind attribute (return: bool)
                    check_personAccessAllowedInformations_conformity: method used for check the conformity of the personAccessAllowedInformations attribute (return: bool)
                    check_personAccessAskedInformations_conformity: method used for check the conformity of the personAccessAskedInformations attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                access methods:
                    get_state: method used for know what the program can do with an information (return: str (allowed, asked, or refused))
                    set_state: method used for change what the program can do with an information (return: bool (False if the class is locked or if a value is not conform))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, personAccessReader: str = "", personAccessKind: str = PERSON_ACCESS_KIND_APPLICATION, personAccessAllowedInformations: list = None, personAccessAskedInformations: list = None, id: int = 0, readOnly: bool = True, classType: str = "PersonAccess", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonAccess", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # None: a list or a dict written in the parameters would be shared by all the instances
            if personAccessAllowedInformations is None:
                personAccessAllowedInformations = []

            if personAccessAskedInformations is None:
                personAccessAskedInformations = []

            if personAccessReader == "" or Person.check_name_conformity(personAccessReader):
                if self.check_attribute_type_conformity(personAccessKind, str) and personAccessKind in PERSON_ACCESS_KINDS:
                    if self.check_informations_conformity(personAccessAllowedInformations):
                        if self.check_informations_conformity(personAccessAskedInformations):
                            self._personAccessReader = personAccessReader
                            self._personAccessKind = personAccessKind
                            self._personAccessAllowedInformations = copy.deepcopy(personAccessAllowedInformations)
                            self._personAccessAskedInformations = copy.deepcopy(personAccessAskedInformations)
                        else:
                            raise TypeError("personAccessAskedInformations must be a list of different names")
                    else:
                        raise TypeError("personAccessAllowedInformations must be a list of different names")
                else:
                    raise TypeError("personAccessKind must be one of PERSON_ACCESS_KINDS")
            else:
                raise TypeError("personAccessReader must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_informations_conformity(informations):
        """
            method used for check if a value can be a list of names of informations, all different

                return:
                    bool
        """
        informationsAreConform = False

        if MainClass.check_attribute_type_conformity(informations, list):
            informationsAreConform = all(Person.check_preference_name_conformity(name) for name in informations) and len(set(informations)) == len(informations)

        return informationsAreConform

    """name methods"""
    @staticmethod
    def get_access_name(kind: str, readerName: str):
        """
            method used for get the name which identifies a program: an application and a mod can have the same name

                example:
                    PersonAccess.get_access_name("application", "meteo")     # application:meteo

                return:
                    str
        """
        return f"{kind}:{readerName}"

    ###Properties###
    @property
    def personAccessReader(self):
        return self._personAccessReader

    @personAccessReader.setter
    def personAccessReader(self, value):
        if self.readOnly == False:
            if value == "" or Person.check_name_conformity(value):
                self._personAccessReader = value
                self.update_update_informations()
            else:
                raise TypeError("personAccessReader must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personAccessKind(self):
        return self._personAccessKind

    @personAccessKind.setter
    def personAccessKind(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str) and value in PERSON_ACCESS_KINDS:
                self._personAccessKind = value
                self.update_update_informations()
            else:
                raise TypeError("personAccessKind must be one of PERSON_ACCESS_KINDS")
        else:
            raise PermissionError("readOnly class")

    @property
    def personAccessAllowedInformations(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personAccessAllowedInformations)

    @personAccessAllowedInformations.setter
    def personAccessAllowedInformations(self, value):
        if self.readOnly == False:
            if self.check_informations_conformity(value):
                self._personAccessAllowedInformations = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personAccessAllowedInformations must be a list of different names")
        else:
            raise PermissionError("readOnly class")

    @property
    def personAccessAskedInformations(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personAccessAskedInformations)

    @personAccessAskedInformations.setter
    def personAccessAskedInformations(self, value):
        if self.readOnly == False:
            if self.check_informations_conformity(value):
                self._personAccessAskedInformations = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personAccessAskedInformations must be a list of different names")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_personAccessReader_conformity(self):
        """
            method used for check the personAccessReader attribute conformity

                return:
                    bool
        """
        personAccessReaderIsConform = False

        if self._personAccessReader == "" or Person.check_name_conformity(self._personAccessReader):
            personAccessReaderIsConform = True

        return personAccessReaderIsConform

    def check_personAccessKind_conformity(self):
        """
            method used for check the personAccessKind attribute conformity

                return:
                    bool
        """
        personAccessKindIsConform = False

        if self.check_attribute_type_conformity(self._personAccessKind, str) and self._personAccessKind in PERSON_ACCESS_KINDS:
            personAccessKindIsConform = True

        return personAccessKindIsConform

    def check_personAccessAllowedInformations_conformity(self):
        """
            method used for check the personAccessAllowedInformations attribute conformity

                return:
                    bool
        """
        personAccessAllowedInformationsIsConform = False

        if self.check_informations_conformity(self._personAccessAllowedInformations):
            personAccessAllowedInformationsIsConform = True

        return personAccessAllowedInformationsIsConform

    def check_personAccessAskedInformations_conformity(self):
        """
            method used for check the personAccessAskedInformations attribute conformity

                return:
                    bool
        """
        personAccessAskedInformationsIsConform = False

        if self.check_informations_conformity(self._personAccessAskedInformations):
            personAccessAskedInformationsIsConform = True

        return personAccessAskedInformationsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_personAccessReader_conformity()
                    and self.check_personAccessKind_conformity()
                    and self.check_personAccessAllowedInformations_conformity()
                    and self.check_personAccessAskedInformations_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """access methods"""
    def get_state(self, informationName: str):
        """
            method used for know what the program can do with an information

                return:
                    str (allowed, asked, or refused)
        """
        state = PERSON_ACCESS_REFUSED

        if informationName in self._personAccessAllowedInformations:
            state = PERSON_ACCESS_ALLOWED
        elif informationName in self._personAccessAskedInformations:
            state = PERSON_ACCESS_ASKED

        return state

    def set_state(self, informationName: str, state: str):
        """
            method used for change what the program can do with an information
            (see set_access of PersonAccessManager for save it)

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and Person.check_preference_name_conformity(informationName) and state in [PERSON_ACCESS_ALLOWED, PERSON_ACCESS_ASKED, PERSON_ACCESS_REFUSED]:
            allowedInformations = [name for name in self._personAccessAllowedInformations if name != informationName]
            askedInformations = [name for name in self._personAccessAskedInformations if name != informationName]

            if state == PERSON_ACCESS_ALLOWED:
                allowedInformations.append(informationName)
            elif state == PERSON_ACCESS_ASKED:
                askedInformations.append(informationName)

            self.personAccessAllowedInformations = allowedInformations
            self.personAccessAskedInformations = askedInformations
            success = True

        return success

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
                    if key == "personAccessReader":
                        self.personAccessReader = updateData[key]
                        success = True

                    elif key == "personAccessKind":
                        self.personAccessKind = updateData[key]
                        success = True

                    elif key == "personAccessAllowedInformations":
                        self.personAccessAllowedInformations = updateData[key]
                        success = True

                    elif key == "personAccessAskedInformations":
                        self.personAccessAskedInformations = updateData[key]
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

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'personAccessReader': self.personAccessReader,
                    'personAccessKind': self.personAccessKind,
                    'personAccessAllowedInformations': self.personAccessAllowedInformations,
                    'personAccessAskedInformations': self.personAccessAskedInformations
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
                    self.personAccessReader = data['personAccessReader']
                    self.personAccessKind = data['personAccessKind']
                    self.personAccessAllowedInformations = data['personAccessAllowedInformations']
                    self.personAccessAskedInformations = data['personAccessAskedInformations']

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
                personAccessReader: {self.personAccessReader}\n\
                personAccessKind: {self.personAccessKind}\n\
                personAccessAllowedInformations: {self.personAccessAllowedInformations}\n\
                personAccessAskedInformations: {self.personAccessAskedInformations}\n")
        else:
            return NOT_CONFORM_TEXT
