"""extra import"""
import os
import threading
from datetime import datetime, timezone

"""core imports"""
from globalValues import MONITOR_INTERVAL
from globalValues import MONITOR_STOP_TIMEOUT
from globalValues import MONITOR_WAIT_INTERVAL
from globalValues import MAX_LOG_SIZE
from globalValues import BASIC_LOG_LEVEL
from classes.mainClass import *
from classes.events.event import Event
from classes.events.errors.error import Error
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.utils.files.logFiles.logFile import LogFile

"""basic values"""
BASIC_DESCRIPTION = "instance of monitor"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functionality of all monitor of the core"

class Monitor(MainClass):
    """
        class contained all basic information/functionality of all monitor of the core:
        a monitor checks something at regular intervals, in the background: the program which starts it continues during this time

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

                monitorName: str
                monitorInterval: int or float (in seconds)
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

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                monitor work informations (never saved: a monitor loaded from a dict is not started):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)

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
                    check_duration_conformity: method used for check if a value can be a duration in seconds, more than 0 (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Monitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Monitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Monitor)

                check methods:
                    check_monitorName_conformity: method used for check the conformity of the monitorName attribute (return: bool)
                    check_monitorInterval_conformity: method used for check the conformity of the monitorInterval attribute (return: bool)
                    check_logFilePath_conformity: method used for check the conformity of the logFilePath attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                monitor manipulation methods:
                    start: method used for start the monitor in the background (return: bool (False if it is already started))
                    stop: method used for stop the monitor, after the check in progress (return: bool (True if the monitor is stopped))
                    wait: method used for wait for the end of the monitor (return: bool (True if the monitor is stopped))
                    run_checks: method executed in the background, it does the checks until the stop (return: None)
                    check: method used for do one check immediately, used also in the background (return: bool (True if all is good))

                methods written again by the daughters and the mods:
                    execute_check: work of the monitor, called at each check (return: bool (True if all is good))
                    on_event: method called for each event of the monitor (return: None)
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)

                event methods:
                    emit_event: method used for write an event in the log, then give it to on_event (return: bool (False if on_event failed))
                    emit_monitor_event: method used for create an event about the monitor and emit it (return: bool)

                log methods:
                    write_log: method used for write a message in the log of the monitor (return: bool)
                    get_log_file: method used for get the log of the monitor (return: LogFile (None if the monitor has no log))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked monitor can not be started, stopped or modified, but if it is started its checks continue)
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "Monitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Monitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(monitorName, str):
                if self.check_duration_conformity(monitorInterval):
                    if self.check_attribute_type_conformity(logFilePath, str):
                        self._monitorName = monitorName
                        self._monitorInterval = float(monitorInterval)
                        self._logFilePath = logFilePath

                        # work of the monitor: never saved
                        self._monitorCheckCount = 0
                        self._monitorLastCheckDatetime = None

                        # thread: second work done by the program at the same time as the first one
                        self._monitorThread = None

                        # request read by the thread between two checks: it ends when the request is set
                        self._stopRequest = threading.Event()

                        # lock: the thread and the rest of the program never modify the monitor at the same time
                        self._monitorLock = threading.RLock()
                    else:
                        raise TypeError("logFilePath must be str")
                else:
                    raise TypeError("monitorInterval must be a number of seconds, more than 0")
            else:
                raise TypeError("monitorName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_duration_conformity(duration):
        """
            method used for check if a value can be a duration in seconds, more than 0
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        durationIsConform = False

        if MainClass.check_attribute_type_conformity(duration, (int, float)) and MainClass.check_attribute_type_conformity(duration, bool) == False:
            # TIMEOUT_MAX: longest duration that a thread can wait
            if 0 < duration <= threading.TIMEOUT_MAX:
                durationIsConform = True

        return durationIsConform

    ###Properties###
    @property
    def monitorName(self):
        return self._monitorName

    @monitorName.setter
    def monitorName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._monitorName = value
                self.update_update_informations()
            else:
                raise TypeError("monitorName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def monitorInterval(self):
        return self._monitorInterval

    @monitorInterval.setter
    def monitorInterval(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._monitorInterval = float(value)
                self.update_update_informations()
            else:
                raise TypeError("monitorInterval must be a number of seconds, more than 0")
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
    def monitorIsRunning(self):
        isRunning = False

        if self._monitorThread is not None and self._monitorThread.is_alive():
            isRunning = True

        return isRunning

    @monitorIsRunning.setter
    def monitorIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorCheckCount(self):
        return self._monitorCheckCount

    @monitorCheckCount.setter
    def monitorCheckCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorLastCheckDatetime(self):
        return self._monitorLastCheckDatetime

    @monitorLastCheckDatetime.setter
    def monitorLastCheckDatetime(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_monitorName_conformity(self):
        """
            method used for check the monitorName attribute conformity

                return:
                    bool
        """
        monitorNameIsConform = False

        if self.check_attribute_type_conformity(self.monitorName, str):
            monitorNameIsConform = True

        return monitorNameIsConform

    def check_monitorInterval_conformity(self):
        """
            method used for check the monitorInterval attribute conformity

                return:
                    bool
        """
        monitorIntervalIsConform = False

        if self.check_attribute_type_conformity(self.monitorInterval, float) and self.check_duration_conformity(self.monitorInterval):
            monitorIntervalIsConform = True

        return monitorIntervalIsConform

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
            if self.check_monitorName_conformity() and self.check_monitorInterval_conformity() and self.check_logFilePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """monitor manipulation methods"""
    def start(self):
        """
            method used for start the monitor in the background: the first check is done immediately
            (the monitor ends with the program: use wait at the end of a program which only has its monitor to do)

                return:
                    bool (False if the monitor is locked, already started, or if the computer refuses to start it)
        """
        success = False

        # the first check waits for the end of the method: "started" is always the first event
        with self._monitorLock:
            if self.readOnly == False and self.monitorIsRunning == False:
                try:
                    # a new request for each start: the old one asked the end
                    self._stopRequest = threading.Event()

                    # daemon: the program can end without waiting for the monitor
                    monitorThread = threading.Thread(target=self.run_checks, args=(self._stopRequest,), daemon=True)
                    monitorThread.start()
                    self._monitorThread = monitorThread
                    success = True
                except Exception as error:
                    self.emit_monitor_event("failedStart", type(error).__name__)

                if success:
                    self.emit_monitor_event("started")

        return success

    def stop(self, timeout: float = MONITOR_STOP_TIMEOUT):
        """
            method used for stop the monitor: the check in progress is finished before
            (timeout: maximum duration in seconds given to the check in progress)

                return:
                    bool (True if the monitor is stopped, False if it is locked, not started, or if the check in progress is too long)
        """
        success = False

        if self.readOnly == False and self.monitorIsRunning and self.check_duration_conformity(timeout):
            monitorThread = self._monitorThread
            self._stopRequest.set()

            # called by on_event during a check: the monitor can not wait for its own end, it ends just after this check
            if monitorThread is threading.current_thread():
                success = True
            else:
                monitorThread.join(timeout)
                success = monitorThread.is_alive() == False

            if success:
                self.emit_monitor_event("stopped")
            else:
                # the request stays: the monitor ends after its check
                self.emit_monitor_event("failedStop")

        return success

    def wait(self, timeout: float = None):
        """
            method used for wait for the end of the monitor: the program does nothing else during this time
            (timeout: maximum duration in seconds, None for wait without limit)

                return:
                    bool (True if the monitor is stopped)
        """
        if timeout is None or self.check_duration_conformity(timeout):
            limit = None

            # monotonic: clock which never goes back, even if the hour of the computer is changed
            if timeout is not None:
                limit = time.monotonic() + timeout

            while (self.monitorIsRunning and self._monitorThread is not threading.current_thread()
                   and (limit is None or time.monotonic() < limit)):
                duration = MONITOR_WAIT_INTERVAL

                if limit is not None:
                    duration = max(0, min(duration, limit - time.monotonic()))

                self._monitorThread.join(duration)

        return self.monitorIsRunning == False

    def run_checks(self, stopRequest: threading.Event):
        """
            method executed in the background by start: it does the checks until the stop
            (an error never stops the monitor: check gives it to on_event and the next check is done)

                return:
                    None
        """
        while stopRequest.is_set() == False:
            self.check()

            # the wait ends immediately if the stop is asked
            stopRequest.wait(self.monitorInterval)

    def check(self):
        """
            method used for do one check immediately, the monitor does not need to be started

                return:
                    bool (True if all is good)
        """
        success = False

        with self._monitorLock:
            self._monitorCheckCount += 1
            self._monitorLastCheckDatetime = datetime.now(timezone.utc)

            try:
                success = self.execute_check()
            except Exception as error:
                # the text of the error can contain a secret: only its name is given
                self.emit_monitor_event("failedCheck", type(error).__name__)

        return success

    """methods written again by the daughters and the mods"""
    def execute_check(self):
        """
            work of the monitor, called at each check: written again by each monitor

                return:
                    bool (True if all is good)
        """
        return True

    def on_event(self, event: Event):
        """
            method called for each event and each error of the monitor: written again for react to them (send an alert, warn another program...)
            (it is called during the check: a long work delays the next checks)

                example:
                    class MyMonitor(ProcessMonitor):
                        def on_event(self, event):
                            if isinstance(event, ProcessCrashed):
                                print(event.targetProcessName)

                return:
                    None
        """
        pass

    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor: written again by a monitor which has its own events
            (imported here and not at the beginning of the file: these events import the class Monitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.monitorOperationEvents.monitorStarted import MonitorStarted
        from classes.events.monitorEvents.monitorOperationEvents.monitorStopped import MonitorStopped
        from classes.events.errors.monitorErrors.monitorOperationErrors.failedStartMonitor import FailedStartMonitor
        from classes.events.errors.monitorErrors.monitorOperationErrors.failedStopMonitor import FailedStopMonitor
        from classes.events.errors.monitorErrors.monitorOperationErrors.failedExecuteMonitorCheck import FailedExecuteMonitorCheck

        return {
            "started": MonitorStarted,
            "stopped": MonitorStopped,
            "failedStart": FailedStartMonitor,
            "failedStop": FailedStopMonitor,
            "failedCheck": FailedExecuteMonitorCheck
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log

                return:
                    str
        """
        text = event.event

        if event.subEvent != "":
            text = f"{text}: {event.subEvent}"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = BASIC_LOG_LEVEL

        if self.check_attribute_type_conformity(event, Error):
            level = "ERROR"

        return level

    """event methods"""
    def emit_event(self, event: Event):
        """
            method used for write an event in the log, then give it to on_event
            (an error in the on_event of a mod never stops the monitor: it is only written in the log)

                return:
                    bool (False if on_event failed)
        """
        success = False
        self.write_log(self.get_event_text(event), self.get_event_log_level(event))

        try:
            self.on_event(event)
            success = True
        except Exception as error:
            self.write_log(f"on_event failed: {type(error).__name__}", "ERROR")

        return success

    def emit_monitor_event(self, operation: str, subEvent: str = ""):
        """
            method used for create an event about the monitor and emit it
            (operation: key of get_event_classes, example: "started")

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_monitor(self)

        return self.emit_event(event)

    """log methods"""
    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the monitor
            (the folder of the log is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the monitor has no log, or if the log can not be written)
        """
        success = False

        if self.logFilePath != "":
            with self._monitorLock:
                sourceName = self.monitorName

                if sourceName == "":
                    sourceName = self.className

                if LogFileTool.is_log_rotation_needed(self.logFilePath, MAX_LOG_SIZE):
                    LogFileTool.rotate_log_file(self.logFilePath)

                success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

                if success == False:
                    if FolderTool.create_folder(os.path.dirname(self.logFilePath), createParents=True):
                        success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

        return success

    def get_log_file(self):
        """
            method used for get the log of the monitor, with its informations

                return:
                    LogFile (None if the monitor has no log)
        """
        logFile = None

        if self.logFilePath != "":
            logFile = LogFile(filePath=self.logFilePath)

        return logFile

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used from the next check, without stopping the monitor)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "monitorName":
                        self.monitorName = updateData[key]
                        success = True

                    elif key == "monitorInterval":
                        self.monitorInterval = updateData[key]
                        success = True

                    elif key == "logFilePath":
                        self.logFilePath = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the work of the monitor is not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'monitorName': self.monitorName,
                    'monitorInterval': self.monitorInterval,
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
                    self.monitorName = data['monitorName']
                    self.monitorInterval = data['monitorInterval']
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
                monitorName: {self.monitorName}\n\
                monitorInterval: {self.monitorInterval}\n\
                logFilePath: {self.logFilePath}\n\
                monitorIsRunning: {self.monitorIsRunning}\n\
                monitorCheckCount: {self.monitorCheckCount}\n")
        else:
            return NOT_CONFORM_TEXT
