"""core imports"""
from globalValues import MAX_PROCESS_RESTARTS
from globalValues import PROCESS_RESTART_PERIOD
from globalValues import PROCESS_STOP_TIMEOUT
from globalValues import UNKNOWN_PROCESS_PID
from globalValues import PROCESS_WAITING
from globalValues import PROCESS_RUNNING
from globalValues import PROCESS_CRASHED
from globalValues import PROCESS_STOPPED
from globalValues import PROCESS_ABANDONED
from classes.monitors.monitor import *
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.process import Process
from classes.events.processEvents.processEvent import ProcessEvent
from classes.events.processEvents.processLifeCycleEvents.processRefreshed import ProcessRefreshed
from classes.events.processEvents.processOperationEvents.processCrashed import ProcessCrashed
from classes.events.processEvents.processOperationEvents.processRestarted import ProcessRestarted
from classes.events.processEvents.processOperationEvents.processStarted import ProcessStarted
from classes.events.processEvents.processOperationEvents.processStopped import ProcessStopped
from classes.events.processEvents.processStorageEvents.processRegistered import ProcessRegistered
from classes.events.processEvents.processStorageEvents.processUnregistered import ProcessUnregistered
from classes.events.errors.processErrors.processLifeCycleErrors.failedRefreshProcess import FailedRefreshProcess
from classes.events.errors.processErrors.processOperationErrors.failedRestartProcess import FailedRestartProcess
from classes.events.errors.processErrors.processOperationErrors.failedStartProcess import FailedStartProcess
from classes.events.errors.processErrors.processOperationErrors.failedStopProcess import FailedStopProcess
from classes.events.errors.processErrors.processOperationErrors.processRestartLimitReached import ProcessRestartLimitReached

"""basic values"""
BASIC_DESCRIPTION = "instance of process monitor"
BASIC_CLASS_DESCRIPTION = "class which watches programs, starts again those which crash and writes all in a log"

