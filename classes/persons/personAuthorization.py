"""extra import"""
import copy

"""core imports"""
from globalValues import PERSON_AUTHORIZATION_ALLOWED
from globalValues import PERSON_AUTHORIZATION_ASKED
from globalValues import PERSON_AUTHORIZATION_KINDS
from globalValues import PERSON_AUTHORIZATION_KIND_APPLICATION
from globalValues import PERSON_AUTHORIZATION_REFUSED
from classes.persons.person import Person
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of person authorization"
BASIC_CLASS_DESCRIPTION = "class which describes what a program can read about the persons: an application, a mod or another system"

class PersonAuthorization(MainClass):
    """
        class which describes what a program can read about the persons: an application, a mod or another system

            everything is refused before the choice of the administrator: see PersonAuthorizationManager, which keeps and checks the accesses

            example:
                access = PersonAuthorization(personAuthorizationReader="meteo", personAuthorizationKind="application", personAuthorizationAllowedInformations=["language"])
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

                personAuthorizationReader: str
                personAuthorizationKind: str
                personAuthorizationAllowedInformations: list
                personAuthorizationAskedInformations: list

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
                    personAuthorizationReader: name of the program which reads (str)
                    personAuthorizationKind: kind of program: application, mod or system (str)
                    personAuthorizationAllowedInformations: informations and preferences that the program can read (list)
                    personAuthorizationAskedInformations: informations and preferences that the program asks, without answer of the administrator (list)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonAuthorization)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonAuthorization)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonAuthorization)

                check methods:
                    check_personAuthorizationReader_conformity: method used for check the conformity of the personAuthorizationReader attribute (return: bool)
                    check_personAuthorizationKind_conformity: method used for check the conformity of the personAuthorizationKind attribute (return: bool)
                    check_personAuthorizationAllowedInformations_conformity: method used for check the conformity of the personAuthorizationAllowedInformations attribute (return: bool)
                    check_personAuthorizationAskedInformations_conformity: method used for check the conformity of the personAuthorizationAskedInformations attribute (return: bool)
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

    def __init__(self, personAuthorizationReader: str = "", personAuthorizationKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION, personAuthorizationAllowedInformations: list = None, personAuthorizationAskedInformations: list = None, id: int = 0, readOnly: bool = True, classType: str = "PersonAuthorization", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonAuthorization", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            if personAuthorizationAllowedInformations is None:
                personAuthorizationAllowedInformations = []

            if personAuthorizationAskedInformations is None:
                personAuthorizationAskedInformations = []

            if personAuthorizationReader == "" or Person.check_name_conformity(personAuthorizationReader):
                if self.check_attribute_type_conformity(personAuthorizationKind, str) and personAuthorizationKind in PERSON_AUTHORIZATION_KINDS:
                    if self.check_informations_conformity(personAuthorizationAllowedInformations):
                        if self.check_informations_conformity(personAuthorizationAskedInformations):
                            self._personAuthorizationReader = personAuthorizationReader
                            self._personAuthorizationKind = personAuthorizationKind
                            self._personAuthorizationAllowedInformations = copy.deepcopy(personAuthorizationAllowedInformations)
                            self._personAuthorizationAskedInformations = copy.deepcopy(personAuthorizationAskedInformations)
                        else:
                            raise TypeError("personAuthorizationAskedInformations must be a list of different names")
                    else:
                        raise TypeError("personAuthorizationAllowedInformations must be a list of different names")
                else:
                    raise TypeError("personAuthorizationKind must be one of PERSON_AUTHORIZATION_KINDS")
            else:
                raise TypeError("personAuthorizationReader must be a short text without invisible character")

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
                    PersonAuthorization.get_access_name("application", "meteo")     # application:meteo

                return:
                    str
        """
        return f"{kind}:{readerName}"

    ###Properties###
    @property
    def personAuthorizationReader(self):
        return self._personAuthorizationReader

    @personAuthorizationReader.setter
    def personAuthorizationReader(self, value):
        if self.readOnly == False:
            if value == "" or Person.check_name_conformity(value):
                self._personAuthorizationReader = value
                self.update_update_informations()
            else:
                raise TypeError("personAuthorizationReader must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personAuthorizationKind(self):
        return self._personAuthorizationKind

    @personAuthorizationKind.setter
    def personAuthorizationKind(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str) and value in PERSON_AUTHORIZATION_KINDS:
                self._personAuthorizationKind = value
                self.update_update_informations()
            else:
                raise TypeError("personAuthorizationKind must be one of PERSON_AUTHORIZATION_KINDS")
        else:
            raise PermissionError("readOnly class")

    @property
    def personAuthorizationAllowedInformations(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personAuthorizationAllowedInformations)

    @personAuthorizationAllowedInformations.setter
    def personAuthorizationAllowedInformations(self, value):
        if self.readOnly == False:
            if self.check_informations_conformity(value):
                self._personAuthorizationAllowedInformations = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personAuthorizationAllowedInformations must be a list of different names")
        else:
            raise PermissionError("readOnly class")

    @property
    def personAuthorizationAskedInformations(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personAuthorizationAskedInformations)

    @personAuthorizationAskedInformations.setter
    def personAuthorizationAskedInformations(self, value):
        if self.readOnly == False:
            if self.check_informations_conformity(value):
                self._personAuthorizationAskedInformations = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personAuthorizationAskedInformations must be a list of different names")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_personAuthorizationReader_conformity(self):
        """
            method used for check the personAuthorizationReader attribute conformity

                return:
                    bool
        """
        personAuthorizationReaderIsConform = False

        if self._personAuthorizationReader == "" or Person.check_name_conformity(self._personAuthorizationReader):
            personAuthorizationReaderIsConform = True

        return personAuthorizationReaderIsConform

    def check_personAuthorizationKind_conformity(self):
        """
            method used for check the personAuthorizationKind attribute conformity

                return:
                    bool
        """
        personAuthorizationKindIsConform = False

        if self.check_attribute_type_conformity(self._personAuthorizationKind, str) and self._personAuthorizationKind in PERSON_AUTHORIZATION_KINDS:
            personAuthorizationKindIsConform = True

        return personAuthorizationKindIsConform

    def check_personAuthorizationAllowedInformations_conformity(self):
        """
            method used for check the personAuthorizationAllowedInformations attribute conformity

                return:
                    bool
        """
        personAuthorizationAllowedInformationsIsConform = False

        if self.check_informations_conformity(self._personAuthorizationAllowedInformations):
            personAuthorizationAllowedInformationsIsConform = True

        return personAuthorizationAllowedInformationsIsConform

    def check_personAuthorizationAskedInformations_conformity(self):
        """
            method used for check the personAuthorizationAskedInformations attribute conformity

                return:
                    bool
        """
        personAuthorizationAskedInformationsIsConform = False

        if self.check_informations_conformity(self._personAuthorizationAskedInformations):
            personAuthorizationAskedInformationsIsConform = True

        return personAuthorizationAskedInformationsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_personAuthorizationReader_conformity()
                    and self.check_personAuthorizationKind_conformity()
                    and self.check_personAuthorizationAllowedInformations_conformity()
                    and self.check_personAuthorizationAskedInformations_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """access methods"""
    def get_state(self, informationName: str):
        """
            method used for know what the program can do with an information

                return:
                    str (allowed, asked, or refused)
        """
        state = PERSON_AUTHORIZATION_REFUSED

        if informationName in self._personAuthorizationAllowedInformations:
            state = PERSON_AUTHORIZATION_ALLOWED
        elif informationName in self._personAuthorizationAskedInformations:
            state = PERSON_AUTHORIZATION_ASKED

        return state

    def set_state(self, informationName: str, state: str):
        """
            method used for change what the program can do with an information
            (see set_access of PersonAuthorizationManager for save it)

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and Person.check_preference_name_conformity(informationName) and state in [PERSON_AUTHORIZATION_ALLOWED, PERSON_AUTHORIZATION_ASKED, PERSON_AUTHORIZATION_REFUSED]:
            allowedInformations = [name for name in self._personAuthorizationAllowedInformations if name != informationName]
            askedInformations = [name for name in self._personAuthorizationAskedInformations if name != informationName]

            if state == PERSON_AUTHORIZATION_ALLOWED:
                allowedInformations.append(informationName)
            elif state == PERSON_AUTHORIZATION_ASKED:
                askedInformations.append(informationName)

            self.personAuthorizationAllowedInformations = allowedInformations
            self.personAuthorizationAskedInformations = askedInformations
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
                    if key == "personAuthorizationReader":
                        self.personAuthorizationReader = updateData[key]
                        success = True

                    elif key == "personAuthorizationKind":
                        self.personAuthorizationKind = updateData[key]
                        success = True

                    elif key == "personAuthorizationAllowedInformations":
                        self.personAuthorizationAllowedInformations = updateData[key]
                        success = True

                    elif key == "personAuthorizationAskedInformations":
                        self.personAuthorizationAskedInformations = updateData[key]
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
                    'personAuthorizationReader': self.personAuthorizationReader,
                    'personAuthorizationKind': self.personAuthorizationKind,
                    'personAuthorizationAllowedInformations': self.personAuthorizationAllowedInformations,
                    'personAuthorizationAskedInformations': self.personAuthorizationAskedInformations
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
                    self.personAuthorizationReader = data['personAuthorizationReader']
                    self.personAuthorizationKind = data['personAuthorizationKind']
                    self.personAuthorizationAllowedInformations = data['personAuthorizationAllowedInformations']
                    self.personAuthorizationAskedInformations = data['personAuthorizationAskedInformations']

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
                personAuthorizationReader: {self.personAuthorizationReader}\n\
                personAuthorizationKind: {self.personAuthorizationKind}\n\
                personAuthorizationAllowedInformations: {self.personAuthorizationAllowedInformations}\n\
                personAuthorizationAskedInformations: {self.personAuthorizationAskedInformations}\n")
        else:
            return NOT_CONFORM_TEXT
