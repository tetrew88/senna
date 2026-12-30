"""extra import"""
import os
import threading
import time
from datetime import datetime, timedelta

"""core imports"""
from globalValues import BASIC_LOG_LEVEL
from globalValues import MAX_LOG_SIZE
from globalValues import PROGRAMMED_TASK_MANAGER_INTERVAL
from globalValues import PROGRAMMED_TASK_MANAGER_SAVE_INTERVAL
from globalValues import PROGRAMMED_TASK_MANAGER_STOP_TIMEOUT
from globalValues import PROGRAMMED_TASK_MAXIMUM_DELAY
from classes.mainClass import *
from classes.events.event import Event
from classes.events.errors.error import Error
from classes.programmedTasks.programmedTask import ProgrammedTask
from classes.registries.classRegistry import ClassRegistry
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool

"""basic values"""
BASIC_DESCRIPTION = "instance of programmed task manager"
BASIC_CLASS_DESCRIPTION = "class which keeps the programmed tasks of a program and launches them at the right moment"

class ProgrammedTaskManager(MainClass):
    """
        class which keeps the programmed tasks of a program and launches them at the right moment:

            example of use in a program of senna:
                def close_shutters(room):
                    print("the shutters are closed:", room)

                class MyProgrammedTaskManager(ProgrammedTaskManager):
                    def on_event(self, event):
                        # a task is executed, missed, crashed...: warn the user
                        print(self.get_event_text(event))

                manager = MyProgrammedTaskManager(programmedTasksFilePath="tasks.json", readOnly=False)

                # at each start of the program: a function can not be saved, only its name
                manager.add_action("closeShutters", close_shutters)

                # the tasks of the last time come back, a new one is added only the first time
                manager.load_programmed_tasks()

                if manager.get_programmed_task("shutters") is None:
                    manager.add_programmed_task(DailyProgrammedTask(dailyProgrammedTaskTime="22:00", programmedTaskName="shutters", programmedTaskAction="closeShutters", programmedTaskActionParameters={"room": "kitchen"}, readOnly=False))

                manager.start()

                # end of the program
                manager.stop()

            rules:
                - each action is executed in the background: a long action never delays the other tasks
                - an action which raises an error never stops the program: the task is crashed, its next execution is still planned
                - a task is never launched two times at the same moment: if its action is too long, the execution planned during it waits its end, or is missed
                - a missed execution (computer off) is forgotten or done late, see programmedTaskIsCaughtUp in ProgrammedTask
                - a task whose class is unknown (its mod is disabled) stays in the file: it comes back when load_programmed_tasks is called after the return of the mod

            limits:
                - an action works in the program: python can not stop it by force, use an Application for a risky action
                - the actions in progress are interrupted if the program ends: stop waits for them only a few seconds
                - change a task with update_programmed_task: a direct change is saved only with the next execution
                - two managers must never use the same file
                - a locked manager can not be started, stopped or modified, but if it is started its tasks continue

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

                programmedTaskManagerName: str
                programmedTasksFilePath: str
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

                programmed task manager informations:
                    programmedTaskManagerName: name of the manager, written in its log (str)
                    programmedTasksFilePath: path of the json file where the tasks are saved (str ("": the tasks are lost at the end of the program))
                    logFilePath: path of the log of the manager (str ("": no log))

                programmed task manager work informations (never saved with the manager: the tasks have their own file):
                    classRegistry: registry used for build again the saved tasks, see set_class_registry (ClassRegistry) (readonly)
                    actionsNames: names of the known actions, in alphabetical order (list(str)) (readonly)
                    programmedTasksNames: names of the tasks, in alphabetical order (list(str)) (readonly)
                    programmedTasksCount: number of tasks (int) (readonly)
                    runningProgrammedTasksCount: number of tasks whose action is in progress (int) (readonly)
                    programmedTaskManagerIsRunning: allow to know if the manager works in the background (bool) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProgrammedTaskManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProgrammedTaskManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProgrammedTaskManager)

                set methods:
                    set_class_registry: method used for give the registry of the program, it knows the classes of the mods: to do before load_programmed_tasks (return: bool (False if the manager is locked or if the value is not a registry))

                action methods:
                    add_action: method used for give the function executed by the tasks which have this action: to do at each start of the program, a function can not be saved (return: bool (False if the manager is locked, if the name is not conform or already used, or if function is not a function))
                    remove_action: method used for forget the function of an action, example: its mod is disabled (return: bool (False if the manager is locked or if the action is unknown))

                tasks methods:
                    add_programmed_task: method used for add a task to the manager and save it (return: bool (False if the task is refused: an event tells why))
                    get_register_error: method used for know why a task can not be added, for tell it to the user (return: str ("" if the task can be added))
                    remove_programmed_task: method used for remove a task from the manager and from its file (return: bool (False if the manager is locked or if the task is unknown: an event tells it))
                    update_programmed_task: method used for change a task and save it: new hour, new parameters, isActive for stop or start it again... (return: bool (False if the manager is locked, if the task is unknown or if a value is bad: the task does not change))
                    get_programmed_task: method used for get a task: its state, its next execution, its last error... (return: ProgrammedTask (None if the task is unknown))
                    get_crashes_count: method used for get the number of crashes of a task since its last success, or since the start of the program (return: int (0 if the task is unknown))
                    get_execution_duration: method used for get the duration since the start of the action of a task (return: float (in seconds, 0.0 if the action is not in progress))

                file methods:
                    load_programmed_tasks: method used for load the tasks saved in programmedTasksFilePath, a task already in the manager does not change (return: bool (False if the manager is locked, if it has no file, or if the file can not be read))
                    read_programmed_tasks_file: method used by load_programmed_tasks for read the file (return: list ([] if the file does not exist yet, None if it can not be read))
                    load_programmed_task: method used by load_programmed_tasks for build again one task and add it (return: list of tuple (events to emit: name of the operation, task, reason, values))
                    save_programmed_tasks: method used for save the tasks in programmedTasksFilePath, called by the manager after each change (return: bool (False if the manager has no file, or if the file can not be written))
                    get_tasks_to_save: method used by save_programmed_tasks for get the content of the file (return: list of dict ([{"class": name of the class, "data": to_dict of the task}]))
                    save_executions: method used by the manager for save the last executions, at most one time by minute (return: bool (True if the file was written))

                manager manipulation methods:
                    start: method used for start the manager in the background: it launches the tasks at their hour (return: bool (False if the manager is locked, already started, or if the computer refuses to start it))
                    stop: method used for stop the manager: no more task is launched, then the actions in progress have some seconds for end (return: bool (True if the manager is stopped and if no action is in progress, False if it is locked, not started, or if an action is too long))
                    wait_executions: method used by stop for wait for the end of the actions in progress (return: bool (True if no other action is in progress))
                    run_checks: method executed in the background by start: it looks at the tasks each second until the stop (return: None)
                    check: method used for look one time at all the tasks and launch those whose hour has come, the manager does not need to be started (return: list(str) (names of the launched tasks))
                    check_clock: method used by check for plan again the tasks if the clock of the computer went back (return: bool (True if the tasks are planned again))
                    check_programmed_task: method used by check for look at one task: a missed execution is forgotten, and a task whose hour has come is launched (return: bool (True if the task is launched))

                execution methods:
                    run_programmed_task: method used for launch a task immediately, asked by the user: its planned hour does not count (return: bool (False if the manager is locked, if the task or its action is unknown, if it is disabled or already in progress: an event tells why))
                    miss_programmed_task: method used by check_programmed_task for forget an execution which was not done at its hour, and plan the next one (return: bool (False if the task is locked or was removed))
                    launch_programmed_task: method used for execute the action of a task in the background (return: bool (False if the action is not launched: an event tells why))
                    execute_action: method executed in the background by launch_programmed_task: it calls the function of the action, an error never leaves the method (return: None)
                    end_programmed_task: method used by the manager for write the end of an action in its task (return: None)

                methods written by the user in its daughter:
                    on_event: method called for each event and each error of the tasks and of the manager: written again for react to them (warn the user...) (return: None)

                event methods:
                    get_event_classes: method used for get the classes of the events of the manager (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the task (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str (see LOG_LEVELS))
                    emit_event: method used for write an event in the log, then give it to on_event (return: bool (False if on_event failed))
                    emit_manager_event: method used for create an event about the manager and emit it (return: bool)
                    emit_programmed_task_event: method used for create an event about a task and emit it (return: bool)
                    emit_not_found_event: method used for signal that a task asked by the user is unknown (return: bool)
                    emit_failed_start_event: method used for signal that a task can not be launched, only one time until its next success: the manager tries again each second (return: bool (False if the failure is already signaled))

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

    def __init__(self, programmedTaskManagerName: str = "", programmedTasksFilePath: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ProgrammedTaskManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProgrammedTaskManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(programmedTaskManagerName, str):
                if self.check_attribute_type_conformity(programmedTasksFilePath, str):
                    if self.check_attribute_type_conformity(logFilePath, str):
                        self._programmedTaskManagerName = programmedTaskManagerName
                        self._programmedTasksFilePath = programmedTasksFilePath
                        self._logFilePath = logFilePath

                        # registry used for build again the saved tasks, see set_class_registry for use the one of the program
                        self._classRegistry = ClassRegistry(readOnly=False)

                        # functions given by the program and the mods: {name of the action: function}
                        self._actions = {}

                        # tasks of the manager: {name of the task: ProgrammedTask}
                        self._programmedTasks = {}

                        # saved tasks which can not be built (their mod is disabled...): they are written again in the file, without change
                        self._unloadedProgrammedTasks = []

                        # start of the actions in progress: {name of the task: float (time.monotonic)}
                        self._executions = {}

                        # threads of the actions, until the end of their events: stop waits for them
                        self._actionsThreads = []

                        # number of crashes of each task since its last success: {name of the task: int}
                        self._crashesCounts = {}

                        # names of the tasks whose failed start is already signaled: the manager tries again each second, the event is not repeated
                        self._signaledFailures = set()

                        # a file which was never read is never replaced: its tasks would be lost
                        self._fileIsLoaded = False

                        # the last executions are not in the file yet, see save_executions
                        self._saveIsNeeded = False
                        self._lastSaveTime = None

                        # used for notice that the clock of the computer went back
                        self._lastCheckDatetime = None

                        # thread: second work done by the program at the same time as the first one
                        self._managerThread = None

                        # request read by the thread between two checks: it ends when the request is set
                        self._stopRequest = threading.Event()

                        # lock: two threads never modify the tasks at the same time
                        self._managerLock = threading.RLock()
                    else:
                        raise TypeError("logFilePath must be str")
                else:
                    raise TypeError("programmedTasksFilePath must be str")
            else:
                raise TypeError("programmedTaskManagerName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def programmedTaskManagerName(self):
        return self._programmedTaskManagerName

    @programmedTaskManagerName.setter
    def programmedTaskManagerName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._programmedTaskManagerName = value
                self.update_update_informations()
            else:
                raise TypeError("programmedTaskManagerName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def programmedTasksFilePath(self):
        return self._programmedTasksFilePath

    @programmedTasksFilePath.setter
    def programmedTasksFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                # a new file must be read before being replaced
                if value != self._programmedTasksFilePath:
                    self._fileIsLoaded = False

                self._programmedTasksFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("programmedTasksFilePath must be str")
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
    def classRegistry(self):
        return self._classRegistry

    @classRegistry.setter
    def classRegistry(self, value):
        raise PermissionError("readOnly attribute, see set_class_registry")

    @property
    def actionsNames(self):
        return sorted(self._actions)

    @actionsNames.setter
    def actionsNames(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTasksNames(self):
        return sorted(self._programmedTasks)

    @programmedTasksNames.setter
    def programmedTasksNames(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTasksCount(self):
        return len(self._programmedTasks)

    @programmedTasksCount.setter
    def programmedTasksCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def runningProgrammedTasksCount(self):
        return len(self._executions)

    @runningProgrammedTasksCount.setter
    def runningProgrammedTasksCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTaskManagerIsRunning(self):
        isRunning = False

        if self._managerThread is not None and self._managerThread.is_alive():
            isRunning = True

        return isRunning

    @programmedTaskManagerIsRunning.setter
    def programmedTaskManagerIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_programmedTaskManagerName_conformity(self):
        """
            method used for check the programmedTaskManagerName attribute conformity

                return:
                    bool
        """
        programmedTaskManagerNameIsConform = False

        if self.check_attribute_type_conformity(self.programmedTaskManagerName, str):
            programmedTaskManagerNameIsConform = True

        return programmedTaskManagerNameIsConform

    def check_programmedTasksFilePath_conformity(self):
        """
            method used for check the programmedTasksFilePath attribute conformity

                return:
                    bool
        """
        programmedTasksFilePathIsConform = False

        if self.check_attribute_type_conformity(self.programmedTasksFilePath, str):
            programmedTasksFilePathIsConform = True

        return programmedTasksFilePathIsConform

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
            if self.check_programmedTaskManagerName_conformity() and self.check_programmedTasksFilePath_conformity() and self.check_logFilePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_class_registry(self, classRegistry: ClassRegistry):
        """
            method used for give the registry of the program, it knows the classes of the mods: to do before load_programmed_tasks
            (example: programmedTaskManager.set_class_registry(modManager.classRegistry))

                return:
                    bool (False if the manager is locked or if the value is not a registry)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(classRegistry, ClassRegistry):
            self._classRegistry = classRegistry
            success = True

        return success

    """action methods"""
    def add_action(self, name: str, function, replaceAction: bool = False):
        """
            method used for give the function executed by the tasks which have this action: to do at each start of the program, a function can not be saved
            (function: it receives the parameters of the task: {"room": "kitchen"} -> function(room="kitchen"))
            (replaceAction: True for replace the function of an action already known)

                return:
                    bool (False if the manager is locked, if the name is not conform or already used, or if function is not a function)
        """
        success = False

        if self.readOnly == False and ProgrammedTask.check_name_conformity(name) and callable(function):
            with self._managerLock:
                if name not in self._actions or replaceAction == True:
                    self._actions[name] = function
                    # the tasks which waited this action can signal a new failure
                    self._signaledFailures.clear()
                    success = True

        return success

    def remove_action(self, name: str):
        """
            method used for forget the function of an action, example: its mod is disabled
            (the tasks which use it stay in the manager, but they are not launched anymore)

                return:
                    bool (False if the manager is locked or if the action is unknown)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                if name in self._actions:
                    del self._actions[name]
                    success = True

        return success

    """tasks methods"""
    def add_programmed_task(self, programmedTask: ProgrammedTask):
        """
            method used for add a task to the manager and save it

                return:
                    bool (False if the task is refused: an event tells why)
        """
        reason = self.get_register_error(programmedTask)

        if reason == "":
            with self._managerLock:
                # checked again: another thread can have added the same name
                if programmedTask.programmedTaskName not in self._programmedTasks:
                    self._programmedTasks[programmedTask.programmedTaskName] = programmedTask
                else:
                    reason = "name already used"

        if reason == "":
            self.emit_programmed_task_event("registered", programmedTask)
            self.save_programmed_tasks()
        else:
            self.emit_programmed_task_event("failedRegister", programmedTask, reason)

        return reason == ""

    def get_register_error(self, programmedTask: ProgrammedTask):
        """
            method used for know why a task can not be added, for tell it to the user

                return:
                    str ("" if the task can be added)
        """
        reason = ""

        if self.readOnly:
            reason = "manager locked"
        elif self.check_attribute_type_conformity(programmedTask, ProgrammedTask) == False:
            reason = "not a programmed task"
        elif programmedTask.check_conformity() == False:
            reason = "task not conform"
        elif programmedTask.readOnly:
            reason = "task locked"
        elif programmedTask.programmedTaskName == "":
            reason = "task without name"
        elif programmedTask.programmedTaskName in self._programmedTasks:
            reason = "name already used"
        elif self.programmedTasksFilePath != "" and self.classRegistry.get_class_name(programmedTask) == "":
            # without its class, the task could be saved but never loaded
            reason = "class unknown by the registry"

        return reason

    def remove_programmed_task(self, name: str):
        """
            method used for remove a task from the manager and from its file
            (an action in progress continues until its end)

                return:
                    bool (False if the manager is locked or if the task is unknown: an event tells it)
        """
        success = False
        programmedTask = None

        if self.readOnly == False:
            with self._managerLock:
                programmedTask = self.get_programmed_task(name)

                if programmedTask is not None:
                    del self._programmedTasks[name]
                    self._crashesCounts.pop(name, None)
                    self._signaledFailures.discard(name)
                    success = True

            if success:
                self.emit_programmed_task_event("unregistered", programmedTask)
                self.save_programmed_tasks()
            else:
                self.emit_not_found_event(name)

        return success

    def update_programmed_task(self, name: str, updateData: dict):
        """
            method used for change a task and save it: new hour, new parameters, isActive for stop or start it again...
            (example: manager.update_programmed_task("shutters", {"dailyProgrammedTaskTime": "21:30"}))
            (the name of a task can not be changed: remove the task and add another one)

                return:
                    bool (False if the manager is locked, if the task is unknown or if a value is bad: the task does not change)
        """
        success = False
        reason = "bad value"
        programmedTask = None

        if self.readOnly == False:
            with self._managerLock:
                programmedTask = self.get_programmed_task(name)

                if programmedTask is not None and self.check_attribute_type_conformity(updateData, dict) and updateData.get("programmedTaskName", name) == name:
                    # if a value is bad, the task takes back these values
                    backup = programmedTask.__dict__.copy()

                    try:
                        success = programmedTask.update(updateData)
                    except Exception as error:
                        reason = type(error).__name__

                    if success:
                        self._signaledFailures.discard(name)
                    else:
                        programmedTask.__dict__.update(backup)

            if success:
                self.emit_programmed_task_event("updated", programmedTask)
                self.save_programmed_tasks()
            elif programmedTask is None:
                self.emit_not_found_event(name)
            else:
                self.emit_programmed_task_event("failedUpdate", programmedTask, reason)

        return success

    def get_programmed_task(self, name: str):
        """
            method used for get a task: its state, its next execution, its last error...

                return:
                    ProgrammedTask (None if the task is unknown)
        """
        programmedTask = None

        if self.check_attribute_type_conformity(name, str):
            programmedTask = self._programmedTasks.get(name)

        return programmedTask

    def get_crashes_count(self, name: str):
        """
            method used for get the number of crashes of a task since its last success, or since the start of the program

                return:
                    int (0 if the task is unknown)
        """
        crashesCount = 0

        if self.get_programmed_task(name) is not None:
            crashesCount = self._crashesCounts.get(name, 0)

        return crashesCount

    def get_execution_duration(self, name: str):
        """
            method used for get the duration since the start of the action of a task

                return:
                    float (in seconds, 0.0 if the action is not in progress)
        """
        duration = 0.0

        if self.get_programmed_task(name) is not None:
            startTime = self._executions.get(name)

            if startTime is not None:
                duration = time.monotonic() - startTime

        return duration

    """file methods"""
    def load_programmed_tasks(self):
        """
            method used for load the tasks saved in programmedTasksFilePath, a task already in the manager does not change
            (called by start if it was not done, and to call again when a mod which has its own tasks is enabled)

                return:
                    bool (False if the manager is locked, if it has no file, or if the file can not be read)
        """
        success = False
        events = []

        if self.readOnly == False and self.programmedTasksFilePath != "":
            with self._managerLock:
                savedTasks = self.read_programmed_tasks_file()

                if savedTasks is not None:
                    self._unloadedProgrammedTasks = []

                    for savedTask in savedTasks:
                        events.extend(self.load_programmed_task(savedTask))

                    self._fileIsLoaded = True
                    success = True

            # after the lock: a long on_event never blocks the other threads
            for operation, programmedTask, reason, values in events:
                self.emit_programmed_task_event(operation, programmedTask, reason, **values)

            if success == False:
                self.emit_manager_event("failedLoad", "file not readable")

        return success

    def read_programmed_tasks_file(self):
        """
            method used by load_programmed_tasks for read the file

                return:
                    list ([] if the file does not exist yet, None if it can not be read)
        """
        savedTasks = None

        if FileTool.file_exists(self.programmedTasksFilePath):
            data = JsonFileTool.read_json_file(self.programmedTasksFilePath)

            if self.check_attribute_type_conformity(data, dict) and self.check_attribute_type_conformity(data.get("programmedTasks"), list):
                savedTasks = data["programmedTasks"]
        else:
            savedTasks = []

        return savedTasks

    def load_programmed_task(self, savedTask: dict):
        """
            method used by load_programmed_tasks for build again one task and add it
            (a task which can not be built is kept: it is written again in the file)

                return:
                    list of tuple (events to emit: name of the operation, task, reason, values)
        """
        events = []
        name = ""
        programmedTask = None

        if self.check_attribute_type_conformity(savedTask, dict) and self.check_attribute_type_conformity(savedTask.get("data"), dict) and self.check_attribute_type_conformity(savedTask.get("class"), str):
            savedName = savedTask["data"].get("programmedTaskName")

            # the file can be changed by hand: its texts are checked before being written in an event
            if ProgrammedTask.check_name_conformity(savedName):
                name = savedName
                programmedTask = self.get_programmed_task(name)

                if programmedTask is None:
                    programmedTask = self.classRegistry.create_instance_from_dict(savedTask["data"], savedTask["class"], awaitedClass=ProgrammedTask)

                    if programmedTask is not None:
                        # the program was stopped during the action: it will never end
                        programmedTask.cancel_execution()
                        self._programmedTasks[name] = programmedTask
                        events.append(("loaded", programmedTask, "", {}))

        if programmedTask is None:
            self._unloadedProgrammedTasks.append(savedTask)
            events.append(("failedLoadTask", None, "class unknown or bad data", {"targetProgrammedTaskName": name}))

        return events

    def save_programmed_tasks(self):
        """
            method used for save the tasks in programmedTasksFilePath, called by the manager after each change
            (if the file is not loaded yet, nothing is written: the save is done after load_programmed_tasks)

                return:
                    bool (False if the manager has no file, or if the file can not be written)
        """
        success = False
        isTried = False
        reason = "file not writable"

        if self.programmedTasksFilePath != "":
            with self._managerLock:
                self._saveIsNeeded = True

                if self._fileIsLoaded:
                    isTried = True

                    # an error in the class of a mod never stops the manager: the file does not change
                    try:
                        data = {"programmedTasks": self.get_tasks_to_save()}
                        success = JsonFileTool.write_json_file(self.programmedTasksFilePath, data)

                        if success == False:
                            if FolderTool.create_folder(os.path.dirname(self.programmedTasksFilePath), createParents=True):
                                success = JsonFileTool.write_json_file(self.programmedTasksFilePath, data)
                    except Exception as error:
                        reason = type(error).__name__

                    # after a failure too: the next try waits a little, see save_executions
                    self._lastSaveTime = time.monotonic()
                    self._saveIsNeeded = success == False

            if isTried and success == False:
                self.emit_manager_event("failedSave", reason)

        return success

    def get_tasks_to_save(self):
        """
            method used by save_programmed_tasks for get the content of the file

                return:
                    list of dict ([{"class": name of the class, "data": to_dict of the task}])
        """
        tasksToSave = []

        for name in self.programmedTasksNames:
            programmedTask = self._programmedTasks[name]
            tasksToSave.append({"class": self.classRegistry.get_class_name(programmedTask), "data": programmedTask.to_dict()})

        # the tasks which can not be built are written again without change
        return tasksToSave + self._unloadedProgrammedTasks

    def save_executions(self):
        """
            method used by the manager for save the last executions, at most one time by minute
            (a power cut can only lose the state of the last minute: the tasks done late are saved immediately, see launch_programmed_task)

                return:
                    bool (True if the file was written)
        """
        success = False

        if self._saveIsNeeded and self._fileIsLoaded:
            if self._lastSaveTime is None or time.monotonic() - self._lastSaveTime >= PROGRAMMED_TASK_MANAGER_SAVE_INTERVAL:
                success = self.save_programmed_tasks()

        return success

    """manager manipulation methods"""
    def start(self):
        """
            method used for start the manager in the background: it launches the tasks at their hour
            (the manager ends with the program)

                return:
                    bool (False if the manager is locked, already started, or if the computer refuses to start it)
        """
        success = False

        if self.readOnly == False and self.programmedTaskManagerIsRunning == False:
            if self._fileIsLoaded == False:
                self.load_programmed_tasks()

            # the first check waits for the end of the lock: "started" is always the first event
            with self._managerLock:
                if self.programmedTaskManagerIsRunning == False:
                    try:
                        # a new request for each start: the old one asked the end
                        self._stopRequest = threading.Event()

                        # daemon: the program can end without waiting for the manager
                        managerThread = threading.Thread(target=self.run_checks, args=(self._stopRequest,), daemon=True)
                        managerThread.start()
                        self._managerThread = managerThread
                        success = True
                    except Exception as error:
                        self.emit_manager_event("failedStart", type(error).__name__)

                    if success:
                        self.emit_manager_event("started")

        return success

    def stop(self, timeout: float = PROGRAMMED_TASK_MANAGER_STOP_TIMEOUT):
        """
            method used for stop the manager: no more task is launched, then the actions in progress have some seconds for end
            (timeout: maximum duration in seconds given to the actions in progress)

                return:
                    bool (True if the manager is stopped and if no action is in progress, False if it is locked, not started, or if an action is too long)
        """
        success = False

        if self.readOnly == False and self.programmedTaskManagerIsRunning and self.check_attribute_type_conformity(timeout, (int, float)):
            limit = time.monotonic() + timeout
            managerThread = self._managerThread
            self._stopRequest.set()

            # called by on_event during a check: the manager can not wait for its own end, it ends just after this check
            managerIsStopped = True

            if managerThread is not threading.current_thread():
                managerThread.join(max(0, limit - time.monotonic()))
                managerIsStopped = managerThread.is_alive() == False

            # both are done: a long check does not hide the actions in progress
            success = self.wait_executions(max(0, limit - time.monotonic())) and managerIsStopped

            if self._saveIsNeeded:
                self.save_programmed_tasks()

            if success:
                self.emit_manager_event("stopped")
            else:
                # the request stays: the manager launches nothing more
                self.emit_manager_event("failedStop", "work in progress")

        return success

    def wait_executions(self, timeout: float):
        """
            method used by stop for wait for the end of the actions in progress
            (an action which stops itself the manager is not waited: it would wait for itself)

                return:
                    bool (True if no other action is in progress)
        """
        success = True
        limit = time.monotonic() + timeout

        with self._managerLock:
            threads = list(self._actionsThreads)

        for thread in threads:
            # is_alive: an action which is not started yet can not be waited
            if thread is not threading.current_thread() and thread.is_alive():
                thread.join(max(0, limit - time.monotonic()))

                if thread.is_alive():
                    success = False

        return success

    def run_checks(self, stopRequest: threading.Event):
        """
            method executed in the background by start: it looks at the tasks each second until the stop

                return:
                    None
        """
        while stopRequest.is_set() == False:
            # the class of a mod can rewrite check: its error never stops the manager
            try:
                self.check()
            except Exception as error:
                self.write_log(f"check failed: {type(error).__name__}", "ERROR")

            # the wait ends immediately if the stop is asked
            stopRequest.wait(PROGRAMMED_TASK_MANAGER_INTERVAL)

    def check(self, currentDatetime: datetime = None):
        """
            method used for look one time at all the tasks and launch those whose hour has come, the manager does not need to be started
            (currentDatetime: None for the current datetime)

                return:
                    list(str) (names of the launched tasks)
        """
        launchedTasks = []
        currentDatetime = ProgrammedTask.get_current_datetime(currentDatetime)
        self.check_clock(currentDatetime)

        # the list is a copy: on_event can add or remove a task
        for name in self.programmedTasksNames:
            if self.check_programmed_task(name, currentDatetime):
                launchedTasks.append(name)

        self.save_executions()

        return launchedTasks

    def check_clock(self, currentDatetime: datetime):
        """
            method used by check for plan again the tasks if the clock of the computer went back
            (example: a computer which was wrongly in 2030 takes back the good hour, without this method its tasks would wait until 2030)

                return:
                    bool (True if the tasks are planned again)
        """
        isPlanned = False

        with self._managerLock:
            if self._lastCheckDatetime is not None and self._lastCheckDatetime - currentDatetime > timedelta(seconds=PROGRAMMED_TASK_MAXIMUM_DELAY):
                for programmedTask in self._programmedTasks.values():
                    programmedTask.update_next_execution_datetime(currentDatetime)

                self._saveIsNeeded = True
                isPlanned = True

            self._lastCheckDatetime = currentDatetime

        return isPlanned

    def check_programmed_task(self, name: str, currentDatetime: datetime):
        """
            method used by check for look at one task: a missed execution is forgotten, and a task whose hour has come is launched
            (an error in the class of a mod never stops the other tasks)

                return:
                    bool (True if the task is launched)
        """
        isLaunched = False
        programmedTask = self.get_programmed_task(name)

        if programmedTask is not None:
            try:
                if programmedTask.isExpired == False:
                    if programmedTask.is_missed(currentDatetime):
                        self.miss_programmed_task(name, currentDatetime)
                    elif programmedTask.is_due(currentDatetime):
                        isLaunched = self.launch_programmed_task(name, currentDatetime)
            except Exception as error:
                self.emit_failed_start_event("failedStartTask", name, programmedTask, type(error).__name__)

        return isLaunched

    """execution methods"""
    def run_programmed_task(self, name: str):
        """
            method used for launch a task immediately, asked by the user: its planned hour does not count

                return:
                    bool (False if the manager is locked, if the task or its action is unknown, if it is disabled or already in progress: an event tells why)
        """
        success = False

        if self.readOnly == False:
            if self.get_programmed_task(name) is not None:
                # asked by the user: a failure is always signaled
                self._signaledFailures.discard(name)
                success = self.launch_programmed_task(name, ProgrammedTask.get_current_datetime())
            else:
                self.emit_not_found_event(name)

        return success

    def miss_programmed_task(self, name: str, currentDatetime: datetime):
        """
            method used by check_programmed_task for forget an execution which was not done at its hour, and plan the next one

                return:
                    bool (False if the task is locked or was removed)
        """
        success = False
        missedIsoFormat = ""

        with self._managerLock:
            programmedTask = self.get_programmed_task(name)

            # an action too long: the executions planned during it are looked at after its end
            if programmedTask is not None and name not in self._executions:
                missedIsoFormat = programmedTask.programmedTaskNextExecutionDatetimeIsoFormat

                if programmedTask.skip_execution(currentDatetime):
                    self._saveIsNeeded = True
                    success = True

        if success:
            self.emit_programmed_task_event("missed", programmedTask, programmedTaskMissedDatetimeIsoFormat=missedIsoFormat)

        return success

    def launch_programmed_task(self, name: str, currentDatetime: datetime):
        """
            method used for execute the action of a task in the background

                return:
                    bool (False if the action is not launched: an event tells why)
        """
        isLaunched = False
        operation = "failedStartTask"
        reason = "task locked, disabled or already in progress"
        isDue = False
        thread = None

        with self._managerLock:
            programmedTask = self.get_programmed_task(name)

            if programmedTask is not None and name not in self._executions:
                function = self._actions.get(programmedTask.programmedTaskAction)

                if function is None:
                    operation = "actionNotFound"
                    reason = ""
                    isDue = programmedTask.is_due(currentDatetime)

                    # the next execution is tried again: the action can come back with its mod
                    if isDue:
                        programmedTask.skip_execution(currentDatetime)
                        self._saveIsNeeded = True

                elif programmedTask.start_execution(currentDatetime):
                    startTime = time.monotonic()
                    # daemon: the program can end without waiting for the action
                    thread = threading.Thread(target=self.execute_action, args=(name, programmedTask, function, startTime), daemon=True)
                    self._executions[name] = startTime
                    self._actionsThreads.append(thread)
                    self._signaledFailures.discard(name)
                    self._saveIsNeeded = True

        if thread is not None:
            # a task done late if it is missed: without this save, a power cut during the action would launch it two times
            if programmedTask.programmedTaskIsCaughtUp:
                self.save_programmed_tasks()

            # before the start of the thread: "started" is always before "executed"
            self.emit_programmed_task_event("startedTask", programmedTask)

            try:
                thread.start()
                isLaunched = True
            except Exception as error:
                self.end_programmed_task(name, programmedTask, type(error).__name__)
                self._actionsThreads.remove(thread)
                reason = type(error).__name__

        if isLaunched == False:
            self.emit_failed_start_event(operation, name, programmedTask, reason)

        return isLaunched

    def execute_action(self, name: str, programmedTask: ProgrammedTask, function, startTime: float):
        """
            method executed in the background by launch_programmed_task: it calls the function of the action, an error never leaves the method

                return:
                    None
        """
        errorName = ""

        try:
            function(**programmedTask.programmedTaskActionParameters)
        except BaseException as error:
            # BaseException: an action which calls sys.exit must not leave its task in progress
            # the text of the error can contain a secret: only its name is given
            errorName = type(error).__name__

        duration = time.monotonic() - startTime
        self.end_programmed_task(name, programmedTask, errorName)

        if errorName == "":
            self.emit_programmed_task_event("executed", programmedTask, programmedTaskDuration=duration)
        else:
            self.emit_programmed_task_event("crashed", programmedTask, programmedTaskErrorName=errorName)

        # after the events: stop waits for them too
        with self._managerLock:
            self._actionsThreads.remove(threading.current_thread())

    def end_programmed_task(self, name: str, programmedTask: ProgrammedTask, errorName: str = ""):
        """
            method used by the manager for write the end of an action in its task

                return:
                    None
        """
        with self._managerLock:
            # a class of error can have a very long name: the task must be ended anyway
            if programmedTask.end_execution(errorName) == False:
                programmedTask.end_execution("Exception")

            # the task can be removed during its action, and another one can have the same name
            if self.get_programmed_task(name) is programmedTask:
                if errorName == "":
                    self._crashesCounts[name] = 0
                else:
                    self._crashesCounts[name] = self._crashesCounts.get(name, 0) + 1

            self._executions.pop(name, None)
            self._saveIsNeeded = True

    """methods written by the user in its daughter"""
    def on_event(self, event: Event):
        """
            method called for each event and each error of the tasks and of the manager: written again for react to them (warn the user...)
            (the events of an action come from the thread of this action)

                return:
                    None
        """
        pass

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the manager
            (imported here and not at the beginning of the file: these events import the class ProgrammedTaskManager)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashed import ProgrammedTaskCrashed
        from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskExecuted import ProgrammedTaskExecuted
        from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskMissed import ProgrammedTaskMissed
        from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskStarted import ProgrammedTaskStarted
        from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskLoaded import ProgrammedTaskLoaded
        from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskRegistered import ProgrammedTaskRegistered
        from classes.events.programmedTaskEvents.programmedTaskStorageEvents.programmedTaskUnregistered import ProgrammedTaskUnregistered
        from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskUpdated import ProgrammedTaskUpdated
        from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStarted import ProgrammedTaskManagerStarted
        from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStopped import ProgrammedTaskManagerStopped
        from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedUpdateProgrammedTask import FailedUpdateProgrammedTask
        from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.failedStartProgrammedTask import FailedStartProgrammedTask
        from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskActionNotFound import ProgrammedTaskActionNotFound
        from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskNotFound import ProgrammedTaskNotFound
        from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedLoadProgrammedTask import FailedLoadProgrammedTask
        from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedRegisterProgrammedTask import FailedRegisterProgrammedTask
        from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStartProgrammedTaskManager import FailedStartProgrammedTaskManager
        from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStopProgrammedTaskManager import FailedStopProgrammedTaskManager
        from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedLoadProgrammedTaskManager import FailedLoadProgrammedTaskManager
        from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedSaveProgrammedTaskManager import FailedSaveProgrammedTaskManager

        return {
            # events of the tasks
            "registered": ProgrammedTaskRegistered,
            "unregistered": ProgrammedTaskUnregistered,
            "updated": ProgrammedTaskUpdated,
            "loaded": ProgrammedTaskLoaded,
            "startedTask": ProgrammedTaskStarted,
            "executed": ProgrammedTaskExecuted,
            "crashed": ProgrammedTaskCrashed,
            "missed": ProgrammedTaskMissed,
            "notFound": ProgrammedTaskNotFound,
            "actionNotFound": ProgrammedTaskActionNotFound,
            "failedRegister": FailedRegisterProgrammedTask,
            "failedUpdate": FailedUpdateProgrammedTask,
            "failedLoadTask": FailedLoadProgrammedTask,
            "failedStartTask": FailedStartProgrammedTask,

            # events of the manager
            "started": ProgrammedTaskManagerStarted,
            "stopped": ProgrammedTaskManagerStopped,
            "failedStart": FailedStartProgrammedTaskManager,
            "failedStop": FailedStopProgrammedTaskManager,
            "failedLoad": FailedLoadProgrammedTaskManager,
            "failedSave": FailedSaveProgrammedTaskManager
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the task

                return:
                    str
        """
        text = event.event
        name = getattr(event, "targetProgrammedTaskName", "")

        if name != "":
            text = f"{text}: {name}"

        # the most useful information of the event, if it has one
        for detail in [event.subEvent, getattr(event, "programmedTaskErrorName", ""), getattr(event, "programmedTaskMissedDatetimeIsoFormat", "")]:
            if detail != "":
                text = f"{text} ({detail})"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = BASIC_LOG_LEVEL

        if self.check_attribute_type_conformity(event, Error) or self.check_attribute_type_conformity(event, self.get_event_classes()["crashed"]):
            level = "ERROR"
        elif self.check_attribute_type_conformity(event, self.get_event_classes()["missed"]):
            level = "WARNING"

        return level

    def emit_event(self, event: Event):
        """
            method used for write an event in the log, then give it to on_event
            (an error in on_event never stops the manager: it is only written in the log)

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

    def emit_manager_event(self, operation: str, subEvent: str = ""):
        """
            method used for create an event about the manager and emit it
            (operation: key of get_event_classes, example: "started")

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_programmedTaskManager(self)

        return self.emit_event(event)

    def emit_programmed_task_event(self, operation: str, programmedTask: ProgrammedTask, subEvent: str = "", **values):
        """
            method used for create an event about a task and emit it
            (operation: key of get_event_classes, example: "executed")
            (programmedTask: None if the task is unknown)

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)

        # if the task is not a real one, the event stays without target
        if programmedTask is not None:
            event.set_target_from_programmedTask(programmedTask)

        return self.emit_event(event)

    def emit_not_found_event(self, name: str):
        """
            method used for signal that a task asked by the user is unknown

                return:
                    bool
        """
        targetName = ""

        # the names are written in the log: a line break would allow to write a false line
        if ProgrammedTask.check_name_conformity(name):
            targetName = name

        return self.emit_programmed_task_event("notFound", None, targetProgrammedTaskName=targetName)

    def emit_failed_start_event(self, operation: str, name: str, programmedTask: ProgrammedTask, subEvent: str = ""):
        """
            method used for signal that a task can not be launched, only one time until its next success: the manager tries again each second

                return:
                    bool (False if the failure is already signaled)
        """
        success = False

        if name not in self._signaledFailures:
            self._signaledFailures.add(name)
            success = self.emit_programmed_task_event(operation, programmedTask, subEvent)

        return success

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
            with self._managerLock:
                sourceName = self.programmedTaskManagerName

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
                    if key == "programmedTaskManagerName":
                        self.programmedTaskManagerName = updateData[key]
                        success = True

                    elif key == "programmedTasksFilePath":
                        self.programmedTasksFilePath = updateData[key]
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
            (only the settings are given: the tasks have their own file, and the actions are functions)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'programmedTaskManagerName': self.programmedTaskManagerName,
                    'programmedTasksFilePath': self.programmedTasksFilePath,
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
                    self.programmedTaskManagerName = data['programmedTaskManagerName']
                    self.programmedTasksFilePath = data['programmedTasksFilePath']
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
                programmedTaskManagerName: {self.programmedTaskManagerName}\n\
                programmedTasksFilePath: {self.programmedTasksFilePath}\n\
                logFilePath: {self.logFilePath}\n\
                actionsNames: {self.actionsNames}\n\
                programmedTasksNames: {self.programmedTasksNames}\n\
                programmedTaskManagerIsRunning: {self.programmedTaskManagerIsRunning}\n")
        else:
            return NOT_CONFORM_TEXT
