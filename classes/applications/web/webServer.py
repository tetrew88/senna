"""extra import"""
import json
import math
import os
import secrets
import subprocess
import threading
import time
from http import HTTPStatus
from urllib.parse import urlsplit

"""core imports"""
from globalValues import BYTES_ENCODING
from globalValues import MAX_WEB_SESSIONS
from globalValues import MAX_WEB_VISITORS
from globalValues import SENNA_PROCESS_MARK
from globalValues import USER_CATEGORY_SUPER_USER
from globalValues import WEB_ACCOUNTS_IN_USE_MARK
from globalValues import WEB_ACCOUNTS_MARK
from globalValues import WEB_ANSWER_TIMEOUT
from globalValues import WEB_FAILURES_PAUSE
from globalValues import WEB_HOUSE_ADDRESS
from globalValues import WEB_LOCAL_ADDRESS
from globalValues import WEB_MAX_FAILURES
from globalValues import WEB_PAGE_FILE_NAME
from globalValues import WEB_PICTURE_MARK
from globalValues import WEB_PORT
from globalValues import WEB_SESSION_CHECK_INTERVAL
from globalValues import WEB_SESSION_DURATION
from globalValues import WEB_SESSION_SIZE
from globalValues import WEB_STOP_TIMEOUT
from globalValues import WEB_TEXTS
from globalValues import WEB_WINDOW_STOP_TIMEOUT
from classes.mainClass import *
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.processTools.processTool import ProcessTool
from classes.tools.webTools.webTool import WebTool
from classes.users.userIdentifier import UserIdentifier

"""basic values"""
BASIC_DESCRIPTION = "instance of web server"
BASIC_CLASS_DESCRIPTION = "server which shows the applications in the browsers of the house"

