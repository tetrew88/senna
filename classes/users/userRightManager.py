"""extra import"""
import os

"""core imports"""
from globalValues import USER_RIGHTS
from globalValues import USER_RIGHTS_FOR_ADMIN
from globalValues import USER_RIGHTS_FILE_NAME
from globalValues import USER_RIGHTS_LOG_FILE_NAME
from globalValues import USER_CATEGORY_ADMIN
from classes.registries.classRegistry import ClassRegistry
from classes.storages.elementManager import *
from classes.storages.encryptedElementStorage import EncryptedElementStorage
from classes.users.user import User
from classes.users.userRight import UserRight
from classes.users.userSession import UserSession

"""basic values"""
BASIC_DESCRIPTION = "instance of user right manager"
BASIC_CLASS_DESCRIPTION = "class which knows all the rights, and says if a user has one of them"

class UserRightManager(ElementManager):
    """
        class which knows all the rights, and says if a user has one of them

            it is the only place which decides: the screen, the browser and the programs of the network ask it
                is_allowed: for choose what is shown, without event
                check_right, check_rights and execute: when somebody does something, a refusal gives the event UserRightRefused and a line in the log

            a right can have a minimum age, chosen with set_right_minimum_age: it does not concern the administrators, or a person who received this right (see set_user_right)
                a person whose age is not known does not have this right

            only these ages are kept on the disk, if a storage was given to open: the rights changed for one person are in its account, see set_user_right of UserManager
            a right which is unknown is always refused

            only a person needs a right: a scenario launched by its trigger, a programmed task or a remote control has no connected user
                the program then calls the manager of the devices directly: the right was checked when a person wrote the scenario or the task
                see get_actions_rights of ScenarioManager: nobody can write in a scenario what he is not allowed to do

            example:
                rights = identifier.get_right_manager()

                rights.is_allowed(session, USER_RIGHT_CONTROL_LIGHTS)
                rights.execute(session, [deviceManager.get_control_right(lamp.uuid)], deviceManager.request_value, lamp.uuid, "on", True)

                # right of a program or of a mod
                rights.add_right(UserRight(userRightName="playMusic", userRightText="Ecouter la musique", userRightCategories=["Invited", "SuperUser"]))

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

                rights informations:
                    rightsCount: number of known rights, with the ones of the mods (int) (readonly)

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
                    create_computer_manager: method used by the class which manages the accounts of a folder: the refusals are written in a log of this folder, the minimum ages in a file (return: UserRightManager)
                    create_core_rights: method used for create the rights of the core, see USER_RIGHTS of globalValues (return: dict ({name: UserRight}))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserRightManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserRightManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserRightManager)

                opening methods:
                    is_available: method used for know if the rights can be checked now (return: bool)

                registry methods:
                    set_class_registry: method used for give the registry of the mods, if one of them adds a right (return: bool)
                    get_mods_rights: method used for get the rights added by the mods: daughters of UserRight written in the registry (return: dict ({name: UserRight}))

                rights methods:
                    get_rights: method used for get all the rights: the ones of the core, then the ones of the programs and of the mods (return: list(UserRight))
                    get_right: method used for get a right (return: UserRight (None if it is unknown))
                    add_right: method used by a program for add its own right (return: bool (False if it is not conform or if its name is already used))
                    remove_right: method used for remove a right added by add_right (return: bool (False if it is unknown or if it is a right of the core))

                ages methods:
                    get_minimum_age: method used for get the age needed for have a right: the one chosen by the administrator, else the one of the right (return: int (0: everybody))
                    set_right_minimum_age: method used for choose the age needed for have a right (return: bool (False if the right is unknown, if it is reserved to the administrators, or if the age is not conform or can not be saved))
                    read_minimum_ages: method used for read the ages chosen by the administrator, also the ones written by the other programs (return: dict ({name of the right: int}))
                    save_minimum_age: method used by set_right_minimum_age for keep an age (return: bool)
                    is_old_enough: method used for know if a user has the minimum age of a right (return: bool)

                check methods:
                    is_allowed: method used for know if a user has a right, without event: for choose what is shown (return: bool)
                    check_right: method used when a user does something which needs a right: a refusal gives an event (return: bool)
                    check_rights: method used when a user does something which needs several rights (return: bool (False if one of them is refused, or without right))
                    execute: method used for do something for a user, only if it has all the needed rights (return: answer of the method (False if a right is refused))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the right and of the user (return: str)
                    emit_right_event: method used for create an event about a right and emit it (return: bool (False if on_event failed))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "UserRightManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserRightManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # values which only exist in the current program, never saved
            self._rights = self.create_core_rights()
            self._classRegistry = None
            # rights of the mods already created: {class: UserRight}
            self._modsRights = {}
            # ages chosen by the administrator, {name of the right: age}, with the version of the storage where they were read
            self._lastAges = (None, {})

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(usersDirectory: str):
        """
            method used by the class which manages the accounts of a folder: the refusals are written in a log of this folder, the minimum ages in an encrypted file

                return:
                    UserRightManager
        """
        storage = EncryptedElementStorage(storageName="rights", storagePath=os.path.join(usersDirectory, USER_RIGHTS_FILE_NAME))
        manager = UserRightManager(managerName="rights", logFilePath=os.path.join(usersDirectory, USER_RIGHTS_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)

        return manager

    @staticmethod
    def create_core_rights():
        """
            method used for create the rights of the core, see USER_RIGHTS of globalValues

                return:
                    dict ({name: UserRight})
        """
        return {name: UserRight(userRightName=name, userRightText=values["text"], userRightCategories=values["categories"], userRightIsForAdmin=name in USER_RIGHTS_FOR_ADMIN, userRightMinimumAge=values.get("minimumAge", 0)) for name, values in USER_RIGHTS.items()}

    ###Properties###
    @property
    def rightsCount(self):
        return len(self.get_rights())

    @rightsCount.setter
    def rightsCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """opening methods"""
    def is_available(self):
        """
            method used for know if the rights can be checked now: always, the storage only keeps the minimum ages

                return:
                    bool
        """
        return True

    """registry methods"""
    def set_class_registry(self, registry: ClassRegistry):
        """
            method used for give the registry of the mods, if one of them adds a right

                example:
                    manager.set_class_registry(modManager.classRegistry)

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(registry, ClassRegistry):
            self._classRegistry = registry
            success = True

        return success

    def get_mods_rights(self):
        """
            method used for get the rights added by the mods: daughters of UserRight written in the registry
            (a mod can never replace a right of the core or of a program: this right would be given to everybody)

                return:
                    dict ({name: UserRight})
        """
        rights = {}

        if self._classRegistry is not None:
            for modClass in self._classRegistry.modClasses.values():
                if issubclass(modClass, UserRight):
                    if modClass not in self._modsRights:
                        try:
                            self._modsRights[modClass] = modClass()
                        except Exception as error:
                            # kept: the error is written in the log only one time
                            self._modsRights[modClass] = None
                            self.write_log(f"right of a mod not created: {modClass.__name__} ({type(error).__name__})", "ERROR")

                    right = self._modsRights[modClass]

                    if right is not None and right.userRightName != "" and right.userRightName not in [*self._rights, *rights]:
                        rights[right.userRightName] = right

        return rights

    """rights methods"""
    def get_rights(self):
        """
            method used for get all the rights: the ones of the core, then the ones of the programs and of the mods

                return:
                    list(UserRight)
        """
        return [*self._rights.values(), *self.get_mods_rights().values()]

    def get_right(self, rightName: str):
        """
            method used for get a right

                return:
                    UserRight (None if it is unknown)
        """
        right = None

        if self.check_attribute_type_conformity(rightName, str):
            right = self._rights.get(rightName)

            if right is None:
                right = self.get_mods_rights().get(rightName)

        return right

    def add_right(self, right: UserRight):
        """
            method used by a program for add its own right

                return:
                    bool (False if it is not conform or if its name is already used)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                if self.check_attribute_type_conformity(right, UserRight) == False or right.check_conformity() == False:
                    self.emit_right_event("failedRegister", None, "right not conform")
                elif right.userRightName == "":
                    self.emit_right_event("failedRegister", right, "no name")
                elif self.get_right(right.userRightName) is not None:
                    self.emit_right_event("alreadyExists", right)
                else:
                    # a new dict: another thread can be reading the old one
                    self._rights = {**self._rights, right.userRightName: right}
                    success = True
                    self.emit_right_event("registered", right)

        return success

    def remove_right(self, rightName: str):
        """
            method used for remove a right added by add_right

                return:
                    bool (False if it is unknown or if it is a right of the core)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                right = self.get_right(rightName)

                if right is None:
                    self.emit_right_event("notFound")
                elif rightName in USER_RIGHTS:
                    self.emit_right_event("failedUnregister", right, "right of the core")
                elif rightName not in self._rights:
                    self.emit_right_event("failedUnregister", right, "right of a mod")
                else:
                    self._rights = {name: value for name, value in self._rights.items() if name != rightName}
                    success = True
                    self.emit_right_event("unregistered", right)

        return success

    """ages methods"""
    def get_minimum_age(self, rightName: str):
        """
            method used for get the age needed for have a right: the one chosen by the administrator, else the one of the right

                return:
                    int (0: everybody)
        """
        minimumAge = 0
        right = self.get_right(rightName)

        if right is not None:
            minimumAge = self.read_minimum_ages().get(rightName, right.userRightMinimumAge)

        return minimumAge

    def set_right_minimum_age(self, rightName: str, minimumAge: int):
        """
            method used for choose the age needed for have a right
            (the interface must check before that the user can manage the accounts: USER_RIGHT_MANAGE_USERS)

                example:
                    rights.set_right_minimum_age(USER_RIGHT_OPEN_DOORS, 12)

                return:
                    bool (False if the right is unknown, if it is reserved to the administrators, or if the age is not conform or can not be saved)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                right = self.get_right(rightName)

                if right is None:
                    self.emit_right_event("notFound")
                elif right.userRightIsForAdmin:
                    self.emit_right_event("failedChangeMinimumAge", right, "right reserved to the administrators")
                elif UserRight.check_age_conformity(minimumAge) == False:
                    self.emit_right_event("failedChangeMinimumAge", right, "value not conform")
                elif self.get_minimum_age(rightName) == minimumAge:
                    success = True
                elif self.save_minimum_age(rightName, minimumAge):
                    success = True
                    self.emit_right_event("minimumAgeChanged", right, str(minimumAge))
                else:
                    self.emit_right_event("failedChangeMinimumAge", right, "age not saved")

        return success

    def read_minimum_ages(self):
        """
            method used for read the ages chosen by the administrator, also the ones written by the other programs
            (the storage is only read again if it changed. If it can not be read, the last ages known stay used)

                return:
                    dict ({name of the right: int})
        """
        lastVersion, ages = self._lastAges

        if self.managerIsOpen:
            # before the reading: if another program writes at the same time, the next call reads again
            version = self._elementStorage.get_data_version()

            if version is None or version != lastVersion:
                elements = self._elementStorage.read_elements()

                if elements is not None:
                    ages = {element["uuid"]: element.get("minimumAge") for element in elements if UserRight.check_age_conformity(element.get("minimumAge"))}
                    self._lastAges = (version, ages)

        return ages

    def save_minimum_age(self, rightName: str, minimumAge: int):
        """
            method used by set_right_minimum_age for keep an age
            (without storage, it is only kept until the end of the program)

                return:
                    bool
        """
        success = True

        if self.managerIsOpen:
            success = self._elementStorage.save_element({"uuid": rightName, "minimumAge": minimumAge})
        else:
            # a new dict: another thread can be reading the old one
            self._lastAges = (None, {**self._lastAges[1], rightName: minimumAge})

        return success

    def is_old_enough(self, user, right: UserRight):
        """
            method used for know if a user has the minimum age of a right
            (an administrator, and a person who received this right, do not need it)

                return:
                    bool (False if its age is not known)
        """
        minimumAge = self.get_minimum_age(right.userRightName)

        return minimumAge == 0 or user.has_category(USER_CATEGORY_ADMIN) or right.userRightName in user.userAllowedRights or user.userAge >= minimumAge

    """check methods"""
    def is_allowed(self, user, rightName: str):
        """
            method used for know if a user has a right, without event: for choose what is shown
            (user: User or UserSession, False or None if nobody is connected)

                return:
                    bool (False if the right is unknown)
        """
        isAllowed = False
        right = self.get_right(rightName)

        if right is not None and (self.check_attribute_type_conformity(user, User) or self.check_attribute_type_conformity(user, UserSession)):
            try:
                # is True: the answer of a mod can be anything
                isAllowed = right.is_allowed_for(user) is True and self.is_old_enough(user, right)
            except Exception as error:
                self.write_log(f"right {rightName} refused, its check failed: {type(error).__name__}", "ERROR")

        return isAllowed

    def check_right(self, user, rightName: str):
        """
            method used when a user does something which needs a right: a refusal gives an event
            (user: User or UserSession, False or None if nobody is connected)

                return:
                    bool (False if the right is unknown)
        """
        isAllowed = self.is_allowed(user, rightName)

        if isAllowed == False:
            right = self.get_right(rightName)

            if right is None:
                # the name is not given: it can come from the network
                self.emit_right_event("notFound")
            else:
                values = {}

                # nobody is connected, or the value is not a user: the event has no name
                if self.check_attribute_type_conformity(user, User) or self.check_attribute_type_conformity(user, UserSession):
                    values = {"refusedUserName": user.userName, "refusedUserCategory": user.userCategory}

                self.emit_right_event("refused", right, **values)

        return isAllowed

    def check_rights(self, user, rightsNames: list):
        """
            method used when a user does something which needs several rights, for example launch a scenario

                return:
                    bool (False if one of them is refused, or without right: a forgotten right never gives an access)
        """
        # a list and not a generator: each refused right gives its event
        return self.check_attribute_type_conformity(rightsNames, list) and rightsNames != [] and all([self.check_right(user, rightName) for rightName in rightsNames])

    def execute(self, user, rightsNames: list, method, *values):
        """
            method used for do something for a user, only if it has all the needed rights

                example:
                    rights.execute(session, scenarioManager.get_launch_rights(scenarioUuid), scenarioManager.run_scenario, scenarioUuid)

                return:
                    answer of the method (False if a right is refused)
        """
        answer = False

        if self.check_rights(user, rightsNames):
            answer = method(*values)

        return answer

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import UserRight)

                return:
                    dict ({operation: class})
        """
        from classes.events.userRightEvents.userRightOperationEvents.userRightMinimumAgeChanged import UserRightMinimumAgeChanged
        from classes.events.userRightEvents.userRightStorageEvents.userRightRegistered import UserRightRegistered
        from classes.events.userRightEvents.userRightStorageEvents.userRightUnregistered import UserRightUnregistered
        from classes.events.errors.userRightErrors.userRightOperationErrors.failedChangeUserRightMinimumAge import FailedChangeUserRightMinimumAge
        from classes.events.errors.userRightErrors.userRightOperationErrors.userRightAlreadyExists import UserRightAlreadyExists
        from classes.events.errors.userRightErrors.userRightOperationErrors.userRightNotFound import UserRightNotFound
        from classes.events.errors.userRightErrors.userRightOperationErrors.userRightRefused import UserRightRefused
        from classes.events.errors.userRightErrors.userRightStorageErrors.failedRegisterUserRight import FailedRegisterUserRight
        from classes.events.errors.userRightErrors.userRightStorageErrors.failedUnregisterUserRight import FailedUnregisterUserRight

        return {
            **ElementManager.get_event_classes(self),
            "registered": UserRightRegistered,
            "unregistered": UserRightUnregistered,
            "minimumAgeChanged": UserRightMinimumAgeChanged,
            "failedChangeMinimumAge": FailedChangeUserRightMinimumAge,
            "refused": UserRightRefused,
            "alreadyExists": UserRightAlreadyExists,
            "notFound": UserRightNotFound,
            "failedRegister": FailedRegisterUserRight,
            "failedUnregister": FailedUnregisterUserRight
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the right and of the user

                return:
                    str
        """
        text = ElementManager.get_event_text(self, event)
        rightName = getattr(event, "targetUserRightName", "")

        if rightName != "":
            text = f"{event.event}: {rightName}"
            userName = getattr(event, "refusedUserName", "")

            if userName != "":
                text = f"{text}, {userName}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def emit_right_event(self, operation: str, right: UserRight = None, subEvent: str = "", **values):
        """
            method used for create an event about a right and emit it: it is written in the log and given to on_event
                - right: None if it is unknown
                - values: attributes which only exist in this event, for example refusedUserName

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)

        if right is not None:
            event.set_target_from_instance(right)

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{ElementManager.__str__(self)}\
                rightsCount: {self.rightsCount}\n")
        else:
            return NOT_CONFORM_TEXT
