"""extra import"""
import os

"""core imports"""
from globalValues import MAX_PROGRAMS_PREFERENCES
from globalValues import PERSONS_LOG_FILE_NAME
from globalValues import PERSON_INFORMATIONS
from globalValues import PERSON_PREFERENCES
from globalValues import PERSON_PREFERENCES_FILE_NAME
from classes.persons.personElementManager import *
from classes.persons.personPreference import PersonPreference
from classes.registries.classRegistry import ClassRegistry
from classes.storages.encryptedElementStorage import EncryptedElementStorage

"""basic values"""
BASIC_DESCRIPTION = "instance of person preference manager"
BASIC_CLASS_DESCRIPTION = "class which knows all the preferences that the persons can have"

class PersonPreferenceManager(PersonElementManager):
    """
        class which knows all the preferences that the persons can have

            it does not contain the choices of the persons: see PersonManager

            three origins:
                the core: PERSON_PREFERENCES of globalValues
                the mods: daughters of PersonPreference, see set_class_registry
                the applications and the systems: add_preference, they are saved and the other programs know them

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
                    preferencesCount: number of preferences (int) (readonly)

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
                    create_computer_manager: method used for share the values kept in the folder of the accounts of this computer (return: PersonPreferenceManager)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonPreferenceManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonPreferenceManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonPreferenceManager)

                elements methods:
                    get_element_class: method used for get the class of the elements kept by the manager (return: type)
                    get_element_key: method used for get the name which identifies a preference in the storage (return: str)

                registry methods:
                    set_class_registry: method used for give the registry of the mods, if one of them adds a preference (return: bool)
                    get_mods_preferences: method used for get the preferences added by the mods: daughters of PersonPreference written in the registry (return: dict ({name: PersonPreference}))

                preferences methods:
                    get_preferences: method used for get all the preferences: the ones of the core, of the mods, then of the programs (return: list(PersonPreference))
                    get_preference: method used for get a preference (return: PersonPreference (None if it is unknown))
                    add_preference: method used by a program for add its own preference: the interface shows it to the users with the others (return: bool (False if it is not conform, if its name is used by another program, or if it can not be saved))
                    remove_preference: method used for remove a preference added by a program: the choices of the persons stay in their informations (return: bool (False if it is unknown, or if it is one of the core or of a mod))

                storage methods:
                    put_preference: method used by add_preference for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written))
                    is_same: method used by put_preference for know if two preferences ask the same thing (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "PersonPreferenceManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonPreferenceManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # values which only exist in the current program, never saved
            self._corePreferences = self.create_core_preferences()
            self._classRegistry = None
            # preferences of the mods already created: {class: PersonPreference}
            self._modsPreferences = {}

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(usersDirectory: str):
        """
            method used by the class which manages the accounts of a folder: the preferences of the programs are kept in the same folder, in an encrypted file
            (if they can not be read, nothing is given: see is_available)

                return:
                    PersonPreferenceManager
        """
        storage = EncryptedElementStorage(storageName="personPreferences", storagePath=os.path.join(usersDirectory, PERSON_PREFERENCES_FILE_NAME))
        manager = PersonPreferenceManager(managerName="personPreferences", logFilePath=os.path.join(usersDirectory, PERSONS_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)

        return manager

    @staticmethod
    def create_core_preferences():
        """
            method used for create the preferences of the core, see PERSON_PREFERENCES of globalValues

                return:
                    dict ({name: PersonPreference})
        """
        return {name: PersonPreference(personPreferenceName=name, personPreferenceText=values["text"], personPreferenceGroup=values["group"], personPreferenceKind=values["kind"], personPreferenceChoices=values.get("choices"), personPreferenceMinimum=values.get("minimum"), personPreferenceMaximum=values.get("maximum"), personPreferenceUnit=values.get("unit", "")) for name, values in PERSON_PREFERENCES.items()}

    ###Properties###
    @property
    def preferencesCount(self):
        return len(self.get_preferences())

    @preferencesCount.setter
    def preferencesCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """elements methods"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager

                return:
                    type
        """
        return PersonPreference

    def get_element_key(self, element):
        """
            method used for get the name which identifies a preference in the storage

                return:
                    str
        """
        return element.personPreferenceName

    """registry methods"""
    def set_class_registry(self, registry: ClassRegistry):
        """
            method used for give the registry of the mods, if one of them adds a preference

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(registry, ClassRegistry):
            self._classRegistry = registry
            success = True

        return success

    def get_mods_preferences(self):
        """
            method used for get the preferences added by the mods: daughters of PersonPreference written in the registry

                return:
                    dict ({name: PersonPreference})
        """
        preferences = {}

        if self._classRegistry is not None:
            for modClass in self._classRegistry.modClasses.values():
                if issubclass(modClass, PersonPreference):
                    if modClass not in self._modsPreferences:
                        try:
                            self._modsPreferences[modClass] = modClass()
                        except Exception as error:
                            # kept: the error is written in the log only one time
                            self._modsPreferences[modClass] = None
                            self.write_log(f"preference of a mod not created: {modClass.__name__} ({type(error).__name__})", "ERROR")

                    preference = self._modsPreferences[modClass]

                    if preference is not None and preference.personPreferenceName not in ["", *PERSON_INFORMATIONS]:
                        preferences[preference.personPreferenceName] = preference

        return preferences

    """preferences methods"""
    def get_preferences(self):
        """
            method used for get all the preferences: the ones of the core, of the mods, then of the programs
            (two preferences with the same name: the first one is kept, nobody replaces a preference of the core)

                return:
                    list(PersonPreference)
        """
        return list({**self.read_instances(), **self.get_mods_preferences(), **self._corePreferences}.values())

    def get_preference(self, preferenceName: str):
        """
            method used for get a preference

                return:
                    PersonPreference (None if it is unknown)
        """
        foundPreference = None

        for preference in self.get_preferences():
            if preference.personPreferenceName == preferenceName:
                foundPreference = preference

        return foundPreference

    def add_preference(self, preference: PersonPreference):
        """
            method used by a program for add its own preference: the interface shows it to the users with the others
            (it is saved: a program can call this method at each start, its last version replaces the old one)

                example:
                    manager.add_preference(PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceOwner="application:meteo"))

                return:
                    bool (False if it is not conform, if its name is used by another program, or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(preference, PersonPreference) == False or preference.check_conformity() == False:
                self.emit_element_event("failedRegister", None, "preference not conform")
            elif preference.personPreferenceName == "":
                self.emit_element_event("failedRegister", preference, "no name")
            elif self.managerIsOpen == False:
                self.emit_element_event("failedRegister", preference, "storage not ready")
            elif preference.personPreferenceName in [*PERSON_INFORMATIONS, *self._corePreferences, *self.get_mods_preferences()]:
                self.emit_element_event("alreadyExists", preference)
            else:
                # filled by put_preference
                answer = {"problem": "preference not saved"}
                isSaved = self._elementStorage.change_data(self.put_preference, preference, answer)
                success = isSaved or answer["problem"] == ""

                if isSaved:
                    self.emit_element_event("registered", preference)
                elif answer["problem"] == "already exists":
                    self.emit_element_event("alreadyExists", preference)
                elif success == False:
                    self.emit_element_event("failedRegister", preference, answer["problem"])

        return success

    def remove_preference(self, preferenceName: str):
        """
            method used for remove a preference added by a program: the choices of the persons stay in their informations

                return:
                    bool (False if it is unknown, or if it is one of the core or of a mod)
        """
        success = False

        if self.readOnly == False:
            preference = self.get_preference(preferenceName)

            if preference is None:
                self.emit_element_event("notFound")
            elif preferenceName in [*self._corePreferences, *self.get_mods_preferences()]:
                self.emit_element_event("failedUnregister", preference, "preference of the core or of a mod")
            elif self._elementStorage.remove_element(preferenceName):
                success = True
                self.emit_element_event("unregistered", preference)
            else:
                self.emit_element_event("failedUnregister", preference, "storage not written")

        return success

    """storage methods"""
    def put_preference(self, data: dict, preference: PersonPreference, answer: dict):
        """
            method used by add_preference for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written)
        """
        success = False
        savedPreference = None
        record = self.find_record(data, preference.personPreferenceName)

        if record is not None:
            savedPreference = PersonTool.build_instance(record, PersonPreference)

        if savedPreference is not None and savedPreference.personPreferenceOwner != preference.personPreferenceOwner:
            answer["problem"] = "already exists"
        elif savedPreference is not None and self.is_same(savedPreference, preference):
            # the program has only started again
            answer["problem"] = ""
        elif record is None and len(data["elements"]) >= MAX_PROGRAMS_PREFERENCES:
            answer["problem"] = "too many preferences"
        else:
            success = self.put_record(data, preference)

        return success

    def is_same(self, firstPreference: PersonPreference, secondPreference: PersonPreference):
        """
            method used by put_preference for know if two preferences ask the same thing

                return:
                    bool
        """
        names = [name for name in firstPreference.to_dict() if name.startswith("personPreference")]

        return all(getattr(firstPreference, name) == getattr(secondPreference, name) for name in names)

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import the class of the elements)

                return:
                    dict ({operation: class})
        """
        from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceRegistered import PersonPreferenceRegistered
        from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceUnregistered import PersonPreferenceUnregistered
        from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceAlreadyExists import PersonPreferenceAlreadyExists
        from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceNotFound import PersonPreferenceNotFound
        from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedRegisterPersonPreference import FailedRegisterPersonPreference
        from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedUnregisterPersonPreference import FailedUnregisterPersonPreference

        return {
            **PersonElementManager.get_event_classes(self),
            "registered": PersonPreferenceRegistered,
            "unregistered": PersonPreferenceUnregistered,
            "alreadyExists": PersonPreferenceAlreadyExists,
            "notFound": PersonPreferenceNotFound,
            "failedRegister": FailedRegisterPersonPreference,
            "failedUnregister": FailedUnregisterPersonPreference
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
                preferencesCount: {self.preferencesCount}\n")
        else:
            return NOT_CONFORM_TEXT
