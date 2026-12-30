"""extra import"""
import time

"""core imports"""
from globalValues import PROGRAMMED_TASK_BLOCKED_DURATION
from globalValues import PROGRAMMED_TASK_BLOCKED_PROBLEM
from globalValues import PROGRAMMED_TASK_CRASHED_PROBLEM
from globalValues import PROGRAMMED_TASK_LATE_PROBLEM
from globalValues import PROGRAMMED_TASK_MAXIMUM_CRASHES
from globalValues import PROGRAMMED_TASK_MAXIMUM_DELAY
from classes.monitors.monitor import *
from classes.programmedTasks.programmedTask import ProgrammedTask
from classes.programmedTasks.programmedTaskManager import ProgrammedTaskManager
from classes.events.programmedTaskEvents.programmedTaskEvent import ProgrammedTaskEvent
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskBlocked import ProgrammedTaskBlocked
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashedRepeatedly import ProgrammedTaskCrashedRepeatedly
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskLate import ProgrammedTaskLate
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskRecovered import ProgrammedTaskRecovered

"""basic values"""
BASIC_DESCRIPTION = "instance of programmed task monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the tasks of a ProgrammedTaskManager and signals those which are blocked, late, or which crash each time"

class ProgrammedTaskMonitor(Monitor):
    """
        class which watches the tasks of a ProgrammedTaskManager and signals those which are blocked, late, or which crash each time
        (it only signals: it never launches, stops or changes a task, the program or the user decides)
            heritage:
                MainClass
                Monitor

            example:
                class MyMonitor(ProgrammedTaskMonitor):
                    def on_event(self, event):
                        if isinstance(event, ProgrammedTaskCrashedRepeatedly):
                            print("this task does not work anymore:", event.targetProgrammedTaskName)

                monitor = MyMonitor(monitorName="tasks", logFilePath="logs/tasks.log", readOnly=False)
                monitor.set_programmed_task_manager(manager)
                monitor.start()

                print(monitor.get_problems())   # {"shutters": "late"}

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

                monitor work informations (never saved: a monitor loaded from a dict is not started and has no manager):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorProgrammedTaskCount: number of watched tasks, seen at the last check (int) (readonly)
                    monitorProblemCount: number of tasks which have a problem, seen at the last check (int) (readonly)
                    programmedTaskManager: manager of the watched tasks, see set_programmed_task_manager (ProgrammedTaskManager (None: nothing is watched)) (readonly)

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

            events of a task (one time at the start of the problem, and one time at its end):
                ProgrammedTaskBlocked: its action is in progress since more than one hour, see get_maximum_duration
                ProgrammedTaskLate: its planned hour is exceeded since more than one minute and it is not launched (manager stopped, task locked...)
                ProgrammedTaskCrashedRepeatedly: its last 3 executions have crashed
                ProgrammedTaskRecovered: the problem is ended, programmedTaskProblem tells which one

            limits:
                - one crash alone and a missed execution are not signaled here: on_event of the ProgrammedTaskManager receives them
                - the crashes are counted since the start of the program
                - only one problem by task is signaled at the same time: blocked, then late, then crashed
                - the on_event of the ProgrammedTaskManager must not call the monitor: each one could wait for the other without end

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProgrammedTaskMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProgrammedTaskMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProgrammedTaskMonitor)

                set methods:
                    set_programmed_task_manager: method used for give the manager of the tasks to watch, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    forget_checks: method used for forget the previous checks: the problems are signaled again (return: None)

                get methods:
                    get_problems: method used for get the tasks which had a problem at the last check (return: dict ({name of the task: problem, see PROGRAMMED_TASK_PROBLEMS}))
                    get_maximum_duration: method used for get the duration from which the action of a task is blocked, written again by a program which has long actions (return: int or float (in seconds))

                programmed task check methods:
                    execute_check: work of the monitor, called at each check (return: bool (True if all is good, False if a task has a problem or if the monitor has no manager))
                    get_problem: method used by execute_check for get the problem of a task (return: str (see PROGRAMMED_TASK_PROBLEMS, "" if all is good))
                    is_late: method used by get_problem for know if a task is not launched since too long (return: bool)
                    signal_problem: method used by execute_check for signal the start of a problem (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log, with the name of the task (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)
                    emit_programmed_task_event: method used for create an event about a task and emit it (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (the other methods, start, stop, check, write_log... are written in Monitor)
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ProgrammedTaskMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProgrammedTaskMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # manager of the watched tasks: never saved
            self._programmedTaskManager = None

            self.forget_checks()

        except Exception as error:
            raise error

    ###Properties###
    @property
    def programmedTaskManager(self):
        return self._programmedTaskManager

    @programmedTaskManager.setter
    def programmedTaskManager(self, value):
        raise PermissionError("readOnly attribute, see set_programmed_task_manager")

    @property
    def monitorProgrammedTaskCount(self):
        return self._watchedTasksCount

    @monitorProgrammedTaskCount.setter
    def monitorProgrammedTaskCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorProblemCount(self):
        return len(self._problems)

    @monitorProblemCount.setter
    def monitorProblemCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """set methods"""
    def set_programmed_task_manager(self, programmedTaskManager: ProgrammedTaskManager):
        """
            method used for give the manager of the tasks to watch, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(programmedTaskManager, ProgrammedTaskManager):
            with self._monitorLock:
                self._programmedTaskManager = programmedTaskManager
                # the tasks of the previous manager are forgotten
                self.forget_checks()
                success = True

        return success

    def forget_checks(self):
        """
            method used for forget the previous checks: the problems are signaled again

                return:
                    None
        """
        # number of tasks seen at the last check
        self._watchedTasksCount = 0

        # problems already signaled: {name of the task: problem}
        self._problems = {}

        # executions whose hour is exceeded: {name of the task: (planned datetime, moment when the monitor saw it)}
        self._lateExecutions = {}

    """get methods"""
    def get_problems(self):
        """
            method used for get the tasks which had a problem at the last check

                return:
                    dict ({name of the task: problem, see PROGRAMMED_TASK_PROBLEMS})
        """
        return dict(self._problems)

    def get_maximum_duration(self, programmedTask: ProgrammedTask):
        """
            method used for get the duration from which the action of a task is blocked: written again by a program which has long actions

                example:
                    def get_maximum_duration(self, programmedTask):
                        duration = ProgrammedTaskMonitor.get_maximum_duration(self, programmedTask)

                        if programmedTask.programmedTaskAction == "saveMovies":
                            duration = 6 * 3600

                        return duration

                return:
                    int or float (in seconds)
        """
        return PROGRAMMED_TASK_BLOCKED_DURATION

    """programmed task check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check

                return:
                    bool (True if all is good, False if a task has a problem or if the monitor has no manager)
        """
        success = False

        if self.programmedTaskManager is not None:
            oldProblems = self._problems
            newProblems = {}
            programmedTasks = {}

            for name in self.programmedTaskManager.programmedTasksNames:
                programmedTask = self.programmedTaskManager.get_programmed_task(name)

                # None: another thread has just removed the task
                if programmedTask is not None:
                    programmedTasks[name] = programmedTask
                    problem = self.get_problem(name, programmedTask)

                    if problem != "":
                        newProblems[name] = problem

            # before the events: on_event can use get_problems
            self._watchedTasksCount = len(programmedTasks)
            self._problems = newProblems
            self._lateExecutions = {name: value for name, value in self._lateExecutions.items() if name in programmedTasks}

            for name, programmedTask in programmedTasks.items():
                oldProblem = oldProblems.get(name, "")
                newProblem = newProblems.get(name, "")

                if newProblem != oldProblem:
                    if oldProblem != "":
                        self.emit_programmed_task_event(ProgrammedTaskRecovered, programmedTask, programmedTaskProblem=oldProblem)

                    if newProblem != "":
                        self.signal_problem(name, programmedTask, newProblem)

            success = newProblems == {}

        return success

    def get_problem(self, name: str, programmedTask: ProgrammedTask):
        """
            method used by execute_check for get the problem of a task

                return:
                    str (see PROGRAMMED_TASK_PROBLEMS, "" if all is good)
        """
        problem = ""

        # always called: it remembers since when the hour of the task is exceeded
        isLate = self.is_late(name, programmedTask)

        if self.programmedTaskManager.get_execution_duration(name) > self.get_maximum_duration(programmedTask):
            problem = PROGRAMMED_TASK_BLOCKED_PROBLEM
        elif isLate:
            problem = PROGRAMMED_TASK_LATE_PROBLEM
        elif self.programmedTaskManager.get_crashes_count(name) >= PROGRAMMED_TASK_MAXIMUM_CRASHES:
            problem = PROGRAMMED_TASK_CRASHED_PROBLEM

        return problem

    def is_late(self, name: str, programmedTask: ProgrammedTask):
        """
            method used by get_problem for know if a task is not launched since too long
            (the duration is counted since the monitor sees it: when the computer wakes up, the manager has the time to treat the missed executions)

                return:
                    bool
        """
        isLate = False
        plannedDatetime = programmedTask.programmedTaskNextExecutionDatetime
        isAwaited = programmedTask.isActive and programmedTask.isExpired == False and self.programmedTaskManager.get_execution_duration(name) == 0.0

        if isAwaited and plannedDatetime is not None and plannedDatetime <= ProgrammedTask.get_current_datetime():
            lateExecution = self._lateExecutions.get(name)

            if lateExecution is None or lateExecution[0] != plannedDatetime:
                self._lateExecutions[name] = (plannedDatetime, time.monotonic())
            elif time.monotonic() - lateExecution[1] > PROGRAMMED_TASK_MAXIMUM_DELAY:
                isLate = True
        else:
            self._lateExecutions.pop(name, None)

        return isLate

    def signal_problem(self, name: str, programmedTask: ProgrammedTask, problem: str):
        """
            method used by execute_check for signal the start of a problem

                return:
                    bool
        """
        success = False

        if problem == PROGRAMMED_TASK_BLOCKED_PROBLEM:
            success = self.emit_programmed_task_event(ProgrammedTaskBlocked, programmedTask, programmedTaskDuration=self.programmedTaskManager.get_execution_duration(name))

        elif problem == PROGRAMMED_TASK_LATE_PROBLEM:
            reason = ""

            if self.programmedTaskManager.programmedTaskManagerIsRunning == False:
                reason = "manager stopped"

            delay = ProgrammedTask.get_current_datetime() - self._lateExecutions[name][0]
            success = self.emit_programmed_task_event(ProgrammedTaskLate, programmedTask, reason, programmedTaskDelay=delay.total_seconds())

        else:
            success = self.emit_programmed_task_event(ProgrammedTaskCrashedRepeatedly, programmedTask, programmedTask.programmedTaskLastErrorName, programmedTaskCrashesCount=self.programmedTaskManager.get_crashes_count(name))

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class ProgrammedTaskMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStarted import ProgrammedTaskMonitorStarted
        from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStopped import ProgrammedTaskMonitorStopped
        from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStartProgrammedTaskMonitor import FailedStartProgrammedTaskMonitor
        from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStopProgrammedTaskMonitor import FailedStopProgrammedTaskMonitor
        from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedCheckProgrammedTasks import FailedCheckProgrammedTasks

        return {
            "started": ProgrammedTaskMonitorStarted,
            "stopped": ProgrammedTaskMonitorStopped,
            "failedStart": FailedStartProgrammedTaskMonitor,
            "failedStop": FailedStopProgrammedTaskMonitor,
            "failedCheck": FailedCheckProgrammedTasks
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the task

                return:
                    str
        """
        text = Monitor.get_event_text(self, event)

        if self.check_attribute_type_conformity(event, ProgrammedTaskEvent) and event.targetProgrammedTaskName != "":
            text = f"{event.event}: {event.targetProgrammedTaskName}"

            for detail in [event.subEvent, getattr(event, "programmedTaskProblem", "")]:
                if detail != "":
                    text = f"{text} ({detail})"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = Monitor.get_event_log_level(self, event)

        if self.check_attribute_type_conformity(event, (ProgrammedTaskBlocked, ProgrammedTaskLate, ProgrammedTaskCrashedRepeatedly)):
            level = "WARNING"

        return level

    def emit_programmed_task_event(self, eventClass, programmedTask: ProgrammedTask, subEvent: str = "", **values):
        """
            method used for create an event about a task and emit it

                return:
                    bool
        """
        event = eventClass(subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)
        event.set_target_from_programmedTask(programmedTask)

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Monitor.__str__(self)}\
                monitorProgrammedTaskCount: {self.monitorProgrammedTaskCount}\n\
                monitorProblemCount: {self.monitorProblemCount}\n")
        else:
            return NOT_CONFORM_TEXT