class ProcessMonitor(Monitor):
    """
        class which watches programs, starts again those which crash and writes all in a log:
            heritage:
                MainClass
                Monitor

            example:
                monitor = ProcessMonitor(monitorName="senna", logFilePath="logs/monitor.log", readOnly=False)
                monitor.add_process("homeAutomationServer", Process(processCommand=["python3", "main.py"], processDirectory="/home/pi/server", readOnly=False))
                monitor.start()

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

                process monitor informations:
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
                    check_restart_count_conformity: method used for check if a value can be a number of restarts (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProcessMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProcessMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProcessMonitor)

                check methods:
                    check_maxProcessRestarts_conformity: method used for check the conformity of the maxProcessRestarts attribute (return: bool)
                    check_processRestartPeriod_conformity: method used for check the conformity of the processRestartPeriod attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                get methods:
                    get_process_names: method used for get the names of the watched programs (return: list of str)
                    get_process: method used for get a watched program (return: Process (None if the name is unknown))
                    get_process_state: method used for get the state of a watched program (return: str ("" if the name is unknown))

                process manipulation methods:
                    add_process: method used for give a program to watch (return: bool)
                    remove_process: method used for stop watching a program, the program continues (return: bool)
                    start_process: method used for start a watched program which is stopped or given up (return: bool)
                    stop_process: method used for stop a watched program without starting it again (return: bool)
                    restart_process: method used for stop a watched program and start it again (return: bool)

                process check methods:
                    execute_check: work of the monitor, called at each check (return: bool (True if all is good))
                    check_processes: method used for check all the watched programs (return: bool (True if all is good))
                    check_process: method used for check one watched program (return: bool (True if all is good))
                    handle_ended_process: method used when a watched program is ended for know if it crashed (return: bool (True if it ended normally))
                    launch_process: method used for start a program for the first time, or after a crash (return: bool)
                    find_process_again: method used for find a program already in progress on the computer (return: bool (True if it is found))
                    count_recent_restarts: method used for count the restarts done during the period (return: int)

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)
                    emit_process_event: method used for create an event about a watched program and emit it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, maxProcessRestarts: int = MAX_PROCESS_RESTARTS, processRestartPeriod: float = PROCESS_RESTART_PERIOD, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ProcessMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProcessMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Monitor.__init__(self,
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

            if self.check_restart_count_conformity(maxProcessRestarts):
                if self.check_duration_conformity(processRestartPeriod):
                    self._maxProcessRestarts = maxProcessRestarts
                    self._processRestartPeriod = float(processRestartPeriod)

                    # {name chosen for the program: {"process": Process, "state": str, "restartTimes": list of float}}
                    self._watchedProcesses = {}
                else:
                    raise TypeError("processRestartPeriod must be a number of seconds, more than 0")
            else:
                raise TypeError("maxProcessRestarts must be int, 0 or more")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_restart_count_conformity(restartCount):
        """
            method used for check if a value can be a number of restarts: 0 or more

                return:
                    bool
        """
        restartCountIsConform = False

        if MainClass.check_attribute_type_conformity(restartCount, int) and MainClass.check_attribute_type_conformity(restartCount, bool) == False:
            if restartCount >= 0:
                restartCountIsConform = True

        return restartCountIsConform

    ###Properties###
    @property
    def maxProcessRestarts(self):
        return self._maxProcessRestarts

    @maxProcessRestarts.setter
    def maxProcessRestarts(self, value):
        if self.readOnly == False:
            if self.check_restart_count_conformity(value):
                self._maxProcessRestarts = value
                self.update_update_informations()
            else:
                raise TypeError("maxProcessRestarts must be int, 0 or more")
        else:
            raise PermissionError("readOnly class")

    @property
    def processRestartPeriod(self):
        return self._processRestartPeriod

    @processRestartPeriod.setter
    def processRestartPeriod(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._processRestartPeriod = float(value)
                self.update_update_informations()
            else:
                raise TypeError("processRestartPeriod must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def monitorProcessCount(self):
        return len(self._watchedProcesses)

    @monitorProcessCount.setter
    def monitorProcessCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorRunningProcessCount(self):
        # list: a copy, the monitor can receive another program during the count
        return len([watched for watched in list(self._watchedProcesses.values()) if watched["state"] == PROCESS_RUNNING])

    @monitorRunningProcessCount.setter
    def monitorRunningProcessCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_maxProcessRestarts_conformity(self):
        """
            method used for check the maxProcessRestarts attribute conformity

                return:
                    bool
        """
        maxProcessRestartsIsConform = False

        if self.check_restart_count_conformity(self.maxProcessRestarts):
            maxProcessRestartsIsConform = True

        return maxProcessRestartsIsConform

    def check_processRestartPeriod_conformity(self):
        """
            method used for check the processRestartPeriod attribute conformity

                return:
                    bool
        """
        processRestartPeriodIsConform = False

        if self.check_attribute_type_conformity(self.processRestartPeriod, float) and self.check_duration_conformity(self.processRestartPeriod):
            processRestartPeriodIsConform = True

        return processRestartPeriodIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Monitor.check_attributes_conformity(self):
            if self.check_maxProcessRestarts_conformity() and self.check_processRestartPeriod_conformity():
                attributesAreConform = True

        return attributesAreConform

    """get methods"""
    def get_process_names(self):
        """
            method used for get the names of the watched programs

                return:
                    list of str
        """
        return list(self._watchedProcesses.keys())

    def get_process(self, name: str):
        """
            method used for get a watched program
            (it is the instance used by the monitor: stop the program with stop_process, else the monitor takes its end for a crash)

                return:
                    Process (None if the name is unknown)
        """
        process = None

        # copy: the monitor can remove the program at the same time
        watchedProcesses = self._watchedProcesses.copy()

        if name in list(watchedProcesses.keys()):
            process = watchedProcesses[name]["process"]

        return process

    def get_process_state(self, name: str):
        """
            method used for get the state of a watched program at the last check

                return:
                    str ("" if the name is unknown)
        """
        state = ""

        # copy: the monitor can remove the program at the same time
        watchedProcesses = self._watchedProcesses.copy()

        if name in list(watchedProcesses.keys()):
            state = watchedProcesses[name]["state"]

        return state

    """process manipulation methods"""
    def add_process(self, name: str, process: Process):
        """
            method used for give a program to watch: if it is not in progress, the next check starts it
                - name: name chosen for the program, "homeAutomationServer" is clearer than "python3"
                - process: it must not be locked (readOnly=False), else the monitor can not start it again

            (the command is never saved, because it can contain a password: give the programs again at each start of your program)

                return:
                    bool (False if a value is not conform, if the name is already used or if the monitor is locked)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and self.check_attribute_type_conformity(name, str) and name.strip() != "":
                if self.check_attribute_type_conformity(process, Process) and process.readOnly == False and name not in self.get_process_names():
                    state = PROCESS_WAITING
                    process.refresh()

                    if process.processIsRunning:
                        state = PROCESS_RUNNING

                        # program found by its number: its command must be known before its end for start it again
                        # a program of another user would be started again with the rights of senna: it is only watched
                        if process.processCommand == [] and process.processUser == ProcessTool.get_process_user(ProcessTool.get_current_process_pid()):
                            process.processCommand = ProcessTool.get_process_command(process.processPid, process.processIdentity)

                    self._watchedProcesses[name] = {"process": process, "state": state, "restartTimes": []}
                    self.emit_process_event(ProcessRegistered, name, process, storageName=self.monitorName)
                    success = True

        return success

    def remove_process(self, name: str):
        """
            method used for stop watching a program: the program is not stopped, it continues

                return:
                    bool (False if the name is unknown or if the monitor is locked)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and name in self.get_process_names():
                watched = self._watchedProcesses.pop(name)
                self.emit_process_event(ProcessUnregistered, name, watched["process"], storageName=self.monitorName)
                success = True

        return success

    def start_process(self, name: str):
        """
            method used for start a watched program which is stopped or given up: it is watched again

                return:
                    bool (False if the program is already in progress or if it can not be started)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and name in self.get_process_names():
                watched = self._watchedProcesses[name]
                watched["process"].refresh()

                if watched["process"].processIsRunning == False:
                    watched["state"] = PROCESS_WAITING
                    watched["restartTimes"] = []
                    success = self.launch_process(name)

        return success

    def stop_process(self, name: str, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for stop a watched program: the monitor does not start it again
            (forceStop: True for kill the program if it does not stop by itself, needed on Windows for the programs without window)

                return:
                    bool (True if the program is ended)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and name in self.get_process_names():
                watched = self._watchedProcesses[name]
                process = watched["process"]

                # the program can be in progress since the previous monitor
                if watched["state"] == PROCESS_WAITING:
                    self.find_process_again(name)

                process.refresh()

                if process.processIsRunning == False or process.stop(timeout, forceStop) or process.processIsRunning == False:
                    watched["state"] = PROCESS_STOPPED
                    self.emit_process_event(ProcessStopped, name, process)
                    success = True
                else:
                    self.emit_process_event(FailedStopProcess, name, process)

        return success

    def restart_process(self, name: str, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for stop a watched program and start it again: its number of restarts goes back to 0
            (forceStop: True for kill the program if it does not stop by itself, needed on Windows for the programs without window)

                return:
                    bool (True if the program is started again)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and name in self.get_process_names():
                watched = self._watchedProcesses[name]
                process = watched["process"]

                # the program can be in progress since the previous monitor
                if watched["state"] == PROCESS_WAITING:
                    self.find_process_again(name)

                oldPid = process.processPid
                watched["restartTimes"] = []

                if process.restart(timeout, forceStop):
                    watched["state"] = PROCESS_RUNNING
                    self.emit_process_event(ProcessRestarted, name, process, oldProcessPid=oldPid)
                    success = True
                else:
                    # stopped but not started: the next check tries again
                    if process.processIsRunning == False:
                        watched["state"] = PROCESS_CRASHED

                    self.emit_process_event(FailedRestartProcess, name, process)

        return success

    """process check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check

                return:
                    bool (True if all is good)
        """
        return self.check_processes()

    def check_processes(self):
        """
            method used for check all the watched programs
            (an error on a program does not prevent the check of the others)

                return:
                    bool (True if all is good)
        """
        success = True

        with self._monitorLock:
            for name in self.get_process_names():
                try:
                    # on_event can remove a program during the check
                    if name in self.get_process_names() and self.check_process(name) == False:
                        success = False
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    self.emit_monitor_event("failedCheck", f"{name}: {type(error).__name__}")
                    success = False

        return success

    def check_process(self, name: str):
        """
            method used for check one watched program: a program which crashed is started again

                return:
                    bool (True if all is good, False if the program crashed or if it is not watched)
        """
        success = False

        with self._monitorLock:
            if name in self.get_process_names():
                watched = self._watchedProcesses[name]
                process = watched["process"]

                # a program never started has nothing to search
                if process.processPid != UNKNOWN_PROCESS_PID and process.refresh() == False:
                    # the program was locked after add_process
                    self.emit_process_event(FailedRefreshProcess, name, process)

                elif process.processIsRunning:
                    # started by someone else after its end: it is watched again
                    watched["state"] = PROCESS_RUNNING
                    success = True

                elif watched["state"] == PROCESS_RUNNING:
                    success = self.handle_ended_process(name)

                    # on_event can remove or start the program
                    if self.get_process_state(name) == PROCESS_CRASHED:
                        self.launch_process(name)

                elif watched["state"] in (PROCESS_WAITING, PROCESS_CRASHED):
                    success = self.launch_process(name)

                elif watched["state"] == PROCESS_STOPPED:
                    success = True

        return success

    def handle_ended_process(self, name: str):
        """
            method used when a watched program is ended, for know if it crashed
            (the end of a program started by a previous monitor has no known code: it is taken for a crash)

                return:
                    bool (True if the program ended normally)
        """
        success = False
        watched = self._watchedProcesses[name]
        process = watched["process"]

        if process.processExitCode == 0:
            watched["state"] = PROCESS_STOPPED
            self.emit_process_event(ProcessStopped, name, process)
            success = True
        else:
            exitCode = process.processExitCode

            # in the event, 0 means that the code is unknown
            if exitCode is None:
                exitCode = 0

            watched["state"] = PROCESS_CRASHED
            self.emit_process_event(ProcessCrashed, name, process, exitCode=exitCode)

        return success

    def launch_process(self, name: str):
        """
            method used for start a watched program which is not in progress: for the first time, or after a crash
                - for the first time, a program already in progress on the computer is found again: there are never two copies
                - after a crash, the restarts are counted: the program is given up if there are too many

                return:
                    bool (True if the program is in progress)
        """
        success = False
        watched = self._watchedProcesses[name]
        process = watched["process"]
        oldPid = process.processPid

        if watched["state"] == PROCESS_WAITING:
            if self.find_process_again(name):
                success = True
            elif process.start():
                watched["state"] = PROCESS_RUNNING
                self.emit_process_event(ProcessStarted, name, process)
                success = True
            else:
                # the next checks try again, with the same limit as after a crash
                watched["state"] = PROCESS_CRASHED
                self.emit_process_event(FailedStartProcess, name, process)

        elif self.count_recent_restarts(name) >= self.maxProcessRestarts:
            watched["state"] = PROCESS_ABANDONED
            self.emit_process_event(ProcessRestartLimitReached, name, process, restartCount=self.count_recent_restarts(name), restartPeriod=self.processRestartPeriod)

        else:
            watched["restartTimes"].append(time.monotonic())

            if process.start():
                watched["state"] = PROCESS_RUNNING
                self.emit_process_event(ProcessRestarted, name, process, oldProcessPid=oldPid)
                success = True
            else:
                self.emit_process_event(FailedRestartProcess, name, process)

        return success

    def find_process_again(self, name: str):
        """
            method used for find a watched program already in progress on the computer, started by a previous monitor
            (a program already watched with another name is not taken: two copies can be wanted)

                return:
                    bool (True if the program is found)
        """
        isFound = False
        watched = self._watchedProcesses[name]
        process = watched["process"]
        watchedPids = [other["process"].processPid for other in self._watchedProcesses.values()]

        for pid in ProcessTool.find_processes_by_command(process.processCommand, process.processDirectory):
            if isFound == False and pid not in watchedPids:
                process.processPid = pid

                # the program can end between the search and this line
                if process.processIsRunning:
                    watched["state"] = PROCESS_RUNNING
                    self.emit_process_event(ProcessRefreshed, name, process, event="process found again")
                    isFound = True

        return isFound

    def count_recent_restarts(self, name: str):
        """
            method used for count the restarts of a watched program during the last period, the older ones are forgotten

                return:
                    int
        """
        watched = self._watchedProcesses[name]

        # monotonic: clock which never goes back, even if the hour of the computer is changed
        limit = time.monotonic() - self.processRestartPeriod
        watched["restartTimes"] = [restartTime for restartTime in watched["restartTimes"] if restartTime > limit]

        return len(watched["restartTimes"])

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class ProcessMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStarted import ProcessMonitorStarted
        from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStopped import ProcessMonitorStopped
        from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStartProcessMonitor import FailedStartProcessMonitor
        from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStopProcessMonitor import FailedStopProcessMonitor
        from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedCheckProcesses import FailedCheckProcesses

        return {
            "started": ProcessMonitorStarted,
            "stopped": ProcessMonitorStopped,
            "failedStart": FailedStartProcessMonitor,
            "failedStop": FailedStopProcessMonitor,
            "failedCheck": FailedCheckProcesses
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the number of the program and its exit code
            (its command is never written: it can contain a password)

                return:
                    str
        """
        text = Monitor.get_event_text(self, event)

        if self.check_attribute_type_conformity(event, ProcessEvent) and event.targetProcessPid != UNKNOWN_PROCESS_PID:
            text = f"{text} (pid {event.targetProcessPid})"

        # 0 means that the code is unknown
        if self.check_attribute_type_conformity(event, ProcessCrashed) and event.exitCode != 0:
            text = f"{text} (exit code {event.exitCode})"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = Monitor.get_event_log_level(self, event)

        if self.check_attribute_type_conformity(event, ProcessCrashed):
            level = "WARNING"

        return level

    def emit_process_event(self, eventClass, name: str, process: Process, **attributes):
        """
            method used for create an event about a watched program and emit it
                - the name chosen for the program is in the subEvent
                - **attributes: other attributes of the event, example: exitCode=3

                return:
                    bool
        """
        event = eventClass(subEvent=name, sourceName=self.sourceName, readOnly=False, **attributes)
        event.set_target_from_process(process)

        return self.emit_event(event)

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
                    if key == "maxProcessRestarts":
                        self.maxProcessRestarts = updateData[key]
                        success = True

                    elif key == "processRestartPeriod":
                        self.processRestartPeriod = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Monitor.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the watched programs are not given: their command can contain a password, so they could not be started again)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = Monitor.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'maxProcessRestarts': self.maxProcessRestarts,
                    'processRestartPeriod': self.processRestartPeriod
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
                    self.maxProcessRestarts = data['maxProcessRestarts']
                    self.processRestartPeriod = data['processRestartPeriod']

                    if Monitor.from_dict(self, data):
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
            return (f"{Monitor.__str__(self)}\
                maxProcessRestarts: {self.maxProcessRestarts}\n\
                processRestartPeriod: {self.processRestartPeriod}\n\
                monitorProcessCount: {self.monitorProcessCount}\n\
                monitorRunningProcessCount: {self.monitorRunningProcessCount}\n")
        else:
            return NOT_CONFORM_TEXT
