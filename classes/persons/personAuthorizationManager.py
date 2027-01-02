"""extra import"""
import os

"""core imports"""
from globalValues import MAX_PERSON_AUTHORIZATIONS
from globalValues import MAX_PROGRAMS_PREFERENCES
from globalValues import PERSONS_LOG_FILE_NAME
from globalValues import PERSON_AUTHORIZATIONS_FILE_NAME
from globalValues import PERSON_AUTHORIZATION_ALLOWED
from globalValues import PERSON_AUTHORIZATION_ASKED
from globalValues import PERSON_AUTHORIZATION_REFUSED
from classes.persons.personElementManager import *
from classes.persons.personAuthorization import PersonAuthorization
from classes.storages.encryptedElementStorage import EncryptedElementStorage

"""basic values"""
BASIC_DESCRIPTION = "instance of person authorization manager"
BASIC_CLASS_DESCRIPTION = "class which knows what each program can read about the persons: applications, mods, other systems"

class PersonAuthorizationManager(PersonElementManager):
    """
        class which knows what each program can read about the persons: applications, mods, other systems

            everything is refused before the choice of the administrator
            a program which reads something without access does not receive it, and the administrator sees what it asked

            limit: it protects the informations from a program which uses the methods of senna
                an application has the same rights as the user of the computer: a malicious one could open the files itself
                only authorize the applications and the mods whose origin is known

            example:
                manager.check_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", "language")              -> False: the access is asked
                manager.set_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", "language", True)          # choice of the administrator
                manager.check_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", "language")              -> True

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
                    accessesCount: number of programs which have asked something (int) (readonly)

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
                    create_computer_manager: method used for share the values kept in the folder of the accounts of this computer (return: PersonAuthorizationManager)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PersonAuthorizationManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PersonAuthorizationManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PersonAuthorizationManager)

                elements methods:
                    get_element_class: method used for get the class of the elements kept by the manager (return: type)
                    get_element_key: method used for get the name which identifies an access in the storage (return: str)

                access methods:
                    get_accesses: method used for get the accesses of all the programs which have asked something (return: list(PersonAuthorization))
                    get_access: method used for get the access of a program (return: PersonAuthorization (None if it never asked anything))
                    is_allowed: method used for know if a program can read an information or a preference, without event (return: bool (False if the administrator has not chosen))
                    check_access: method used when a program reads an information: a refusal gives an event, and the administrator sees what the program asks (return: bool)
                    ask_access: method used by a program for ask to read informations: the administrator chooses in the interface (return: bool (False if a value is not conform or if it can not be saved))
                    set_access: method used by the administrator for allow or refuse an information to a program (return: bool (False if a value is not conform or if it can not be saved))
                    remove_access: method used for forget a program: it must ask again (return: bool (False if it is unknown or if the storage can not be written))

                storage methods:
                    change_access: method used by ask_access and set_access for change what a program can read, and save it (return: bool)
                    put_access: method used by change_access for change the data of the storage, without another change at the same time (return: bool (False if nothing must be written))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "PersonAuthorizationManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PersonAuthorizationManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # refusals already given by this program: {(kind, name of the program, name of the information)}. Never saved
            self._refusals = set()

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(usersDirectory: str):
        """
            method used by the class which manages the accounts of a folder: the choices of the administrator are kept in the same folder, in an encrypted file
            (if they can not be read, nothing is given: see is_available)

                return:
                    PersonAuthorizationManager
        """
        storage = EncryptedElementStorage(storageName="personAuthorizations", storagePath=os.path.join(usersDirectory, PERSON_AUTHORIZATIONS_FILE_NAME))
        manager = PersonAuthorizationManager(managerName="personAuthorizations", logFilePath=os.path.join(usersDirectory, PERSONS_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)

        return manager

    ###Properties###
    @property
    def accessesCount(self):
        return len(self.read_instances())

    @accessesCount.setter
    def accessesCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """elements methods"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager

                return:
                    type
        """
        return PersonAuthorization

    def get_element_key(self, element):
        """
            method used for get the name which identifies an access in the storage

                return:
                    str
        """
        return PersonAuthorization.get_access_name(element.personAuthorizationKind, element.personAuthorizationReader)

    """access methods"""
    def get_accesses(self):
        """
            method used for get the accesses of all the programs which have asked something

                return:
                    list(PersonAuthorization)
        """
        return self.get_elements()

    def get_access(self, kind: str, readerName: str):
        """
            method used for get the access of a program

                return:
                    PersonAuthorization (None if it never asked anything)
        """
        return self.get_element(PersonAuthorization.get_access_name(kind, readerName))

    def is_allowed(self, kind: str, readerName: str, informationName: str):
        """
            method used for know if a program can read an information or a preference, without event

                return:
                    bool (False if the administrator has not chosen)
        """
        access = self.read_instances().get(PersonAuthorization.get_access_name(kind, readerName))

        return access is not None and access.get_state(informationName) == PERSON_AUTHORIZATION_ALLOWED

    def check_access(self, kind: str, readerName: str, informationName: str, personName: str = ""):
        """
            method used when a program reads an information: a refusal gives an event, and the administrator sees what the program asks
            (the event is only given the first time: a program can ask again every second)

                return:
                    bool
        """
        isAllowed = self.is_allowed(kind, readerName, informationName)
        refusal = (kind, readerName, informationName)

        if isAllowed:
            self._refusals.discard(refusal)
        elif refusal not in self._refusals:
            # the names come from the program: their number is limited
            if len(self._refusals) < MAX_PERSON_AUTHORIZATIONS * MAX_PROGRAMS_PREFERENCES:
                self._refusals.add(refusal)

            self.ask_access(kind, readerName, [informationName])
            self.emit_element_event("refused", self.get_access(kind, readerName), refusedPersonAuthorizationInformation=str(informationName), refusedPersonName=personName)

        return isAllowed

    def ask_access(self, kind: str, readerName: str, informationsNames: list):
        """
            method used by a program for ask to read informations: the administrator chooses in the interface

                example:
                    manager.ask_access(PERSON_AUTHORIZATION_KIND_APPLICATION, "meteo", ["language", "wakeUpTime"])

                return:
                    bool (False if a value is not conform or if it can not be saved)
        """
        success = False

        if self.check_attribute_type_conformity(informationsNames, list) and informationsNames != []:
            # a list and not a generator: each information is asked
            success = all([self.change_access(kind, readerName, name, PERSON_AUTHORIZATION_ASKED) for name in informationsNames])

        return success

    def set_access(self, kind: str, readerName: str, informationName: str, isAllowed: bool):
        """
            method used by the administrator for allow or refuse an information to a program
            (the interface must check before that the user is an administrator)

                return:
                    bool (False if a value is not conform or if it can not be saved)
        """
        state = PERSON_AUTHORIZATION_REFUSED

        if isAllowed is True:
            state = PERSON_AUTHORIZATION_ALLOWED

        return self.change_access(kind, readerName, informationName, state)

    def remove_access(self, kind: str, readerName: str):
        """
            method used for forget a program: it must ask again

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        success = False

        if self.readOnly == False:
            access = self.get_access(kind, readerName)

            if access is None:
                self.emit_element_event("notFound")
            elif self._elementStorage.remove_element(self.get_element_key(access)):
                success = True
                # the program can ask again, and the administrator sees it
                self._refusals = {refusal for refusal in self._refusals if refusal[:2] != (kind, readerName)}
                self.emit_element_event("unregistered", access)
            else:
                self.emit_element_event("failedUnregister", access, "storage not written")

        return success

    """storage methods"""
    def change_access(self, kind: str, readerName: str, informationName: str, state: str):
        """
            method used by ask_access and set_access for change what a program can read, and save it

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            # filled by put_access
            answer = {"problem": "access not saved", "access": None}

            if self.managerIsOpen == False:
                answer["problem"] = "storage not ready"
            elif self._elementStorage.change_data(self.put_access, kind, readerName, informationName, state, answer):
                answer["problem"] = ""
                self.emit_element_event("changed", answer["access"], changedPersonAuthorizationInformation=informationName, changedPersonAuthorizationState=state)

            success = answer["problem"] == ""

            if success == False:
                self.emit_element_event("failedChange", answer["access"], answer["problem"])

        return success

    def put_access(self, data: dict, kind: str, readerName: str, informationName: str, state: str, answer: dict):
        """
            method used by change_access for change the data of the storage, without another change at the same time

                return:
                    bool (False if nothing must be written)
        """
        success = False
        access = None
        record = self.find_record(data, PersonAuthorization.get_access_name(kind, readerName))

        if record is not None:
            access = PersonTool.build_instance(record, PersonAuthorization)

        if access is None:
            try:
                access = PersonAuthorization(personAuthorizationReader=readerName, personAuthorizationKind=kind, readOnly=False)
            except TypeError:
                access = None

        if access is None or access.personAuthorizationReader == "":
            answer["problem"] = "value not conform"
        elif record is None and len(data["elements"]) >= MAX_PERSON_AUTHORIZATIONS:
            answer["problem"] = "too many programs"
        else:
            answer["access"] = access
            lastState = access.get_state(informationName)
            informationsCount = len(access.personAuthorizationAskedInformations) + len(access.personAuthorizationAllowedInformations)

            # a program never changes the choice of the administrator by asking again
            if lastState == state or (state == PERSON_AUTHORIZATION_ASKED and lastState == PERSON_AUTHORIZATION_ALLOWED):
                answer["problem"] = ""
            elif state == PERSON_AUTHORIZATION_ASKED and informationsCount >= MAX_PROGRAMS_PREFERENCES:
                answer["problem"] = "too many informations"
            elif access.set_state(informationName, state) == False:
                answer["problem"] = "value not conform"
            else:
                success = self.put_record(data, access)

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import the class of the elements)

                return:
                    dict ({operation: class})
        """
        from classes.events.personAuthorizationEvents.personAuthorizationOperationEvents.personAuthorizationChanged import PersonAuthorizationChanged
        from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationUnregistered import PersonAuthorizationUnregistered
        from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationRefused import PersonAuthorizationRefused
        from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.failedChangePersonAuthorization import FailedChangePersonAuthorization
        from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.personAuthorizationNotFound import PersonAuthorizationNotFound
        from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedUnregisterPersonAuthorization import FailedUnregisterPersonAuthorization

        return {
            **PersonElementManager.get_event_classes(self),
            "changed": PersonAuthorizationChanged,
            "unregistered": PersonAuthorizationUnregistered,
            "refused": PersonAuthorizationRefused,
            "failedChange": FailedChangePersonAuthorization,
            "notFound": PersonAuthorizationNotFound,
            "failedUnregister": FailedUnregisterPersonAuthorization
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
                accessesCount: {self.accessesCount}\n")
        else:
            return NOT_CONFORM_TEXT
