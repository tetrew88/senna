"""extra import"""
import os

"""core imports"""
from globalValues import MAX_PERSON_RELATIONS
from globalValues import PERSONS_FILE_NAME
from globalValues import PERSONS_LOG_FILE_NAME
from globalValues import PERSON_INFORMATIONS
from globalValues import PERSON_INFORMATION_DEFINED
from globalValues import PERSON_INFORMATION_ERASED
from globalValues import PERSON_RELATIONS
from globalValues import UNKNOWN_AGE
from classes.persons.person import Person
from classes.persons.personAuthorization import PersonAuthorization
from classes.persons.personAuthorizationManager import PersonAuthorizationManager
from classes.persons.personElementManager import *
from classes.persons.personPreferenceManager import PersonPreferenceManager
from classes.storages.encryptedElementStorage import EncryptedElementStorage
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of person manager"
BASIC_CLASS_DESCRIPTION = "class which keeps the persons: their informations, their family, their preferences"

class PersonManager(PersonElementManager):
    """
        class which keeps the persons: their informations, their family, their preferences

            a person can have an account, see set_user_person of UserManager, but it is not needed

            the methods which change a person do not check who calls them: the interface must check it with check_right and USER_RIGHT_MANAGE_USERS
            (UserManager gives to a connected user what it can do with its own person: see set_person_preference)

            the applications, the mods and the other systems never receive a Person: they use read_information, which checks their access

            security:
                the persons are in an encrypted file, in the folder of the accounts
                the values are never in the log, in an event or in an error: only the shown name, the status, and the names of the changed informations

            example:
                manager = PersonManager.create_computer_manager(usersDirectory)
                lea = manager.create_person("Léa", personBirthDate="2019-03-08")
                manager.get_person(lea.uuid).personAge                       -> 7
                manager.set_preference(lea.uuid, "dayTemperature", 20.5)

            heritage:
                MainClass
                ElementManager
                PersonElementManager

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
                    personsCount: number of persons (int) (readonly)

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
                    create_computer_manager: method used for share the values kept in the folder of the accounts of this computer (return: PersonManager)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonManager)

                elements methods:
                    get_element_class: method used for get the class of the elements kept by the manager (return: type)

                managers methods:
                    get_preference_manager: method used for get the class which knows the preferences that the persons can have (return: PersonPreferenceManager)
                    set_preference_manager: method used for choose the class which knows the preferences (return: bool)
                    get_access_manager: method used for get the class which knows what each program can read (return: PersonAuthorizationManager)
                    set_access_manager: method used for choose the class which knows what each program can read (return: bool)

                get methods:
                    get_persons: method used for get a copy of all the persons, in the order of the alphabet (return: list(Person) ([] if they can not be read, see is_available))
                    get_person: method used for get a copy of a person (return: Person (None if it is unknown))
                    get_person_age: method used for get the age of a person, without copy: it can be called often (return: int (-1 if the person or its birth date is not known))

                persons methods:
                    create_person: method used for create a person and save it (return: Person (None if a value is not conform, if the name is already used, or if it can not be saved))
                    add_person: method used for save a new person (return: bool (False if it is not conform, if its name is already used, or if it can not be saved))
                    update_person: method used for change informations of a person: one event for each one, without its value (return: bool (False if the person is unknown, if a value is not conform, or if it can not be saved))
                    remove_person: method used for remove a person, also from the relations of the others (return: bool (False if it is unknown or if the storage can not be written))
                    set_relation: method used for write what a person is for another one: the opposite is written for the other one at the same time (return: bool (False if a person is unknown, if the relation is not conform, or if it can not be saved))

                preferences methods:
                    set_preference: method used for write a preference of a person, None for erase it (return: bool (False if the person or the preference is unknown, if the value is not conform, or if it can not be saved))
                    check_preferences: method used for check values with the preferences known by the manager (return: bool)

                programs methods:
                    is_information_known: method used for know if an information or a preference exists (return: bool)
                    read_information: method used when an application, a mod or another system reads an information or a preference: its access is checked (return: value of the information (None if it is not known, or if the access is refused))
                    write_preference: method used when an application, a mod or another system writes a preference: it can only change the ones that it added itself (return: bool)
                    is_owner: method used for know if a program added a preference (return: bool)

                storage methods:
                    is_born: method used for check that a birth date is not in the future (return: bool (True without date))
                    is_name_used: method used for know if another person has the same name: the users could not know who is who (return: bool)
                    put_person: method used by add_person for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written))
                    change_person: method used by update_person for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written))
                    change_values: method used by change_person for write the new values in the person, with all the checks (return: str (problem, "" if all the values are accepted))
                    get_changes: method used by change_person for know what changed, without the values (return: dict ({name of the information: defined or erased}))
                    change_relations: method used by set_relation for change the two persons with only one writing (return: bool (False if nothing must be written))
                    take_person: method used by remove_person for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written: another program has already removed it))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "PersonManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            PersonElementManager.__init__(self,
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

            # managers of the preferences and of the accesses: these ones keep nothing, see create_computer_manager
            self._preferenceManager = PersonPreferenceManager(readOnly=False)
            self._accessManager = PersonAuthorizationManager(readOnly=False)

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(usersDirectory: str):
        """
            method used by the class which manages the accounts of a folder: the persons are kept in the same folder, in an encrypted file
            (if they can not be read, nothing is given: see is_available)

                return:
                    PersonManager
        """
        storage = EncryptedElementStorage(storageName="persons", storagePath=os.path.join(usersDirectory, PERSONS_FILE_NAME))
        manager = PersonManager(managerName="persons", logFilePath=os.path.join(usersDirectory, PERSONS_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)
        manager.set_preference_manager(PersonPreferenceManager.create_computer_manager(usersDirectory))
        manager.set_access_manager(PersonAuthorizationManager.create_computer_manager(usersDirectory))

        return manager

    ###Properties###
    @property
    def personsCount(self):
        return len(self.read_instances())

    @personsCount.setter
    def personsCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """elements methods"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager

                return:
                    type
        """
        return Person

    """managers methods"""
    def get_preference_manager(self):
        """
            method used for get the class which knows the preferences that the persons can have

                return:
                    PersonPreferenceManager
        """
        return self._preferenceManager

    def set_preference_manager(self, preferenceManager: PersonPreferenceManager):
        """
            method used for choose the class which knows the preferences

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(preferenceManager, PersonPreferenceManager):
            self._preferenceManager = preferenceManager
            success = True

        return success

    def get_access_manager(self):
        """
            method used for get the class which knows what each program can read

                return:
                    PersonAuthorizationManager
        """
        return self._accessManager

    def set_access_manager(self, accessManager: PersonAuthorizationManager):
        """
            method used for choose the class which knows what each program can read

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(accessManager, PersonAuthorizationManager):
            self._accessManager = accessManager
            success = True

        return success

    """get methods"""
    def get_persons(self):
        """
            method used for get a copy of all the persons, in the order of the alphabet

                return:
                    list(Person) ([] if they can not be read, see is_available)
        """
        return PersonTool.sort_persons(self.get_elements())

    def get_person(self, personUuid: str):
        """
            method used for get a copy of a person

                return:
                    Person (None if it is unknown)
        """
        return self.get_element(personUuid)

    def get_person_age(self, personUuid: str):
        """
            method used for get the age of a person, without copy: it can be called often

                return:
                    int (-1 if the person or its birth date is not known)
        """
        age = UNKNOWN_AGE
        person = self.read_instances().get(personUuid)

        if person is not None:
            age = person.personAge

        return age

    """persons methods"""
    def create_person(self, personName: str, **values):
        """
            method used for create a person and save it
            (values: other attributes of Person)

                example:
                    manager.create_person("Léa", personBirthDate="2019-03-08")

                return:
                    Person (None if a value is not conform, if the name is already used, or if it can not be saved)
        """
        person = None

        try:
            person = Person(personName=personName, readOnly=False, **values)
        except TypeError:
            self.emit_element_event("failedRegister", None, "value not conform")

        if person is not None and self.add_person(person) == False:
            person = None

        return person

    def add_person(self, person: Person):
        """
            method used for save a new person

                return:
                    bool (False if it is not conform, if its name is already used, or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(person, Person) == False or person.check_conformity() == False:
                self.emit_element_event("failedRegister", None, "person not conform")
            elif person.personName == "":
                self.emit_element_event("failedRegister", person, "no name")
            elif self.is_born(person.personBirthDate) == False:
                self.emit_element_event("failedRegister", person, "birth date in the future")
            elif self.check_preferences(person.personPreferences) == False:
                self.emit_element_event("failedRegister", person, "preference unknown or not conform")
            elif self.managerIsOpen == False:
                self.emit_element_event("failedRegister", person, "storage not ready")
            else:
                # filled by put_person
                answer = {"isKnown": False}
                success = self._elementStorage.change_data(self.put_person, person, answer)

                if success:
                    self.emit_element_event("registered", person)
                elif answer["isKnown"]:
                    self.emit_element_event("alreadyExists", person)
                else:
                    self.emit_element_event("failedRegister", person, "person not saved")

        return success

    def update_person(self, personUuid: str, values: dict):
        """
            method used for change informations of a person: one event for each one, without its value
            (values: names of the attributes of Person. If one value is refused, nothing changes)

                example:
                    manager.update_person(lea.uuid, {"personBirthDate": "2019-03-08", "personLanguage": "fr"})

                return:
                    bool (False if the person is unknown, if a value is not conform, or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            person = self.get_person(personUuid)

            if person is None:
                self.emit_element_event("notFound")
            else:
                # filled by change_person
                answer = {"problem": "person not saved", "person": person, "changes": {}}
                isSaved = self._elementStorage.change_data(self.change_person, personUuid, values, answer)
                success = isSaved or answer["problem"] == ""

                if isSaved:
                    for name, state in answer["changes"].items():
                        self.emit_element_event("informationChanged", answer["person"], changedPersonInformation=name, changedPersonInformationState=state)
                elif success == False:
                    self.emit_element_event("failedChangeInformation", person, answer["problem"])

        return success

    def remove_person(self, personUuid: str):
        """
            method used for remove a person, also from the relations of the others
            (its account stays: it is only not linked anymore)

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        success = False

        if self.readOnly == False:
            person = self.get_person(personUuid)

            if person is None:
                self.emit_element_event("notFound")
            elif self._elementStorage.change_data(self.take_person, personUuid):
                success = True
                self.emit_element_event("unregistered", person)
            else:
                self.emit_element_event("failedUnregister", person, "storage not written")

        return success

    def set_relation(self, personUuid: str, otherUuid: str, relation: str):
        """
            method used for write what a person is for another one: the opposite is written for the other one at the same time
            (relation: one of PERSON_RELATIONS, "" for erase it)

                example:
                    manager.set_relation(lea.uuid, paul.uuid, "parent")     # Paul is a parent of Léa, Léa is a child of Paul

                return:
                    bool (False if a person is unknown, if the relation is not conform, or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            person = self.get_person(personUuid)
            otherPerson = self.get_person(otherUuid)

            if person is None or otherPerson is None:
                self.emit_element_event("notFound")
            elif personUuid == otherUuid or self.check_attribute_type_conformity(relation, str) == False or relation not in ["", *PERSON_RELATIONS]:
                self.emit_element_event("failedChangeInformation", person, "relation not conform", changedPersonInformation="relations")
            elif self._elementStorage.change_data(self.change_relations, personUuid, otherUuid, relation):
                success = True
                state = PERSON_INFORMATION_ERASED

                if relation != "":
                    state = PERSON_INFORMATION_DEFINED

                for changedPerson in [person, otherPerson]:
                    self.emit_element_event("informationChanged", changedPerson, changedPersonInformation="relations", changedPersonInformationState=state)
            else:
                self.emit_element_event("failedChangeInformation", person, "person not saved", changedPersonInformation="relations")

        return success

    """preferences methods"""
    def set_preference(self, personUuid: str, preferenceName: str, value):
        """
            method used for write a preference of a person, None for erase it

                example:
                    manager.set_preference(lea.uuid, "wakeUpTime", "07:30")

                return:
                    bool (False if the person or the preference is unknown, if the value is not conform, or if it can not be saved)
        """
        success = False
        person = self.get_person(personUuid)

        if person is None:
            self.emit_element_event("notFound")
        elif person.set_preference(preferenceName, value) == False or (value is not None and self.check_preferences({preferenceName: value}) == False):
            # the name is not given: it can come from the network
            self.emit_element_event("failedChangeInformation", person, "preference unknown or not conform")
        else:
            # only this preference is given: another one can be changed by another program at the same time
            success = self.update_person(personUuid, {"personPreferences": {preferenceName: value}})

        return success

    def check_preferences(self, preferences: dict):
        """
            method used for check values with the preferences known by the manager

                return:
                    bool
        """
        knownPreferences = {preference.personPreferenceName: preference for preference in self.get_preference_manager().get_preferences()}

        return all(name in knownPreferences and knownPreferences[name].check_value(value) for name, value in preferences.items())

    """programs methods"""
    def is_information_known(self, informationName: str):
        """
            method used for know if an information or a preference exists

                return:
                    bool
        """
        return self.check_attribute_type_conformity(informationName, str) and (informationName in PERSON_INFORMATIONS or self.get_preference_manager().get_preference(informationName) is not None)

    def read_information(self, kind: str, readerName: str, personUuid: str, informationName: str):
        """
            method used when an application, a mod or another system reads an information or a preference: its access is checked
            (a program always reads the preferences that it added itself)

                example:
                    manager.read_information(PERSON_AUTHORIZATION_KIND_MOD, "ambiance", lea.uuid, "lightColor")

                return:
                    value of the information (None if it is not known, or if the access is refused)
        """
        value = None
        person = self.get_person(personUuid)

        if person is not None and self.is_information_known(informationName):
            if self.is_owner(kind, readerName, informationName) or self.get_access_manager().check_access(kind, readerName, informationName, person.personName):
                value = person.get_information(informationName)

        return value

    def write_preference(self, kind: str, readerName: str, personUuid: str, preferenceName: str, value):
        """
            method used when an application, a mod or another system writes a preference: it can only change the ones that it added itself

                return:
                    bool
        """
        success = False

        if self.is_owner(kind, readerName, preferenceName):
            success = self.set_preference(personUuid, preferenceName, value)
        else:
            self.emit_element_event("failedChangeInformation", self.get_person(personUuid), "preference of another program")

        return success

    def is_owner(self, kind: str, readerName: str, preferenceName: str):
        """
            method used for know if a program added a preference

                return:
                    bool
        """
        preference = self.get_preference_manager().get_preference(preferenceName)

        return preference is not None and preference.personPreferenceOwner == PersonAuthorization.get_access_name(kind, readerName)

    """storage methods"""
    def is_born(self, birthDate: str):
        """
            method used for check that a birth date is not in the future

                return:
                    bool (True without date)
        """
        return birthDate == "" or TimeTool.get_age(birthDate) >= 0

    def is_name_used(self, data: dict, personName: str, personUuid: str):
        """
            method used for know if another person has the same name: the users could not know who is who
            (upper and lower case are the same)

                return:
                    bool
        """
        return any(record["uuid"] != personUuid and record["data"]["personName"].casefold() == personName.casefold() for record in data["elements"])

    def put_person(self, data: dict, person: Person, answer: dict):
        """
            method used by add_person for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written)
        """
        success = False

        if self.find_record(data, person.uuid) is not None or self.is_name_used(data, person.personName, person.uuid):
            answer["isKnown"] = True
        else:
            success = self.put_record(data, person)

        return success

    def change_person(self, data: dict, personUuid: str, values: dict, answer: dict):
        """
            method used by update_person for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written)
        """
        success = False
        record = self.find_record(data, personUuid)
        person = None

        if record is not None:
            person = PersonTool.build_instance(record, Person)

        if person is not None:
            # a person locked before its creation can still be changed by the manager
            person = self.copy_element(person)
            lastPerson = self.copy_element(person)
            answer["problem"] = self.change_values(data, person, values)

            if answer["problem"] == "":
                answer["changes"] = self.get_changes(lastPerson, person)
                answer["person"] = person

                # nothing changed: nothing is written
                if answer["changes"] != {}:
                    answer["problem"] = "person not saved"
                    success = self.put_record(data, person, record)

        return success

    def change_values(self, data: dict, person: Person, values: dict):
        """
            method used by change_person for write the new values in the person, with all the checks

                return:
                    str (problem, "" if all the values are accepted)
        """
        problem = ""
        # the relations are changed by set_relation, which also changes the other person
        names = [value["attribute"] for value in PERSON_INFORMATIONS.values() if value["attribute"] not in ["personAge", "personRelations"]] + ["personPreferences"]

        if self.check_attribute_type_conformity(values, dict) == False or any(name not in names for name in values):
            problem = "value not conform"
        else:
            values = values.copy()
            changedPreferences = values.pop("personPreferences", {})

            try:
                person.update(values)

                # None: this preference is erased, and the ones which are not given do not change
                for name, value in changedPreferences.items():
                    if person.set_preference(name, value) == False:
                        raise TypeError("preference not conform")
            except Exception as error:
                problem = "value not conform"

            if problem == "":
                if person.personName == "":
                    problem = "no name"
                elif self.is_name_used(data, person.personName, person.uuid):
                    problem = "name already used"
                elif self.is_born(person.personBirthDate) == False:
                    problem = "birth date in the future"
                elif self.check_preferences({name: value for name, value in changedPreferences.items() if value is not None}) == False:
                    problem = "preference unknown or not conform"

        return problem

    def get_changes(self, lastPerson: Person, person: Person):
        """
            method used by change_person for know what changed, without the values

                return:
                    dict ({name of the information: defined or erased})
        """
        changes = {}
        # the age changes with the birth date: one event is enough
        names = [name for name in PERSON_INFORMATIONS if name != "age"]

        for name in [*names, *sorted({*lastPerson.personPreferences, *person.personPreferences})]:
            value = person.get_information(name)

            if value != lastPerson.get_information(name):
                changes[name] = PERSON_INFORMATION_DEFINED

                if value is None:
                    changes[name] = PERSON_INFORMATION_ERASED

        return changes

    def change_relations(self, data: dict, personUuid: str, otherUuid: str, relation: str):
        """
            method used by set_relation for change the two persons with only one writing

                return:
                    bool (False if nothing must be written)
        """
        success = True
        inverse = ""

        if relation != "":
            inverse = PERSON_RELATIONS[relation]["inverse"]

        for changedUuid, linkedUuid, newRelation in [(personUuid, otherUuid, relation), (otherUuid, personUuid, inverse)]:
            record = self.find_record(data, changedUuid)
            person = None

            if record is not None:
                person = PersonTool.build_instance(record, Person)

            if person is None:
                # removed by another program
                success = False
            else:
                person = self.copy_element(person)
                relations = person.personRelations
                relations.pop(linkedUuid, None)

                if newRelation != "":
                    relations[linkedUuid] = newRelation

                if len(relations) > MAX_PERSON_RELATIONS:
                    success = False
                else:
                    person.personRelations = relations
                    success = success and self.put_record(data, person, record)

        return success

    def take_person(self, data: dict, personUuid: str):
        """
            method used by remove_person for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written: another program has already removed it)
        """
        personsCount = len(data["elements"])
        data["elements"] = [record for record in data["elements"] if record["uuid"] != personUuid]

        for record in data["elements"]:
            if personUuid in record["data"]["personRelations"]:
                del record["data"]["personRelations"][personUuid]

        return len(data["elements"]) < personsCount

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import the class of the elements)

                return:
                    dict ({operation: class})
        """
        from classes.events.personEvents.personStorageEvents.personRegistered import PersonRegistered
        from classes.events.personEvents.personStorageEvents.personUnregistered import PersonUnregistered
        from classes.events.personEvents.personOperationEvents.personInformationChanged import PersonInformationChanged
        from classes.events.errors.personErrors.personOperationErrors.personAlreadyExists import PersonAlreadyExists
        from classes.events.errors.personErrors.personOperationErrors.personNotFound import PersonNotFound
        from classes.events.errors.personErrors.personOperationErrors.failedChangePersonInformation import FailedChangePersonInformation
        from classes.events.errors.personErrors.personStorageErrors.failedRegisterPerson import FailedRegisterPerson
        from classes.events.errors.personErrors.personStorageErrors.failedUnregisterPerson import FailedUnregisterPerson

        return {
            **PersonElementManager.get_event_classes(self),
            "registered": PersonRegistered,
            "unregistered": PersonUnregistered,
            "informationChanged": PersonInformationChanged,
            "alreadyExists": PersonAlreadyExists,
            "notFound": PersonNotFound,
            "failedChangeInformation": FailedChangePersonInformation,
            "failedRegister": FailedRegisterPerson,
            "failedUnregister": FailedUnregisterPerson
        }

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{PersonElementManager.__str__(self)}\
                personsCount: {self.personsCount}\n")
        else:
            return NOT_CONFORM_TEXT