class WebServer(MainClass):
    """
        server which shows the applications in the browsers of the house:

            example of use:
                server = WebServer(readOnly=False)
                server.set_password_record(WebTool.create_password_record("a long password"))
                server.set_applications_method(lambda: ["applications/house"])
                server.start()
                print(server.get_url())

            the user rather starts webLauncher.py, see WebApplication

            way of a visitor:
                1. its browser receives the page (webPage.html)
                2. the page opens a link, and gives the password: check_visitor (then only the session: check_session)
                3. the visitor chooses an authorized application
                4. the server starts a program for it, and stays between the browser and the program, see WebWindow

            security:
                - closed by default: only the computer itself can enter, serverIsOpen=True opens the server to the house
                - an open server refuses to start without certificate: the password always crosses the network in https
                - an address of internet is always refused
                - nothing is started before the password: a stranger can not use the memory of the computer
                - after WEB_MAX_FAILURES wrong passwords, the address waits WEB_FAILURES_PAUSE seconds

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

                serverPort: int
                serverIsOpen: bool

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

                web server informations:
                    serverPort: port of the computer where the browsers enter (int)
                    serverIsOpen: allow to know who can enter: only the computer itself, or all the house (bool)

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
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WebServer)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WebServer)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WebServer)

                check methods:
                    check_serverPort_conformity: method used for check the serverPort attribute conformity (return: bool)
                    check_serverIsOpen_conformity: method used for check the serverIsOpen attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_password_record: method used for choose the password of the visitors, see create_password_record of the WebTool (return: bool (False if the class is locked or if the value is not a dict))
                    set_certificate_path: method used for choose the certificate of the https, see create_certificate of the WebTool (return: bool (False if the class is locked or if the value is not a text))
                    set_user_identifier: method used for give an account to each visitor: the password of the house is not used anymore (return: bool (False if the class is locked or if the value is not conform))
                    set_applications_method: method used for choose the method which gives the applications proposed to the visitors: a list of folders (return: bool (False if the class is locked or if the value is not a method))

                server methods:
                    start: method used for start the server in the background (return: bool (False if the class is locked, if the server is already started, or if the computer refuses: port already used, websockets not installed...))
                    is_started: method used for know if the server waits the visitors (return: bool)
                    stop: method used for stop the server and close the windows of the visitors (return: bool (False if the server was not started, or if it does not answer))
                    get_url: method used for get the address to write in a browser (return: str)

                identification methods:
                    check_visitor: method used for check a visitor, before any other work: with its account, or with the password of the house (return: str (session given to the browser, "" if the visitor is refused))
                    get_waiting_time: method used for know how long a visitor must wait after too many wrong passwords (return: int (in seconds, 0 if it can try))
                    create_session: method used for remember a visitor: its browser does not ask again the password during WEB_SESSION_DURATION (return: str)
                    check_session: method used for recognize a visitor at each link (return: str (name of the user, "" if the session is unknown or finished))
                    close_session: method used for forget a visitor who logs out (return: bool (False if the session is unknown))
                    is_visitor_allowed: method used for know if a visitor can open the applications: a guest can not, as on the home page (return: bool)

                visitors methods:
                    answer_request: method called before the opening of each link: it gives the page, or lets the page open its link (return: Response of websockets (None: the link can be opened))
                    serve_visitor: work of the thread of a visitor: its password, the choice of an application, then its window (return: None)
                    identify_visitor: method used for wait the session or the password of a visitor (return: bool (False if the visitor is refused: a message tells why))
                    get_applications: method used for get the applications proposed to the visitors: only the authorized ones (return: dict ({name of the folder: (name of the application, folder)}))
                    refuse: method used for tell to a visitor why it is refused (return: bool (False if the visitor left))
                    send_text: method used for send a message to the browser (return: bool (False if the visitor left))
                    send_content: method used for send a text or a picture to the browser (return: bool (False if the visitor left))
                    receive_message: method used for wait a message of the browser (return: dict ({} if the visitor left, if it is too slow, or if the message is not conform))

                windows methods:
                    open_window: method used for show an application to a visitor, in a new program, until one of them leaves (return: None)
                    start_window: method used for start the program which shows an application, without screen (return: subprocess.Popen (None if the program can not be started))
                    give_messages: method used for give to the window what the visitor does, until one of them leaves (return: None)
                    give_pictures: work of the thread which gives to the browser the pictures of the window, until one of them leaves (return: None)
                    end_window: method used for end the program of a visitor: it stops when its input is closed, and it is killed if it does not answer (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)
    """

    # server of websockets and its thread, never saved
    _server = None
    _thread = None

    # certificate of the https, fingerprint of the password, and method which gives the applications
    _certificatePath = ""
    _passwordRecord = None
    _applicationsMethod = None

    # object which checks the accounts (None: only one password for the house)
    _userIdentifier = None

    def __init__(self, serverPort: int = WEB_PORT, serverIsOpen: bool = False, id: int = 0, readOnly: bool = True, classType: str = "WebServer", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WebServer", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            if NetworkTool.check_port_conformity(serverPort):
                self._serverPort = serverPort
            else:
                raise ValueError("serverPort must be a port number")

            if self.check_attribute_type_conformity(serverIsOpen, bool):
                self._serverIsOpen = serverIsOpen
            else:
                raise TypeError("serverIsOpen must be bool")

            # visitors: opened links, sessions ({session: end}), wrong passwords ({address: (number, date)}) and number of windows
            self._lock = threading.RLock()
            self._connections = set()
            self._visitorsSessions = {}
            self._sessions = {}
            self._failures = {}
            self._windowsCount = 0

        except Exception as error:
            raise error

    ###Properties###
    @property
    def serverPort(self):
        return self._serverPort

    @serverPort.setter
    def serverPort(self, value):
        if self.readOnly == False:
            if NetworkTool.check_port_conformity(value):
                self._serverPort = value
                self.update_update_informations()
            else:
                raise ValueError("serverPort must be a port number")
        else:
            raise PermissionError("readOnly class")

    @property
    def serverIsOpen(self):
        return self._serverIsOpen

    @serverIsOpen.setter
    def serverIsOpen(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._serverIsOpen = value
                self.update_update_informations()
            else:
                raise TypeError("serverIsOpen must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_serverPort_conformity(self):
        """
            method used for check the serverPort attribute conformity

                return:
                    bool
        """
        return NetworkTool.check_port_conformity(self.serverPort)

    def check_serverIsOpen_conformity(self):
        """
            method used for check the serverIsOpen attribute conformity

                return:
                    bool
        """
        return self.check_attribute_type_conformity(self.serverIsOpen, bool)

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_serverPort_conformity(), self.check_serverIsOpen_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_password_record(self, passwordRecord: dict):
        """
            method used for choose the password of the visitors, see create_password_record of the WebTool
            (the sessions already opened are closed)

                return:
                    bool (False if the class is locked or if the value is not a dict)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(passwordRecord, dict):
            self._passwordRecord = passwordRecord
            self._sessions.clear()
            success = True

        return success

    def set_user_identifier(self, userIdentifier: UserIdentifier):
        """
            method used for give an account to each visitor: the password of the house is not used anymore
            (userIdentifier: UserManager on the computer which keeps the accounts, UserClient on the others)

                return:
                    bool (False if the class is locked or if the value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(userIdentifier, UserIdentifier):
            self._userIdentifier = userIdentifier
            self._sessions.clear()
            success = True

        return success

    def set_certificate_path(self, certificatePath: str):
        """
            method used for choose the certificate of the https, see create_certificate of the WebTool

                return:
                    bool (False if the class is locked or if the value is not a text)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(certificatePath, str):
            self._certificatePath = certificatePath
            success = True

        return success

    def set_applications_method(self, applicationsMethod):
        """
            method used for choose the method which gives the applications proposed to the visitors: a list of folders
            (the applications which are not authorized are never proposed)

                return:
                    bool (False if the class is locked or if the value is not a method)
        """
        success = False

        if self.readOnly == False and callable(applicationsMethod):
            self._applicationsMethod = applicationsMethod
            success = True

        return success

    """server methods"""
    def start(self):
        """
            method used for start the server in the background

                return:
                    bool (False if the class is locked, if the server is already started, or if the computer refuses: port already used, websockets not installed...)
        """
        success = False
        address = WEB_LOCAL_ADDRESS

        if self.serverIsOpen:
            address = WEB_HOUSE_ADDRESS

        # the password and the pictures must never cross the network without encryption
        if self.readOnly == False and self.is_started() == False and (self.serverIsOpen == False or self._certificatePath != ""):
            self._server = WebTool.create_server(self.serve_visitor, self.answer_request, address, self.serverPort, self._certificatePath)

            if self._server is not None:
                # daemon: the program can end without waiting for the server
                self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
                self._thread.start()
                success = True

        return success

    def is_started(self):
        """
            method used for know if the server waits the visitors

                return:
                    bool
        """
        return self._thread is not None and self._thread.is_alive()

    def stop(self):
        """
            method used for stop the server and close the windows of the visitors

                return:
                    bool (False if the server was not started, or if it does not answer)
        """
        success = False

        if self.is_started():
            self._server.shutdown()

            for connection in list(self._connections):
                connection.close()

            self._thread.join(WEB_STOP_TIMEOUT)
            success = self.is_started() == False
            self._sessions.clear()

        return success

    def get_url(self):
        """
            method used for get the address to write in a browser

                return:
                    str
        """
        protocol = "http"
        address = WEB_LOCAL_ADDRESS

        if self._certificatePath != "":
            protocol = "https"

        if self.serverIsOpen:
            address = WebTool.get_house_address()

        return f"{protocol}://{address}:{self.serverPort}"

    """identification methods"""
    def check_visitor(self, userName: str, password: str, address: str):
        """
            method used for check a visitor, before any other work: with its account, or with the password of the house
            (userName is only used with the accounts, see set_user_identifier)

                return:
                    str (session given to the browser, "" if the visitor is refused)
        """
        session = ""

        if self._userIdentifier is not None:
            # it counts the wrong passwords itself
            userSession = self._userIdentifier.login(userName, password, address)

            if userSession is not False:
                session = userSession.userSessionToken
        else:
            # one at a time: a program can not try a lot of passwords together
            with self._lock:
                if self.get_waiting_time(userName, address) == 0:
                    if WebTool.check_password(password, self._passwordRecord):
                        self._failures.pop(address, None)
                        session = self.create_session()
                    else:
                        count = self._failures.get(address, (0, 0))[0]

                        # the pause is finished: the visitor has all its tries again
                        if count >= WEB_MAX_FAILURES:
                            count = 0

                        self._failures[address] = (count + 1, time.monotonic())

        return session

    def get_waiting_time(self, userName: str, address: str):
        """
            method used for know how long a visitor must wait after too many wrong passwords

                return:
                    int (in seconds, 0 if it can try)
        """
        waitingTime = 0
        count, date = self._failures.get(address, (0, 0))

        if self._userIdentifier is not None:
            waitingTime = self._userIdentifier.get_waiting_time(userName, address)
        elif count >= WEB_MAX_FAILURES:
            waitingTime = max(0, math.ceil(WEB_FAILURES_PAUSE - (time.monotonic() - date)))

        return waitingTime

    def create_session(self):
        """
            method used for remember a visitor: its browser does not ask again the password during WEB_SESSION_DURATION

                return:
                    str
        """
        session = secrets.token_urlsafe(WEB_SESSION_SIZE)

        # the oldest one leaves its place
        while len(self._sessions) >= MAX_WEB_SESSIONS:
            self._sessions.pop(next(iter(self._sessions)))

        self._sessions[session] = time.monotonic() + WEB_SESSION_DURATION

        return session

    def check_session(self, session: str):
        """
            method used for recognize a visitor at each link

                return:
                    str (name of the user, "" if the session is unknown or finished)
        """
        userName = ""

        if self._userIdentifier is not None:
            userSession = self._userIdentifier.check_session(session)

            if userSession is not False:
                userName = userSession.userName
        elif self.check_attribute_type_conformity(session, str) and time.monotonic() < self._sessions.get(session, 0):
            userName = "senna"

        return userName

    def close_session(self, session: str):
        """
            method used for forget a visitor who logs out

                return:
                    bool (False if the session is unknown)
        """
        if self._userIdentifier is not None:
            success = self._userIdentifier.logout(session)
        else:
            success = self._sessions.pop(session, None) is not None

        return success

    def is_visitor_allowed(self, session: str):
        """
            method used for know if a visitor can open the applications: a guest can not, as on the home page

                return:
                    bool
        """
        isAllowed = self.check_session(session) != ""

        if isAllowed and self._userIdentifier is not None:
            userSession = self._userIdentifier.check_session(session)
            isAllowed = userSession is not False and userSession.has_category(USER_CATEGORY_SUPER_USER)

        return isAllowed

    """visitors methods"""
    def answer_request(self, connection, request):
        """
            method called before the opening of each link: it gives the page, or lets the page open its link

                return:
                    Response of websockets (None: the link can be opened)
        """
        answer = None
        path = urlsplit(request.path).path

        if WebTool.is_house_address(connection.remote_address[0]) == False:
            answer = connection.respond(HTTPStatus.FORBIDDEN, "")
        elif path == "/":
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), WEB_PAGE_FILE_NAME), "rb") as pageFile:
                content = pageFile.read()

            if self._userIdentifier is not None:
                content = content.replace(WEB_ACCOUNTS_MARK, WEB_ACCOUNTS_IN_USE_MARK)

            answer = WebTool.create_page_answer(content)
        elif path != "/link":
            answer = connection.respond(HTTPStatus.NOT_FOUND, "")
        # another web site, opened in the same browser, can not use the link
        elif urlsplit(request.headers.get("Origin", "")).netloc != request.headers.get("Host"):
            answer = connection.respond(HTTPStatus.FORBIDDEN, "")

        return answer

    def serve_visitor(self, connection):
        """
            work of the thread of a visitor: its password, the choice of an application, then its window

                return:
                    None
        """
        self._connections.add(connection)

        try:
            visitorIsKnown = self.identify_visitor(connection)

            if visitorIsKnown and self.is_visitor_allowed(self._visitorsSessions[connection]) == False:
                self.refuse(connection, "notAllowed")
            elif visitorIsKnown:
                applications = self.get_applications()
                self.send_text(connection, {"applications": [{"name": name, "title": title} for name, (title, directory) in applications.items()]})
                message = self.receive_message(connection, WEB_SESSION_DURATION)

                if message.get("logout") is True:
                    self.close_session(self._visitorsSessions[connection])
                    self.refuse(connection, "loggedOut")
                elif message.get("application") in applications:
                    self.open_window(connection, applications[message["application"]][1], WebTool.read_visitor_size(message))
                elif message != {}:
                    self.refuse(connection, "unknownApplication")
        except (OSError, EOFError, TypeError):
            # TypeError: the name of the application is a list or a dict; the others: the visitor left
            pass
        finally:
            connection.close()
            self._connections.discard(connection)
            self._visitorsSessions.pop(connection, None)

    def identify_visitor(self, connection):
        """
            method used for wait the session or the password of a visitor

                return:
                    bool (False if the visitor is refused: a message tells why)
        """
        visitorIsKnown = False
        address = connection.remote_address[0]
        message = self.receive_message(connection, WEB_ANSWER_TIMEOUT)

        if "session" in message:
            session = message["session"]
            visitorIsKnown = self.check_session(session) != ""

            if visitorIsKnown == False:
                self.refuse(connection, "sessionEnded")
        elif message != {}:
            userName, password = message.get("userName", ""), message.get("password", "")
            session = ""

            if self.check_attribute_type_conformity(userName, str) and self.check_attribute_type_conformity(password, str):
                session = self.check_visitor(userName, password, address)

            if session != "":
                visitorIsKnown = self.send_text(connection, {"session": session})
            elif self.get_waiting_time(userName, address) > 0:
                self.refuse(connection, "tooManyFailures", self.get_waiting_time(userName, address))
            elif self._userIdentifier is None:
                self.refuse(connection, "badPassword")
            elif self._userIdentifier.is_available():
                self.refuse(connection, "badLogin")
            else:
                self.refuse(connection, "accountsUnavailable")

        if visitorIsKnown:
            self._visitorsSessions[connection] = session

        return visitorIsKnown

    def get_applications(self):
        """
            method used for get the applications proposed to the visitors: only the authorized ones

                return:
                    dict ({name of the folder: (name of the application, folder)})
        """
        applications = {}

        if self._applicationsMethod is not None:
            for directory in self._applicationsMethod():
                if ApplicationTool.is_application_authorized(directory):
                    applications[os.path.basename(directory)] = (ApplicationTool.read_application_sheet(directory)["name"], directory)

        return applications

    def refuse(self, connection, textName: str, *values):
        """
            method used for tell to a visitor why it is refused

                return:
                    bool (False if the visitor left)
        """
        return self.send_text(connection, {"refused": WEB_TEXTS[textName].format(*values), "reason": textName})

    def send_text(self, connection, message: dict):
        """
            method used for send a message to the browser

                return:
                    bool (False if the visitor left)
        """
        return self.send_content(connection, json.dumps(message))

    def send_content(self, connection, content):
        """
            method used for send a text or a picture to the browser

                return:
                    bool (False if the visitor left)
        """
        success = False

        try:
            connection.send(content)
            success = True
        except Exception:
            # websockets has its own errors for a closed link
            success = False

        return success

    def receive_message(self, connection, timeout: float = None):
        """
            method used for wait a message of the browser

                return:
                    dict ({} if the visitor left, if it is too slow, or if the message is not conform)
        """
        message = {}

        try:
            message = WebTool.read_message(connection.recv(timeout=timeout))
        except Exception:
            # TimeoutError, or the errors of websockets for a closed link
            message = {}

        return message

    """windows methods"""
    def open_window(self, connection, applicationDirectory: str, size: dict):
        """
            method used for show an application to a visitor, in a new program, until one of them leaves

                return:
                    None
        """
        with self._lock:
            canOpen = self._windowsCount < MAX_WEB_VISITORS
            self._windowsCount += int(canOpen)

        if canOpen == False:
            self.refuse(connection, "tooManyVisitors")
        else:
            try:
                program = self.start_window(applicationDirectory, size)

                if program is None:
                    self.refuse(connection, "windowFailed")
                else:
                    try:
                        # the pictures are sent by another thread: the touches of the visitor never wait
                        threading.Thread(target=self.give_pictures, args=(program, connection), daemon=True).start()
                        self.give_messages(program, connection, size)
                    finally:
                        self.end_window(program)
            finally:
                with self._lock:
                    self._windowsCount -= 1

    def start_window(self, applicationDirectory: str, size: dict):
        """
            method used for start the program which shows an application, without screen

                return:
                    subprocess.Popen (None if the program can not be started)
        """
        program = None
        command = WebTool.get_window_command(applicationDirectory)

        if command != []:
            environment = os.environ | {
                SENNA_PROCESS_MARK: ProcessTool.create_senna_process_mark(),
                # read by Qt when it starts: no screen, and letters as precise as the screen of the visitor
                "QT_QPA_PLATFORM": "offscreen",
                "QT_SCALE_FACTOR": str(size["pixelRatio"])
            }

            try:
                # CREATE_NO_WINDOW: on Windows, no black window is opened (this value only exists on Windows)
                program = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=environment, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except OSError:
                program = None

        return program

    def give_messages(self, program: subprocess.Popen, connection, size: dict):
        """
            method used for give to the window what the visitor does, until one of them leaves

                return:
                    None
        """
        message = {"kind": "size"} | size
        session = self._visitorsSessions.get(connection, "")
        lastCheck = time.monotonic()

        # the application can know who uses it, see get_user_session of the GraphicApplication
        if self._userIdentifier is not None:
            WebTool.send_to_program(program.stdin, json.dumps({"kind": "user", "session": session}).encode(BYTES_ENCODING))

        while message != {} and WebTool.send_to_program(program.stdin, json.dumps(message).encode(BYTES_ENCODING)):
            message = WebTool.read_window_message(self.receive_message(connection))

            # an account closed by an administrator does not keep its window
            if self._userIdentifier is not None and time.monotonic() - lastCheck > WEB_SESSION_CHECK_INTERVAL:
                lastCheck = time.monotonic()

                if self.is_visitor_allowed(session) == False:
                    self.refuse(connection, "sessionEnded")
                    message = {}

    def give_pictures(self, program: subprocess.Popen, connection):
        """
            work of the thread which gives to the browser the pictures of the window, until one of them leaves

                return:
                    None
        """
        content = WebTool.receive_from_program(program.stdout)

        # the first byte tells what it is, see WEB_PICTURE_MARK and WEB_TEXT_MARK
        while content is not None and self.send_content(connection, content[1:] if content[:1] == WEB_PICTURE_MARK else content[1:].decode(BYTES_ENCODING)):
            content = WebTool.receive_from_program(program.stdout)

        # the application stopped by itself, or it has no window (if the visitor left, this message goes nowhere)
        self.refuse(connection, "windowFailed")
        connection.close()

    def end_window(self, program: subprocess.Popen):
        """
            method used for end the program of a visitor: it stops when its input is closed, and it is killed if it does not answer

                return:
                    None
        """
        try:
            program.stdin.close()
        except OSError:
            # the program is already ended
            pass

        try:
            program.wait(WEB_WINDOW_STOP_TIMEOUT)
        except subprocess.TimeoutExpired:
            program.kill()
            program.wait()

        program.stdout.close()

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
                for key in ["serverPort", "serverIsOpen"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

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
                    'serverPort': self.serverPort,
                    'serverIsOpen': self.serverIsOpen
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
                    self.serverPort = data['serverPort']
                    self.serverIsOpen = data['serverIsOpen']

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
                serverPort: {self.serverPort}\n\
                serverIsOpen: {self.serverIsOpen}\n")
        else:
            return NOT_CONFORM_TEXT
