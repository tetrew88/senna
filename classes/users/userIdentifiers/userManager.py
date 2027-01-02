"""extra import"""
import math
import os
import threading
import time

"""core imports"""
from globalValues import BASIC_LOG_LEVEL
from globalValues import LOGIN_ERRORS_DURATION
from globalValues import LOGIN_PAUSE_DURATION
from globalValues import MAX_ADDRESS_LOGIN_ERRORS
from globalValues import MAX_LOGIN_ERRORS
from globalValues import MAX_LOGIN_ERRORS_RECORDS
from globalValues import MAX_LOGIN_PAUSE_DURATION
from globalValues import MAX_LOG_SIZE
from globalValues import MAX_NAME_LOGIN_ERRORS
from globalValues import MAX_PIN_ERRORS
from globalValues import PERSON_AUTHORIZATION_KIND_APPLICATION
from globalValues import UNKNOWN_AGE
from globalValues import USERS_FILE_NAME
from globalValues import USERS_LOG_FILE_NAME
from globalValues import USER_CATEGORIES
from globalValues import USER_CATEGORY_ADMIN
from globalValues import USER_CATEGORY_INVITED
from globalValues import USER_LONG_SESSION_DURATION
from globalValues import USER_SESSION_DURATION
from globalValues import USER_RIGHT_ALLOWED
from globalValues import USER_RIGHT_DEFAULT
from globalValues import USER_RIGHT_REFUSED
from globalValues import USER_PERSON_LINKED
from globalValues import USER_PERSON_UNLINKED
from classes.events.errors.error import Error
from classes.events.event import Event
from classes.persons.personAuthorization import PersonAuthorization
from classes.persons.personManager import PersonManager
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.passwordTools.passwordTool import PasswordTool
from classes.tools.userTools.userTool import UserTool
from classes.users.userStorages.encryptedUserStorage import EncryptedUserStorage
from classes.users.userStorages.userStorage import UserStorage
from classes.users.userRightManager import UserRightManager
from classes.users.userIdentifiers.userIdentifier import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user manager"
BASIC_CLASS_DESCRIPTION = "class which manages the accounts: creation, login, sessions, categories"

