"""extra import"""
import queue
from multiprocessing import AuthenticationError
from multiprocessing.connection import Client

"""core imports"""
from globalValues import APPLICATION_WIDGET_FILE_NAME
from globalValues import WIDGET_ADDRESS
from globalValues import WIDGET_CHANGE_INTERVAL
from globalValues import WIDGET_CONNECTION_INTERVAL
from globalValues import WINDOW_ACTIONS
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.applications.widgets.widgetLink import *

"""basic values"""
BASIC_DESCRIPTION = "instance of widget client"
BASIC_CLASS_DESCRIPTION = "end of the link which is in the home page"

class WidgetClient(WidgetLink):
    """
        end of the link which is in the home page: it receives the widget of an application:

            example of use:
                client = WidgetClient(applicationDirectory="applications/music", readOnly=False)
                client.start()
                client.get_description()                   {} as long as the application is stopped, or if it has no widget
                client.send_change(["volume"], 50)         the user moved the element "volume"

            if the application stops then starts again, the client finds it again by itself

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

                widget client informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WidgetClient)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WidgetClient)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WidgetClient)

                widget methods:
                    get_description: method used for get the last description of the widget given by the application (return: dict ({} if the application is stopped, or if it has no widget))
                    send_change: method used for ask to give a value to an element of the application (return: bool (False if the application is not connected))

                window methods:
                    get_window_state: method used for get what the application says of its window (return: dict ({} if the application is stopped, or if it does not share a window))
                    send_window_action: method used for ask to the application to show its window, to close it, or to give its picture (return: bool (False if the application does not share a window, or if the action is unknown))

                link methods:
                    read_address: method used for read the address and the key written by the application (return: dict ({} if the application is stopped, or if it has no widget))
                    run: work of the client: it searches the application, then receives its widget (return: None)
                    follow: method used for receive the descriptions and send the changes, until one of the two programs ends (return: None (OSError or EOFError at the end of the application))
    """

    # last description of the widget, and changes to send, never saved
    _widgetDescription = {}
    _windowState = {}
    _changes = None

    def __init__(self, applicationDirectory: str = "", id: int = 0, readOnly: bool = True, classType: str = "WidgetClient", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WidgetClient", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    def get_description(self):
        """
            method used for get the last description of the widget given by the application

                return:
                    dict ({} if the application is stopped, or if it has no widget)
        """
        return self._widgetDescription

    def send_change(self, path: list, value):
        """
            method used for ask to give a value to an element of the application
            (path: names of the containers, then name of the element)

                return:
                    bool (False if the application is not connected)
        """
        success = False

        if self._widgetDescription != {}:
            # sent by the thread: the window never waits the application
            self._changes.put({"path": path, "value": value})
            success = True

        return success

    """window methods"""
    def get_window_state(self):
        """
            method used for get what the application says of its window: {"title": str, "isVisible": bool, "picture": str (jpg in base64, "" without picture)}

                return:
                    dict ({} if the application is stopped, or if it does not share a window)
        """
        return self._windowState

    def send_window_action(self, action: str):
        """
            method used for ask to the application to show its window, to close it, or to give its picture (action: see WINDOW_ACTIONS)

                return:
                    bool (False if the application does not share a window, or if the action is unknown)
        """
        success = False

        if self._windowState != {} and action in WINDOW_ACTIONS:
            # sent by the thread: the window of this program never waits the application
            self._changes.put({"window": action})
            success = True

        return success

    """link methods"""
    def read_address(self):
        """
            method used for read the address and the key written by the application

                return:
                    dict ({} if the application is stopped, or if it has no widget)
        """
        path = ApplicationTool.get_application_file_path(self.applicationDirectory, APPLICATION_WIDGET_FILE_NAME)
        data = JsonFileTool.read_json_file(path, defaultValue={})
        address = {}

        if self.check_attribute_type_conformity(data, dict) and self.check_attribute_type_conformity(data.get("port"), int) and self.check_attribute_type_conformity(data.get("key"), str):
            address = data

        return address

    def run(self, stopRequest: threading.Event):
        """
            work of the client: it searches the application, then receives its widget

                return:
                    None
        """
        while stopRequest.is_set() == False:
            address = self.read_address()

            if address != {}:
                try:
                    with Client((WIDGET_ADDRESS, address["port"]), authkey=address["key"].encode(BYTES_ENCODING)) as connection:
                        self.follow(connection, stopRequest)
                except (OSError, EOFError, ValueError, OverflowError, AuthenticationError):
                    # the application is ended, or its file is an old one: tried again later
                    pass

                self._widgetDescription = {}
                self._windowState = {}

            stopRequest.wait(WIDGET_CONNECTION_INTERVAL)

    def follow(self, connection, stopRequest: threading.Event):
        """
            method used for receive the descriptions and send the changes, until one of the two programs ends

                return:
                    None (OSError or EOFError at the end of the application)
        """
        self._changes = queue.Queue()

        while stopRequest.is_set() == False:
            if connection.poll(WIDGET_CHANGE_INTERVAL):
                message = self.receive_message(connection)
                description = message.get("description")

                if self.check_attribute_type_conformity(description, dict):
                    self._widgetDescription = description

                if self.check_window_state_conformity(message.get("window")):
                    self._windowState = message["window"]

            while self._changes.empty() == False:
                self.send_message(connection, self._changes.get())
