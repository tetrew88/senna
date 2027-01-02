"""extra import"""
import json
import threading

"""core imports"""
from globalValues import BYTES_ENCODING
from globalValues import MAX_WIDGET_MESSAGE_SIZE
from globalValues import WIDGET_STOP_TIMEOUT
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of widget link"
BASIC_CLASS_DESCRIPTION = "class mother of the two ends of the link between an application and the home page"

class WidgetLink(MainClass):
    """
        class mother of the two ends of the link between an application and the home page:

            the application stays in its own program: WidgetServer is in the application, WidgetClient is in the home page
                application -> home page: description of the widget (to_dict of its container), at each change
                home page -> application: name of the touched element, and its new value

            the link never leaves the computer (address 127.0.0.1), and its key is new at each start of the application
            the address and the key are in the data folder of the application, see APPLICATION_WIDGET_FILE_NAME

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

                widget link informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WidgetLink)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WidgetLink)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WidgetLink)

                check methods:
                    check_applicationDirectory_conformity: method used for check the applicationDirectory attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                window methods:
                    check_window_state_conformity: method used for check what an application says of its window (return: bool)

                message methods:
                    send_message: method used for send a message to the other program (return: None (OSError if the other program is ended))
                    receive_message: method used for read a message of the other program (return: dict (OSError or EOFError if the other program is ended, ValueError if the message is not conform))

                thread methods:
                    start: method used for start the link in the background (return: bool (False if the class is locked or already started))
                    is_started: method used for know if the link works in the background (return: bool)
                    stop: method used for stop the link (return: bool (True if the link is stopped, False if it was not started or if it does not answer))
                    wake: method called by stop, for interrupt a long wait (return: None)
                    run: work of the link, in its thread, until the request to stop (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # thread of the link, never saved
    _thread = None
    _stopRequest = None

    def __init__(self, applicationDirectory: str = "", id: int = 0, readOnly: bool = True, classType: str = "WidgetLink", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WidgetLink", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(applicationDirectory, str):
                self._applicationDirectory = applicationDirectory
            else:
                raise TypeError("applicationDirectory must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def applicationDirectory(self):
        return self._applicationDirectory

    @applicationDirectory.setter
    def applicationDirectory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._applicationDirectory = value
                self.update_update_informations()
            else:
                raise TypeError("applicationDirectory must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_applicationDirectory_conformity(self):
        """
            method used for check the applicationDirectory attribute conformity

                return:
                    bool
        """
        applicationDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.applicationDirectory, str):
            applicationDirectoryIsConform = True

        return applicationDirectoryIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_applicationDirectory_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """window methods"""
    def check_window_state_conformity(self, windowState: dict):
        """
            method used for check what an application says of its window: {"title": str, "isVisible": bool, "picture": str}

                return:
                    bool
        """
        return (self.check_attribute_type_conformity(windowState, dict) and self.check_attribute_type_conformity(windowState.get("title"), str) and
                self.check_attribute_type_conformity(windowState.get("isVisible"), bool) and self.check_attribute_type_conformity(windowState.get("picture"), str))

    """message methods"""
    def send_message(self, connection, message: dict):
        """
            method used for send a message to the other program

                return:
                    None (OSError if the other program is ended)
        """
        # json, never pickle: a received pickle could execute code
        connection.send_bytes(json.dumps(message).encode(BYTES_ENCODING))

    def receive_message(self, connection):
        """
            method used for read a message of the other program

                return:
                    dict (OSError or EOFError if the other program is ended, ValueError if the message is not conform)
        """
        try:
            message = json.loads(connection.recv_bytes(MAX_WIDGET_MESSAGE_SIZE).decode(BYTES_ENCODING))
        except RecursionError:
            raise ValueError("a message must not contain too many values one in the other")

        if self.check_attribute_type_conformity(message, dict) == False:
            raise ValueError("a message must be a dict")

        return message

    """thread methods"""
    def start(self):
        """
            method used for start the link in the background

                return:
                    bool (False if the class is locked or already started)
        """
        success = False

        if self.readOnly == False and self.is_started() == False:
            self._stopRequest = threading.Event()

            # daemon: the program can end without waiting for the link
            self._thread = threading.Thread(target=self.run, args=(self._stopRequest,), daemon=True)
            self._thread.start()
            success = True

        return success

    def is_started(self):
        """
            method used for know if the link works in the background

                return:
                    bool
        """
        return self._thread is not None and self._thread.is_alive()

    def stop(self, timeout: float = WIDGET_STOP_TIMEOUT):
        """
            method used for stop the link
            (timeout: maximum duration in seconds given to the message in progress)

                return:
                    bool (True if the link is stopped, False if it was not started or if it does not answer)
        """
        success = False

        if self.is_started():
            self._stopRequest.set()
            self.wake()
            self._thread.join(timeout)
            success = self.is_started() == False

        return success

    """methods written again by the daughters"""
    def wake(self):
        """
            method called by stop, for interrupt a long wait

                return:
                    None
        """
        pass

    def run(self, stopRequest: threading.Event):
        """
            work of the link, in its thread, until the request to stop

                return:
                    None
        """
        pass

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
                for key in ["applicationDirectory"]:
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
                    'applicationDirectory': self.applicationDirectory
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
                    self.applicationDirectory = data['applicationDirectory']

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
                applicationDirectory: {self.applicationDirectory}\n")
        else:
            return NOT_CONFORM_TEXT
