"""extra import"""
import os
import threading

"""core imports"""
from globalValues import BASIC_LOG_LEVEL
from globalValues import MAX_LOG_SIZE
from classes.mainClass import *
from classes.events.event import Event
from classes.events.errors.error import Error
from classes.storages.elementStorage import ElementStorage
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation manager"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functionality of the managers of the home (domiciles, devices...)"

class HomeAutomationManager(MainClass):
    """
        class contained all basic information/functionality of the managers of the home (domiciles, devices...)

            a manager keeps its elements in an ElementStorage, given to open: another storage (database...) does not change the managers
            each change gives an event, written in the log of the manager and given to on_event

            example:
                class MyManager(DomicileManager):
                    def on_event(self, event):
                        print(event.event)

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

                managerName: str
                logFilePath: str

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

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationManager)

                check methods:
                    check_managerName_conformity: method used for check the managerName attribute conformity (return: bool)
                    check_logFilePath_conformity: method used for check the logFilePath attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                opening methods:
                    open: method used for choose where the elements are kept (return: bool (False if the class is locked or if the storage is not ready))
                    is_available: method used for know if the elements can be read now (return: bool)

                event methods:
                    on_event: method called for each event and each error of the manager: written again for react to them (send them to the other programs...) (return: None)
                    get_event_classes: method used for get the classes of the events of the manager: a daughter adds its own events (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log: a daughter adds the name of its element (return: str)
                    emit_event: method used for write an event in the log, then give it to on_event (return: bool (False if on_event failed))
                    emit_manager_event: method used for create an event about the manager and emit it (return: bool)

                log methods:
                    write_log: method used for write a message in the log of the manager (return: bool (False if the manager has no log, or if the log can not be written))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(managerName, str):
                if self.check_attribute_type_conformity(logFilePath, str):
                    self._managerName = managerName
                    self._logFilePath = logFilePath
                    # values which only exist in the current program, never saved
                    self._elementStorage = None
                    self._managerLock = threading.RLock()
                    self._logLock = threading.RLock()
                else:
                    raise TypeError("logFilePath must be str")
            else:
                raise TypeError("managerName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def managerName(self):
        return self._managerName

    @managerName.setter
    def managerName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._managerName = value
                self.update_update_informations()
            else:
                raise TypeError("managerName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def logFilePath(self):
        return self._logFilePath

    @logFilePath.setter
    def logFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._logFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("logFilePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def managerIsOpen(self):
        return self._elementStorage is not None

    @managerIsOpen.setter
    def managerIsOpen(self, value):
        raise PermissionError("readOnly attribute, see open")

    ###methods###
    """check methods"""
    def check_managerName_conformity(self):
        """
            method used for check the managerName attribute conformity

                return:
                    bool
        """
        managerNameIsConform = False

        if self.check_attribute_type_conformity(self.managerName, str):
            managerNameIsConform = True

        return managerNameIsConform

    def check_logFilePath_conformity(self):
        """
            method used for check the logFilePath attribute conformity

                return:
                    bool
        """
        logFilePathIsConform = False

        if self.check_attribute_type_conformity(self.logFilePath, str):
            logFilePathIsConform = True

        return logFilePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_managerName_conformity() and self.check_logFilePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """opening methods"""
    def open(self, storage: ElementStorage):
        """
            method used for choose where the elements are kept

                return:
                    bool (False if the class is locked or if the storage is not ready)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(storage, ElementStorage):
            if storage.is_ready():
                self._elementStorage = storage
                success = True
                self.emit_manager_event("opened")
            else:
                self.emit_manager_event("failedOpen", "storage not ready")

        return success

    def is_available(self):
        """
            method used for know if the elements can be read now

                return:
                    bool
        """
        return self._elementStorage is not None and self._elementStorage.is_ready()

    """event methods"""
    def on_event(self, event: Event):
        """
            method called for each event and each error of the manager: written again for react to them (send them to the other programs...)

                return:
                    None
        """
        pass

    def get_event_classes(self):
        """
            method used for get the classes of the events of the manager: a daughter adds its own events
            (imported here and not at the beginning of the file: these events import the class HomeAutomationManager)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.homeAutomationManagerEvents.homeAutomationManagerOperationEvents.homeAutomationManagerOpened import HomeAutomationManagerOpened
        from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerOperationErrors.failedOpenHomeAutomationManager import FailedOpenHomeAutomationManager

        return {
            "opened": HomeAutomationManagerOpened,
            "failedOpen": FailedOpenHomeAutomationManager
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log: a daughter adds the name of its element

                return:
                    str
        """
        text = event.event

        if event.subEvent != "":
            text = f"{text}: {event.subEvent}"

        return text

    def emit_event(self, event: Event):
        """
            method used for write an event in the log, then give it to on_event
            (an error in the on_event of a mod never stops the manager: it is only written in the log)

                return:
                    bool (False if on_event failed)
        """
        success = False
        level = BASIC_LOG_LEVEL

        if self.check_attribute_type_conformity(event, Error):
            level = "ERROR"

        self.write_log(self.get_event_text(event), level)

        try:
            self.on_event(event)
            success = True
        except Exception as error:
            # the text of the error can contain a secret: only its name is given
            self.write_log(f"on_event failed: {type(error).__name__}", "ERROR")

        return success

    def emit_manager_event(self, operation: str, subEvent: str = ""):
        """
            method used for create an event about the manager and emit it
            (operation: key of get_event_classes, example: "opened")

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_instance(self)

        return self.emit_event(event)

    """log methods"""
    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the manager
            (the folder of the log is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the manager has no log, or if the log can not be written)
        """
        success = False

        if self.logFilePath != "":
            with self._logLock:
                sourceName = self.managerName

                if sourceName == "":
                    sourceName = self.className

                if LogFileTool.is_log_rotation_needed(self.logFilePath, MAX_LOG_SIZE):
                    LogFileTool.rotate_log_file(self.logFilePath)

                success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

                if success == False:
                    if FolderTool.create_folder(os.path.dirname(self.logFilePath), createParents=True):
                        success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

        return success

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
                for key in updateData.keys():
                    if key == "managerName":
                        self.managerName = updateData[key]
                        success = True

                    elif key == "logFilePath":
                        self.logFilePath = updateData[key]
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
                    'managerName': self.managerName,
                    'logFilePath': self.logFilePath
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
                    self.managerName = data['managerName']
                    self.logFilePath = data['logFilePath']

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
                managerName: {self.managerName}\n\
                logFilePath: {self.logFilePath}\n")
        else:
            return NOT_CONFORM_TEXT