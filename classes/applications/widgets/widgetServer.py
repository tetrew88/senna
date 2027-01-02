"""extra import"""
import os
import secrets
import socket
import threading
from multiprocessing import AuthenticationError
from multiprocessing.connection import Listener

"""core imports"""
from globalValues import APPLICATION_WIDGET_FILE_NAME
from globalValues import MAX_WIDGET_HOMES
from globalValues import WIDGET_ADDRESS
from globalValues import WIDGET_FILE_PERMISSIONS
from globalValues import WIDGET_KEY_SIZE
from globalValues import WIDGET_REFRESH_INTERVAL
from globalValues import WINDOW_ACTIONS
from classes.graphics.elements.containers.graphicContainer import GraphicContainer
from classes.graphics.elements.inputs.graphicInput import GraphicInput
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.qtTools.qtTool import QtTool
from classes.applications.widgets.widgetLink import *

"""basic values"""
BASIC_DESCRIPTION = "instance of widget server"
BASIC_CLASS_DESCRIPTION = "end of the link which is in the program of the application"

class WidgetServer(WidgetLink):
    """
        end of the link which is in the program of the application: it gives the widget to the home page:

            the application does not use it directly: senna creates it if create_widget gives a container, see Application

            heritage:
                MainClass
                WidgetLink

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

                applicationDirectory: str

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

                widget server informations:
                    applicationDirectory: folder of the application (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WidgetServer)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WidgetServer)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WidgetServer)

                widget methods:
                    set_widget: method used for choose the container given to the home page (return: bool (False if the class is locked or if the value is not a container))
                    set_change_method: method used for choose the method which receives the changes of the user: the element, and its new value (return: bool (False if the value is not a method))
                    find_element: method used for find the element touched by the user (return: GraphicInput (None if the element does not exist anymore))
                    receive_change: method used for give a change of the user to the element of the application (return: bool (False if the element is unknown or if the user can not touch it))

                window methods:
                    set_window_method: method used for choose the method which receives what the home page asks for the window: show, close or picture (return: bool (False if the value is not a method))
                    set_window_state: method used for give to the home pages what they show of the window (return: bool (False if the value is not conform))
                    receive_window_action: method used for give to the application what the home page asks for its window (return: bool (False if the action is unknown, or if the application does not share its window))

                link methods:
                    create_listener: method used for wait the home page on a free port of the computer, and write the address in the data folder (return: Listener (OSError if the computer refuses, or if the file can not be written))
                    wake: method called by stop: the thread waits the home page, a short visit wakes it (return: None)
                    run: work of the server: it accepts the home pages (the one of the screen, and those of the visitors), each one has its own thread (return: None)
                    serve_home: work of the thread of a home page, until one of the two programs ends (return: None)
                    refuse_start: method called when the link can not be created: the errorMethod of QtTool receives the error, the application continues without widget (return: None)
                    serve: method used for give the widget to a home page and receive its changes, until one of the two programs ends (return: None (OSError or EOFError at the end of the home page))
                    get_state: method used for know quickly if an element changed, or one of those that it contains (return: list)
    """

    # widget given to the home page, address of the link, never saved
    _widget = None
    _changeMethod = None
    _windowMethod = None
    _windowState = {}
    _address = None
    _threads = ()

    def __init__(self, applicationDirectory: str = "", id: int = 0, readOnly: bool = True, classType: str = "WidgetServer", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WidgetServer", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            WidgetLink.__init__(self,
                                applicationDirectory=applicationDirectory,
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

    ###methods###
    """widget methods"""
    def set_widget(self, widget: GraphicContainer):
        """
            method used for choose the container given to the home page

                return:
                    bool (False if the class is locked or if the value is not a container)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(widget, GraphicContainer):
            self._widget = widget
            success = True

        return success

    def set_change_method(self, changeMethod):
        """
            method used for choose the method which receives the changes of the user: the element, and its new value
            (without method, the server gives directly the value to the element)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if changeMethod is None or callable(changeMethod):
            self._changeMethod = changeMethod
            success = True

        return success

    def find_element(self, path: list):
        """
            method used for find the element touched by the user
            (path: names of the containers, then name of the element)

                return:
                    GraphicInput (None if the element does not exist anymore)
        """
        element = self._widget

        for name in path:
            # a list or a dict received in place of a name can not be searched
            if isinstance(element, GraphicContainer) and self.check_attribute_type_conformity(name, str):
                element = element.get_elements().get(name)
            else:
                element = None

        if isinstance(element, GraphicInput) == False:
            element = None

        return element

    def receive_change(self, message: dict):
        """
            method used for give a change of the user to the element of the application

                return:
                    bool (False if the element is unknown or if the user can not touch it)
        """
        success = False
        path = message.get("path")

        if self.check_attribute_type_conformity(path, list) and "value" in message:
            element = self.find_element(path)

            if element is not None and element.elementIsVisible and element.elementIsEnabled:
                if self._changeMethod is None:
                    success = element.receive_change(message["value"])
                else:
                    success = QtTool.execute_method(self._changeMethod, element, message["value"])

        return success

    """window methods"""
    def set_window_method(self, windowMethod):
        """
            method used for choose the method which receives what the home page asks for the window: one of WINDOW_ACTIONS

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if windowMethod is None or callable(windowMethod):
            self._windowMethod = windowMethod
            success = True

        return success

    def set_window_state(self, windowState: dict):
        """
            method used for give to the home pages what they show of the window
            (windowState: {"title": str, "isVisible": bool, "picture": str (jpg in base64, "" without picture)}, a new dict for each change)

                return:
                    bool (False if the value is not conform)
        """
        success = False

        if self.check_window_state_conformity(windowState):
            self._windowState = windowState
            success = True

        return success

    def receive_window_action(self, action: str):
        """
            method used for give to the application what the home page asks for its window

                return:
                    bool (False if the action is unknown, or if the application does not share its window)
        """
        success = False

        if self._windowMethod is not None and self.check_attribute_type_conformity(action, str) and action in WINDOW_ACTIONS:
            success = QtTool.execute_method(self._windowMethod, action)

        return success

    """link methods"""
    def create_listener(self):
        """
            method used for wait the home page on a free port of the computer, and write the address in the data folder

                return:
                    Listener (OSError if the computer refuses, or if the file can not be written)
        """
        key = secrets.token_hex(WIDGET_KEY_SIZE)
        # 0: the computer chooses a free port
        listener = Listener((WIDGET_ADDRESS, 0), authkey=key.encode(BYTES_ENCODING))
        self._address = listener.address
        path = ApplicationTool.get_application_file_path(self.applicationDirectory, APPLICATION_WIDGET_FILE_NAME)

        if JsonFileTool.write_json_file(path, {"port": listener.address[1], "key": key}) == False:
            listener.close()
            raise OSError("the file of the widget can not be written")

        # the other users of the computer must not read the key
        os.chmod(path, WIDGET_FILE_PERMISSIONS)

        return listener

    def wake(self):
        """
            method called by stop: the thread waits the home page, a short visit wakes it

                return:
                    None
        """
        if self._address is not None:
            try:
                # without waiting an answer: the port can already belong to another program, which would never answer
                socket.create_connection(tuple(self._address), WIDGET_STOP_TIMEOUT).close()
            except OSError:
                # the thread is already ended
                pass

    def run(self, stopRequest: threading.Event):
        """
            work of the server: it accepts the home pages (the one of the screen, and those of the visitors), each one has its own thread

                return:
                    None
        """
        listener = None

        try:
            listener = self.create_listener()

            while stopRequest.is_set() == False:
                try:
                    connection = listener.accept()
                    self._threads = [thread for thread in self._threads if thread.is_alive()]

                    if stopRequest.is_set() or len(self._threads) >= MAX_WIDGET_HOMES:
                        connection.close()
                    else:
                        # daemon: the program can end without waiting for the home page
                        thread = threading.Thread(target=self.serve_home, args=(connection, stopRequest), daemon=True)
                        self._threads.append(thread)
                        thread.start()
                except (OSError, EOFError, ValueError, AuthenticationError):
                    # another program tried to enter: the next one is waited, never too fast
                    stopRequest.wait(WIDGET_REFRESH_INTERVAL)
        except OSError as error:
            QtTool.execute_method(self.refuse_start, error)
        finally:
            if listener is not None:
                listener.close()
                FileTool.delete_file(ApplicationTool.get_application_file_path(self.applicationDirectory, APPLICATION_WIDGET_FILE_NAME))

    def serve_home(self, connection, stopRequest: threading.Event):
        """
            work of the thread of a home page, until one of the two programs ends

                return:
                    None
        """
        try:
            with connection:
                self.serve(connection, stopRequest)
        except (OSError, EOFError, ValueError):
            # the home page is closed, or its message is not conform
            pass

    def refuse_start(self, error: OSError):
        """
            method called when the link can not be created: the errorMethod of QtTool receives the error, the application continues without widget

                return:
                    None
        """
        raise error

    def serve(self, connection, stopRequest: threading.Event):
        """
            method used for give the widget and the window to a home page and receive its changes, until one of the two programs ends

                return:
                    None (OSError or EOFError at the end of the home page)
        """
        sentDescription = {}
        sentState = None
        sentWindowState = {}

        while stopRequest.is_set() == False:
            if connection.poll(WIDGET_REFRESH_INTERVAL):
                message = self.receive_message(connection)
                self.receive_change(message)
                self.receive_window_action(message.get("window"))

            # kept here: the application can change it during the sending
            windowState = self._windowState

            if windowState != sentWindowState:
                self.send_message(connection, {"window": windowState})
                sentWindowState = windowState

            # an application can share its window without having a widget
            state = self.get_state(self._widget) if self._widget is not None else None

            # created again only if an element changed: the wait costs nothing to a small computer
            if state != sentState:
                sentState = state
                description = self._widget.to_dict()

                # not sent if the widget is not conform, or if it did not really change
                if description not in ({}, sentDescription):
                    self.send_message(connection, {"description": description})
                    sentDescription = description

    def get_state(self, element):
        """
            method used for know quickly if an element changed, or one of those that it contains

                return:
                    list
        """
        state = [id(element), element.instanceVersion]

        if isinstance(element, GraphicContainer):
            for child in element.get_elements().values():
                state += self.get_state(child)

        return state
