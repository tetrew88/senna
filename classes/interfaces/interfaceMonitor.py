"""core imports"""
from globalValues import INTERFACE_MONITOR_INTERVAL
from globalValues import INTERFACE_PROCESS_NAME
from globalValues import SPARE_INTERFACE_PROCESS_NAME
from classes.monitors.processMonitor import *

"""basic values"""
BASIC_DESCRIPTION = "instance of interface monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the program of an interface, and opens the spare one after too many crashes"

class InterfaceMonitor(ProcessMonitor):
    """
        class which watches the program of an interface, and opens the spare one after too many crashes:

            it is created and used by Interface: a system does not use it directly

            - the interface has its own program: if it crashes, the system continues, and the interface is opened again
            - after too many crashes, the spare interface (the one of senna) takes its place
            - an interface closed by the user stays closed until the next enable

            heritage:
                MainClass
                Monitor
                ProcessMonitor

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

                maxProcessRestarts: int
                processRestartPeriod: int or float (in seconds)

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

                interface monitor informations:
                    maxProcessRestarts: number of restarts accepted during the period, the program is given up after (int (0: never start again))
                    processRestartPeriod: duration of the period, in seconds (float)

                monitor work informations (never saved: a monitor loaded from a dict is not started and watches no program):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorProcessCount: number of watched programs (int) (readonly)
                    monitorRunningProcessCount: number of watched programs in progress at the last check (int) (readonly)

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

            states of a watched program (see get_process_state):
                PROCESS_WAITING: it will be started, or found again, at the next check
                PROCESS_RUNNING: it is in progress
                PROCESS_CRASHED: it ended with an error and its restart failed, the next check tries again
                PROCESS_STOPPED: it ended normally, or it was stopped with the monitor: it is not started again
                PROCESS_ABANDONED: it crashed too many times: it is not started again

            (a program stopped or given up is watched again if it is started with start_process or restart_process)
            (the watched programs continue when the monitor stops: the next monitor finds them again with their command)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: InterfaceMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: InterfaceMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: InterfaceMonitor)

                interface methods:
                    set_interface: method used by an interface for receive the events of its program, see receive_process_event of Interface (return: None)
                    set_spare_process: method used for choose the program opened after too many crashes of the interface (return: bool (False if the value is not a process, None: nothing is opened))
                    get_interface_process_name: method used for get the name of the program watched now: the interface, or the spare one (return: str (None if nothing is watched))
                    forget_processes: method used for stop watching the interface and the spare one (return: None)

                watch methods:
                    launch_process: method used for start a program which is not in progress: after too many crashes of the interface, the spare one is opened (return: bool (True if a program is in progress))

                event methods:
                    on_event: method called for each event of the monitor: the interface creates its own events from them (return: None)
    """

    # interface which receives the events, and program which takes its place after too many crashes, never saved
    _interface = None
    _spareProcess = None

    def __init__(self, maxProcessRestarts: int = MAX_PROCESS_RESTARTS, processRestartPeriod: float = PROCESS_RESTART_PERIOD, monitorName: str = "", monitorInterval: float = INTERFACE_MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "InterfaceMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "InterfaceMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            ProcessMonitor.__init__(self,
                                    maxProcessRestarts=maxProcessRestarts,
                                    processRestartPeriod=processRestartPeriod,
                                    monitorName=monitorName,
                                    monitorInterval=monitorInterval,
                                    logFilePath=logFilePath,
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
    """interface methods"""
    def set_interface(self, interface):
        """
            method used by an interface for receive the events of its program, see receive_process_event of Interface

                return:
                    None
        """
        self._interface = interface

    def set_spare_process(self, process):
        """
            method used for choose the program opened after too many crashes of the interface

                return:
                    bool (False if the value is not a process, None: nothing is opened)
        """
        success = False

        if process is None or self.check_attribute_type_conformity(process, Process):
            self._spareProcess = process
            success = True

        return success

    def get_interface_process_name(self):
        """
            method used for get the name of the program watched now: the interface, or the spare one

                return:
                    str (None if nothing is watched)
        """
        foundName = None

        for name in [INTERFACE_PROCESS_NAME, SPARE_INTERFACE_PROCESS_NAME]:
            if name in self.get_process_names():
                foundName = name

        return foundName

    def forget_processes(self):
        """
            method used for stop watching the interface and the spare one

                return:
                    None
        """
        for name in [INTERFACE_PROCESS_NAME, SPARE_INTERFACE_PROCESS_NAME]:
            if name in self.get_process_names():
                self.remove_process(name)

    """watch methods"""
    def launch_process(self, name: str):
        """
            method used for start a program which is not in progress: after too many crashes of the interface, the spare one is opened

                return:
                    bool (True if a program is in progress)
        """
        success = ProcessMonitor.launch_process(self, name)

        if success == False and name == INTERFACE_PROCESS_NAME and self.get_process_state(name) == PROCESS_ABANDONED and self._spareProcess is not None:
            if self.add_process(SPARE_INTERFACE_PROCESS_NAME, self._spareProcess):
                success = self.start_process(SPARE_INTERFACE_PROCESS_NAME)

        return success

    """event methods"""
    def on_event(self, event: Event):
        """
            method called for each event of the monitor: the interface creates its own events from them

                return:
                    None
        """
        if self._interface is not None and self.check_attribute_type_conformity(event, ProcessEvent):
            self._interface.receive_process_event(event, self.get_interface_process_name())
        elif self._interface is not None and self.check_attribute_type_conformity(event, ProcessRestartLimitReached):
            self._interface.receive_process_event(event, self.get_interface_process_name())
