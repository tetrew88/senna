"""extra import"""
import copy
import re

"""core imports"""
from globalValues import MAX_PERSON_NAME_LENGTH
from globalValues import MAX_PERSON_PREFERENCE_VALUES
from globalValues import PERSON_PREFERENCE_KINDS
from globalValues import PERSON_PREFERENCE_KIND_BOOLEAN
from globalValues import PERSON_PREFERENCE_KIND_CHOICE
from globalValues import PERSON_PREFERENCE_KIND_CHOICES
from globalValues import PERSON_PREFERENCE_KIND_NUMBER
from globalValues import PERSON_PREFERENCE_KIND_TEXT
from globalValues import PERSON_PREFERENCE_KIND_TEXTS
from globalValues import PERSON_PREFERENCE_KIND_TIME
from classes.persons.person import Person
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of person preference"
BASIC_CLASS_DESCRIPTION = "class which describes a preference that the persons can have: wanted temperature, favorite music..."

class PersonPreference(MainClass):
    """
        class which describes a preference that the persons can have: wanted temperature, favorite music...

            it does not contain the choice of somebody: this one is in personPreferences of Person

            the preferences of the core are in PERSON_PREFERENCES of globalValues, PersonPreferenceManager knows them all

            an application or a system adds its own preference with add_preference of PersonPreferenceManager
            a mod adds its own one: a daughter of this class, which only changes the basic values of its __init__, registered in the ClassRegistry
            it is then shown to the user with the others, in the interface

            example:
                preference = PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceGroup="Météo", personPreferenceKind="text")
                preference.check_value("Lyon")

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

                personPreferenceName: str
                personPreferenceText: str
                personPreferenceGroup: str
                personPreferenceKind: str
                personPreferenceChoices: dict
                personPreferenceMinimum: float
                personPreferenceMaximum: float
                personPreferenceUnit: str
                personPreferenceOwner: str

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

                preference informations:
                    personPreferenceName: name of the preference, a program writes its own name before: meteo.city (str)
                    personPreferenceText: text shown to the user (str)
                    personPreferenceGroup: group in the interface: one of PERSON_PREFERENCE_GROUPS, or another text (str)
                    personPreferenceKind: kind of the value: boolean, number, text, texts, time, choice, choices (str)
                    personPreferenceChoices: choices of the kinds choice and choices: {value: text shown} (dict)
                    personPreferenceMinimum: smallest number accepted, None without limit (float)
                    personPreferenceMaximum: biggest number accepted, None without limit (float)
                    personPreferenceUnit: unit of the number: %, °C... (str)
                    personPreferenceOwner: program which added it, it can always read it: see get_access_name of PersonAuthorization, "" for the core (str)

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
                    check_choices_conformity: method used for check if a value can be the choices (return: bool)
                    check_limit_conformity: method used for check if a value can be the minimum or the maximum (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonPreference)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonPreference)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonPreference)

                check methods:
                    check_personPreferenceName_conformity: method used for check the conformity of the personPreferenceName attribute (return: bool)
                    check_personPreferenceText_conformity: method used for check the conformity of the personPreferenceText attribute (return: bool)
                    check_personPreferenceGroup_conformity: method used for check the conformity of the personPreferenceGroup attribute (return: bool)
                    check_personPreferenceKind_conformity: method used for check the conformity of the personPreferenceKind attribute (return: bool)
                    check_personPreferenceChoices_conformity: method used for check the conformity of the personPreferenceChoices attribute (return: bool)
                    check_personPreferenceMinimum_conformity: method used for check the conformity of the personPreferenceMinimum attribute (return: bool)
                    check_personPreferenceMaximum_conformity: method used for check the conformity of the personPreferenceMaximum attribute (return: bool)
                    check_personPreferenceUnit_conformity: method used for check the conformity of the personPreferenceUnit attribute (return: bool)
                    check_personPreferenceOwner_conformity: method used for check the conformity of the personPreferenceOwner attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                values methods:
                    check_value: method used for check if a person can have a value for this preference (return: bool)
                    check_number: method used by check_value for check a number (return: bool)
                    check_time: method used by check_value for check an hour (return: bool)
                    read_text: method used by an interface for change the text written by the user into a value (return: value of the preference (None if the text is not conform))
                    write_text: method used by an interface for write a value in a field (return: str)
                    get_shown_text: method used for get the text shown to the user, with its unit (return: str)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, personPreferenceName: str = "", personPreferenceText: str = "", personPreferenceGroup: str = "", personPreferenceKind: str = PERSON_PREFERENCE_KIND_TEXT, personPreferenceChoices: dict = None, personPreferenceMinimum: float = None, personPreferenceMaximum: float = None, personPreferenceUnit: str = "", personPreferenceOwner: str = "", id: int = 0, readOnly: bool = True, classType: str = "PersonPreference", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonPreference", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            if personPreferenceChoices is None:
                personPreferenceChoices = {}

            if personPreferenceName == "" or Person.check_preference_name_conformity(personPreferenceName):
                if Person.check_text_conformity(personPreferenceText, MAX_PERSON_NAME_LENGTH):
                    if Person.check_text_conformity(personPreferenceGroup, MAX_PERSON_NAME_LENGTH):
                        if self.check_attribute_type_conformity(personPreferenceKind, str) and personPreferenceKind in PERSON_PREFERENCE_KINDS:
                            if self.check_choices_conformity(personPreferenceChoices):
                                if self.check_limit_conformity(personPreferenceMinimum):
                                    if self.check_limit_conformity(personPreferenceMaximum):
                                        if Person.check_text_conformity(personPreferenceUnit, MAX_PERSON_NAME_LENGTH):
                                            if Person.check_text_conformity(personPreferenceOwner, MAX_PERSON_NAME_LENGTH):
                                                self._personPreferenceName = personPreferenceName
                                                self._personPreferenceText = personPreferenceText
                                                self._personPreferenceGroup = personPreferenceGroup
                                                self._personPreferenceKind = personPreferenceKind
                                                self._personPreferenceChoices = copy.deepcopy(personPreferenceChoices)
                                                self._personPreferenceMinimum = personPreferenceMinimum
                                                self._personPreferenceMaximum = personPreferenceMaximum
                                                self._personPreferenceUnit = personPreferenceUnit
                                                self._personPreferenceOwner = personPreferenceOwner
                                            else:
                                                raise TypeError("personPreferenceOwner must be a short text without invisible character")
                                        else:
                                            raise TypeError("personPreferenceUnit must be a short text without invisible character")
                                    else:
                                        raise TypeError("personPreferenceMaximum must be a number, or None")
                                else:
                                    raise TypeError("personPreferenceMinimum must be a number, or None")
                            else:
                                raise TypeError("personPreferenceChoices must be a dict of short texts")
                        else:
                            raise TypeError("personPreferenceKind must be one of PERSON_PREFERENCE_KINDS")
                    else:
                        raise TypeError("personPreferenceGroup must be a short text without invisible character")
                else:
                    raise TypeError("personPreferenceText must be a short text without invisible character")
            else:
                raise TypeError("personPreferenceName must be letters, numbers, dots and underscores, or empty")

        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_choices_conformity(choices):
        """
            method used for check if a value can be the choices: {value: text shown}

                return:
                    bool
        """
        choicesAreConform = False

        if MainClass.check_attribute_type_conformity(choices, dict) and len(choices) <= MAX_PERSON_PREFERENCE_VALUES:
            choicesAreConform = all(Person.check_name_conformity(value) and Person.check_name_conformity(text) for value, text in choices.items())

        return choicesAreConform

    @staticmethod
    def check_limit_conformity(limit):
        """
            method used for check if a value can be the minimum or the maximum: a number, or None without limit

                return:
                    bool
        """
        return limit is None or (MainClass.check_attribute_type_conformity(limit, (int, float)) and MainClass.check_attribute_type_conformity(limit, bool) == False and Person.check_preference_value_conformity(limit))

    ###Properties###
    @property
    def personPreferenceName(self):
        return self._personPreferenceName

    @personPreferenceName.setter
    def personPreferenceName(self, value):
        if self.readOnly == False:
            if value == "" or Person.check_preference_name_conformity(value):
                self._personPreferenceName = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceName must be letters, numbers, dots and underscores, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceText(self):
        return self._personPreferenceText

    @personPreferenceText.setter
    def personPreferenceText(self, value):
        if self.readOnly == False:
            if Person.check_text_conformity(value, MAX_PERSON_NAME_LENGTH):
                self._personPreferenceText = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceText must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceGroup(self):
        return self._personPreferenceGroup

    @personPreferenceGroup.setter
    def personPreferenceGroup(self, value):
        if self.readOnly == False:
            if Person.check_text_conformity(value, MAX_PERSON_NAME_LENGTH):
                self._personPreferenceGroup = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceGroup must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceKind(self):
        return self._personPreferenceKind

    @personPreferenceKind.setter
    def personPreferenceKind(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str) and value in PERSON_PREFERENCE_KINDS:
                self._personPreferenceKind = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceKind must be one of PERSON_PREFERENCE_KINDS")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceChoices(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personPreferenceChoices)

    @personPreferenceChoices.setter
    def personPreferenceChoices(self, value):
        if self.readOnly == False:
            if self.check_choices_conformity(value):
                self._personPreferenceChoices = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceChoices must be a dict of short texts")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceMinimum(self):
        return self._personPreferenceMinimum

    @personPreferenceMinimum.setter
    def personPreferenceMinimum(self, value):
        if self.readOnly == False:
            if self.check_limit_conformity(value):
                self._personPreferenceMinimum = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceMinimum must be a number, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceMaximum(self):
        return self._personPreferenceMaximum

    @personPreferenceMaximum.setter
    def personPreferenceMaximum(self, value):
        if self.readOnly == False:
            if self.check_limit_conformity(value):
                self._personPreferenceMaximum = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceMaximum must be a number, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceUnit(self):
        return self._personPreferenceUnit

    @personPreferenceUnit.setter
    def personPreferenceUnit(self, value):
        if self.readOnly == False:
            if Person.check_text_conformity(value, MAX_PERSON_NAME_LENGTH):
                self._personPreferenceUnit = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceUnit must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferenceOwner(self):
        return self._personPreferenceOwner

    @personPreferenceOwner.setter
    def personPreferenceOwner(self, value):
        if self.readOnly == False:
            if Person.check_text_conformity(value, MAX_PERSON_NAME_LENGTH):
                self._personPreferenceOwner = value
                self.update_update_informations()
            else:
                raise TypeError("personPreferenceOwner must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_personPreferenceName_conformity(self):
        """
            method used for check the personPreferenceName attribute conformity

                return:
                    bool
        """
        personPreferenceNameIsConform = False

        if self._personPreferenceName == "" or Person.check_preference_name_conformity(self._personPreferenceName):
            personPreferenceNameIsConform = True

        return personPreferenceNameIsConform

    def check_personPreferenceText_conformity(self):
        """
            method used for check the personPreferenceText attribute conformity

                return:
                    bool
        """
        personPreferenceTextIsConform = False

        if Person.check_text_conformity(self._personPreferenceText, MAX_PERSON_NAME_LENGTH):
            personPreferenceTextIsConform = True

        return personPreferenceTextIsConform

    def check_personPreferenceGroup_conformity(self):
        """
            method used for check the personPreferenceGroup attribute conformity

                return:
                    bool
        """
        personPreferenceGroupIsConform = False

        if Person.check_text_conformity(self._personPreferenceGroup, MAX_PERSON_NAME_LENGTH):
            personPreferenceGroupIsConform = True

        return personPreferenceGroupIsConform

    def check_personPreferenceKind_conformity(self):
        """
            method used for check the personPreferenceKind attribute conformity

                return:
                    bool
        """
        personPreferenceKindIsConform = False

        if self.check_attribute_type_conformity(self._personPreferenceKind, str) and self._personPreferenceKind in PERSON_PREFERENCE_KINDS:
            personPreferenceKindIsConform = True

        return personPreferenceKindIsConform

    def check_personPreferenceChoices_conformity(self):
        """
            method used for check the personPreferenceChoices attribute conformity

                return:
                    bool
        """
        personPreferenceChoicesIsConform = False

        if self.check_choices_conformity(self._personPreferenceChoices):
            personPreferenceChoicesIsConform = True

        return personPreferenceChoicesIsConform

    def check_personPreferenceMinimum_conformity(self):
        """
            method used for check the personPreferenceMinimum attribute conformity

                return:
                    bool
        """
        personPreferenceMinimumIsConform = False

        if self.check_limit_conformity(self._personPreferenceMinimum):
            personPreferenceMinimumIsConform = True

        return personPreferenceMinimumIsConform

    def check_personPreferenceMaximum_conformity(self):
        """
            method used for check the personPreferenceMaximum attribute conformity

                return:
                    bool
        """
        personPreferenceMaximumIsConform = False

        if self.check_limit_conformity(self._personPreferenceMaximum):
            personPreferenceMaximumIsConform = True

        return personPreferenceMaximumIsConform

    def check_personPreferenceUnit_conformity(self):
        """
            method used for check the personPreferenceUnit attribute conformity

                return:
                    bool
        """
        personPreferenceUnitIsConform = False

        if Person.check_text_conformity(self._personPreferenceUnit, MAX_PERSON_NAME_LENGTH):
            personPreferenceUnitIsConform = True

        return personPreferenceUnitIsConform

    def check_personPreferenceOwner_conformity(self):
        """
            method used for check the personPreferenceOwner attribute conformity

                return:
                    bool
        """
        personPreferenceOwnerIsConform = False

        if Person.check_text_conformity(self._personPreferenceOwner, MAX_PERSON_NAME_LENGTH):
            personPreferenceOwnerIsConform = True

        return personPreferenceOwnerIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_personPreferenceName_conformity()
                    and self.check_personPreferenceText_conformity()
                    and self.check_personPreferenceGroup_conformity()
                    and self.check_personPreferenceKind_conformity()
                    and self.check_personPreferenceChoices_conformity()
                    and self.check_personPreferenceMinimum_conformity()
                    and self.check_personPreferenceMaximum_conformity()
                    and self.check_personPreferenceUnit_conformity()
                    and self.check_personPreferenceOwner_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """values methods"""
    def check_value(self, value):
        """
            method used for check if a person can have a value for this preference

                example:
                    preference.check_value(20.5)

                return:
                    bool
        """
        valueIsConform = False

        if Person.check_preference_value_conformity(value):
            if self.personPreferenceKind == PERSON_PREFERENCE_KIND_BOOLEAN:
                valueIsConform = self.check_attribute_type_conformity(value, bool)
            elif self.personPreferenceKind == PERSON_PREFERENCE_KIND_NUMBER:
                valueIsConform = self.check_number(value)
            elif self.personPreferenceKind == PERSON_PREFERENCE_KIND_TEXT:
                valueIsConform = self.check_attribute_type_conformity(value, str) and value != ""
            elif self.personPreferenceKind == PERSON_PREFERENCE_KIND_TEXTS:
                valueIsConform = self.check_attribute_type_conformity(value, list) and value != [] and all(self.check_attribute_type_conformity(part, str) and part != "" for part in value)
            elif self.personPreferenceKind == PERSON_PREFERENCE_KIND_TIME:
                valueIsConform = self.check_time(value)
            elif self.personPreferenceKind == PERSON_PREFERENCE_KIND_CHOICE:
                valueIsConform = self.check_attribute_type_conformity(value, str) and value in self.personPreferenceChoices
            else:
                # choices: several of them, each one only one time
                valueIsConform = self.check_attribute_type_conformity(value, list) and value != [] and all(part in self.personPreferenceChoices for part in value) and len(set(value)) == len(value)

        return valueIsConform

    def check_number(self, value):
        """
            method used by check_value for check a number with the minimum and the maximum
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        numberIsConform = self.check_attribute_type_conformity(value, (int, float)) and self.check_attribute_type_conformity(value, bool) == False

        if numberIsConform and self.personPreferenceMinimum is not None:
            numberIsConform = value >= self.personPreferenceMinimum

        if numberIsConform and self.personPreferenceMaximum is not None:
            numberIsConform = value <= self.personPreferenceMaximum

        return numberIsConform

    def check_time(self, value):
        """
            method used by check_value for check an hour written like 07:30

                return:
                    bool
        """
        return self.check_attribute_type_conformity(value, str) and re.match(r"([01][0-9]|2[0-3]):[0-5][0-9]\Z", value) is not None

    def read_text(self, text: str):
        """
            method used by an interface for change the text written by the user into a value of this preference
            (several texts are separated by commas, 20,5 and 20.5 are the same number, 7:30 and 07:30 the same hour)

                return:
                    value of the preference (None if the text is not conform)
        """
        value = None

        if self.check_attribute_type_conformity(text, str):
            text = text.strip()

            if self.personPreferenceKind == PERSON_PREFERENCE_KIND_NUMBER:
                try:
                    value = float(text.replace(",", "."))

                    if value.is_integer():
                        value = int(value)
                except (ValueError, OverflowError):
                    value = None
            elif self.personPreferenceKind == PERSON_PREFERENCE_KIND_TIME:
                value = text.replace("h", ":").rjust(5, "0")
            elif self.personPreferenceKind in [PERSON_PREFERENCE_KIND_TEXTS, PERSON_PREFERENCE_KIND_CHOICES]:
                value = [part.strip() for part in text.split(",") if part.strip() != ""]
            else:
                value = text

            if self.check_value(value) == False:
                value = None

        return value

    def write_text(self, value):
        """
            method used by an interface for write a value in a field: the opposite of read_text

                return:
                    str ("" if there is no value)
        """
        text = ""

        if self.check_attribute_type_conformity(value, list):
            text = ", ".join(str(part) for part in value)
        elif value is not None:
            text = str(value)

        return text

    def get_shown_text(self):
        """
            method used for get the text shown to the user, with its unit

                return:
                    str (the name if it has no text)
        """
        text = self.personPreferenceText or self.personPreferenceName

        if self.personPreferenceUnit != "":
            text = f"{text} ({self.personPreferenceUnit})"

        return text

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
                    if key == "personPreferenceName":
                        self.personPreferenceName = updateData[key]
                        success = True

                    elif key == "personPreferenceText":
                        self.personPreferenceText = updateData[key]
                        success = True

                    elif key == "personPreferenceGroup":
                        self.personPreferenceGroup = updateData[key]
                        success = True

                    elif key == "personPreferenceKind":
                        self.personPreferenceKind = updateData[key]
                        success = True

                    elif key == "personPreferenceChoices":
                        self.personPreferenceChoices = updateData[key]
                        success = True

                    elif key == "personPreferenceMinimum":
                        self.personPreferenceMinimum = updateData[key]
                        success = True

                    elif key == "personPreferenceMaximum":
                        self.personPreferenceMaximum = updateData[key]
                        success = True

                    elif key == "personPreferenceUnit":
                        self.personPreferenceUnit = updateData[key]
                        success = True

                    elif key == "personPreferenceOwner":
                        self.personPreferenceOwner = updateData[key]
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
                    'personPreferenceName': self.personPreferenceName,
                    'personPreferenceText': self.personPreferenceText,
                    'personPreferenceGroup': self.personPreferenceGroup,
                    'personPreferenceKind': self.personPreferenceKind,
                    'personPreferenceChoices': self.personPreferenceChoices,
                    'personPreferenceMinimum': self.personPreferenceMinimum,
                    'personPreferenceMaximum': self.personPreferenceMaximum,
                    'personPreferenceUnit': self.personPreferenceUnit,
                    'personPreferenceOwner': self.personPreferenceOwner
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
                    self.personPreferenceName = data['personPreferenceName']
                    self.personPreferenceText = data['personPreferenceText']
                    self.personPreferenceGroup = data['personPreferenceGroup']
                    self.personPreferenceKind = data['personPreferenceKind']
                    self.personPreferenceChoices = data['personPreferenceChoices']
                    self.personPreferenceMinimum = data['personPreferenceMinimum']
                    self.personPreferenceMaximum = data['personPreferenceMaximum']
                    self.personPreferenceUnit = data['personPreferenceUnit']
                    self.personPreferenceOwner = data['personPreferenceOwner']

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
                personPreferenceName: {self.personPreferenceName}\n\
                personPreferenceText: {self.personPreferenceText}\n\
                personPreferenceGroup: {self.personPreferenceGroup}\n\
                personPreferenceKind: {self.personPreferenceKind}\n\
                personPreferenceChoices: {self.personPreferenceChoices}\n\
                personPreferenceMinimum: {self.personPreferenceMinimum}\n\
                personPreferenceMaximum: {self.personPreferenceMaximum}\n\
                personPreferenceUnit: {self.personPreferenceUnit}\n\
                personPreferenceOwner: {self.personPreferenceOwner}\n")
        else:
            return NOT_CONFORM_TEXT
