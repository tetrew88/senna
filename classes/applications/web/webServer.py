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
from globalValues import USER_RIGHT_USE_APPLICATIONS
from globalValues import WEB_ACCOUNTS_IN_USE_MARK
from globalValues import WEB_ACCOUNTS_MARK
from globalValues import WEB_ANSWER_TIMEOUT
from globalValues import WEB_COLORS_MARK
from globalValues import WEB_FAILURES_PAUSE
from globalValues import WEB_HOUSE_ADDRESS
from globalValues import WEB_LOCAL_ADDRESS
from globalValues import WEB_MAX_FAILURES
from globalValues import WEB_PAGE_COLORS
from globalValues import WEB_PAGE_FILE_NAME
from globalValues import WEB_PICTURE_MARK
from globalValues import WEB_PORT
from globalValues import WEB_REQUEST_MARK
from globalValues import WEB_SESSION_CHECK_INTERVAL
from globalValues import WEB_SESSION_DURATION
from globalValues import WEB_SESSION_SIZE
from globalValues import WEB_STOP_TIMEOUT
from globalValues import WEB_TEXTS
from globalValues import WEB_WINDOW_STOP_TIMEOUT
from classes.mainClass import *
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.webTools.webTool import WebTool
from classes.users.userIdentifiers.userIdentifier import UserIdentifier
from classes.users.userIdentifiers.userManager import UserManager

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
                3. the server starts a program which shows the home page, and stays between the browser and the program, see WebWindow
                4. the home page asks an authorized application: the server starts a second program, shown over the home page until the visitor comes back
                (without set_home_directory, the visitor chooses an application in a list)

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
                    set_home_directory: method used for show the whole home page of senna to the visitors, in place of a list of applications (return: bool (False if the class is locked or if the value is not a text))
                    set_home_launcher: method used for show the graphic interface of a system to the visitors, in place of the home page of senna (return: bool (False if the class is locked or if the value is not a text))
                    set_colors_method: method used for give to the login the colors of the theme (return: bool (False if the class is locked or if the value is not a method))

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
                    get_colors_style: method used for write the colors of the theme in the page, only the real colors are kept (return: str ("" if there is no theme: the page keeps its own colors))
                    serve_visitor: work of the thread of a visitor: its password, the choice of an application, then its window (return: None)
                    show_home: method used for show the home page to a visitor, a guest too: the home page knows the rights of each one (return: None)
                    show_applications: method used for propose the applications to a visitor, then show the one that it chooses (return: None)
                    logout_visitor: method used for close the session of a visitor, its browser shows again the login (return: None)
                    identify_visitor: method used for wait the session or the password of a visitor (return: bool (False if the visitor is refused: a message tells why))
                    has_no_account: method used for know if the first account must be created: only on the screen of the computer, never in a browser (return: bool)
                    get_applications: method used for get the applications proposed to the visitors: only the authorized ones (return: dict ({name of the folder: (name of the application, folder)}))
                    refuse: method used for tell to a visitor why it is refused (return: bool (False if the visitor left))
                    send_text: method used for send a message to the browser (return: bool (False if the visitor left))
                    send_content: method used for send a text or a picture to the browser (return: bool (False if the visitor left))
                    receive_message: method used for wait a message of the browser (return: dict ({} if the visitor left, if it is too slow, or if the message is not conform))

                windows methods:
                    open_window: method used for show an application to a visitor, in a new program, until one of them leaves (return: None)
                    start_window: method used for start the program which shows an application, without screen (return: subprocess.Popen (None if the program can not be started))
                    send_to_window: method used for send a message to the program of a window, see use_message of the WebWindow (return: bool (False if the program is ended))
                    introduce_visitor: method used for give to a new window the session of its visitor, if it has an account, and the size of its screen (return: bool (False if the program is ended))
                    give_messages: method used for give to the window what the visitor does, until one of them leaves (return: None)
                    is_window_allowed: method used for know if a visitor can keep its windows: everybody keeps the home page, not the applications (return: bool)
                    give_message: method used for give one message of the visitor to the visible window (return: bool (False if the first window is ended))
                    give_pictures: work of the thread which gives to the browser the pictures of the window, until one of them leaves (return: None)
                    open_spare_window: method used when the graphic interface of the system can not be opened: the home page of senna takes its place (return: bool (False if it is already the one of senna, if the system does not want it, or if it can not be started))
                    give_content: method used for give a message of a window to the browser: the first byte tells what it is, see WEB_PICTURE_MARK, WEB_TEXT_MARK and WEB_REQUEST_MARK (return: bool (False if the visitor left))
                    answer_window: method used for do what the home page of a visitor asks: open an application in the same browser, or close the session (return: None)
                    open_application: method used for show an application over the home page of a visitor (return: bool (False if the application can not be started: the home page is told))
                    close_application: method used for end the application shown over the home page of a visitor, and show the home page again (return: bool (False if the application is not shown))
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

    # folder of the home page shown to each visitor ("": the visitor chooses an application in a list)
    _homeDirectory = ""

    # file which opens the graphic interface of the system, in place of the home page of senna ("": the one of senna), and method which gives the colors of the login
    _homeLauncherPath = ""
    _homeIsSpared = True
    _colorsMethod = None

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

            # programs of each visitor: {link: its record, see open_window}
            self._windows = {}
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

    def set_home_directory(self, homeDirectory: str):
        """
            method used for show the whole home page of senna to the visitors, in place of a list of applications
            (an application opened from the home page takes its place in the browser, until the visitor comes back)

                return:
                    bool (False if the class is locked or if the value is not a text)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(homeDirectory, str):
            self._homeDirectory = homeDirectory
            success = True

        return success

    def set_home_launcher(self, launcherPath: str, isSpared: bool = True):
        """
            method used for show the graphic interface of a system to the visitors, in place of the home page of senna
            (launcherPath: "" for the one of senna; isSpared: if the interface can not be opened, the one of senna takes its place, as on the screen)

                return:
                    bool (False if the class is locked or if the value is not a text)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(launcherPath, str) and self.check_attribute_type_conformity(isSpared, bool):
            self._homeLauncherPath = launcherPath
            self._homeIsSpared = isSpared
            success = True

        return success

    def set_colors_method(self, colorsMethod):
        """
            method used for give to the login the colors of the theme: the method gives a dict ({name of the color: color}), it is called each time the page is opened

                return:
                    bool (False if the class is locked or if the value is not a method)
        """
        success = False

        if self.readOnly == False and callable(colorsMethod):
            self._colorsMethod = colorsMethod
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

    def is_visitor_allowed(self, session: str, isAction: bool = False):
        """
            method used for know if a visitor can open the applications: a guest can not by default, as on the home page
            (isAction: the visitor is opening one, a refusal gives an event)

                return:
                    bool
        """
        isAllowed = self.check_session(session) != ""

        if isAllowed and self._userIdentifier is not None:
            if isAction:
                isAllowed = self._userIdentifier.check_right(session, USER_RIGHT_USE_APPLICATIONS)
            else:
                isAllowed = self._userIdentifier.is_allowed(session, USER_RIGHT_USE_APPLICATIONS)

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

            answer = WebTool.create_page_answer(content.replace(WEB_COLORS_MARK, self.get_colors_style().encode(BYTES_ENCODING)))
        elif path != "/link":
            answer = connection.respond(HTTPStatus.NOT_FOUND, "")
        # another web site, opened in the same browser, can not use the link
        elif urlsplit(request.headers.get("Origin", "")).netloc != request.headers.get("Host"):
            answer = connection.respond(HTTPStatus.FORBIDDEN, "")

        return answer

    def get_colors_style(self):
        """
            method used for write the colors of the theme in the page, only the real colors are kept

                return:
                    str ("" if there is no theme: the page keeps its own colors)
        """
        style = ""

        if self._colorsMethod is not None:
            colors = self._colorsMethod()
            values = [f"--{name}:{colors[name]}" for name in WEB_PAGE_COLORS if WebTool.check_color_conformity(colors.get(name))]

            if values != []:
                style = f":root{{{';'.join(values)}}}"

        return style

    def serve_visitor(self, connection):
        """
            work of the thread of a visitor: its password, then the home page (or the choice of an application, if the server has no home page)

                return:
                    None
        """
        self._connections.add(connection)

        try:
            if self.identify_visitor(connection):
                if self._homeDirectory != "":
                    self.show_home(connection)
                elif self.is_visitor_allowed(self._visitorsSessions[connection], True):
                    self.show_applications(connection)
                else:
                    self.refuse(connection, "notAllowed")
        except (OSError, EOFError, TypeError):
            # TypeError: the name of the application is a list or a dict; the others: the visitor left
            pass
        finally:
            connection.close()
            self._connections.discard(connection)
            self._visitorsSessions.pop(connection, None)

    def show_home(self, connection):
        """
            method used for show the home page to a visitor, a guest too: the home page knows the rights of each one

                return:
                    None
        """
        self.send_text(connection, {"home": True})
        # the size of the screen of the visitor
        message = self.receive_message(connection, WEB_ANSWER_TIMEOUT)

        if message != {}:
            self.open_window(connection, "", WebTool.read_visitor_size(message))

    def show_applications(self, connection):
        """
            method used for propose the applications to a visitor, then show the one that it chooses

                return:
                    None
        """
        applications = self.get_applications()
        self.send_text(connection, {"applications": [{"name": name, "title": title} for name, (title, directory) in applications.items()]})
        message = self.receive_message(connection, WEB_SESSION_DURATION)

        if message.get("logout") is True:
            self.logout_visitor(connection)
        elif message.get("application") in applications:
            self.open_window(connection, applications[message["application"]][1], WebTool.read_visitor_size(message))
        elif message != {}:
            self.refuse(connection, "unknownApplication")

    def logout_visitor(self, connection):
        """
            method used for close the session of a visitor, its browser shows again the login

                return:
                    None
        """
        self.close_session(self._visitorsSessions.get(connection, ""))
        self.refuse(connection, "loggedOut")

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
            elif self.has_no_account():
                self.refuse(connection, "noAccount")
            elif self._userIdentifier.is_available():
                self.refuse(connection, "badLogin")
            else:
                self.refuse(connection, "accountsUnavailable")

        if visitorIsKnown:
            self._visitorsSessions[connection] = session

        return visitorIsKnown

    def has_no_account(self):
        """
            method used for know if the first account must be created: only on the screen of the computer, never in a browser

                return:
                    bool
        """
        identifier = self._userIdentifier

        return self.check_attribute_type_conformity(identifier, UserManager) and identifier.is_available() and identifier.has_users() == False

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
            method used for show a window to a visitor, in a new program, until one of them leaves
            (applicationDirectory: "" for the home page)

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
                    # program: first window; application: the one opened from the home page, over it (None: the home page is visible)
                    # lock: a picture is never sent during the change of the visible window
                    self._windows[connection] = {"program": program, "application": None, "applicationName": "", "spareIsUsed": False, "isClosed": False, "size": size, "lock": threading.RLock()}

                    try:
                        self.introduce_visitor(connection, program)
                        # the pictures are sent by another thread: the touches of the visitor never wait
                        threading.Thread(target=self.give_pictures, args=(program, connection), daemon=True).start()
                        self.give_messages(connection)
                    finally:
                        window = self._windows.pop(connection)

                        with window["lock"]:
                            application = window["application"]
                            window["application"] = None
                            window["isClosed"] = True

                        if application is not None:
                            self.end_window(application)

                        self.end_window(window["program"])
            finally:
                with self._lock:
                    self._windowsCount -= 1

    def start_window(self, applicationDirectory: str, size: dict, homeIsSpare: bool = False):
        """
            method used for start the program which shows an application, or the home page (""), without screen
            (homeIsSpare: the interface of the system can not be opened, the home page of senna takes its place)

                return:
                    subprocess.Popen (None if the program can not be started)
        """
        program = None

        if applicationDirectory == "":
            command = WebTool.get_home_command(self._homeDirectory, "" if homeIsSpare else self._homeLauncherPath)
        else:
            command = WebTool.get_window_command(applicationDirectory)

        if command != []:
            try:
                # CREATE_NO_WINDOW: on Windows, no black window is opened (this value only exists on Windows)
                program = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=WebTool.get_window_environment(size["pixelRatio"]), creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except OSError:
                program = None

        return program

    def send_to_window(self, program: subprocess.Popen, message: dict):
        """
            method used for send a message to the program of a window, see use_message of the WebWindow

                return:
                    bool (False if the program is ended)
        """
        return WebTool.send_to_program(program.stdin, json.dumps(message).encode(BYTES_ENCODING))

    def introduce_visitor(self, connection, program: subprocess.Popen):
        """
            method used for give to a new window the session of its visitor, if it has an account, and the size of its screen

                return:
                    bool (False if the program is ended)
        """
        # the application can know who uses it, see get_user_session of the GraphicApplication
        if self._userIdentifier is not None:
            self.send_to_window(program, {"kind": "user", "session": self._visitorsSessions.get(connection, "")})

        return self.send_to_window(program, {"kind": "size"} | self._windows[connection]["size"])

    def give_messages(self, connection):
        """
            method used for give to the visible window what the visitor does, until one of them leaves

                return:
                    None
        """
        session = self._visitorsSessions.get(connection, "")
        lastCheck = time.monotonic()
        message = WebTool.read_window_message(self.receive_message(connection))

        while message != {} and self.give_message(connection, message):
            message = WebTool.read_window_message(self.receive_message(connection))

            # an account closed by an administrator does not keep its window
            if self._userIdentifier is not None and time.monotonic() - lastCheck > WEB_SESSION_CHECK_INTERVAL:
                lastCheck = time.monotonic()

                if self.is_window_allowed(connection, session) == False:
                    self.refuse(connection, "sessionEnded")
                    message = {}

    def is_window_allowed(self, connection, session: str):
        """
            method used for know if a visitor can keep its windows: everybody keeps the home page, not the applications

                return:
                    bool
        """
        isAllowed = self.check_session(session) != ""

        if self._homeDirectory == "" or self._windows[connection]["application"] is not None:
            isAllowed = self.is_visitor_allowed(session)

        return isAllowed

    def give_message(self, connection, message: dict):
        """
            method used for give one message of the visitor to the visible window

                return:
                    bool (False if the first window is ended)
        """
        success = True
        window = self._windows[connection]
        application = window["application"]

        if message["kind"] == "size":
            window["size"] = {name: value for name, value in message.items() if name != "kind"}

        if message["kind"] == "back":
            self.close_application(connection, application)
        elif application is not None:
            # if it is ended, give_pictures comes back to the home page
            self.send_to_window(application, message)
        else:
            # the interface of a system which ends is replaced by the home page of senna, see open_spare_window: give_pictures closes the link if it can not
            success = self.send_to_window(window["program"], message) or self._homeLauncherPath != ""

        return success

    def give_pictures(self, program: subprocess.Popen, connection):
        """
            work of the thread which gives to the browser the pictures of a window, until one of them leaves

                return:
                    None
        """
        isFailed = True
        content = WebTool.receive_from_program(program.stdout)

        while content is not None and self.give_content(program, connection, content):
            # a window which showed nothing could not be opened
            isFailed = isFailed and content[:1] != WEB_PICTURE_MARK
            content = WebTool.receive_from_program(program.stdout)

        window = self._windows.get(connection)

        if isFailed and window is not None and window["program"] is program and self.open_spare_window(connection, program):
            # the home page of senna now speaks to the visitor
            pass
        elif window is None or window["program"] is program:
            # the application stopped by itself, or it has no window (if the visitor left, this message goes nowhere)
            self.refuse(connection, "windowFailed")
            connection.close()
        else:
            self.close_application(connection, program, isFailed)

    def open_spare_window(self, connection, program: subprocess.Popen):
        """
            method used when the graphic interface of the system can not be opened: the home page of senna takes its place

                return:
                    bool (False if it is already the one of senna, if the system does not want it, or if it can not be started)
        """
        success = False
        window = self._windows.get(connection)

        if self._homeLauncherPath != "" and self._homeIsSpared and window["spareIsUsed"] == False:
            window["spareIsUsed"] = True
            spareProgram = self.start_window("", window["size"], homeIsSpare=True)

            if spareProgram is not None:
                with window["lock"]:
                    # the visitor can leave during the start
                    success = window["isClosed"] == False

                    if success:
                        window["program"] = spareProgram

                if success:
                    self.introduce_visitor(connection, spareProgram)
                    threading.Thread(target=self.give_pictures, args=(spareProgram, connection), daemon=True).start()
                    self.end_window(program)
                else:
                    self.end_window(spareProgram)

        return success

    def give_content(self, program: subprocess.Popen, connection, content: bytes):
        """
            method used for give a message of a window to the browser: the first byte tells what it is, see WEB_PICTURE_MARK, WEB_TEXT_MARK and WEB_REQUEST_MARK

                return:
                    bool (False if the visitor left)
        """
        success = True
        window = self._windows.get(connection)

        if window is None:
            success = False
        elif content[:1] == WEB_REQUEST_MARK:
            # only the home page asks something to the server
            if self._homeDirectory != "" and program is window["program"]:
                self.answer_window(connection, json.loads(content[1:].decode(BYTES_ENCODING)))
        else:
            with window["lock"]:
                # the hidden home page shows nothing
                if program is (window["application"] or window["program"]):
                    if content[:1] == WEB_PICTURE_MARK:
                        success = self.send_content(connection, content[1:])
                    else:
                        success = self.send_content(connection, content[1:].decode(BYTES_ENCODING))

        return success

    def answer_window(self, connection, request: dict):
        """
            method used for do what the home page of a visitor asks: open an application in the same browser, or close the session

                return:
                    None
        """
        if request.get("kind") == "logout":
            self.logout_visitor(connection)
            connection.close()
        elif request.get("kind") == "open":
            self.open_application(connection, request.get("application"))

    def open_application(self, connection, name: str):
        """
            method used for show an application over the home page of a visitor
            (name: name of its folder)

                return:
                    bool (False if the application can not be started: the home page is told)
        """
        success = False
        window = self._windows[connection]
        application = None

        # checked again here: the home page is modified by the mods of the user
        if self.check_attribute_type_conformity(name, str) and window["application"] is None and self.is_visitor_allowed(self._visitorsSessions.get(connection, ""), True):
            title, directory = self.get_applications().get(name, ("", ""))

            if directory != "":
                application = self.start_window(directory, window["size"])

        if application is None:
            self.send_to_window(window["program"], {"kind": "show", "application": name, "isFailed": True})
        else:
            with window["lock"]:
                window["application"] = application
                window["applicationName"] = name
                self.send_to_window(window["program"], {"kind": "hide"})
                self.send_text(connection, {"window": title})

            self.introduce_visitor(connection, application)
            threading.Thread(target=self.give_pictures, args=(application, connection), daemon=True).start()
            success = True

        return success

    def close_application(self, connection, application: subprocess.Popen, isFailed: bool = False):
        """
            method used for end the application shown over the home page of a visitor, and show the home page again
            (isFailed: the application showed nothing, the home page tells it to the visitor)

                return:
                    bool (False if the application is not shown)
        """
        success = False
        window = self._windows.get(connection)

        if window is not None and application is not None:
            with window["lock"]:
                # the visitor and the application can end at the same time
                if window["application"] is application:
                    window["application"] = None
                    self.send_text(connection, {"window": ""})
                    self.send_to_window(window["program"], {"kind": "size"} | window["size"])
                    self.send_to_window(window["program"], {"kind": "show", "application": window["applicationName"], "isFailed": isFailed})
                    success = True

        if success:
            # in a thread: the home page does not wait for the end of the application
            threading.Thread(target=self.end_window, args=(application,), daemon=True).start()

        return success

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
