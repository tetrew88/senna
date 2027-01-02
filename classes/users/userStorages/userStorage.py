"""extra import"""
import copy
import threading

"""core imports"""
from globalValues import USER_CATEGORY_INVITED
from classes.tools.userTools.userTool import UserTool
from classes.registries.classRegistry import ClassRegistry
from classes.users.user import User
from classes.users.userSession import UserSession
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user storage"
BASIC_CLASS_DESCRIPTION = "class which keeps the accounts and the sessions, in the memory of the program"

class UserStorage(MainClass):
    """
        class which keeps the accounts and the sessions, in the memory of the program

            everything is lost at the end of the program: for keep the accounts, a daughter writes them somewhere (see EncryptedUserStorage)

            for write a daughter, two ways:
                one file or one text: write again read_data, write_data and is_ready
                a database: write again is_ready, read_users, save_user, remove_user, read_sessions, save_session, change_session_lock and remove_session

            UserManager only uses these methods: nothing else has to be modified

            no method raises an exception, they return None or False if the accounts can not be read or written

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserStorage)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserStorage)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserStorage)

                registry methods:
                    get_class_registry: method used for get the registry which knows the categories of users (return: ClassRegistry)
                    set_class_registry: method used for give the registry of the mods, if one of them adds a category of users (return: bool)

                methods written again by the daughters:
                    is_ready: method used for know if the accounts can be read and written now (return: bool)
                    read_data: method used for read all the accounts and all the sessions (return: dict ({"users": list(dict), "sessions": list(dict)}, None if they can not be read))
                    write_data: method used for write all the accounts and all the sessions (return: bool)
                    change_data: method used for read the data, change it and write it, without another change at the same time (return: bool (False if nothing is written))

                accounts methods:
                    read_users: method used for read the accounts, with the fingerprints of their passwords (return: list(User) (None if they can not be read: it does not mean that there is no account))
                    build_user: method used by read_users for create an account from its saved data, in the class of its category (return: User (None if the data is not conform))
                    save_user: method used for add an account, or replace the one with the same name (return: bool)
                    remove_user: method used for remove an account and its sessions (return: bool (False if the account does not exist))
                    put_user: method used by save_user for change the data (return: bool)
                    take_user: method used by remove_user for change the data (return: bool)

                sessions methods:
                    read_sessions: method used for read the sessions, without their tokens (return: list(UserSession) (None if they can not be read))
                    save_session: method used for add a session, the expired ones are removed at the same time (return: bool)
                    remove_session: method used for remove a session (return: bool (False if the session does not exist))
                    put_session: method used by save_session for change the data (return: bool)
                    change_session_lock: method used for lock or unlock a saved session (return: bool (False if the session does not exist))
                    put_session_lock: method used by change_session_lock for change the data (return: bool)
                    take_session: method used by remove_session for change the data (return: bool)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "UserStorage", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserStorage", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # values which only exist in the current program, never saved
            self._classRegistry = ClassRegistry()
            self._storedData = {"users": [], "sessions": []}
            self._storageLock = threading.RLock()

        except Exception as error:
            raise error

    ###methods###
    """registry methods"""
    def get_class_registry(self):
        """
            method used for get the registry which knows the categories of users

                return:
                    ClassRegistry
        """
        return self._classRegistry

    def set_class_registry(self, registry: ClassRegistry):
        """
            method used for give the registry of the mods, if one of them adds a category of users

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(registry, ClassRegistry):
            self._classRegistry = registry
            success = True

        return success

    """methods written again by the daughters"""
    def is_ready(self):
        """
            method used for know if the accounts can be read and written now

                return:
                    bool
        """
        return True

    def read_data(self):
        """
            method used for read all the accounts and all the sessions

                return:
                    dict ({"users": list(dict), "sessions": list(dict)}, None if they can not be read)
        """
        return self._storedData

    def write_data(self, data: dict):
        """
            method used for write all the accounts and all the sessions

                return:
                    bool
        """
        self._storedData = data

        return True

    def change_data(self, method, *values):
        """
            method used for read the data, change it and write it, without another change at the same time
            (method: it receives the data then the values, and returns True if the data must be written)

                return:
                    bool (False if nothing is written)
        """
        success = False

        with self._storageLock:
            data = self.read_data()

            if data is not None:
                # a copy: if the writing fails, the previous data did not change
                data = copy.deepcopy(data)

                if method(data, *values):
                    success = self.write_data(data)

        return success

    """accounts methods"""
    def read_users(self):
        """
            method used for read the accounts, with the fingerprints of their passwords

                return:
                    list(User) (None if they can not be read: it does not mean that there is no account)
        """
        users = None
        data = self.read_data()

        if data is not None:
            users = [self.build_user(userData) for userData in data["users"]]

            # one damaged account: the others are not used, somebody could take its name
            if None in users:
                users = None

        return users

    def build_user(self, userData: dict):
        """
            method used by read_users for create an account from its saved data, in the class of its category
            (category of a mod which is not here anymore: the account becomes Invited, never more rights than expected)

                return:
                    User (None if the data is not conform)
        """
        user = self._classRegistry.create_instance_from_dict(userData, str(userData.get("userCategory")), User)

        if self.check_attribute_type_conformity(user, User) == False:
            user = self._classRegistry.create_instance_from_dict(userData, USER_CATEGORY_INVITED, User)

        if self.check_attribute_type_conformity(user, User) == False or user.set_saved_data(userData) == False:
            user = None

        return user

    def save_user(self, user: User):
        """
            method used for add an account, or replace the one with the same name

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(user, User) and user.userName != "":
            userData = user.get_saved_data()

            if userData != {}:
                success = self.change_data(self.put_user, userData)

        return success

    def remove_user(self, userName: str):
        """
            method used for remove an account and its sessions

                return:
                    bool (False if the account does not exist)
        """
        return UserTool.get_user_name_key(userName) != "" and self.change_data(self.take_user, UserTool.get_user_name_key(userName))

    def put_user(self, data: dict, userData: dict):
        """
            method used by save_user for change the data

                return:
                    bool
        """
        key = UserTool.get_user_name_key(userData["userName"])
        names = [UserTool.get_user_name_key(savedData["userName"]) for savedData in data["users"]]

        if key in names:
            data["users"][names.index(key)] = userData
        else:
            data["users"].append(userData)

        return True

    def take_user(self, data: dict, key: str):
        """
            method used by remove_user for change the data

                return:
                    bool
        """
        usersCount = len(data["users"])
        data["users"] = [userData for userData in data["users"] if UserTool.get_user_name_key(userData["userName"]) != key]
        data["sessions"] = [sessionData for sessionData in data["sessions"] if UserTool.get_user_name_key(sessionData["userName"]) != key]

        return len(data["users"]) < usersCount

    """sessions methods"""
    def read_sessions(self):
        """
            method used for read the sessions, without their tokens

                return:
                    list(UserSession) (None if they can not be read)
        """
        sessions = None
        data = self.read_data()

        if data is not None:
            sessions = []

            for sessionData in data["sessions"]:
                # a damaged session is forgotten: its user must only login again
                try:
                    sessions.append(UserSession.__init_from_dict__(sessionData))
                except Exception as error:
                    pass

        return sessions

    def save_session(self, session: UserSession):
        """
            method used for add a session, the expired ones are removed at the same time

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(session, UserSession) and session.userSessionFingerprint != "":
            sessionData = session.to_dict()

            if sessionData != {}:
                expiredFingerprints = [savedSession.userSessionFingerprint for savedSession in self.read_sessions() or [] if savedSession.isExpired]
                success = self.change_data(self.put_session, sessionData, expiredFingerprints)

        return success

    def remove_session(self, sessionFingerprint: str):
        """
            method used for remove a session

                return:
                    bool (False if the session does not exist)
        """
        return self.change_data(self.take_session, sessionFingerprint)

    def put_session(self, data: dict, sessionData: dict, expiredFingerprints: list):
        """
            method used by save_session for change the data

                return:
                    bool
        """
        oldFingerprints = [*expiredFingerprints, sessionData["userSessionFingerprint"]]
        data["sessions"] = [savedData for savedData in data["sessions"] if savedData.get("userSessionFingerprint") not in oldFingerprints]
        data["sessions"].append(sessionData)

        return True

    def change_session_lock(self, sessionFingerprint: str, isLocked: bool):
        """
            method used for lock or unlock a saved session, nothing else changes: its end stays the same
            (a session closed by another program at the same time never comes back)

                return:
                    bool (False if the session does not exist)
        """
        return self.check_attribute_type_conformity(isLocked, bool) and self.change_data(self.put_session_lock, sessionFingerprint, isLocked)

    def put_session_lock(self, data: dict, sessionFingerprint: str, isLocked: bool):
        """
            method used by change_session_lock for change the data

                return:
                    bool
        """
        success = False

        for index, savedData in enumerate(data["sessions"]):
            if savedData.get("userSessionFingerprint") == sessionFingerprint:
                session = UserSession.__init_from_dict__(savedData)
                # _userSessionIsLocked: the property would change the date of the session, and give it a new duration
                session._userSessionIsLocked = isLocked
                data["sessions"][index] = session.to_dict()
                success = True

        return success

    def take_session(self, data: dict, sessionFingerprint: str):
        """
            method used by remove_session for change the data

                return:
                    bool
        """
        sessionsCount = len(data["sessions"])
        data["sessions"] = [sessionData for sessionData in data["sessions"] if sessionData.get("userSessionFingerprint") != sessionFingerprint]

        return len(data["sessions"]) < sessionsCount
