"""extra import"""
import threading

"""core imports"""
from globalValues import PERSON_AUTHORIZATION_KIND_APPLICATION
from globalValues import USER_ANSWER_SUBJECT
from globalValues import USER_REQUEST_SUBJECT
from globalValues import USER_REQUEST_TIMEOUT
from classes.tools.userTools.userTool import UserTool
from classes.messages.message import Message
from classes.networks.networkClient import NetworkClient
from classes.users.userIdentifiers.userIdentifier import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user client"
BASIC_CLASS_DESCRIPTION = "class which asks to homeAutomationSystem to login the users, by the network"

class UserClient(UserIdentifier):
    """
        class which asks to homeAutomationSystem to login the users, by the network

            it has the same methods as UserManager: an interface works in the same way on all the computers of the project
            it uses the NetworkClient of the program: the messages are encrypted and signed

            never call its methods in on_message or on_event of the client: the answer could not be received

            example:
                class MediaClient(NetworkClient):
                    def on_message(self, message):
                        if userClient.receive_message(message) == False:
                            ...   # the message does not speak about the accounts

                userClient.start(client)
                session = userClient.login("tetrew", "my long password")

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserClient)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserClient)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserClient)

                client methods:
                    start: method used for choose the client which sends the requests (return: bool)
                    receive_message: method used in on_message of the client: the answer is given to the method which waits for it (return: bool (False if the message does not speak about the accounts))
                    ask: method used for send a request and wait its answer (return: dict or bool or int or other value (None without answer))
                    read_session: method used for create the session described by an answer (return: UserSession (False if the answer does not contain a session))

                login methods:
                    is_available: method used for know if homeAutomationSystem can be asked now (return: bool)
                    login: method used for open a session with a name and a password (return: UserSession (with its token, False if the login is refused))
                    check_session: method used for find again the session of a token, with the current category of its user (return: UserSession (False if the session is expired, closed, or if the account is removed or disabled, or without answer: see is_available))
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

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "UserClient", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserClient", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # values which only exist in the current program, never saved
            self._networkClient = None
            self._requests = {}
            self._requestsLock = threading.Lock()

        except Exception as error:
            raise error

    ###methods###
    """client methods"""
    def start(self, networkClient: NetworkClient):
        """
            method used for choose the client which sends the requests

                return:
                    bool
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(networkClient, NetworkClient):
            self._networkClient = networkClient
            success = True

        return success

    def receive_message(self, message: Message):
        """
            method used in on_message of the client: the answer is given to the method which waits for it

                return:
                    bool (False if the message does not speak about the accounts)
        """
        isAnswer = self.check_attribute_type_conformity(message, Message) and message.messageSubject == USER_ANSWER_SUBJECT

        if isAnswer:
            requestId = message.messageContent.get("requestId")

            with self._requestsLock:
                if self.check_attribute_type_conformity(requestId, str) and requestId in self._requests:
                    self._requests[requestId]["result"] = message.messageContent.get("result")
                    self._requests[requestId]["isAnswered"].set()

        return isAnswer

    def ask(self, action: str, values: dict):
        """
            method used for send a request and wait its answer

                return:
                    dict or bool or int (None without answer)
        """
        result = None

        if self.is_available():
            requestId = str(uuid.uuid4())
            request = {"isAnswered": threading.Event(), "result": None}

            with self._requestsLock:
                self._requests[requestId] = request

            if self._networkClient.send_message(Message(messageSubject=USER_REQUEST_SUBJECT, messageContent={"requestId": requestId, "action": action, "values": values})):
                request["isAnswered"].wait(USER_REQUEST_TIMEOUT)

            with self._requestsLock:
                del self._requests[requestId]

            result = request["result"]

        return result

    def read_session(self, answer):
        """
            method used for create the session described by an answer

                return:
                    UserSession (False if the answer does not contain a session)
        """
        session = False

        try:
            newSession = UserSession.__init_from_dict__(answer["session"])

            # the fingerprint proves that the token is the one of this session
            if newSession.userSessionFingerprint == UserTool.get_token_fingerprint(answer["token"]) != "":
                newSession._userSessionToken = answer["token"]
                session = newSession
        except Exception as error:
            session = False

        return session

    """login methods"""
    def is_available(self):
        """
            method used for know if homeAutomationSystem can be asked now

                return:
                    bool
        """
        return self._networkClient is not None and self._networkClient.networkClientIsConnected

    def login(self, userName: str, password: str, userAddress: str = "", stayConnected: bool = False):
        """
            method used for open a session with a name and a password
            (userAddress: address of the visitor, "" for the screen of this computer)

                return:
                    UserSession (with its token, False if the login is refused)
        """
        return self.read_session(self.ask("login", {"userName": userName, "password": password, "userAddress": userAddress, "stayConnected": stayConnected}))

    def check_session(self, sessionToken: str):
        """
            method used for find again the session of a token, with the current category of its user

                return:
                    UserSession (False if the session is expired, closed, or if the account is removed or disabled, or without answer: see is_available)
        """
        return self.read_session(self.ask("checkSession", {"sessionToken": sessionToken}))

    def logout(self, sessionToken: str):
        """
            method used for close a session

                return:
                    bool (False if the session does not exist)
        """
        return self.ask("logout", {"sessionToken": sessionToken}) is True

    def lock_session(self, sessionToken: str):
        """
            method used for lock a session without close it (example: nobody touches the screen anymore): it has no right before unlock_session

                return:
                    bool (False if the session does not exist)
        """
        return self.ask("lockSession", {"sessionToken": sessionToken}) is True

    def unlock_session(self, sessionToken: str, password: str):
        """
            method used for give back its rights to a locked session, with the password of its user: the wrong passwords are counted as for a login

                return:
                    UserSession (False if the password is refused, or if the session does not exist anymore: login opens then a new one)
        """
        return self.read_session(self.ask("unlockSession", {"sessionToken": sessionToken, "password": password}))

    def get_waiting_time(self, userName: str, userAddress: str = ""):
        """
            method used for know how long a user must wait before a new try, after too many wrong passwords

                return:
                    int (in seconds, 0: no wait)
        """
        waitingTime = self.ask("getWaitingTime", {"userName": userName, "userAddress": userAddress})

        if self.check_attribute_type_conformity(waitingTime, int) == False:
            waitingTime = 0

        return waitingTime

    def change_password(self, sessionToken: str, password: str, newPassword: str):
        """
            method used by a connected user for change its own password: its other sessions are closed

                return:
                    bool (False if the current password is wrong or if the new one is not conform)
        """
        return self.ask("changePassword", {"sessionToken": sessionToken, "password": password, "newPassword": newPassword}) is True

    """pin methods"""
    def unlock_session_with_pin(self, sessionToken: str, pin: str):
        """
            method used for give back its rights to a locked session, with the PIN code of its user: after too many wrong codes, only the password is accepted

                return:
                    UserSession (False if the PIN code is refused, or if the session does not exist anymore: the password is then needed)
        """
        return self.read_session(self.ask("unlockSessionWithPin", {"sessionToken": sessionToken, "pin": pin}))

    def can_use_pin(self, sessionToken: str):
        """
            method used for know if the user of a session can give its PIN code

                return:
                    bool (False without PIN code, after too many wrong codes, or if the session does not exist anymore)
        """
        return self.ask("canUsePin", {"sessionToken": sessionToken}) is True

    def change_pin(self, sessionToken: str, password: str, newPin: str):
        """
            method used by a connected user for choose its PIN code, with its password

                return:
                    bool (False if the password is wrong or if the PIN code is not conform)
        """
        return self.ask("changePin", {"sessionToken": sessionToken, "password": password, "newPin": newPin}) is True

    def remove_pin(self, sessionToken: str):
        """
            method used by a connected user for remove its PIN code

                return:
                    bool (False if the session does not exist or is locked, or if there is no PIN code)
        """
        return self.ask("removePin", {"sessionToken": sessionToken}) is True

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
        return self.ask("getPersonInformation", {"sessionToken": sessionToken, "informationName": informationName, "readerName": readerName, "readerKind": readerKind})

    def set_person_preference(self, sessionToken: str, preferenceName: str, value, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for write a preference of the connected person, only one that it added itself: see add_person_preference

                return:
                    bool
        """
        return self.ask("setPersonPreference", {"sessionToken": sessionToken, "preferenceName": preferenceName, "value": value, "readerName": readerName, "readerKind": readerKind}) is True

    def ask_person_access(self, informationsNames: list, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for ask to read informations: the administrator chooses in the interface

                example:
                    identifier.ask_person_access(["age", "filmStyles"], "films")

                return:
                    bool (True: the request is saved, not accepted)
        """
        return self.ask("askPersonAuthorization", {"informationsNames": informationsNames, "readerName": readerName, "readerKind": readerKind}) is True

    def add_person_preference(self, preference: PersonPreference, readerName: str, readerKind: str = PERSON_AUTHORIZATION_KIND_APPLICATION):
        """
            method used by a program for add its own preference, shown to the users with the others
            (the program becomes its owner: it can always read it and write it. It can call this method at each start)

                return:
                    bool (False if it is not conform, or if its name is already used)
        """
        return self.check_attribute_type_conformity(preference, PersonPreference) and self.ask("addPersonPreference", {"preference": preference.to_dict(), "readerName": readerName, "readerKind": readerKind}) is True
