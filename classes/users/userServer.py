"""extra import"""
import queue
import threading

"""core imports"""
from globalValues import MAX_USER_REQUESTS
from globalValues import PERSON_AUTHORIZATION_KIND_SYSTEM
from globalValues import PERSON_LOCAL_INFORMATIONS
from globalValues import USER_ANSWER_SUBJECT
from globalValues import USER_REQUEST_SUBJECT
from classes.messages.message import Message
from classes.networks.networkServer import NetworkServer
from classes.persons.personPreference import PersonPreference
from classes.users.userIdentifiers.userIdentifier import UserIdentifier
from classes.users.userSession import UserSession
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user server"
BASIC_CLASS_DESCRIPTION = "class which answers to the other programs about the accounts, on homeAutomationSystem"

class UserServer(MainClass):
    """
        class which answers to the other programs about the accounts, on homeAutomationSystem

            it uses the NetworkServer of the program: the messages are already encrypted and signed, and their sender is known
            the answers are given by a thread: a login is slow, and the other messages do not wait for it

            the other programs can login, check, close a session and change the password of a connected user
            they can not create accounts or change categories: it is done on homeAutomationSystem

            example:
                class HomeServer(NetworkServer):
                    def on_message(self, message):
                        if userServer.receive_message(message) == False:
                            ...   # the message does not speak about the accounts

                userServer.start(manager, server)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserServer)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserServer)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserServer)

                server methods:
                    start: method used for start to answer (return: bool (False if it is already started, or if a value is not conform))
                    stop: method used for stop to answer, after the requests in progress (return: bool (False if it is not started))
                    is_running: method used for know if the class answers to the other programs (return: bool)

                requests methods:
                    receive_message: method used in on_message of the server: a request about the accounts waits its turn (return: bool (False if the message does not speak about the accounts))
                    answer_requests: method executed by the thread: it answers to the requests, one after the other (return: None)
                    get_answer: method used for execute a request (return: dict or bool or int (None if the request is not conform))
                    get_session_answer: method used for write a session in an answer, with its token (return: dict (False without session))
                    get_person_answer: method used by get_answer for execute a request about the persons (return: value of the information or bool (None if the request is not conform or refused))
                    get_reader_name: method used for get the name of a program of another computer, which can not take the name of another one (return: str)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "UserServer", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserServer", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            self._userIdentifier = None
            self._networkServer = None
            self._requests = None
            self._thread = None

        except Exception as error:
            raise error

    ###methods###
    """server methods"""
    def start(self, userIdentifier: UserIdentifier, networkServer: NetworkServer):
        """
            method used for start to answer
            (userIdentifier: usually the UserManager, networkServer: used for send the answers)

                return:
                    bool (False if it is already started, or if a value is not conform)
        """
        success = False

        if self.readOnly == False and self.is_running() == False:
            if self.check_attribute_type_conformity(userIdentifier, UserIdentifier) and self.check_attribute_type_conformity(networkServer, NetworkServer):
                self._userIdentifier = userIdentifier
                self._networkServer = networkServer
                self._requests = queue.Queue(MAX_USER_REQUESTS)
                self._thread = threading.Thread(target=self.answer_requests, args=(self._requests,), daemon=True)
                self._thread.start()
                success = True

        return success

    def stop(self):
        """
            method used for stop to answer, after the requests in progress

                return:
                    bool (False if it is not started)
        """
        success = False

        if self.readOnly == False and self.is_running():
            # None: end of the requests
            self._requests.put(None)
            self._thread.join()
            success = True

        return success

    def is_running(self):
        """
            method used for know if the class answers to the other programs

                return:
                    bool
        """
        return self._thread is not None and self._thread.is_alive()

    """requests methods"""
    def receive_message(self, message: Message):
        """
            method used in on_message of the server: a request about the accounts waits its turn

                return:
                    bool (False if the message does not speak about the accounts)
        """
        isRequest = self.check_attribute_type_conformity(message, Message) and message.messageSubject == USER_REQUEST_SUBJECT

        if isRequest and self.is_running():
            try:
                self._requests.put_nowait(message)
            except queue.Full:
                # too many requests: this one is forgotten, the client sees that nobody answers
                pass

        return isRequest

    def answer_requests(self, requests: queue.Queue):
        """
            method executed by the thread: it answers to the requests, one after the other
        """
        message = requests.get()

        while message is not None:
            try:
                content = message.messageContent
                result = self.get_answer(message.messageSender, content.get("action"), content.get("values"))
                self._networkServer.send_message(message.messageSender, Message(messageSubject=USER_ANSWER_SUBJECT, messageContent={"requestId": content.get("requestId"), "result": result}))
            except Exception as error:
                # a bad request never stops the thread
                pass

            message = requests.get()

    def get_answer(self, clientName: str, action: str, values: dict):
        """
            method used for execute a request
            (clientName: name of the program which asks: two programs never share the same address, and never have the one of the screen of this computer)

                return:
                    dict or bool or int (None if the request is not conform)
        """
        result = None

        if self.check_attribute_type_conformity(values, dict):
            if action == "login":
                result = self.get_session_answer(self._userIdentifier.login(values.get("userName"), values.get("password"), f"{clientName}:{values.get('userAddress')}", values.get("stayConnected")))
            elif action == "checkSession":
                result = self.get_session_answer(self._userIdentifier.check_session(values.get("sessionToken")))
            elif action == "logout":
                result = self._userIdentifier.logout(values.get("sessionToken"))
            elif action == "lockSession":
                result = self._userIdentifier.lock_session(values.get("sessionToken"))
            elif action == "unlockSession":
                result = self.get_session_answer(self._userIdentifier.unlock_session(values.get("sessionToken"), values.get("password")))
            elif action == "getWaitingTime":
                result = self._userIdentifier.get_waiting_time(values.get("userName"), f"{clientName}:{values.get('userAddress')}")
            elif action == "changePassword":
                result = self._userIdentifier.change_password(values.get("sessionToken"), values.get("password"), values.get("newPassword"))
            elif action == "unlockSessionWithPin":
                result = self.get_session_answer(self._userIdentifier.unlock_session_with_pin(values.get("sessionToken"), values.get("pin")))
            elif action == "canUsePin":
                result = self._userIdentifier.can_use_pin(values.get("sessionToken"))
            elif action == "changePin":
                result = self._userIdentifier.change_pin(values.get("sessionToken"), values.get("password"), values.get("newPin"))
            elif action == "removePin":
                result = self._userIdentifier.remove_pin(values.get("sessionToken"))
            else:
                result = self.get_person_answer(clientName, action, values)

        return result

    def get_session_answer(self, session):
        """
            method used for write a session in an answer, with its token

                return:
                    dict (False without session)
        """
        answer = False

        if self.check_attribute_type_conformity(session, UserSession):
            answer = {"session": session.to_dict(), "token": session.userSessionToken}

        return answer

    def get_person_answer(self, clientName: str, action: str, values: dict):
        """
            method used by get_answer for execute a request about the persons
            (the program which asks is always seen as a system: it can not take the accesses of an application of this computer)
            (the birth date and the path of the picture never leave this computer, even if the administrator allowed them)

                return:
                    value of the information or bool (None if the request is not conform or refused)
        """
        result = None
        readerName = self.get_reader_name(clientName, values.get("readerName"))

        if action == "getPersonInformation":
            if values.get("informationName") not in PERSON_LOCAL_INFORMATIONS:
                result = self._userIdentifier.get_person_information(values.get("sessionToken"), values.get("informationName"), readerName, PERSON_AUTHORIZATION_KIND_SYSTEM)
        elif action == "setPersonPreference":
            result = self._userIdentifier.set_person_preference(values.get("sessionToken"), values.get("preferenceName"), values.get("value"), readerName, PERSON_AUTHORIZATION_KIND_SYSTEM)
        elif action == "askPersonAuthorization":
            result = self._userIdentifier.ask_person_access(values.get("informationsNames"), readerName, PERSON_AUTHORIZATION_KIND_SYSTEM)
        elif action == "addPersonPreference":
            result = self._userIdentifier.add_person_preference(PersonPreference.__init_from_dict__(values.get("preference")), readerName, PERSON_AUTHORIZATION_KIND_SYSTEM)

        return result

    def get_reader_name(self, clientName: str, readerName: str):
        """
            method used for get the name of a program of another computer, which can not take the name of another one

                return:
                    str (name of the system, then name of its application)
        """
        fullName = clientName

        if self.check_attribute_type_conformity(readerName, str) and readerName not in ["", clientName]:
            fullName = f"{clientName}:{readerName}"

        return fullName
