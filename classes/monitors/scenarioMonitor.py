"""core imports"""
from globalValues import SCENARIO_BLOCKED_DURATION
from globalValues import SCENARIO_BLOCKED_PROBLEM
from globalValues import SCENARIO_FAILED_PROBLEM
from globalValues import SCENARIO_MAXIMUM_FAILURES
from classes.homeAutomation.homeAutomationManagers.scenarioManager import ScenarioManager
from classes.homeAutomation.scenarios.scenario import Scenario
from classes.monitors.monitor import *
from classes.events.scenarioEvents.scenarioEvent import ScenarioEvent
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioBlocked import ScenarioBlocked
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioFailedRepeatedly import ScenarioFailedRepeatedly
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioRecovered import ScenarioRecovered
from classes.tools.homeAutomationTools.scenarioTool import ScenarioTool

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the scenarios of a ScenarioManager and signals those which are blocked, or which fail each time"

class ScenarioMonitor(Monitor):
    """
        class which watches the scenarios of a ScenarioManager and signals those which are blocked, or which fail each time
        (it only signals: it never launches, stops or changes a scenario, the program or the user decides)
            heritage:
                MainClass
                Monitor

            example:
                class MyMonitor(ScenarioMonitor):
                    def on_event(self, event):
                        if isinstance(event, ScenarioFailedRepeatedly):
                            print("this scenario does not work anymore:", event.targetScenarioName)

                monitor = MyMonitor(monitorName="scenarios", logFilePath="logs/scenarios.log", readOnly=False)
                monitor.set_scenario_manager(manager)
                monitor.start()

                print(monitor.get_problems())   # {"uuid of good night": "failed"}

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
                    monitorScenarioCount: number of watched scenarios, seen at the last check (int) (readonly)
                    monitorProblemCount: number of scenarios which have a problem, seen at the last check (int) (readonly)
                    scenarioManager: manager of the watched scenarios, see set_scenario_manager (ScenarioManager (None: nothing is watched)) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ScenarioMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ScenarioMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ScenarioMonitor)

                set methods:
                    set_scenario_manager: method used for give the manager of the scenarios to watch, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    forget_checks: method used for forget the previous checks: the problems are signaled again (return: None)

                get methods:
                    get_problems: method used for get the scenarios which had a problem at the last check (return: dict ({uuid of the scenario: problem, see SCENARIO_PROBLEMS}))
                    get_maximum_duration: method used for get the duration from which a scenario is blocked, written again by a program which has long actions (return: int or float (in seconds))

                scenario check methods:
                    execute_check: work of the monitor, called at each check (return: bool (True if all is good, False if a scenario has a problem or if the monitor has no manager))
                    get_problem: method used by execute_check for get the problem of a scenario (return: str (see SCENARIO_PROBLEMS, "" if all is good))
                    signal_problem: method used by execute_check for signal the start of a problem (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log, with the name of the scenario (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)
                    emit_scenario_event: method used for create an event about a scenario and emit it (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (the other methods, start, stop, check, write_log... are written in Monitor)
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ScenarioMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ScenarioMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # manager of the watched scenarios: never saved
            self._scenarioManager = None

            self.forget_checks()

        except Exception as error:
            raise error

    ###Properties###
    @property
    def scenarioManager(self):
        return self._scenarioManager

    @scenarioManager.setter
    def scenarioManager(self, value):
        raise PermissionError("readOnly attribute, see set_scenario_manager")

    @property
    def monitorScenarioCount(self):
        return self._watchedScenariosCount

    @monitorScenarioCount.setter
    def monitorScenarioCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorProblemCount(self):
        return len(self._problems)

    @monitorProblemCount.setter
    def monitorProblemCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """set methods"""
    def set_scenario_manager(self, scenarioManager: ScenarioManager):
        """
            method used for give the manager of the scenarios to watch, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(scenarioManager, ScenarioManager):
            with self._monitorLock:
                self._scenarioManager = scenarioManager
                # the scenarios of the previous manager are forgotten
                self.forget_checks()
                success = True

        return success

    def forget_checks(self):
        """
            method used for forget the previous checks: the problems are signaled again

                return:
                    None
        """
        # number of scenarios seen at the last check
        self._watchedScenariosCount = 0

        # problems already signaled: {uuid of the scenario: problem}
        self._problems = {}

    """get methods"""
    def get_problems(self):
        """
            method used for get the scenarios which had a problem at the last check

                return:
                    dict ({uuid of the scenario: problem, see SCENARIO_PROBLEMS})
        """
        return dict(self._problems)

    def get_maximum_duration(self, scenario: Scenario):
        """
            method used for get the duration from which a scenario is blocked: its waits, and those of the scenarios that it launches, are added to the limit
            (written again by a program which has long actions)

                example:
                    def get_maximum_duration(self, scenario):
                        duration = ScenarioMonitor.get_maximum_duration(self, scenario)

                        if scenario.scenarioName == "water the garden":
                            duration = duration + 3600

                        return duration

                return:
                    int or float (in seconds)
        """
        return ScenarioTool.get_waits_duration(scenario, self.scenarioManager.get_scenarios()) + SCENARIO_BLOCKED_DURATION

    """scenario check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check

                return:
                    bool (True if all is good, False if a scenario has a problem or if the monitor has no manager)
        """
        success = False

        if self.scenarioManager is not None:
            oldProblems = self._problems
            newProblems = {}
            scenarios = self.scenarioManager.get_scenarios()

            for scenario in scenarios:
                problem = self.get_problem(scenario)

                if problem != "":
                    newProblems[scenario.uuid] = problem

            # before the events: on_event can use get_problems
            self._watchedScenariosCount = len(scenarios)
            self._problems = newProblems

            for scenario in scenarios:
                oldProblem = oldProblems.get(scenario.uuid, "")
                newProblem = newProblems.get(scenario.uuid, "")

                if newProblem != oldProblem:
                    if oldProblem != "":
                        self.emit_scenario_event(ScenarioRecovered, scenario, scenarioProblem=oldProblem)

                    if newProblem != "":
                        self.signal_problem(scenario, newProblem)

            success = newProblems == {}

        return success

    def get_problem(self, scenario: Scenario):
        """
            method used by execute_check for get the problem of a scenario

                return:
                    str (see SCENARIO_PROBLEMS, "" if all is good)
        """
        problem = ""

        if scenario.scenarioIsRunning and scenario.get_execution_duration() > self.get_maximum_duration(scenario):
            problem = SCENARIO_BLOCKED_PROBLEM
        elif self.scenarioManager.get_failures_count(scenario.uuid) >= SCENARIO_MAXIMUM_FAILURES:
            problem = SCENARIO_FAILED_PROBLEM

        return problem

    def signal_problem(self, scenario: Scenario, problem: str):
        """
            method used by execute_check for signal the start of a problem

                return:
                    bool
        """
        success = False

        if problem == SCENARIO_BLOCKED_PROBLEM:
            success = self.emit_scenario_event(ScenarioBlocked, scenario, scenarioDuration=scenario.get_execution_duration())
        else:
            success = self.emit_scenario_event(ScenarioFailedRepeatedly, scenario, scenarioFailuresCount=self.scenarioManager.get_failures_count(scenario.uuid))

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class ScenarioMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStarted import ScenarioMonitorStarted
        from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStopped import ScenarioMonitorStopped
        from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedStartScenarioMonitor import FailedStartScenarioMonitor
        from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedStopScenarioMonitor import FailedStopScenarioMonitor
        from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedCheckScenarios import FailedCheckScenarios

        return {
            "started": ScenarioMonitorStarted,
            "stopped": ScenarioMonitorStopped,
            "failedStart": FailedStartScenarioMonitor,
            "failedStop": FailedStopScenarioMonitor,
            "failedCheck": FailedCheckScenarios
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the scenario

                return:
                    str
        """
        text = Monitor.get_event_text(self, event)

        if self.check_attribute_type_conformity(event, ScenarioEvent) and event.targetScenarioName != "":
            text = f"{event.event}: {event.targetScenarioName}"
            problem = getattr(event, "scenarioProblem", "")

            if problem != "":
                text = f"{text} ({problem})"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = Monitor.get_event_log_level(self, event)

        if self.check_attribute_type_conformity(event, (ScenarioBlocked, ScenarioFailedRepeatedly)):
            level = "WARNING"

        return level

    def emit_scenario_event(self, eventClass, scenario: Scenario, **values):
        """
            method used for create an event about a scenario and emit it

                return:
                    bool
        """
        event = eventClass(sourceName=self.sourceName, readOnly=False, **values)
        event.set_target_from_instance(scenario)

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
                monitorScenarioCount: {self.monitorScenarioCount}\n\
                monitorProblemCount: {self.monitorProblemCount}\n")
        else:
            return NOT_CONFORM_TEXT