class UserManager(UserIdentifier):
    """
        class which manages the accounts: creation, login, sessions, categories

            it works on the computer which keeps the accounts (homeAutomationSystem), the other programs use UserClient
            the accounts are written by a UserStorage, given to open: another storage (database...) does not change this class

            security:
                a password is never kept, written in a log, in an event or in an error
                after too many wrong passwords, the next tries are refused during a pause, longer at each new error
                an unknown name and a wrong password give the same answer, after the same duration
                the last administrator can not be removed, disabled, or lose its category

            an account can be linked to a person, see set_user_person: its age is given to the other programs with its session, never its birth date

            the methods of the accounts (create_user, set_user_category...) do not check who calls them: the interface must check it with check_right and USER_RIGHT_MANAGE_USERS

            example:
                manager = UserManager(readOnly=False)
                manager.open(storage)

                if manager.has_users() == False:
                    manager.create_first_administrator("tetrew", "my long password")

                session = manager.login("tetrew", "my long password")

            heritage:
                MainClass
                UserIdentifier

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
                    logFilePath: path of the log of the logins and of the changes of the accounts, "" for no log (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserManager)
                    create_computer_manager: method used by the interfaces (home page, browser) for manage the accounts kept in a folder of this computer (return: UserManager)

                check methods:
                    check_logFilePath_conformity: method used for check the conformity of the logFilePath attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                opening methods:
                    open: method used for choose where the accounts are kept (return: bool (False if the class is locked or if the storage is not ready))
                    is_available: method used for know if the accounts can be read now (return: bool)

                accounts methods:
                    has_users: method used for know if an account exists, if not the first administrator must be created (return: bool (True if the accounts can not be read: nobody can become the first administrator because of a damaged file))
                    get_users: method used for get the accounts in the order of the alphabet, without the fingerprints of their passwords (return: list(User) (None if they can not be read))
                    get_user: method used for get an account, without the fingerprint of its password (return: User (None if it does not exist))
                    create_first_administrator: method used for create the first account, only on the screen or in a terminal of this computer: never from the network (return: bool (False if an account already exists))
                    check_system_password: method used before create_first_administrator: the first account can have the name and the password of the user of the computer (return: bool (None if the computer can not check it, or if an account already exists))
                    create_user: method used for create an account (return: bool (False if the name is already used, or if a value is not conform))
                    remove_user: method used for remove an account and close its sessions (return: bool (False if it does not exist, or if it is the last administrator))
                    set_user_category: method used for change the rights of an account, its sessions receive them immediately (return: bool (False if it does not exist, or if it is the last administrator))
                    set_user_right: method used for change a right for one person, its sessions receive it immediately (return: bool (False if the account or the right is unknown, or if the right can not be changed for this person))
                    reset_user_rights: method used for give back to a person all the rights of its category (return: bool (False if the account does not exist))
                    set_user_active: method used for allow or forbid the login of an account without remove it, the sessions of a disabled account are closed (return: bool (False if it does not exist, or if it is the last administrator))
                    reset_password: method used by an administrator when a user has lost its password: all the sessions of this user are closed (return: bool)
                    get_categories: method used for get the categories proposed for an account: the ones of the core, then the ones of the mods (return: list(str))
                    get_changeable_rights: method used for get the rights that an administrator can change for a person (return: list(UserRight) ([] for an administrator: it has all the rights))
                    get_user_rights: method used for get the rights of a person, without regard to the state of its account (return: dict ({name of the right: bool}))
                    get_category_class: method used for get the class of a category (return: type (None if it is not one of get_categories))
                    hide_password: method used for get the copy of an account that an interface can receive, without the fingerprint of the password (return: User (in the class of its category))
                    is_last_administrator: method used for know if nobody could manage the accounts without this user (return: bool)
                    read_users: method used for read the accounts with the fingerprints of their passwords, never give them to an interface (return: list(User) (None if they can not be read))
                    find_user: method used for find an account with the fingerprint of its password, never give it to an interface (return: User (which can be modified, None if it does not exist))
                    save_password: method used for change the password of an account, then close its sessions (return: bool)

                persons methods:
                    get_person_manager: method used for get the class which keeps the persons (return: PersonManager)
                    set_person_manager: method used for choose the class which keeps the persons (return: bool)
                    set_user_person: method used for link an account to a person, or remove this link (return: bool (False if the account or the person is unknown, or if the person already has another account))
                    remove_person: method used for remove a person, and its link with its account: the account stays (return: bool (False if the person is unknown or can not be removed))
                    save_user_person: method used by set_user_person for save the link, with its event (return: bool)
                    get_user_person: method used for get the person linked to an account (return: Person (None without person))
                    get_person_user: method used for get the account linked to a person, without the fingerprint of its password (return: User (None without account))
                    get_user_age: method used for get the age of the person linked to an account (return: int (-1 if it is not known))
                    set_own_preference: method used by the interface when a connected user changes one of its own preferences (return: bool)
                    get_session_person: method used for get the uuid of the person of a session (return: str ("" without person, or if the session is closed or locked))
                    get_person_information: method used by a program for read an information or a preference of the connected person (return: value (None if it is not known, or if the access is refused))
                    set_person_preference: method used by a program for write a preference of the connected person, only one that it added itself (return: bool)
                    ask_person_access: method used by a program for ask to read informations: the administrator chooses in the interface (return: bool)
                    add_person_preference: method used by a program for add its own preference, shown to the users with the others (return: bool)

                login methods:
                    login: method used for open a session with a name and a password (return: UserSession (with its token, False if the login is refused))
                    check_user_password: method used for check the password of an account, and count the errors (return: User (None if it is refused))
                    get_false_hash: method used for get a fingerprint which is the one of nobody (return: str)
                    change_password: method used by a connected user for change its own password: its other sessions are closed (return: bool (False if the current password is wrong or if the new one is not conform))

                pause methods:
                    get_waiting_time: method used for know how long a user must wait before a new try, after too many wrong passwords (return: int (in seconds, 0: no wait))
                    get_login_pauses: method used by UserMonitor for know the pauses in progress (return: list(dict) ({"counter": tuple, "errorCount": int, "user": User (None if the name is not the one of an account)}))
                    get_errors_limits: method used for get the counters of errors of a try, with the number of errors that each one accepts (return: dict ({counter: int}))
                    add_login_error: method used for count a wrong password, and start a pause if there are too many (return: None)

                sessions methods:
                    open_session: method used by login for create and save a session (return: UserSession (with its token, False if it can not be saved))
                    get_session_values: method used for get what a session receives from its account: category, rights, age (return: dict)
                    read_sessions: method used for read all the sessions, without their tokens: never give them to an interface (return: list(UserSession) (None if they can not be read))
                    check_session: method used for find again the session of a token, with the current category and rights of its user (return: UserSession (False if the session is expired, closed, or if the account is removed or disabled))
                    logout: method used for close a session (return: bool (False if the session does not exist))
                    lock_session: method used for lock a session without close it: it has no right before unlock_session (return: bool (False if the session does not exist))
                    unlock_session: method used for give back its rights to a locked session, with the password of its user (return: UserSession (False if the password is refused, or if the session does not exist anymore))
                    close_sessions: method used for close the sessions of an account (return: None)

                pin methods:
                    unlock_session_with_pin: method used for give back its rights to a locked session, with the PIN code of its user: after too many wrong codes, only the password is accepted (return: UserSession (False if the PIN code is refused, or if the session does not exist anymore: the password is then needed))
                    can_use_pin: method used for know if the user of a session can give its PIN code (return: bool (False without PIN code, after too many wrong codes, or if the session does not exist anymore))
                    change_pin: method used by a connected user for choose its PIN code, with its password (return: bool (False if the password is wrong or if the PIN code is not conform))
                    remove_pin: method used by a connected user for remove its PIN code (return: bool (False if the session does not exist or is locked, or if there is no PIN code))
                    add_pin_error: method used for count a wrong PIN code: after too many ones, only the password is accepted (return: None)

                event methods:
                    on_event: method called for each event and each error, a daughter writes it again for react (alert, send to the other programs...) (return: None)
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    emit_user_event: method used for create an event, write it in the log and give it to on_event (return: bool (False if on_event failed))

                log methods:
                    write_log: method used for write a message in the log of the manager (return: bool (False if the manager has no log, or if the log can not be written))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "UserManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            UserIdentifier.__init__(self,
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

            if self.check_attribute_type_conformity(logFilePath, str):
                self._logFilePath = logFilePath
                # values which only exist in the current program, never saved
                self._userStorage = None
                self._personManager = None
                self._falseHash = ""
                self._loginErrors = {}
                # number of wrong PIN codes by user, since the last right one
                self._pinErrors = {}
                self._loginLock = threading.RLock()
                self._changeLock = threading.RLock()
                self._errorsLock = threading.RLock()
                self._logLock = threading.RLock()
            else:
                raise TypeError("logFilePath must be str")

        except Exception as error:
            raise error

    @staticmethod
    def create_computer_manager(usersDirectory: str):
        """
            method used by the interfaces (home page, browser) for manage the accounts kept in a folder of this computer
            (if the accounts can not be read, nobody is accepted: see is_available)

                return:
                    UserManager
        """
        storage = EncryptedUserStorage(storagePath=os.path.join(usersDirectory, USERS_FILE_NAME))
        manager = UserManager(logFilePath=os.path.join(usersDirectory, USERS_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)
        manager.set_right_manager(UserRightManager.create_computer_manager(usersDirectory))
        manager.set_person_manager(PersonManager.create_computer_manager(usersDirectory))

        return manager

    ###Properties###
    @property
    def logFilePath(self):
        return self._logFilePath

    @logFilePath.setter
    def logFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._logFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("logFilePath must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_logFilePath_conformity(self):
        """
            method used for check the logFilePath attribute conformity

                return:
                    bool
        """
        logFilePathIsConform = False

        if self.check_attribute_type_conformity(self.logFilePath, str):
            logFilePathIsConform = True

        return logFilePathIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if UserIdentifier.check_attributes_conformity(self):
            if (self.check_logFilePath_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """opening methods"""
    def open(self, storage: UserStorage):
        """
            method used for choose where the accounts are kept

                return:
                    bool (False if the class is locked or if the storage is not ready)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(storage, UserStorage):
            if storage.is_ready():
                self._userStorage = storage
                success = True

        return success

    def is_available(self):
        """
            method used for know if the accounts can be read now

                return:
                    bool
        """
        return self._userStorage is not None and self._userStorage.is_ready()

    """accounts methods"""
    def has_users(self):
        """
            method used for know if an account exists, if not the first administrator must be created

                return:
                    bool (True if the accounts can not be read: nobody can become the first administrator because of a damaged file)
        """
        return self.get_users() != []

    def get_users(self):
        """
            method used for get the accounts in the order of the alphabet, without the fingerprints of their passwords

                return:
                    list(User) (None if they can not be read)
        """
        users = self.read_users()

        if users is not None:
            users = sorted([self.hide_password(user) for user in users], key=lambda user: UserTool.get_user_name_key(user.userName))

        return users

    def get_user(self, userName: str):
        """
            method used for get an account, without the fingerprint of its password

                return:
                    User (None if it does not exist)
        """
        user = self.find_user(userName)

        if user is not None:
            user = self.hide_password(user)

        return user

    def create_first_administrator(self, userName: str, password: str):
        """
            method used for create the first account, only on the screen or in a terminal of this computer: never from the network

                return:
                    bool (False if an account already exists)
        """
        with self._changeLock:
            return self.has_users() == False and self.create_user(userName, password, USER_CATEGORY_ADMIN)

    def check_system_password(self, password: str):
        """
            method used before create_first_administrator: the first account can have the name and the password of the user of the computer
            (only for the first account, and with the same pauses as a login: nobody can use senna for guess the password of the computer)

                return:
                    bool (None if the computer can not check it, or if an account already exists)
        """
        answer = None

        with self._loginLock:
            if self.has_users() == False:
                userName = UserTool.get_system_user_name()
                answer = False

                if self.get_waiting_time(userName) == 0:
                    answer = UserTool.check_system_password(password)

                    if answer is False:
                        self.add_login_error(userName, "")
                        self.emit_user_event("failedLogin")

        return answer

    def create_user(self, userName: str, password: str, userCategory: str = USER_CATEGORY_INVITED):
        """
            method used for create an account

                return:
                    bool (False if the name is already used, or if a value is not conform)
        """
        success = False
        failure = ""

        with self._changeLock:
            if UserTool.get_user_name_key(userName) == "" or self.get_category_class(userCategory) is None or PasswordTool.check_password_conformity(password) == False:
                failure = "value not conform"
            elif self.read_users() is None:
                failure = "accounts not available"
            elif self.find_user(userName) is not None:
                self.emit_user_event("alreadyExists", self.find_user(userName))
            else:
                user = self.get_category_class(userCategory)(userName=userName, readOnly=False)

                if user.set_password(password) and self._userStorage.save_user(user):
                    success = True
                    self.emit_user_event("registered", user)
                else:
                    failure = "account not saved"

            if failure != "":
                self.emit_user_event("failedRegister", None, failure)

        return success

    def remove_user(self, userName: str):
        """
            method used for remove an account and close its sessions

                return:
                    bool (False if it does not exist, or if it is the last administrator)
        """
        success = False

        with self._changeLock:
            user = self.find_user(userName)

            if user is None:
                self.emit_user_event("notFound")
            elif self.is_last_administrator(user):
                self.emit_user_event("failedUnregister", user, "last administrator")
            elif self._userStorage.remove_user(userName):
                success = True
                self.emit_user_event("unregistered", user)
            else:
                self.emit_user_event("failedUnregister", user, "account not saved")

        return success

    def set_user_category(self, userName: str, userCategory: str):
        """
            method used for change the rights of an account, its sessions receive them immediately

                return:
                    bool (False if it does not exist, or if it is the last administrator)
        """
        success = False

        with self._changeLock:
            user = self.find_user(userName)

            if user is None:
                self.emit_user_event("notFound")
            elif self.get_category_class(userCategory) is None:
                self.emit_user_event("failedChangeCategory", user, "value not conform")
            elif userCategory != USER_CATEGORY_ADMIN and self.is_last_administrator(user):
                self.emit_user_event("failedChangeCategory", user, "last administrator")
            else:
                user = user.change_category(self.get_category_class(userCategory))
                success = self._userStorage.save_user(user)

                if success:
                    self.emit_user_event("categoryChanged", user)
                else:
                    self.emit_user_event("failedChangeCategory", user, "account not saved")

        return success

    def set_user_right(self, userName: str, rightName: str, state: str):
        """
            method used for change a right for one person, its sessions receive it immediately
            (state: USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED, or USER_RIGHT_DEFAULT for take back the one of its category)
            (the account only keeps what is different from its category: the other rights follow it if it changes)

                example:
                    manager.set_user_right("lea", USER_RIGHT_OPEN_DOORS, USER_RIGHT_ALLOWED)

                return:
                    bool (False if the account or the right is unknown, or if the right can not be changed for this person)
        """
        success = False

        with self._changeLock:
            user = self.find_user(userName)
            right = self.get_right_manager().get_right(rightName)

            if user is None:
                self.emit_user_event("notFound")
            elif right is None:
                # the name is not given: it can be anything
                self.emit_user_event("failedChangeRights", user, "right unknown")
            elif state not in [USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED, USER_RIGHT_DEFAULT]:
                self.emit_user_event("failedChangeRights", user, "value not conform", changedUserRightName=rightName)
            elif USER_CATEGORY_ADMIN in user.userCategories:
                self.emit_user_event("failedChangeRights", user, "an administrator has all the rights", changedUserRightName=rightName, changedUserRightState=state)
            elif right.userRightIsForAdmin:
                self.emit_user_event("failedChangeRights", user, "right reserved to the administrators", changedUserRightName=rightName, changedUserRightState=state)
            else:
                # isActive does not change the right of the category: the account can be disabled now
                isDefault = any(category in user.userCategories for category in right.userRightCategories)
                savedState = state

                # refused by its category: no need to write it, even if the person is too young
                if state == USER_RIGHT_REFUSED and isDefault == False:
                    savedState = USER_RIGHT_DEFAULT
                # too young for this right: it is written, the person receives it in spite of its age
                elif state == USER_RIGHT_ALLOWED and isDefault and self.get_right_manager().get_minimum_age(rightName) <= max(user.userAge, 0):
                    savedState = USER_RIGHT_DEFAULT

                success = user.set_right(rightName, savedState) and self._userStorage.save_user(user)

                if success:
                    self.emit_user_event("rightsChanged", user, changedUserRightName=rightName, changedUserRightState=state)
                else:
                    self.emit_user_event("failedChangeRights", user, "account not saved", changedUserRightName=rightName, changedUserRightState=state)

        return success

    def reset_user_rights(self, userName: str):
        """
            method used for give back to a person all the rights of its category

                return:
                    bool (False if the account does not exist)
        """
        success = False

        with self._changeLock:
            user = self.find_user(userName)

            if user is None:
                self.emit_user_event("notFound")
            else:
                changedRights = user.userAllowedRights + user.userRefusedRights
                user.userAllowedRights = []
                user.userRefusedRights = []
                success = self._userStorage.save_user(user)

                for rightName in changedRights:
                    if success:
                        self.emit_user_event("rightsChanged", user, changedUserRightName=rightName, changedUserRightState=USER_RIGHT_DEFAULT)
                    else:
                        self.emit_user_event("failedChangeRights", user, "account not saved", changedUserRightName=rightName, changedUserRightState=USER_RIGHT_DEFAULT)

        return success

    def get_user_rights(self, user: User):
        """
            method used for get the rights of a person, without regard to the state of its account: for show them to the administrator
            (a disabled account has no right, but the administrator must see the ones it will have)

                return:
                    dict ({name of the right: bool})
        """
        activeUser = type(user).__init_from_dict__({**user.to_dict(), "isActive": True})
        activeUser.set_user_age(user.userAge)

        return {right.userRightName: self.get_right_manager().is_allowed(activeUser, right.userRightName) for right in self.get_right_manager().get_rights()}

    def get_changeable_rights(self, user: User):
        """
            method used for get the rights that an administrator can change for a person

                return:
                    list(UserRight) ([] for an administrator: it has all the rights)
        """
        rights = []

        if USER_CATEGORY_ADMIN not in user.userCategories:
            rights = [right for right in self.get_right_manager().get_rights() if right.userRightIsForAdmin == False]

        return rights

    def set_user_active(self, userName: str, isActive: bool):
        """
            method used for allow or forbid the login of an account without remove it, the sessions of a disabled account are closed

                return:
                    bool (False if it does not exist, or if it is the last administrator)
        """
        success = False

        with self._changeLock:
            user = self.find_user(userName)

            if user is None:
                self.emit_user_event("notFound")
            elif self.check_attribute_type_conformity(isActive, bool) == False:
                self.emit_user_event("failedChangeState", user, "value not conform")
            elif isActive == False and self.is_last_administrator(user):
                self.emit_user_event("failedChangeState", user, "last administrator")
            else:
                user.isActive = isActive
                success = self._userStorage.save_user(user)

                if success == False:
                    self.emit_user_event("failedChangeState", user, "account not saved")
                elif isActive:
                    self.emit_user_event("activated", user)
                else:
                    self.close_sessions(user)
                    self.emit_user_event("disabled", user)

        return success

    def reset_password(self, userName: str, newPassword: str):
        """
            method used by an administrator when a user has lost its password: all the sessions of this user are closed, and its PIN code is removed

                return:
                    bool
        """
        with self._changeLock:
            user = self.find_user(userName)

            if user is None:
                self.emit_user_event("notFound")

            if user is not None:
                # somebody else can know the old one
                user.remove_pin()

            return user is not None and self.save_password(user, newPassword)

    def get_categories(self):
        """
            method used for get the categories proposed for an account: the ones of the core, then the ones of the mods

                return:
                    list(str)
        """
        categories = list(USER_CATEGORIES)

        if self._userStorage is not None:
            for name, modClass in self._userStorage.get_class_registry().modClasses.items():
                if issubclass(modClass, User) and name not in [*categories, "User"]:
                    categories.append(name)

        return categories

    def get_category_class(self, category: str):
        """
            method used for get the class of a category

                return:
                    type (None if it is not one of get_categories)
        """
        categoryClass = None

        if self._userStorage is not None and category in self.get_categories():
            categoryClass = self._userStorage.get_class_registry().get_class(category)

        return categoryClass

    def hide_password(self, user: User):
        """
            method used for get the copy of an account that an interface can receive, without the fingerprint of the password

                return:
                    User (in the class of its category)
        """
        copiedUser = type(user).__init_from_dict__(user.to_dict())
        copiedUser.set_user_age(self.get_user_age(user))

        return copiedUser

    def is_last_administrator(self, user: User):
        """
            method used for know if nobody could manage the accounts without this user

                return:
                    bool
        """
        administrators = [UserTool.get_user_name_key(savedUser.userName) for savedUser in self.read_users() or [] if savedUser.has_category(USER_CATEGORY_ADMIN)]

        return administrators == [UserTool.get_user_name_key(user.userName)]

    def read_users(self):
        """
            method used for read the accounts with the fingerprints of their passwords, never give them to an interface

                return:
                    list(User) (None if they can not be read)
        """
        users = None

        if self._userStorage is not None:
            users = self._userStorage.read_users()

        return users

    def find_user(self, userName: str):
        """
            method used for find an account with the fingerprint of its password, never give it to an interface

                return:
                    User (which can be modified, None if it does not exist)
        """
        foundUser = None
        key = UserTool.get_user_name_key(userName)

        for user in self.read_users() or []:
            if key != "" and UserTool.get_user_name_key(user.userName) == key:
                foundUser = user.clone(readOnly=False)
                foundUser.set_user_age(self.get_user_age(user))

        return foundUser

    def save_password(self, user: User, newPassword: str, keptFingerprint: str = ""):
        """
            method used for change the password of an account, then close its sessions
            (keptFingerprint: session which stays open)

                return:
                    bool
        """
        success = user.set_password(newPassword) and self._userStorage.save_user(user)

        if success:
            self.close_sessions(user, keptFingerprint)
            self.emit_user_event("passwordChanged", user)
        else:
            self.emit_user_event("failedChangePassword", user, "value not conform or account not saved")

        return success

    """persons methods"""
    def get_person_manager(self):
        """
            method used for get the class which keeps the persons
            (created at the first use, without storage: see create_computer_manager)

                return:
                    PersonManager
        """
        if self._personManager is None:
            self._personManager = PersonManager(managerName="persons", readOnly=False)

        return self._personManager

    def set_person_manager(self, personManager: PersonManager):
        """
            method used for choose the class which keeps the persons

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(personManager, PersonManager):
            self._personManager = personManager
            success = True

        return success

    def set_user_person(self, userName: str, personUuid: str):
        """
            method used for link an account to a person, or remove this link with ""
            (a person only has one account)

                example:
                    manager.set_user_person("lea", lea.uuid)

                return:
                    bool (False if the account or the person is unknown, or if the person already has another account)
        """
        success = False

        with self._changeLock:
            user = self.find_user(userName)
            # the name is only used in the event: a removed person does not have one anymore
            person = None

            if user is None:
                self.emit_user_event("notFound")
            elif personUuid == "":
                person = self.get_user_person(userName)
                success = self.save_user_person(user, "", getattr(person, "personName", ""), USER_PERSON_UNLINKED)
            else:
                person = self.get_person_manager().get_person(personUuid)
                otherUser = self.get_person_user(personUuid)

                if person is None:
                    self.emit_user_event("failedChangePerson", user, "person unknown")
                elif otherUser is not None and UserTool.get_user_name_key(otherUser.userName) != UserTool.get_user_name_key(userName):
                    self.emit_user_event("failedChangePerson", user, "person already linked to another account", changedUserPersonName=person.personName, changedUserPersonState=USER_PERSON_LINKED)
                else:
                    success = self.save_user_person(user, personUuid, person.personName, USER_PERSON_LINKED)

        return success

    def remove_person(self, personUuid: str):
        """
            method used for remove a person, and its link with its account: the account stays

                return:
                    bool (False if the person is unknown or can not be removed)
        """
        user = self.get_person_user(personUuid)
        success = self.get_person_manager().remove_person(personUuid)

        if success and user is not None:
            self.set_user_person(user.userName, "")

        return success

    def save_user_person(self, user: User, personUuid: str, personName: str, state: str):
        """
            method used by set_user_person for save the link, with its event

                return:
                    bool
        """
        user.userPersonUuid = personUuid
        success = self._userStorage.save_user(user)

        if success:
            self.emit_user_event("personChanged", user, changedUserPersonName=personName, changedUserPersonState=state)
        else:
            self.emit_user_event("failedChangePerson", user, "account not saved", changedUserPersonName=personName, changedUserPersonState=state)

        return success

    def get_user_person(self, userName: str):
        """
            method used for get the person linked to an account

                return:
                    Person (None without person)
        """
        person = None
        user = self.find_user(userName)

        if user is not None and user.userPersonUuid != "":
            person = self.get_person_manager().get_person(user.userPersonUuid)

        return person

    def get_person_user(self, personUuid: str):
        """
            method used for get the account linked to a person, without the fingerprint of its password

                return:
                    User (None without account)
        """
        foundUser = None

        for user in self.read_users() or []:
            if personUuid != "" and user.userPersonUuid == personUuid:
                foundUser = self.hide_password(user)

        return foundUser

    def get_user_age(self, user: User):
        """
            method used for get the age of the person linked to an account

                return:
                    int (-1 if it is not known)
        """
        age = UNKNOWN_AGE

        if user.userPersonUuid != "":
            age = self.get_person_manager().get_person_age(user.userPersonUuid)

        return age

    def set_own_preference(self, sessionToken: str, preferenceName: str, value):
        """
            method used by the interface when a connected user changes one of its own preferences, None for erase it
            (only for the interface of the core: a program uses set_person_preference)

                return:
                    bool
        """
        personUuid = self.get_session_person(sessionToken)

        return personUuid != "" and self.get_person_manager().set_preference(personUuid, preferenceName, value)

    def get_session_person(self, sessionToken: str):
        """
            method used for get the uuid of the person of a session

                return:
                    str ("" without person, or if the session is closed or locked)
        """
        personUuid = ""
        session = self.check_session(sessionToken)

        if session is not False and session.userSessionIsLocked == False:
            personUuid = getattr(self.find_user(session.userName), "userPersonUuid", "")

        return personUuid

    def get_person_information(self, sessionToken: str, informationName: str, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for read an information or a preference of the connected person: the administrator chooses what each program can read
            (informationName: one of PERSON_INFORMATIONS or the name of a preference. readerName: name of the program)

                example:
                    identifier.get_person_information(session.userSessionToken, "age", "films")

                return:
                    value (None if it is not known, if the access is refused, or if the session is locked)
        """
        value = None
        personUuid = self.get_session_person(sessionToken)

        if personUuid != "":
            value = self.get_person_manager().read_information(readerKind, readerName, personUuid, informationName)

        return value

    def set_person_preference(self, sessionToken: str, preferenceName: str, value, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for write a preference of the connected person, only one that it added itself: see add_person_preference

                return:
                    bool
        """
        personUuid = self.get_session_person(sessionToken)

        return personUuid != "" and self.get_person_manager().write_preference(readerKind, readerName, personUuid, preferenceName, value)

    def ask_person_access(self, informationsNames: list, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for ask to read informations: the administrator chooses in the interface

                example:
                    identifier.ask_person_access(["age", "filmStyles"], "films")

                return:
                    bool (True: the request is saved, not accepted)
        """
        return self.get_person_manager().get_access_manager().ask_access(readerKind, readerName, informationsNames)

    def add_person_preference(self, preference: PersonPreference, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for add its own preference, shown to the users with the others
            (the program becomes its owner: it can always read it and write it. It can call this method at each start)

                return:
                    bool (False if it is not conform, or if its name is already used)
        """
        success = False

        try:
            ownPreference = PersonPreference.__init_from_dict__({**preference.to_dict(), "personPreferenceOwner": PersonAuthorization.get_access_name(readerKind, readerName), "readOnly": False})
            success = self.get_person_manager().get_preference_manager().add_preference(ownPreference)
        except Exception as error:
            self.write_log(f"preference of a program refused: {type(error).__name__}", "ERROR")

        return success

    """login methods"""
    def login(self, userName: str, password: str, userAddress: str = "", stayConnected: bool = False):
        """
            method used for open a session with a name and a password
            (userAddress: address of the visitor, "" for the screen of this computer)

                return:
                    UserSession (with its token, False if the login is refused)
        """
        session = False

        if UserTool.check_user_address_conformity(userAddress) and self.check_attribute_type_conformity(stayConnected, bool):
            user = self.check_user_password(userName, password, userAddress)

            if user is not None:
                session = self.open_session(user, userAddress, stayConnected)

        return session

    def check_user_password(self, userName: str, password: str, userAddress: str):
        """
            method used for check the password of an account, and count the errors

                return:
                    User (None if it is refused)
        """
        acceptedUser = None

        # only one check at the same time: several tries sent together can not avoid the pause
        with self._loginLock:
            if self.is_available():
                user = self.find_user(userName)

                if self.get_waiting_time(userName, userAddress) > 0:
                    self.emit_user_event("loginPaused", user)
                else:
                    passwordHash = self.get_false_hash()

                    if user is not None and user.isActive and user.userHasPassword:
                        passwordHash = user.userPasswordHash

                    # an unknown name takes the same time as a wrong password: the names can not be guessed
                    if PasswordTool.check_password(password, passwordHash) and passwordHash != self.get_false_hash():
                        acceptedUser = user
                        self._loginErrors.pop(("both", UserTool.get_user_name_key(userName), userAddress), None)
                        self._pinErrors.pop(UserTool.get_user_name_key(userName), None)

                        # the fingerprints become stronger with the versions of senna
                        if PasswordTool.is_password_hash_old(passwordHash) and user.set_password(password):
                            self._userStorage.save_user(user)
                    else:
                        self.add_login_error(userName, userAddress)
                        self.emit_user_event("failedLogin", user)

        return acceptedUser

    def get_false_hash(self):
        """
            method used for get a fingerprint which is the one of nobody

                return:
                    str
        """
        if self._falseHash == "":
            self._falseHash = PasswordTool.create_password_hash(UserTool.create_session_token())

        return self._falseHash

    def change_password(self, sessionToken: str, password: str, newPassword: str):
        """
            method used by a connected user for change its own password: its other sessions are closed

                return:
                    bool (False if the current password is wrong or if the new one is not conform)
        """
        success = False
        session = self.check_session(sessionToken)

        # a locked session only accepts unlock_session and logout
        if session is not False and session.userSessionIsLocked == False and PasswordTool.check_password_conformity(newPassword):
            user = self.check_user_password(session.userName, password, session.userAddress)

            if user is not None:
                with self._changeLock:
                    # read again: an administrator could have changed it during the check
                    user = self.find_user(session.userName)
                    success = user is not None and self.save_password(user, newPassword, session.userSessionFingerprint)

        return success

    """pause methods"""
    def get_waiting_time(self, userName: str, userAddress: str = ""):
        """
            method used for know how long a user must wait before a new try, after too many wrong passwords

                return:
                    int (in seconds, 0: no wait)
        """
        waitingTime = 0

        with self._errorsLock:
            for key in self.get_errors_limits(userName, userAddress):
                if key in self._loginErrors:
                    waitingTime = max(waitingTime, self._loginErrors[key]["pauseEnd"] - time.monotonic())

        # round: the computer can find 60.00000000001 in place of 60, which would become 61
        return math.ceil(round(waitingTime, 3))

    def get_login_pauses(self):
        """
            method used by UserMonitor for know the pauses in progress
            (counter is only a key: it can contain an address, never write it or give it to an interface)

                return:
                    list(dict) ({"counter": tuple, "errorCount": int, "user": User (None if the name is not the one of an account)})
        """
        pauses = []

        with self._errorsLock:
            records = {counter: dict(record) for counter, record in self._loginErrors.items() if record["pauseEnd"] > time.monotonic()}

        for counter, record in records.items():
            user = None

            # the counter of an address has no name
            if counter[0] != "address":
                user = self.find_user(counter[1])

            pauses.append({"counter": counter, "errorCount": record["count"], "user": user})

        return pauses

    def get_errors_limits(self, userName: str, userAddress: str):
        """
            method used for get the counters of errors of a try, with the number of errors that each one accepts

                return:
                    dict ({counter: int})
        """
        key = UserTool.get_user_name_key(userName)
        limits = {("both", key, str(userAddress)): MAX_LOGIN_ERRORS}

        # the screen of this computer only has the first counter: somebody else on the network can not block it
        if userAddress != "":
            limits[("address", str(userAddress))] = MAX_ADDRESS_LOGIN_ERRORS

            if key != "":
                limits[("name", key)] = MAX_NAME_LOGIN_ERRORS

        return limits

    def add_login_error(self, userName: str, userAddress: str):
        """
            method used for count a wrong password, and start a pause if there are too many
        """
        with self._errorsLock:
            now = time.monotonic()

            for key in list(self._loginErrors):
                if now - self._loginErrors[key]["lastError"] > LOGIN_ERRORS_DURATION:
                    del self._loginErrors[key]

            for key, limit in self.get_errors_limits(userName, userAddress).items():
                record = self._loginErrors.pop(key, {"count": 0, "lastError": now, "pauseEnd": now})
                record["count"] += 1
                record["lastError"] = now

                if record["count"] >= limit:
                    # min: the power never becomes a too big number
                    record["pauseEnd"] = now + min(LOGIN_PAUSE_DURATION * 2 ** min(record["count"] - limit, 10), MAX_LOGIN_PAUSE_DURATION)

                self._loginErrors[key] = record

            # the oldest errors are forgotten: a lot of false names can not fill the memory
            while len(self._loginErrors) > MAX_LOGIN_ERRORS_RECORDS:
                del self._loginErrors[next(iter(self._loginErrors))]

    """sessions methods"""
    def open_session(self, user: User, userAddress: str, stayConnected: bool):
        """
            method used by login for create and save a session

                return:
                    UserSession (with its token, False if it can not be saved)
        """
        duration = USER_SESSION_DURATION

        if stayConnected:
            duration = USER_LONG_SESSION_DURATION

        session = UserSession(userSessionToken=UserTool.create_session_token(), userName=user.userName, userAddress=userAddress, timeToLive=duration, **self.get_session_values(user))

        if self._userStorage.save_session(session):
            self.emit_user_event("loggedIn", user)
        else:
            session = False
            self.emit_user_event("failedLogin", user, "session not saved")

        return session

    def get_session_values(self, user: User):
        """
            method used for get what a session receives from its account: category, rights, age
            (the minimum ages are only known on this computer: the session says to the other programs what the age of the user changes)

                return:
                    dict
        """
        allowedRights = user.userAllowedRights
        refusedRights = user.userRefusedRights

        for right in self.get_changeable_rights(user):
            if right.userRightName not in [*allowedRights, *refusedRights]:
                if self.get_right_manager().is_old_enough(user, right) == False:
                    refusedRights = [*refusedRights, right.userRightName]
                elif right.userRightMinimumAge > 0 and right.is_allowed_for(user) is True:
                    # the administrator chose another age than the one written in the right
                    allowedRights = [*allowedRights, right.userRightName]

        return {"userCategories": user.userCategories, "userAllowedRights": allowedRights, "userRefusedRights": refusedRights, "userAge": user.userAge}

    def read_sessions(self):
        """
            method used for read all the sessions, without their tokens: never give them to an interface

                return:
                    list(UserSession) (None if they can not be read)
        """
        sessions = None

        if self._userStorage is not None:
            sessions = self._userStorage.read_sessions()

        return sessions

    def check_session(self, sessionToken: str):
        """
            method used for find again the session of a token, with the current category and rights of its user

                return:
                    UserSession (False if the session is expired, closed, or if the account is removed or disabled)
        """
        foundSession = False
        fingerprint = UserTool.get_token_fingerprint(sessionToken)

        if fingerprint != "" and self._userStorage is not None:
            for session in self._userStorage.read_sessions() or []:
                if session.userSessionFingerprint == fingerprint and session.isExpired == False:
                    user = self.find_user(session.userName)

                    if user is not None and user.isActive:
                        foundSession = UserSession.__init_from_dict__({**session.to_dict(), **self.get_session_values(user)})
                        foundSession._userSessionToken = sessionToken

        return foundSession

    def logout(self, sessionToken: str):
        """
            method used for close a session

                return:
                    bool (False if the session does not exist)
        """
        success = False
        session = self.check_session(sessionToken)

        if session is not False and self._userStorage.remove_session(session.userSessionFingerprint):
            success = True
            self.emit_user_event("loggedOut", self.find_user(session.userName))

        return success

    def lock_session(self, sessionToken: str):
        """
            method used for lock a session without close it (example: nobody touches the screen anymore): it has no right before unlock_session

                return:
                    bool (False if the session does not exist)
        """
        success = False
        session = self.check_session(sessionToken)

        if session is not False:
            if session.userSessionIsLocked:
                # already locked, for example by another window: nothing to change
                success = True
            elif self._userStorage.change_session_lock(session.userSessionFingerprint, True):
                success = True
                self.emit_user_event("sessionLocked", self.find_user(session.userName))

        return success

    def unlock_session(self, sessionToken: str, password: str):
        """
            method used for give back its rights to a locked session, with the password of its user: the wrong passwords are counted as for a login

                return:
                    UserSession (False if the password is refused, or if the session does not exist anymore: login opens then a new one)
        """
        unlockedSession = False
        session = self.check_session(sessionToken)

        # the address of the login: somebody else on the network can not block the screen of this computer
        if session is not False and self.check_user_password(session.userName, password, session.userAddress) is not None:
            if self._userStorage.change_session_lock(session.userSessionFingerprint, False):
                # read again: the account could have been disabled during the check of the password
                unlockedSession = self.check_session(sessionToken)

            if unlockedSession is False:
                self.emit_user_event("failedUnlockSession", self.find_user(session.userName), "session closed")
            else:
                self.emit_user_event("sessionUnlocked", self.find_user(session.userName))

        return unlockedSession

    def close_sessions(self, user: User, keptFingerprint: str = ""):
        """
            method used for close the sessions of an account
            (keptFingerprint: session which stays open)
        """
        for session in self._userStorage.read_sessions() or []:
            if UserTool.get_user_name_key(session.userName) == UserTool.get_user_name_key(user.userName) and session.userSessionFingerprint != keptFingerprint:
                self._userStorage.remove_session(session.userSessionFingerprint)

    """pin methods"""
    def unlock_session_with_pin(self, sessionToken: str, pin: str):
        """
            method used for give back its rights to a locked session, with the PIN code of its user: after too many wrong codes, only the password is accepted

                return:
                    UserSession (False if the PIN code is refused, or if the session does not exist anymore: the password is then needed)
        """
        unlockedSession = False

        # only one check at the same time: several tries sent together can not avoid the limit
        with self._loginLock:
            session = self.check_session(sessionToken)

            if session is not False and PasswordTool.check_pin_conformity(pin) and self.can_use_pin(sessionToken):
                user = self.find_user(session.userName)

                if user is not None and user.check_pin(pin):
                    self._pinErrors.pop(UserTool.get_user_name_key(session.userName), None)

                    if self._userStorage.change_session_lock(session.userSessionFingerprint, False):
                        unlockedSession = self.check_session(sessionToken)

                    if unlockedSession is not False:
                        self.emit_user_event("sessionUnlocked", user, "pin")
                else:
                    self.add_pin_error(user, session.userName)

        return unlockedSession

    def can_use_pin(self, sessionToken: str):
        """
            method used for know if the user of a session can give its PIN code

                return:
                    bool (False without PIN code, after too many wrong codes, or if the session does not exist anymore)
        """
        canUsePin = False
        session = self.check_session(sessionToken)

        if session is not False:
            user = self.find_user(session.userName)
            canUsePin = user is not None and user.userHasPin and self._pinErrors.get(UserTool.get_user_name_key(session.userName), 0) < MAX_PIN_ERRORS

        return canUsePin

    def change_pin(self, sessionToken: str, password: str, newPin: str):
        """
            method used by a connected user for choose its PIN code, with its password

                return:
                    bool (False if the password is wrong or if the PIN code is not conform)
        """
        success = False
        session = self.check_session(sessionToken)

        # a locked session only accepts to be unlocked or closed
        if session is not False and session.userSessionIsLocked == False and PasswordTool.check_pin_conformity(newPin):
            user = self.check_user_password(session.userName, password, session.userAddress)

            if user is not None:
                with self._changeLock:
                    # read again: an administrator could have changed it during the check
                    user = self.find_user(session.userName)
                    success = user is not None and user.set_pin(newPin) and self._userStorage.save_user(user)

                if success:
                    self.emit_user_event("pinChanged", user)
                else:
                    self.emit_user_event("failedChangePin", user, "account not saved")

        return success

    def remove_pin(self, sessionToken: str):
        """
            method used by a connected user for remove its PIN code

                return:
                    bool (False if the session does not exist or is locked, or if there is no PIN code)
        """
        success = False
        session = self.check_session(sessionToken)

        if session is not False and session.userSessionIsLocked == False:
            with self._changeLock:
                user = self.find_user(session.userName)
                success = user is not None and user.remove_pin() and self._userStorage.save_user(user)

            if success:
                self.emit_user_event("pinRemoved", user)

        return success

    def add_pin_error(self, user: User, userName: str):
        """
            method used for count a wrong PIN code: after too many ones, only the password is accepted
            (the right password or the right PIN code put the count back to 0)

                return:
                    None
        """
        key = UserTool.get_user_name_key(userName)
        self._pinErrors[key] = self._pinErrors.get(key, 0) + 1
        self.emit_user_event("failedUnlockSession", user, "wrong pin")

        if self._pinErrors[key] >= MAX_PIN_ERRORS:
            self.emit_user_event("pinBlocked", user)

    """event methods"""
    def on_event(self, event: Event):
        """
            method called for each event and each error, a daughter writes it again for react (alert, send to the other programs...)
            (the event never contains a password, a token or an address)
        """
        pass

    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import User)

                return:
                    dict ({operation: class})
        """
        from classes.events.userEvents.userOperationEvents.userLoggedIn import UserLoggedIn
        from classes.events.userEvents.userOperationEvents.userLoggedOut import UserLoggedOut
        from classes.events.userEvents.userOperationEvents.userSessionLocked import UserSessionLocked
        from classes.events.userEvents.userOperationEvents.userSessionUnlocked import UserSessionUnlocked
        from classes.events.userEvents.userOperationEvents.userPasswordChanged import UserPasswordChanged
        from classes.events.userEvents.userOperationEvents.userPinChanged import UserPinChanged
        from classes.events.userEvents.userOperationEvents.userPinRemoved import UserPinRemoved
        from classes.events.userEvents.userOperationEvents.userPinBlocked import UserPinBlocked
        from classes.events.userEvents.userOperationEvents.userCategoryChanged import UserCategoryChanged
        from classes.events.userEvents.userOperationEvents.userRightsChanged import UserRightsChanged
        from classes.events.userEvents.userOperationEvents.userPersonChanged import UserPersonChanged
        from classes.events.userEvents.userStateEvents.userActivated import UserActivated
        from classes.events.userEvents.userStateEvents.userDisabled import UserDisabled
        from classes.events.userEvents.userStorageEvents.userRegistered import UserRegistered
        from classes.events.userEvents.userStorageEvents.userUnregistered import UserUnregistered
        from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPassword import FailedChangeUserPassword
        from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPin import FailedChangeUserPin
        from classes.events.errors.userErrors.userOperationErrors.failedChangeUserCategory import FailedChangeUserCategory
        from classes.events.errors.userErrors.userOperationErrors.failedChangeUserRights import FailedChangeUserRights
        from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPerson import FailedChangeUserPerson
        from classes.events.errors.userErrors.userOperationErrors.failedLoginUser import FailedLoginUser
        from classes.events.errors.userErrors.userOperationErrors.failedUnlockUserSession import FailedUnlockUserSession
        from classes.events.errors.userErrors.userOperationErrors.userAlreadyExists import UserAlreadyExists
        from classes.events.errors.userErrors.userOperationErrors.userLoginPaused import UserLoginPaused
        from classes.events.errors.userErrors.userOperationErrors.userNotFound import UserNotFound
        from classes.events.errors.userErrors.userStateErrors.failedChangeUserState import FailedChangeUserState
        from classes.events.errors.userErrors.userStorageErrors.failedRegisterUser import FailedRegisterUser
        from classes.events.errors.userErrors.userStorageErrors.failedUnregisterUser import FailedUnregisterUser

        return {
            "loggedIn": UserLoggedIn,
            "loggedOut": UserLoggedOut,
            "sessionLocked": UserSessionLocked,
            "sessionUnlocked": UserSessionUnlocked,
            "passwordChanged": UserPasswordChanged,
            "pinChanged": UserPinChanged,
            "pinRemoved": UserPinRemoved,
            "pinBlocked": UserPinBlocked,
            "categoryChanged": UserCategoryChanged,
            "rightsChanged": UserRightsChanged,
            "personChanged": UserPersonChanged,
            "failedChangePerson": FailedChangeUserPerson,
            "activated": UserActivated,
            "disabled": UserDisabled,
            "registered": UserRegistered,
            "unregistered": UserUnregistered,
            "failedChangePassword": FailedChangeUserPassword,
            "failedChangePin": FailedChangeUserPin,
            "failedChangeCategory": FailedChangeUserCategory,
            "failedChangeRights": FailedChangeUserRights,
            "failedLogin": FailedLoginUser,
            "failedUnlockSession": FailedUnlockUserSession,
            "alreadyExists": UserAlreadyExists,
            "loginPaused": UserLoginPaused,
            "notFound": UserNotFound,
            "failedChangeState": FailedChangeUserState,
            "failedRegister": FailedRegisterUser,
            "failedUnregister": FailedUnregisterUser
        }

    def emit_user_event(self, operation: str, user: User = None, subEvent: str = "", **values):
        """
            method used for create an event, write it in the log and give it to on_event
            (without user, the name written by the visitor is not kept: some people write their password in place of their name)
            (values: attributes which only exist in this event, for example changedUserRightName)

                return:
                    bool (False if on_event failed)
        """
        success = False
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)
        level = BASIC_LOG_LEVEL

        if user is not None:
            event.set_target_from_user(user)

        if self.check_attribute_type_conformity(event, Error):
            level = "ERROR"

        self.write_log(": ".join(text for text in [event.event, event.targetUserName, getattr(event, "changedUserRightName", ""), getattr(event, "changedUserRightState", ""), getattr(event, "changedUserPersonName", ""), getattr(event, "changedUserPersonState", ""), event.subEvent] if text != ""), level)

        try:
            self.on_event(event)
            success = True
        except Exception as error:
            self.write_log(f"on_event failed: {type(error).__name__}", "ERROR")

        return success

    """log methods"""
    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the manager
            (the folder of the log is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the manager has no log, or if the log can not be written)
        """
        success = False

        if self.logFilePath != "":
            with self._logLock:
                if LogFileTool.is_log_rotation_needed(self.logFilePath, MAX_LOG_SIZE):
                    LogFileTool.rotate_log_file(self.logFilePath)

                success = LogFileTool.append_log_entry(self.logFilePath, message, level, self.className)

                if success == False:
                    if FolderTool.create_folder(os.path.dirname(self.logFilePath), createParents=True):
                        success = LogFileTool.append_log_entry(self.logFilePath, message, level, self.className)

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                if "logFilePath" in updateData.keys():
                    self.logFilePath = updateData["logFilePath"]
                    success = True

                # the mother updates its own attributes
                if UserIdentifier.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = UserIdentifier.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'logFilePath': self.logFilePath
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.logFilePath = data['logFilePath']

                    if UserIdentifier.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{UserIdentifier.__str__(self)}\
                logFilePath: {self.logFilePath}\n")
        else:
            return NOT_CONFORM_TEXT
