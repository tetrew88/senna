"""extra import"""
import copy
import math
import re

"""core imports"""
from globalValues import MAX_PERSON_CONTACTS
from globalValues import MAX_PERSON_LONG_TEXT_LENGTH
from globalValues import MAX_PERSON_NAME_LENGTH
from globalValues import MAX_PERSON_PREFERENCES
from globalValues import MAX_PERSON_PREFERENCE_VALUES
from globalValues import MAX_PERSON_RELATIONS
from globalValues import MAX_PERSON_TEXT_LENGTH
from globalValues import MIN_BIRTH_YEAR
from globalValues import PERSON_AGE_GROUPS
from globalValues import PERSON_INFORMATIONS
from globalValues import PERSON_RELATIONS
from globalValues import PERSON_STATUSES
from globalValues import PERSON_STATUS_RESIDENT
from globalValues import UNKNOWN_AGE
from classes.tools.timeTools.timeTool import TimeTool
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of person"
BASIC_CLASS_DESCRIPTION = "class which describes somebody: an inhabitant, a member of the family, a guest..."

class Person(MainClass):
    """
        class which describes somebody: an inhabitant, a member of the family, a guest...

            a person is not an account: a baby or a guest can exist here without login
                the account of somebody is linked to its person with userPersonUuid of User

            everything is optional, except the shown name: an information which is not known is empty
            the age is never saved: it is calculated with the birth date, it is always exact

            a program or a mod adds its own informations in the preferences: see PersonPreference

            security:
                only the shown name and the status are in the events, in the errors and in the log: everything else is private
                the persons are saved in an encrypted file, and a program of a user reads only what the administrator allows: see PersonManager

            example:
                person = Person(personName="Léa", personBirthDate="2019-03-08", readOnly=False)
                person.personAge                          -> 7
                person.personAgeGroup                     -> "child"
                person.set_preference("wakeUpTime", "07:30")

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

                personName: str
                personStatus: str
                personFirstName: str
                personLastName: str
                personBirthDate: str
                personPicturePath: str
                personLanguage: str
                personContacts: dict
                personRelations: dict
                personPreferences: dict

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

                person informations:
                    personName: name shown, a person without name can not be saved (str)
                    personStatus: link with the house: resident, relative or guest (str)
                    personFirstName: first name (str)
                    personLastName: last name (str)
                    personBirthDate: day of birth, like 2019-03-08 (str)
                    personPicturePath: path of the file of the picture on the computer which keeps the persons (str)
                    personLanguage: language spoken, like fr or fr-FR (str)
                    personContacts: contacts: {phone, email, address, emergency...: text} (dict)
                    personRelations: family and friends: {uuid of another person: what it is for this person} (dict)
                    personPreferences: tastes and habits: {name of the preference: value} (dict)
                    personAge: number of years, -1 if the birth date is not known (int) (readonly)
                    personAgeGroup: child, teenager or adult, "" if the age is not known (str) (readonly)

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
                    check_name_conformity: method used for check if a value can be a name (return: bool)
                    check_text_conformity: method used for check if a value can be a text of a person (return: bool)
                    check_birth_date_conformity: method used for check if a value can be a birth date (return: bool)
                    check_language_conformity: method used for check if a value can be a language (return: bool)
                    check_contacts_conformity: method used for check if a value can be the contacts (return: bool)
                    check_relations_conformity: method used for check if a value can be the relations (return: bool)
                    check_preference_name_conformity: method used for check if a value can be the name of a preference (return: bool)
                    check_preference_value_conformity: method used for check if a value can be kept in a preference (return: bool)
                    check_preferences_conformity: method used for check if a value can be the preferences (return: bool)
                    find_age_group: method used for get the group of an age (return: str (child, teenager or adult, "" if the age is not known))
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Person)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Person)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Person)

                check methods:
                    check_personName_conformity: method used for check the conformity of the personName attribute (return: bool)
                    check_personStatus_conformity: method used for check the conformity of the personStatus attribute (return: bool)
                    check_personFirstName_conformity: method used for check the conformity of the personFirstName attribute (return: bool)
                    check_personLastName_conformity: method used for check the conformity of the personLastName attribute (return: bool)
                    check_personBirthDate_conformity: method used for check the conformity of the personBirthDate attribute (return: bool)
                    check_personPicturePath_conformity: method used for check the conformity of the personPicturePath attribute (return: bool)
                    check_personLanguage_conformity: method used for check the conformity of the personLanguage attribute (return: bool)
                    check_personContacts_conformity: method used for check the conformity of the personContacts attribute (return: bool)
                    check_personRelations_conformity: method used for check the conformity of the personRelations attribute (return: bool)
                    check_personPreferences_conformity: method used for check the conformity of the personPreferences attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                age methods:
                    is_old_enough: method used for know if the person has at least an age (return: bool (False if its birth date is not known))

                informations methods:
                    get_information: method used for read an information or a preference with its name (return: value of the information (None if it is not known))
                    set_preference: method used for write a preference, None for erase it (return: bool (False if the class is locked or if a value is not conform))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, personName: str = "", personStatus: str = PERSON_STATUS_RESIDENT, personFirstName: str = "", personLastName: str = "", personBirthDate: str = "", personPicturePath: str = "", personLanguage: str = "", personContacts: dict = None, personRelations: dict = None, personPreferences: dict = None, id: int = 0, readOnly: bool = True, classType: str = "Person", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Person", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            if personContacts is None:
                personContacts = {}

            if personRelations is None:
                personRelations = {}

            if personPreferences is None:
                personPreferences = {}

            if personName == "" or self.check_name_conformity(personName):
                if self.check_attribute_type_conformity(personStatus, str) and personStatus in PERSON_STATUSES:
                    if self.check_text_conformity(personFirstName):
                        if self.check_text_conformity(personLastName):
                            if self.check_birth_date_conformity(personBirthDate):
                                if self.check_text_conformity(personPicturePath, MAX_PERSON_LONG_TEXT_LENGTH):
                                    if self.check_language_conformity(personLanguage):
                                        if self.check_contacts_conformity(personContacts):
                                            if self.check_relations_conformity(personRelations):
                                                if self.check_preferences_conformity(personPreferences):
                                                    self._personName = personName
                                                    self._personStatus = personStatus
                                                    self._personFirstName = personFirstName
                                                    self._personLastName = personLastName
                                                    self._personBirthDate = personBirthDate
                                                    self._personPicturePath = personPicturePath
                                                    self._personLanguage = personLanguage
                                                    self._personContacts = copy.deepcopy(personContacts)
                                                    self._personRelations = copy.deepcopy(personRelations)
                                                    self._personPreferences = copy.deepcopy(personPreferences)
                                                else:
                                                    raise TypeError("personPreferences must be a dict of names and values")
                                            else:
                                                raise TypeError("personRelations must be a dict of uuids and names of PERSON_RELATIONS")
                                        else:
                                            raise TypeError("personContacts must be a dict of names and texts")
                                    else:
                                        raise TypeError("personLanguage must be a language like fr or fr-FR, or empty")
                                else:
                                    raise TypeError("personPicturePath must be a text without invisible character")
                            else:
                                raise TypeError("personBirthDate must be a day like 2019-03-08, or empty")
                        else:
                            raise TypeError("personLastName must be a short text without invisible character")
                    else:
                        raise TypeError("personFirstName must be a short text without invisible character")
                else:
                    raise TypeError("personStatus must be one of PERSON_STATUSES")
            else:
                raise TypeError("personName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be a name: a text of 1 to 100 visible characters
            (the name is written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        return Person.check_text_conformity(name, MAX_PERSON_NAME_LENGTH) and name != "" and name.strip() == name

    @staticmethod
    def check_text_conformity(text, maximumLength: int = MAX_PERSON_TEXT_LENGTH):
        """
            method used for check if a value can be a text of a person, empty or without invisible character

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(text, str) and len(text) <= maximumLength and (text == "" or text.isprintable())

    @staticmethod
    def check_birth_date_conformity(birthDate):
        """
            method used for check if a value can be a birth date: a real day written like 2019-03-08, or empty
            (a day of the future is refused by the PersonManager and not here: a Raspberry Pi without network can have a late clock, its persons must stay readable)

                return:
                    bool
        """
        birthDateIsConform = birthDate == ""

        if birthDateIsConform == False and TimeTool.check_date_conformity(birthDate):
            birthDateIsConform = int(birthDate[:4]) >= MIN_BIRTH_YEAR

        return birthDateIsConform

    @staticmethod
    def check_language_conformity(language):
        """
            method used for check if a value can be a language: fr, fr-FR..., or empty

                return:
                    bool
        """
        # \Z: the end of the text, $ would accept a line break after it
        return MainClass.check_attribute_type_conformity(language, str) and (language == "" or re.match(r"[a-z]{2,3}(-[A-Z]{2})?\Z", language) is not None)

    @staticmethod
    def check_contacts_conformity(contacts):
        """
            method used for check if a value can be the contacts: {name of the contact: text}

                return:
                    bool
        """
        contactsAreConform = False

        if MainClass.check_attribute_type_conformity(contacts, dict) and len(contacts) <= MAX_PERSON_CONTACTS:
            contactsAreConform = all(Person.check_name_conformity(name) and Person.check_text_conformity(text, MAX_PERSON_LONG_TEXT_LENGTH) and text != "" for name, text in contacts.items())

        return contactsAreConform

    @staticmethod
    def check_relations_conformity(relations):
        """
            method used for check if a value can be the relations: {uuid of another person: name of a relation, see PERSON_RELATIONS}

                return:
                    bool
        """
        relationsAreConform = False

        if MainClass.check_attribute_type_conformity(relations, dict) and len(relations) <= MAX_PERSON_RELATIONS:
            relationsAreConform = all(Person.check_name_conformity(personUuid) and Person.check_attribute_type_conformity(relation, str) and relation in PERSON_RELATIONS for personUuid, relation in relations.items())

        return relationsAreConform

    @staticmethod
    def check_preference_name_conformity(name):
        """
            method used for check if a value can be the name of a preference: a letter, then letters, numbers, dots or underscores
            (a program writes its own name before: meteo.city)

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(name, str) and len(name) <= MAX_PERSON_NAME_LENGTH and re.match(r"[A-Za-z][A-Za-z0-9_.]*\Z", name) is not None

    @staticmethod
    def check_preference_value_conformity(value):
        """
            method used for check if a value can be kept in a preference: boolean, number, text, or list of numbers and texts
            (the PersonPreference checks more: choices, minimum...)

                return:
                    bool
        """
        valueIsConform = False

        if MainClass.check_attribute_type_conformity(value, list):
            valueIsConform = len(value) <= MAX_PERSON_PREFERENCE_VALUES and all(MainClass.check_attribute_type_conformity(part, list) == False and Person.check_preference_value_conformity(part) for part in value)
        elif MainClass.check_attribute_type_conformity(value, str):
            valueIsConform = Person.check_text_conformity(value)
        elif MainClass.check_attribute_type_conformity(value, (bool, int, float)):
            # infinity and "not a number" can not be saved
            valueIsConform = math.isfinite(value)

        return valueIsConform

    @staticmethod
    def check_preferences_conformity(preferences):
        """
            method used for check if a value can be the preferences: {name of the preference: value}

                return:
                    bool
        """
        preferencesAreConform = False

        if MainClass.check_attribute_type_conformity(preferences, dict) and len(preferences) <= MAX_PERSON_PREFERENCES:
            preferencesAreConform = all(Person.check_preference_name_conformity(name) and Person.check_preference_value_conformity(value) for name, value in preferences.items())

        return preferencesAreConform

    """age methods"""
    @staticmethod
    def find_age_group(age: int):
        """
            method used for get the group of an age, see PERSON_AGE_GROUPS of globalValues
            (also used with the age written in a UserSession)

                return:
                    str (child, teenager or adult, "" if the age is not known)
        """
        ageGroup = ""

        for name, firstAge in sorted(PERSON_AGE_GROUPS.items(), key=lambda group: group[1]):
            if age >= firstAge:
                ageGroup = name

        return ageGroup

    """informations methods"""
    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: only the shown name and the status are
            (written again by a daughter or a mod which has another private information)

                return:
                    list(str)
        """
        return ["personFirstName", "personLastName", "personBirthDate", "personPicturePath", "personLanguage", "personContacts", "personRelations", "personPreferences"]

    ###Properties###
    @property
    def personName(self):
        return self._personName

    @personName.setter
    def personName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._personName = value
                self.update_update_informations()
            else:
                raise TypeError("personName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personStatus(self):
        return self._personStatus

    @personStatus.setter
    def personStatus(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str) and value in PERSON_STATUSES:
                self._personStatus = value
                self.update_update_informations()
            else:
                raise TypeError("personStatus must be one of PERSON_STATUSES")
        else:
            raise PermissionError("readOnly class")

    @property
    def personFirstName(self):
        return self._personFirstName

    @personFirstName.setter
    def personFirstName(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._personFirstName = value
                self.update_update_informations()
            else:
                raise TypeError("personFirstName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personLastName(self):
        return self._personLastName

    @personLastName.setter
    def personLastName(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._personLastName = value
                self.update_update_informations()
            else:
                raise TypeError("personLastName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personBirthDate(self):
        return self._personBirthDate

    @personBirthDate.setter
    def personBirthDate(self, value):
        if self.readOnly == False:
            if self.check_birth_date_conformity(value):
                self._personBirthDate = value
                self.update_update_informations()
            else:
                raise TypeError("personBirthDate must be a day like 2019-03-08, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPicturePath(self):
        return self._personPicturePath

    @personPicturePath.setter
    def personPicturePath(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value, MAX_PERSON_LONG_TEXT_LENGTH):
                self._personPicturePath = value
                self.update_update_informations()
            else:
                raise TypeError("personPicturePath must be a text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def personLanguage(self):
        return self._personLanguage

    @personLanguage.setter
    def personLanguage(self, value):
        if self.readOnly == False:
            if self.check_language_conformity(value):
                self._personLanguage = value
                self.update_update_informations()
            else:
                raise TypeError("personLanguage must be a language like fr or fr-FR, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def personContacts(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personContacts)

    @personContacts.setter
    def personContacts(self, value):
        if self.readOnly == False:
            if self.check_contacts_conformity(value):
                self._personContacts = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personContacts must be a dict of names and texts")
        else:
            raise PermissionError("readOnly class")

    @property
    def personRelations(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personRelations)

    @personRelations.setter
    def personRelations(self, value):
        if self.readOnly == False:
            if self.check_relations_conformity(value):
                self._personRelations = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personRelations must be a dict of uuids and names of PERSON_RELATIONS")
        else:
            raise PermissionError("readOnly class")

    @property
    def personPreferences(self):
        # copy: only the setter and the methods of the class change the value
        return copy.deepcopy(self._personPreferences)

    @personPreferences.setter
    def personPreferences(self, value):
        if self.readOnly == False:
            if self.check_preferences_conformity(value):
                self._personPreferences = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("personPreferences must be a dict of names and values")
        else:
            raise PermissionError("readOnly class")

    @property
    def personAge(self):
        return TimeTool.get_age(self.personBirthDate)

    @personAge.setter
    def personAge(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def personAgeGroup(self):
        return self.find_age_group(self.personAge)

    @personAgeGroup.setter
    def personAgeGroup(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_personName_conformity(self):
        """
            method used for check the personName attribute conformity

                return:
                    bool
        """
        personNameIsConform = False

        if self._personName == "" or self.check_name_conformity(self._personName):
            personNameIsConform = True

        return personNameIsConform

    def check_personStatus_conformity(self):
        """
            method used for check the personStatus attribute conformity

                return:
                    bool
        """
        personStatusIsConform = False

        if self.check_attribute_type_conformity(self._personStatus, str) and self._personStatus in PERSON_STATUSES:
            personStatusIsConform = True

        return personStatusIsConform

    def check_personFirstName_conformity(self):
        """
            method used for check the personFirstName attribute conformity

                return:
                    bool
        """
        personFirstNameIsConform = False

        if self.check_text_conformity(self._personFirstName):
            personFirstNameIsConform = True

        return personFirstNameIsConform

    def check_personLastName_conformity(self):
        """
            method used for check the personLastName attribute conformity

                return:
                    bool
        """
        personLastNameIsConform = False

        if self.check_text_conformity(self._personLastName):
            personLastNameIsConform = True

        return personLastNameIsConform

    def check_personBirthDate_conformity(self):
        """
            method used for check the personBirthDate attribute conformity

                return:
                    bool
        """
        personBirthDateIsConform = False

        if self.check_birth_date_conformity(self._personBirthDate):
            personBirthDateIsConform = True

        return personBirthDateIsConform

    def check_personPicturePath_conformity(self):
        """
            method used for check the personPicturePath attribute conformity

                return:
                    bool
        """
        personPicturePathIsConform = False

        if self.check_text_conformity(self._personPicturePath, MAX_PERSON_LONG_TEXT_LENGTH):
            personPicturePathIsConform = True

        return personPicturePathIsConform

    def check_personLanguage_conformity(self):
        """
            method used for check the personLanguage attribute conformity

                return:
                    bool
        """
        personLanguageIsConform = False

        if self.check_language_conformity(self._personLanguage):
            personLanguageIsConform = True

        return personLanguageIsConform

    def check_personContacts_conformity(self):
        """
            method used for check the personContacts attribute conformity

                return:
                    bool
        """
        personContactsIsConform = False

        if self.check_contacts_conformity(self._personContacts):
            personContactsIsConform = True

        return personContactsIsConform

    def check_personRelations_conformity(self):
        """
            method used for check the personRelations attribute conformity

                return:
                    bool
        """
        personRelationsIsConform = False

        if self.check_relations_conformity(self._personRelations):
            personRelationsIsConform = True

        return personRelationsIsConform

    def check_personPreferences_conformity(self):
        """
            method used for check the personPreferences attribute conformity

                return:
                    bool
        """
        personPreferencesIsConform = False

        if self.check_preferences_conformity(self._personPreferences):
            personPreferencesIsConform = True

        return personPreferencesIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_personName_conformity()
                    and self.check_personStatus_conformity()
                    and self.check_personFirstName_conformity()
                    and self.check_personLastName_conformity()
                    and self.check_personBirthDate_conformity()
                    and self.check_personPicturePath_conformity()
                    and self.check_personLanguage_conformity()
                    and self.check_personContacts_conformity()
                    and self.check_personRelations_conformity()
                    and self.check_personPreferences_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """age methods"""
    def is_old_enough(self, minimumAge: int):
        """
            method used for know if the person has at least an age (example: a film)

                return:
                    bool (False if its birth date is not known)
        """
        return self.personAge != UNKNOWN_AGE and self.personAge >= minimumAge

    """informations methods"""
    def get_information(self, informationName: str):
        """
            method used for read an information or a preference with its name: see PERSON_INFORMATIONS of globalValues
            (a program of a user must use read_information of PersonManager, which checks its access)

                example:
                    person.get_information("age")
                    person.get_information("dayTemperature")

                return:
                    value of the information (None if it is not known)
        """
        value = None

        if self.check_attribute_type_conformity(informationName, str):
            if informationName in PERSON_INFORMATIONS:
                value = getattr(self, PERSON_INFORMATIONS[informationName]["attribute"])

                if value in ["", UNKNOWN_AGE, {}]:
                    value = None
            else:
                value = self.personPreferences.get(informationName)

        return value

    def set_preference(self, preferenceName: str, value):
        """
            method used for write a preference, None for erase it
            (see set_preference of PersonManager for check it with its PersonPreference and save it)

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_preference_name_conformity(preferenceName):
            preferences = self.personPreferences

            if value is None:
                preferences.pop(preferenceName, None)
            else:
                preferences[preferenceName] = value

            if self.check_preferences_conformity(preferences):
                self.personPreferences = preferences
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
                    if key == "personName":
                        self.personName = updateData[key]
                        success = True

                    elif key == "personStatus":
                        self.personStatus = updateData[key]
                        success = True

                    elif key == "personFirstName":
                        self.personFirstName = updateData[key]
                        success = True

                    elif key == "personLastName":
                        self.personLastName = updateData[key]
                        success = True

                    elif key == "personBirthDate":
                        self.personBirthDate = updateData[key]
                        success = True

                    elif key == "personPicturePath":
                        self.personPicturePath = updateData[key]
                        success = True

                    elif key == "personLanguage":
                        self.personLanguage = updateData[key]
                        success = True

                    elif key == "personContacts":
                        self.personContacts = updateData[key]
                        success = True

                    elif key == "personRelations":
                        self.personRelations = updateData[key]
                        success = True

                    elif key == "personPreferences":
                        self.personPreferences = updateData[key]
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
                    'personName': self.personName,
                    'personStatus': self.personStatus,
                    'personFirstName': self.personFirstName,
                    'personLastName': self.personLastName,
                    'personBirthDate': self.personBirthDate,
                    'personPicturePath': self.personPicturePath,
                    'personLanguage': self.personLanguage,
                    'personContacts': self.personContacts,
                    'personRelations': self.personRelations,
                    'personPreferences': self.personPreferences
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
                    self.personName = data['personName']
                    self.personStatus = data['personStatus']
                    self.personFirstName = data['personFirstName']
                    self.personLastName = data['personLastName']
                    self.personBirthDate = data['personBirthDate']
                    self.personPicturePath = data['personPicturePath']
                    self.personLanguage = data['personLanguage']
                    self.personContacts = data['personContacts']
                    self.personRelations = data['personRelations']
                    self.personPreferences = data['personPreferences']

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
                personName: {self.personName}\n\
                personStatus: {self.personStatus}\n\
                personFirstName: {self.personFirstName}\n\
                personLastName: {self.personLastName}\n\
                personBirthDate: {self.personBirthDate}\n\
                personPicturePath: {self.personPicturePath}\n\
                personLanguage: {self.personLanguage}\n\
                personContacts: {self.personContacts}\n\
                personRelations: {self.personRelations}\n\
                personPreferences: {self.personPreferences}\n")
        else:
            return NOT_CONFORM_TEXT
