"""extra import"""
import json
import os
import runpy
import struct
import sys
import threading

"""core imports"""
from globalValues import APPLICATION_FAILURE_CODE
from globalValues import APPLICATION_REFUSED_CODE
from globalValues import APPLICATION_SUCCESS_CODE
from globalValues import BYTES_ENCODING
from globalValues import MAX_WEB_WAITING_PICTURES
from globalValues import WEB_PICTURE_INTERVAL
from globalValues import WEB_PICTURE_MARK
from globalValues import WEB_REQUEST_MARK
from globalValues import WEB_TEXT_MARK
from classes.applications.graphicApplication import GraphicApplication
from classes.interfaces.graphicInterfaces.graphicInterfaceApplication import GraphicInterfaceApplication
from classes.mainClass import *
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.processTools.processTool import ProcessTool
from classes.tools.qtTools.qtTool import QtTool
from classes.tools.webTools.webTool import WebTool

"""basic values"""
BASIC_DESCRIPTION = "instance of web window"
BASIC_CLASS_DESCRIPTION = "window of an application, shown in the browser of a visitor"

class WebWindow(MainClass):
    """
        window of an application, shown in the browser of a visitor:

            the application is not modified: same elements, same theme, same mods
            each visitor has its own window, in its own program, started by the WebServer with webWindowLauncher.py:
                1. Qt draws in memory: no screen is needed
                2. the window is as high as its content, and the width is the one of the screen of the visitor: its browser scrolls it alone, without waiting
                3. only the parts which changed are sent, in jpg
                4. the touches and the texts of the visitor are given to the window, as those of a real finger and a real keyboard

            this program speaks to the server by its input and its output: no port is opened
            the data folder is shared with the application started on the computer: a value kept only in memory is not the same in the two windows

            example of use (done by launch):
                webWindow = WebWindow(readOnly=False)
                webWindow.set_link(application, inputFile, outputFile)
                application.run_for_visitor(webWindow)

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
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WebWindow)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WebWindow)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WebWindow)
                    launch: method used by webWindowLauncher.py for show an application to one visitor, until it leaves (return: int (exit code of the program: APPLICATION_SUCCESS_CODE, APPLICATION_FAILURE_CODE or APPLICATION_REFUSED_CODE))
                    launch_home: method used by webWindowLauncher.py for show the home page of senna to one visitor, until it leaves (return: int (exit code of the program: APPLICATION_SUCCESS_CODE or APPLICATION_FAILURE_CODE))
                    launch_interface: method used by webWindowLauncher.py for show the graphic interface of a system to one visitor, until it leaves (return: int (exit code of the program: APPLICATION_FAILURE_CODE if the launcher opened no window))
                    take_program_files: method used by launch for keep the input and the output of the program for the server: the code of the user, and the programs that it starts, can not use them anymore (return: tuple (input file, output file))

                link methods:
                    set_link: method used for choose the application shown, and the two files which speak to the server (return: bool (False if the class is locked))
                    show_application: method used for show an application to the visitor, until one of them leaves (return: int (exit code of the program))
                    is_used: method used for know if an application was shown to the visitor (return: bool)
                    receive_user: method used before the creation of the window: a visitor who has an account gives its session to the application (return: bool (False if the visitor has no account: its first message is kept for the window))
                    open: method called by the application when its window is ready: it is shown in the browser, not on a screen (return: bool (False if the visitor already left, or if the window can not be created))
                    receive_message: method used for wait the next message of the visitor (return: dict ({} if the visitor left))
                    listen_visitor: work of the thread which receives the messages of the visitor, until it leaves: the application then stops (return: None)
                    use_message: method used for give to the window what the visitor does, see read_window_message of the WebTool (return: bool (False if nothing was done))
                    is_hidden: method used for know if the visitor looks at an application opened over this window (return: bool)
                    ask_server: method used by the home page for ask something to the server, see answer_window of the WebServer (return: bool (False if the server is ended))
                    show_again: method used when the visitor comes back from an application: the browser forgot the home page, all is sent again (return: None)

                window methods:
                    refresh: method called regularly: it sends to the browser what changed in the window (return: None)
                    create_picture_message: method used for gather in one message the parts of the window which changed (return: bytes)
                    send_layout: method used for send the places of the text fields, of the fixed part and of the elements which keep the finger, if they changed (return: bool (False if the server is ended))
    """

    # window shown to the visitor and its application, never saved
    _application = None
    _window = None
    _textRevision = 0
    _listener = None

    # files which speak to the server
    _inputFile = None
    _outputFile = None

    # first message of a visitor without account, kept by receive_user for open
    _firstMessage = None

    # state of the browser
    _waitingPictures = 0
    _sentLayout = None
    _fields = ()

    # True when an application is shown over the home page
    _isHidden = False

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "WebWindow", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WebWindow", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def launch(applicationDirectory: str, authorizedChecksum: str):
        """
            method used by webWindowLauncher.py for show an application to one visitor, until it leaves
            (the content is checked just before the code is loaded: files changed after the authorization are never executed)

                return:
                    int (exit code of the program: APPLICATION_SUCCESS_CODE, APPLICATION_FAILURE_CODE or APPLICATION_REFUSED_CODE)
        """
        exitCode = APPLICATION_REFUSED_CODE

        if authorizedChecksum == "" or ApplicationTool.get_application_checksum(applicationDirectory) != authorizedChecksum:
            ApplicationTool.write_application_log(applicationDirectory, "visitor refused: the files of the application are not the authorized ones", "ERROR")
        else:
            exitCode = APPLICATION_FAILURE_CODE
            # before the code of the user: its print must not go to the server
            inputFile, outputFile = WebWindow.take_program_files()
            applicationClass = ApplicationTool.load_application_class(applicationDirectory, GraphicApplication)

            if applicationClass is not None:
                try:
                    application = applicationClass.__init_from_directory__(applicationDirectory, readOnly=False)
                    webWindow = WebWindow(readOnly=False)
                    webWindow.set_link(application, inputFile, outputFile)
                    exitCode = webWindow.show_application(application)
                except Exception as error:
                    # the __init__ written by the user has an error
                    ApplicationTool.write_application_log(applicationDirectory, f"the window of the visitor can not be created: {error!r}", "ERROR")

        return exitCode

    @staticmethod
    def launch_home(homeDirectory: str):
        """
            method used by webWindowLauncher.py for show the home page of senna to one visitor, until it leaves
            (the home page of the screen, and those of the other visitors, are not touched)

                return:
                    int (exit code of the program: APPLICATION_SUCCESS_CODE or APPLICATION_FAILURE_CODE)
        """
        # before the mods of the user: their print must not go to the server
        inputFile, outputFile = WebWindow.take_program_files()
        home = GraphicInterfaceApplication.create_home(homeDirectory)
        webWindow = WebWindow(readOnly=False)
        webWindow.set_link(home, inputFile, outputFile)

        return webWindow.show_application(home)

    @staticmethod
    def launch_interface(homeDirectory: str, launcherPath: str):
        """
            method used by webWindowLauncher.py for show the graphic interface of a system to one visitor, until it leaves
            (the launcher is executed as on the screen, with the same folder: the window is the same, and it is shown in the browser. See run of the GraphicApplication)

                return:
                    int (exit code of the program: APPLICATION_FAILURE_CODE if the launcher opened no window)
        """
        exitCode = APPLICATION_FAILURE_CODE
        # before the code of the system: its print must not go to the server
        inputFile, outputFile = WebWindow.take_program_files()
        webWindow = WebWindow(readOnly=False)
        webWindow.set_link(None, inputFile, outputFile)
        GraphicApplication.visitorWindow = webWindow
        # as python does when it starts a file
        sys.argv = [launcherPath, homeDirectory]
        sys.path.insert(0, os.path.dirname(launcherPath))

        try:
            runpy.run_path(launcherPath, run_name="__main__")
        except SystemExit as request:
            # a launcher ends with sys.exit
            if webWindow.is_used() and request.code in (None, APPLICATION_SUCCESS_CODE):
                exitCode = APPLICATION_SUCCESS_CODE
        except Exception as error:
            ApplicationTool.write_application_log(homeDirectory, f"the interface can not be shown in the browser: {error!r}", "ERROR")
        finally:
            GraphicApplication.visitorWindow = None

        return exitCode

    @staticmethod
    def take_program_files():
        """
            method used by launch for keep the input and the output of the program for the server: the code of the user, and the programs that it starts, can not use them anymore

                return:
                    tuple (input file, output file)
        """
        inputFile = os.fdopen(os.dup(0), "rb")
        outputFile = os.fdopen(os.dup(1), "wb")
        emptyFile = os.open(os.devnull, os.O_RDWR)
        os.dup2(emptyFile, 0)
        os.dup2(emptyFile, 1)
        os.close(emptyFile)

        return inputFile, outputFile

    ###methods###
    """link methods"""
    def set_link(self, application, inputFile, outputFile):
        """
            method used for choose the application shown, and the two files which speak to the server

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self._application = application
            self._inputFile = inputFile
            self._outputFile = outputFile
            success = True

        return success

    def show_application(self, application):
        """
            method used for show an application to the visitor, until one of them leaves

                return:
                    int (exit code of the program)
        """
        self._application = application
        ProcessTool.set_senna_program_name(application.applicationName)
        # before the content of the window: the application can use it
        self.receive_user()

        return application.run_for_visitor(self)

    def is_used(self):
        """
            method used for know if an application was shown to the visitor

                return:
                    bool
        """
        return self._application is not None

    def receive_user(self):
        """
            method used before the creation of the window: a visitor who has an account gives its session to the application

                return:
                    bool (False if the visitor has no account: its first message is kept for the window)
        """
        success = False
        message = self.receive_message()

        if message.get("kind") == "user":
            success = self._application.set_user_session_token(message["session"])
        else:
            self._firstMessage = message

        return success

    def open(self, window):
        """
            method called by the application when its window is ready: it is shown in the browser, not on a screen

                return:
                    bool (False if the visitor already left, or if the window can not be created)
        """
        success = False
        # the first message is always the size of the screen of the visitor (after its session, see receive_user)
        size = self._firstMessage

        if size is None:
            size = self.receive_message()
        if size.get("kind") == "size" and window.set_visitor_size(size["width"], size["height"]) and window.open():
            window.set_visitor_size(size["width"], size["height"])
            self._window = window
            # Qt is started: an application started now appears on the screen of the computer
            WebTool.restore_environment()
            self._listener = QtTool.listen_drawing(window.get_widget())
            self._application.repeat(self.refresh, WEB_PICTURE_INTERVAL)
            # daemon: the program can end without waiting for the next message
            threading.Thread(target=self.listen_visitor, daemon=True).start()
            success = True
        else:
            self._application.ask_stop()

        return success

    def receive_message(self):
        """
            method used for wait the next message of the visitor

                return:
                    dict ({} if the visitor left)
        """
        message = {}
        content = WebTool.receive_from_program(self._inputFile)

        if content is not None:
            message = json.loads(content.decode(BYTES_ENCODING))

        return message

    def listen_visitor(self):
        """
            work of the thread which receives the messages of the visitor, until it leaves: the application then stops

                return:
                    None
        """
        message = self.receive_message()

        while message != {}:
            # only the main thread can use the window
            QtTool.call_in_window(self.use_message, message)
            message = self.receive_message()

        self._application.ask_stop()

    def use_message(self, message: dict):
        """
            method used for give to the window what the visitor does, see read_window_message of the WebTool

                return:
                    bool (False if nothing was done)
        """
        success = False
        kind = message.get("kind")

        if kind == "seen":
            self._waitingPictures = max(0, self._waitingPictures - 1)
            success = True
        elif kind == "size":
            success = self._window.set_visitor_size(message["width"], message["height"])
        elif kind == "touch":
            success = QtTool.give_touch(self._window.get_widget(), message["gesture"], message["point"])
        elif kind == "wheel":
            success = QtTool.give_wheel(self._window.get_widget(), message["movement"], message["point"])
        elif kind == "arrow":
            success = QtTool.give_arrow(self._window.get_widget(), message["arrow"])
        elif kind == "return" and message["field"] < len(self._fields):
            success = QtTool.press_return_in_field(self._fields[message["field"]])
        elif kind == "text" and message["field"] < len(self._fields):
            success = QtTool.write_text_field(self._fields[message["field"]], message["text"])
            self._textRevision = message.get("revision", 0)
        elif kind == "hide":
            self._isHidden = True
            success = True
        elif kind == "show":
            self.show_again(message["application"], message["isFailed"])
            success = True

        return success

    def is_hidden(self):
        """
            method used for know if the visitor looks at an application opened over this window

                return:
                    bool
        """
        return self._isHidden

    def ask_server(self, request: dict):
        """
            method used by the home page for ask something to the server, see answer_window of the WebServer

                return:
                    bool (False if the server is ended)
        """
        return WebTool.send_to_program(self._outputFile, WEB_REQUEST_MARK + json.dumps(request).encode(BYTES_ENCODING))

    def show_again(self, applicationName: str, isFailed: bool):
        """
            method used when the visitor comes back from an application: the browser forgot the home page, all is sent again

                return:
                    None
        """
        self._isHidden = False
        self._waitingPictures = 0
        self._sentLayout = None
        QtTool.stop_listen_drawing(self._listener)
        self._listener = QtTool.listen_drawing(self._window.get_widget())
        self._application.on_visitor_return(applicationName, isFailed)

    """window methods"""
    def refresh(self):
        """
            method called regularly: it sends to the browser what changed in the window

                return:
                    None
        """
        success = self._isHidden or self.send_layout()

        # a slow phone receives fewer pictures, never late ones
        if success and self._isHidden == False and self._waitingPictures < MAX_WEB_WAITING_PICTURES:
            areas = QtTool.draw_window_changes(self._listener)

            if areas != []:
                self._waitingPictures += 1
                success = WebTool.send_to_program(self._outputFile, WEB_PICTURE_MARK + self.create_picture_message(self._listener.picture, areas))

        # the server is ended
        if success == False:
            self._application.ask_stop()

    def create_picture_message(self, picture, areas: list):
        """
            method used for gather in one message the parts of the window which changed
            (width and height of the picture, number of parts, then for each part: left, top, width, height, size of its data, data in jpg)

                return:
                    bytes
        """
        message = struct.pack("<HHH", *QtTool.get_picture_size(picture), len(areas))

        for area in areas:
            data = QtTool.compress_picture(picture, area)
            message += struct.pack("<HHHHI", *area, len(data)) + data

        return message

    def send_layout(self):
        """
            method used for send the places of the text fields, of the fixed part and of the elements which keep the finger, if they changed
            (the browser puts a real field on each text field: the keyboard of a phone opens by itself)

                return:
                    bool (False if the server is ended)
        """
        success = True
        widget = self._window.get_widget()
        self._fields = QtTool.get_text_fields(widget)
        layout = self._window.get_visitor_layout()

        # a field scrolled out of the window would be above the other elements in the browser
        if layout["isScrolled"] == False:
            self._fields = [field for field in self._fields if QtTool.is_field_reachable(widget, field)]

        # textRevision: last text received, the browser knows if the fields already contain what the visitor wrote
        layout |= {"textRevision": self._textRevision, "fields": [QtTool.describe_text_field(widget, field) for field in self._fields], "keptAreas": QtTool.get_kept_areas(widget)}

        if layout != self._sentLayout:
            self._sentLayout = layout
            success = WebTool.send_to_program(self._outputFile, WEB_TEXT_MARK + json.dumps({"layout": layout}).encode(BYTES_ENCODING))

        return success
