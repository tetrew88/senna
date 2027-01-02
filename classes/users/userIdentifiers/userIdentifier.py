"""core imports"""
from globalValues import PERSON_AUTHORIZATION_KIND_APPLICATION
from classes.persons.personPreference import PersonPreference
from classes.users.user import User
from classes.users.userRightManager import UserRightManager
from classes.users.userSession import UserSession
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user identifier"
BASIC_CLASS_DESCRIPTION = "mother of the classes which login the users: the interfaces only know these methods"

class UserIdentifier(MainClass):
    """
        mother of the classes which login the users: the interfaces only know these methods

            two daughters:
                UserManager: the accounts are on this computer (homeAutomationSystem)
                UserClient: the accounts are on homeAutomationSystem, this program asks it by the network

            an interface (window, web page...) works with the two, without know which one it uses

            example:
                session = identifier.login("tetrew", "my long password")

                if session is not False:
                    identifier.check_right(session.userSessionToken, USER_RIGHT_OPEN_DOORS)
                    identifier.check_session(session.userSessionToken)
                    identifier.logout(session.userSessionToken)

            login and change_password are slow on purpose: never call them in the thread of a window
            no method raises an exception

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserIdentifier)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserIdentifier)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserIdentifier)

                rights methods:
                    get_right_manager: method used for get the class which knows the rights and checks them (return: UserRightManager)
                    set_right_manager: method used for choose the class which checks the rights (return: bool)
                    is_allowed: method used for know if the user of a session has a right now, without event: for choose what is shown (return: bool)
                    check_right: method used when the user of a session does something which needs a right: a refusal gives an event (return: bool)

                persons methods:
                    is_old_enough: method used for know if the user of a session has at least an age (return: bool (False if its age is not known, or if the session is locked))

                methods written again by the daughters:
                    is_available: method used for know if the accounts can be asked now: if not, a refused login does not mean that the password is wrong (return: bool)
                    login: method used for open a session with a name and a password (return: UserSession (with its token, False if the login is refused))
                    check_session: method used for find again the session of a token, with the current category of its user (return: UserSession (False if the session is expired, closed, or if the account is removed or disabled))
                    logout: method used for close a session (return: bool (False if the session does not exist))
                    lock_session: method used for lock a session without close it: it has no right before unlock_session (return: bool (False if the session does not exist))
                    unlock_session: method used for give back its rights to a locked session, with the password of its user (return: UserSession (False if the password is refused, or if the session does not exist anymore))
                    get_waiting_time: method used for know how long a user must wait before a new try, after too many wrong passwords (return: int (in seconds, 0: no wait))
                    change_password: method used by a connected user for change its own password: its other sessions are closed (return: bool (False if the current password is wrong or if the new one is not conform))

                pin methods:
                    unlock_session_with_pin: method used for give back its rights to a locked session, with the PIN code of its user: after too many wrong codes, only the password is accepted (return: UserSession (False if the PIN code is refused, or if the session does not exist anymore: the password is then needed))
                    can_use_pin: method used for know if the user of a session can give its PIN code (return: bool (False without PIN code, after too many wrong codes, or if the session does not exist anymore))
                    change_pin: method used by a connected user for choose its PIN code, with its password (return: bool (False if the password is wrong or if the PIN code is not conform))
                    remove_pin: method used by a connected user for remove its PIN code (return: bool (False if the session does not exist or is locked, or if there is no PIN code))

                persons methods:
                    get_person_information: method used by a program for read an information or a preference of the connected person (return: value (None if it is not known, or if the access is refused))
                    set_person_preference: method used by a program for write a preference of the connected person, only one that it added itself (return: bool)
                    ask_person_access: method used by a program for ask to read informations: the administrator chooses in the interface (return: bool)
                    add_person_preference: method used by a program for add its own preference, shown to the users with the others (return: bool)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "UserIdentifier", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserIdentifier", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # value which only exists in the current program, never saved
            self._rightManager = None

        except Exception as error:
            raise error

    ###methods###
    """rights methods"""
    def get_right_manager(self):
        """
            method used for get the class which knows the rights and checks them
            (created at the first use, with the rights of the core)

                return:
                    UserRightManager
        """
        if self._rightManager is None:
            self._rightManager = UserRightManager(managerName="rights", readOnly=False)

        return self._rightManager

    def set_right_manager(self, rightManager: UserRightManager):
        """
            method used for choose the class which checks the rights (log, daughter written by the program...)

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(rightManager, UserRightManager):
            self._rightManager = rightManager
            success = True

        return success

    def is_allowed(self, sessionToken: str, rightName: str):
        """
            method used for know if the user of a session has a right now, without event: for choose what is shown
            (the session is asked again to the computer which keeps the accounts: a right which was just removed is refused)

                return:
                    bool
        """
        return self.get_right_manager().is_allowed(self.check_session(sessionToken), rightName)

    def check_right(self, sessionToken: str, rightName: str):
        """
            method used when the user of a session does something which needs a right: a refusal gives an event, see on_event of the UserRightManager
            (the session is asked again to the computer which keeps the accounts: a right which was just removed is refused)

                return:
                    bool
        """
        return self.get_right_manager().check_right(self.check_session(sessionToken), rightName)

    """persons methods"""
    def is_old_enough(self, sessionToken: str, minimumAge: int):
        """
            method used for know if the user of a session has at least an age (example: a film)

                return:
                    bool (False if its age is not known, or if the session is locked)
        """
        session = self.check_session(sessionToken)

        return session is not False and session.is_old_enough(minimumAge)

    """methods written again by the daughters"""
    def is_available(self):
        """
            method used for know if the accounts can be asked now: if not, a refused login does not mean that the password is wrong

                return:
                    bool
        """
        return False

    def login(self, userName: str, password: str, userAddress: str = "", stayConnected: bool = False):
        """
            method used for open a session with a name and a password
            (userAddress: address of the visitor, "" for the screen of this computer)

                return:
                    UserSession (with its token, False if the login is refused)
        """
        return False

    def check_session(self, sessionToken: str):
        """
            method used for find again the session of a token, with the current category of its user

                return:
                    UserSession (False if the session is expired, closed, or if the account is removed or disabled)
        """
        return False

    def logout(self, sessionToken: str):
        """
            method used for close a session

                return:
                    bool (False if the session does not exist)
        """
        return False

    def lock_session(self, sessionToken: str):
        """
            method used for lock a session without close it (example: nobody touches the screen anymore): it has no right before unlock_session

                return:
                    bool (False if the session does not exist)
        """
        return False

    def unlock_session(self, sessionToken: str, password: str):
        """
            method used for give back its rights to a locked session, with the password of its user: the wrong passwords are counted as for a login

                return:
                    UserSession (False if the password is refused, or if the session does not exist anymore: login opens then a new one)
        """
        return False

    def get_waiting_time(self, userName: str, userAddress: str = ""):
        """
            method used for know how long a user must wait before a new try, after too many wrong passwords

                return:
                    int (in seconds, 0: no wait)
        """
        return 0

    def change_password(self, sessionToken: str, password: str, newPassword: str):
        """
            method used by a connected user for change its own password: its other sessions are closed

                return:
                    bool (False if the current password is wrong or if the new one is not conform)
        """
        return False

    """pin methods"""
    def unlock_session_with_pin(self, sessionToken: str, pin: str):
        """
            method used for give back its rights to a locked session, with the PIN code of its user: after too many wrong codes, only the password is accepted

                return:
                    UserSession (False if the PIN code is refused, or if the session does not exist anymore: the password is then needed)
        """
        return False

    def can_use_pin(self, sessionToken: str):
        """
            method used for know if the user of a session can give its PIN code

                return:
                    bool (False without PIN code, after too many wrong codes, or if the session does not exist anymore)
        """
        return False

    def change_pin(self, sessionToken: str, password: str, newPin: str):
        """
            method used by a connected user for choose its PIN code, with its password

                return:
                    bool (False if the password is wrong or if the PIN code is not conform)
        """
        return False

    def remove_pin(self, sessionToken: str):
        """
            method used by a connected user for remove its PIN code

                return:
                    bool (False if the session does not exist or is locked, or if there is no PIN code)
        """
        return False

    """persons methods"""
    def get_person_information(self, sessionToken: str, informationName: str, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for read an information or a preference of the connected person: the administrator chooses what each program can read
            (informationName: one of PERSON_INFORMATIONS or the name of a preference. readerName: name of the program)

                example:
                    identifier.get_person_information(session.userSessionToken, "age", "films")

                return:
                    value (None if it is not known, if the access is refused, or if the session is locked)
        """
        return None

    def set_person_preference(self, sessionToken: str, preferenceName: str, value, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for write a preference of the connected person, only one that it added itself: see add_person_preference

                return:
                    bool
        """
        return False

    def ask_person_access(self, informationsNames: list, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for ask to read informations: the administrator chooses in the interface

                example:
                    identifier.ask_person_access(["age", "filmStyles"], "films")

                return:
                    bool (True: the request is saved, not accepted)
        """
        return False

    def add_person_preference(self, preference: PersonPreference, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for add its own preference, shown to the users with the others
            (the program becomes its owner: it can always read it and write it. It can call this method at each start)

                return:
                    bool (False if it is not conform, or if its name is already used)
        """
        return False
