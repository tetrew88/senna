"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.programmedTasks.programmedTaskManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testProgrammedTasks import *

class CrashingTask(ProgrammedTask):
    """
        example of bad class of a mod: it can not tell if its hour has come
    """
    def is_missed(self, currentDatetime=None):
        raise RuntimeError("valeur-secrete")

class Test_programmedTaskManager_u(ProgrammedTasksTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManager

            heritage:
                ProgrammedTasksTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                properties
                check methods
                set_class_registry
                actions
                add_programmed_task
                add_programmed_task refused
                remove_programmed_task
                update_programmed_task
                launched task
                crashed task
                long name of error
                missed task
                task done late
                long action
                action not found
                locked task
                expired and disabled tasks
                task of a mod which crashes
                run_programmed_task
                thread refused by the computer
                task removed during its action
                clock which goes back
                save and load
                interrupted action
                tasks which can not be built
                file not readable
                file not loaded
                file not writable
                saves of the executions
                start and stop
                start refused by the computer
                stop with a long action
                stop asked by on_event and by an action
                error during a check
                locked manager
                event text and log level
                log
                update
                to_dict and from_dict
                __str__
    """

    coreClass = ProgrammedTaskManager

    def setUp(self):
        ProgrammedTasksTests.setUp(self)
        self.instance = ProgrammedTaskManager(programmedTaskManagerName="home", programmedTasksFilePath="tasks.json", logFilePath="tasks.log", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)
        self.manager = self.create_manager()
        self.addCleanup(self.manager.stop)

    def launch(self, task, delay: float = 0):
        """
            method used for do a check at the planned hour of a task and wait for the end of the actions

                return:
                    list(str) (names of the launched tasks)
        """
        launchedTasks = self.manager.check(self.get_due_datetime(task, delay))
        assert self.manager.wait_executions(30) == True

        return launchedTasks

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass) == True
        assert (self.instance.classType, self.instance.className) == ("ProgrammedTaskManager", "ProgrammedTaskManager")
        assert self.instance.isConform == True

    def test_creation(self):
        manager = ProgrammedTaskManager()
        assert (manager.programmedTaskManagerName, manager.programmedTasksFilePath, manager.logFilePath, manager.readOnly) == ("", "", "", True)
        assert (manager.actionsNames, manager.programmedTasksNames, manager.programmedTasksCount, manager.runningProgrammedTasksCount) == ([], [], 0, 0)
        assert manager.programmedTaskManagerIsRunning == False
        assert isinstance(manager.classRegistry, ClassRegistry)

        for values in ({"programmedTaskManagerName": 1}, {"programmedTasksFilePath": 1}, {"logFilePath": None}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                ProgrammedTaskManager(**values)

    def test_properties(self):
        names = ("programmedTaskManagerName", "programmedTasksFilePath", "logFilePath")

        for name in names:
            setattr(self.instance, name, "new")
            assert getattr(self.instance, name) == "new"
            with self.assertRaises(TypeError):
                setattr(self.instance, name, 1)

        for name in ("classRegistry", "actionsNames", "programmedTasksNames", "programmedTasksCount", "runningProgrammedTasksCount", "programmedTaskManagerIsRunning"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)

        self.instance.lock()
        for name in names:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, "locked")

    def test_check_methods(self):
        for name, badValue in [("programmedTaskManagerName", 1), ("programmedTasksFilePath", 1), ("logFilePath", 1), ("id", "bad")]:
            manager = ProgrammedTaskManager()
            assert getattr(manager, f"check_{name}_conformity")() == True
            setattr(manager, f"_{name}", badValue)
            assert getattr(manager, f"check_{name}_conformity")() == False
            assert manager.check_attributes_conformity() == False
            assert (manager.to_dict(), str(manager)) == ({}, NOT_CONFORM_TEXT)

    def test_set_class_registry(self):
        registry = ClassRegistry(readOnly=False)
        assert self.manager.set_class_registry(registry) == True
        assert self.manager.classRegistry is registry
        assert self.manager.set_class_registry("registry") == False
        assert ProgrammedTaskManager().set_class_registry(registry) == False

    def test_actions(self):
        assert self.manager.actionsNames == ["crash", "wait", "write"]

        # a name already used is replaced only if it is asked
        assert self.manager.add_action("write", self.crash) == False
        assert self.manager.add_action("write", self.crash, replaceAction=True) == True
        assert self.manager.add_action("new", "not a function") == self.manager.add_action("", self.write) == self.manager.add_action("two\nlines", self.write) == False
        assert self.manager.remove_action("write") == True
        assert self.manager.remove_action("write") == False
        assert self.manager.actionsNames == ["crash", "wait"]

    def test_add_programmed_task(self):
        task = self.create_task()
        assert self.manager.add_programmed_task(task) == True
        assert self.manager.get_programmed_task("shutters") is task
        assert (self.manager.programmedTasksNames, self.manager.programmedTasksCount) == (["shutters"], 1)
        assert (self.manager.events[0].targetProgrammedTaskName, self.manager.events[0].targetProgrammedTaskAction) == ("shutters", "write")
        assert self.manager.get_events_names() == ["ProgrammedTaskRegistered"]
        assert len(JsonFileTool.read_json_file(self.filePath)["programmedTasks"]) == 1
        assert self.manager.get_programmed_task("unknown") is self.manager.get_programmed_task(["shutters"]) is None

    def test_add_programmed_task_refused(self):
        self.manager.add_programmed_task(self.create_task())
        self.manager.events.clear()
        notConform = self.create_task("bins")
        notConform._programmedTaskIsCaughtUp = "bad"

        for task, reason in [(self.create_task(), "name already used"), (self.create_task(""), "task without name"), (self.create_task("bins", readOnly=True), "task locked"),
                             (notConform, "task not conform"), ("bins", "not a programmed task"), (None, "not a programmed task"),
                             (CrashingTask(programmedTaskName="bins", readOnly=False), "class unknown by the registry")]:
            assert self.manager.get_register_error(task) == reason
            assert self.manager.add_programmed_task(task) == False
            assert [event.subEvent for event in self.manager.events] == [reason]
            assert self.manager.get_events_names() == ["FailedRegisterProgrammedTask"]

        # without file, the class does not need to be known
        manager = ProgrammedTaskManager(readOnly=False)
        assert manager.add_programmed_task(CrashingTask(programmedTaskName="bins", readOnly=False)) == True

        # the same name added by another thread just after the first look
        with mock.patch.object(self.manager, "get_register_error", return_value=""):
            assert self.manager.add_programmed_task(self.create_task()) == False
        assert self.manager.events[0].subEvent == "name already used"

    def test_remove_programmed_task(self):
        self.manager.add_programmed_task(self.create_task())
        self.manager.events.clear()
        assert self.manager.remove_programmed_task("shutters") == True
        assert self.manager.remove_programmed_task("shutters") == False
        assert self.manager.remove_programmed_task(1) == False
        assert [event.targetProgrammedTaskName for event in self.manager.events] == ["shutters", "shutters", ""]
        assert self.manager.get_events_names() == ["ProgrammedTaskUnregistered", "ProgrammedTaskNotFound", "ProgrammedTaskNotFound"]
        assert JsonFileTool.read_json_file(self.filePath) == {"programmedTasks": []}

    def test_update_programmed_task(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        self.manager.events.clear()
        assert self.manager.update_programmed_task("shutters", {"intervalProgrammedTaskSeconds": 60, "programmedTaskName": "shutters"}) == True
        assert task.intervalProgrammedTaskSeconds == 60
        assert JsonFileTool.read_json_file(self.filePath)["programmedTasks"][0]["data"]["intervalProgrammedTaskSeconds"] == 60

        # a bad value: nothing changes, even the good values given with it
        before = task.to_dict()
        assert self.manager.update_programmed_task("shutters", {"programmedTaskAction": "crash", "programmedTaskIsCaughtUp": "bad"}) == False
        assert self.manager.update_programmed_task("shutters", {"programmedTaskName": "bins"}) == False
        assert self.manager.update_programmed_task("shutters", "bad") == False
        assert task.to_dict() == before
        assert self.manager.update_programmed_task("bins", {}) == False
        assert [event.subEvent for event in self.manager.events] == ["", "TypeError", "bad value", "bad value", ""]
        assert self.manager.get_events_names() == ["ProgrammedTaskUpdated", *["FailedUpdateProgrammedTask"] * 3, "ProgrammedTaskNotFound"]

    def test_launched_task(self):
        task = self.create_task(programmedTaskActionParameters={"room": "kitchen"})
        self.manager.add_programmed_task(task)
        self.manager.events.clear()
        assert self.launch(task, -1) == []
        assert self.launch(task) == ["shutters"]
        assert self.calls == [{"room": "kitchen"}]
        assert (task.programmedTaskState, task.programmedTaskExecutionsCount) == (PROGRAMMED_TASK_WAITING, 1)
        assert self.manager.events[1].programmedTaskDuration >= 0
        assert self.manager.get_events_names() == ["ProgrammedTaskStarted", "ProgrammedTaskExecuted"]
        assert (self.manager.runningProgrammedTasksCount, self.manager.get_execution_duration("shutters")) == (0, 0.0)

    def test_crashed_task(self):
        task = self.create_task(action="crash")
        other = self.create_task("bins")
        self.manager.add_programmed_task(task)
        self.manager.add_programmed_task(other)
        self.manager.events.clear()
        self.launch(other, 1)
        assert self.calls == [{}]
        assert (task.programmedTaskState, task.programmedTaskLastErrorName, self.manager.get_crashes_count("shutters")) == (PROGRAMMED_TASK_CRASHED, "ZeroDivisionError", 1)
        crashes = [event for event in self.manager.events if type(event).__name__ == "ProgrammedTaskCrashed"]
        assert [(event.targetProgrammedTaskName, event.programmedTaskErrorName) for event in crashes] == [("shutters", "ZeroDivisionError")]

        # the next execution is still planned, and a success forgets the crashes
        self.launch(task)
        assert self.manager.get_crashes_count("shutters") == 2
        self.manager.add_action("crash", self.write, replaceAction=True)
        self.launch(task)
        assert (self.manager.get_crashes_count("shutters"), self.manager.get_crashes_count("unknown")) == (0, 0)

    def test_long_name_of_error(self):
        def crash():
            raise type("E" * 200, (Exception,), {})()

        self.manager.add_action("crash", crash, replaceAction=True)
        task = self.create_task(action="crash")
        self.manager.add_programmed_task(task)
        self.launch(task)
        assert (task.programmedTaskState, task.programmedTaskLastErrorName) == (PROGRAMMED_TASK_CRASHED, "Exception")

    def test_missed_task(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        self.manager.events.clear()
        planned = task.programmedTaskNextExecutionDatetimeIsoFormat
        assert self.launch(task, 61) == []
        assert (self.calls, self.manager.events[0].programmedTaskMissedDatetimeIsoFormat) == ([], planned)
        assert self.manager.get_events_names() == ["ProgrammedTaskMissed"]
        assert task.programmedTaskNextExecutionDatetimeIsoFormat > planned

        # removed since the look, or locked
        assert self.manager.miss_programmed_task("unknown", self.get_due_datetime(task)) == False
        task.lock()
        assert self.launch(task, 61) == []
        assert self.manager.events == []

    def test_task_done_late(self):
        task = self.create_task(programmedTaskIsCaughtUp=True)
        self.manager.add_programmed_task(task)

        # saved before the action: a power cut never launches it two times
        with mock.patch.object(self.manager, "save_programmed_tasks", wraps=self.manager.save_programmed_tasks) as save:
            assert self.launch(task, 7200) == ["shutters"]
            assert save.call_count == 1
        assert self.calls == [{}]
        assert JsonFileTool.read_json_file(self.filePath)["programmedTasks"][0]["data"]["programmedTaskState"] == PROGRAMMED_TASK_RUNNING

    def test_long_action(self):
        task = self.create_task(action="wait")
        self.manager.add_programmed_task(task)
        self.manager.events.clear()
        assert self.manager.check(self.get_due_datetime(task)) == ["shutters"]
        assert (self.manager.runningProgrammedTasksCount, task.programmedTaskState) == (1, PROGRAMMED_TASK_RUNNING)
        assert self.manager.get_execution_duration("shutters") > 0
        assert self.manager.get_execution_duration("unknown") == 0.0

        # never launched two times at the same moment, and not missed before its end
        assert self.manager.check(self.get_due_datetime(task)) == self.manager.check(self.get_due_datetime(task, 100)) == []
        assert self.manager.run_programmed_task("shutters") == False
        assert self.manager.wait_executions(0.01) == False
        self.endRequest.set()
        assert self.manager.wait_executions(30) == True
        assert self.manager.get_events_names() == ["ProgrammedTaskStarted", "FailedStartProgrammedTask", "ProgrammedTaskExecuted"]
        assert self.launch(task, 100) == []
        assert self.manager.get_events_names() == ["ProgrammedTaskMissed"]

    def test_action_not_found(self):
        task = self.create_task(action="unknown")
        self.manager.add_programmed_task(task)
        self.manager.events.clear()

        # signaled only one time, the next execution is tried again
        for number in range(3):
            planned = task.programmedTaskNextExecutionDatetime
            assert self.launch(task) == []
            assert task.programmedTaskNextExecutionDatetime > planned
        assert self.manager.get_events_names() == ["ProgrammedTaskActionNotFound"]

        # asked by the user: always signaled, and the planned execution does not change
        planned = task.programmedTaskNextExecutionDatetime
        assert self.manager.run_programmed_task("shutters") == False
        assert task.programmedTaskNextExecutionDatetime == planned
        assert self.manager.get_events_names() == ["ProgrammedTaskActionNotFound"]

        # the mod which has the action comes back
        assert self.manager.add_action("unknown", self.write) == True
        assert self.launch(task) == ["shutters"]

    def test_locked_task(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        task.lock()
        self.manager.events.clear()
        assert self.launch(task) == self.launch(task) == []
        assert self.manager.get_events_names() == ["FailedStartProgrammedTask"]
        task.unlock()
        assert self.launch(task) == ["shutters"]

    def test_expired_and_disabled_tasks(self):
        task = self.create_task(timeToLive=1)
        self.manager.add_programmed_task(task)
        planned = self.get_due_datetime(task, 100)
        with mock.patch.object(IntervalProgrammedTask, "isExpired", new_callable=mock.PropertyMock, return_value=True):
            assert self.manager.check(planned) == []
        disabled = self.create_task("bins", isActive=False)
        self.manager.add_programmed_task(disabled)
        self.manager.events.clear()
        assert self.manager.check_programmed_task("bins", planned) == self.manager.check_programmed_task("unknown", planned) == False
        assert self.manager.events == []

    def test_task_of_a_mod_which_crashes(self):
        manager = self.create_manager(programmedTasksFilePath="")
        good = self.create_task()
        manager.add_programmed_task(CrashingTask(programmedTaskName="bad", readOnly=False))
        manager.add_programmed_task(good)
        manager.events.clear()
        assert manager.check(self.get_due_datetime(good)) == ["shutters"]
        assert manager.wait_executions(30) == True
        manager.check()
        assert [event.subEvent for event in manager.events] == ["RuntimeError", "", ""]
        assert manager.get_events_names() == ["FailedStartProgrammedTask", "ProgrammedTaskStarted", "ProgrammedTaskExecuted"]

    def test_run_programmed_task(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        self.manager.events.clear()
        assert self.manager.run_programmed_task("shutters") == True
        assert self.manager.wait_executions(30) == True
        assert self.calls == [{}]
        assert self.manager.run_programmed_task("unknown") == False
        assert self.manager.update_programmed_task("shutters", {"isActive": False}) == True
        assert self.manager.run_programmed_task("shutters") == False
        assert self.manager.get_events_names() == ["ProgrammedTaskStarted", "ProgrammedTaskExecuted", "ProgrammedTaskNotFound", "ProgrammedTaskUpdated", "FailedStartProgrammedTask"]

        # removed by another thread just before the launch
        assert self.manager.launch_programmed_task("unknown", self.get_due_datetime(task)) == False

    def test_thread_refused_by_the_computer(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        self.manager.events.clear()
        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("valeur-secrete")):
            assert self.manager.run_programmed_task("shutters") == False
        assert (task.programmedTaskState, self.manager.runningProgrammedTasksCount) == (PROGRAMMED_TASK_CRASHED, 0)
        assert self.manager.events[1].subEvent == "RuntimeError"
        assert self.manager.get_events_names() == ["ProgrammedTaskStarted", "FailedStartProgrammedTask"]
        assert self.manager.run_programmed_task("shutters") == True

    def test_task_removed_during_its_action(self):
        self.manager.add_programmed_task(self.create_task(action="wait"))
        self.manager.events.clear()
        assert self.manager.run_programmed_task("shutters") == True
        assert self.manager.remove_programmed_task("shutters") == True
        self.endRequest.set()
        assert self.manager.wait_executions(30) == True
        assert self.manager._crashesCounts == {}
        assert self.manager.get_events_names() == ["ProgrammedTaskStarted", "ProgrammedTaskUnregistered", "ProgrammedTaskExecuted"]

    def test_clock_which_goes_back(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        now = datetime.now(timezone.utc)
        future = now + timedelta(days=1500)
        self.manager.check(future)
        assert task.programmedTaskNextExecutionDatetime > future

        # a small correction of the clock changes nothing
        assert self.manager.check_clock(future - timedelta(seconds=30)) == False
        assert self.manager.check_clock(now) == True
        assert task.programmedTaskNextExecutionDatetime <= now + timedelta(hours=1)

    def test_save_and_load(self):
        task = self.create_task(programmedTaskActionParameters={"room": "kitchen"})
        daily = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", programmedTaskName="bins", readOnly=False)
        self.manager.add_programmed_task(task)
        self.manager.add_programmed_task(daily)
        manager = self.create_manager()
        assert manager.programmedTasksNames == ["bins", "shutters"]
        assert manager.get_programmed_task("bins") == daily and manager.get_programmed_task("shutters") == task
        assert (type(manager.get_programmed_task("bins")), type(manager.get_programmed_task("shutters"))) == (DailyProgrammedTask, IntervalProgrammedTask)

        # a task already in the manager does not change
        known = manager.get_programmed_task("bins")
        assert manager.load_programmed_tasks() == True
        assert manager.get_programmed_task("bins") is known
        assert manager.get_events_names() == []

        # new folder
        path = os.path.join(self.directory, "new", "folder", "tasks.json")
        manager.programmedTasksFilePath = path
        assert manager.save_programmed_tasks() == False
        assert manager.load_programmed_tasks() == manager.save_programmed_tasks() == True
        assert len(JsonFileTool.read_json_file(path)["programmedTasks"]) == 2

        # without file
        manager.programmedTasksFilePath = ""
        assert manager.load_programmed_tasks() == manager.save_programmed_tasks() == False

    def test_interrupted_action(self):
        task = self.create_task()
        task.start_execution()
        JsonFileTool.write_json_file(self.filePath, {"programmedTasks": [{"class": "IntervalProgrammedTask", "data": task.to_dict()}]})
        manager = self.create_manager()
        assert manager.get_programmed_task("shutters").programmedTaskState == PROGRAMMED_TASK_WAITING

    def test_tasks_which_can_not_be_built(self):
        task = self.create_task()
        unknown = {"class": "TaskOfADisabledMod", "data": {**task.to_dict(), "programmedTaskName": "rain"}}
        savedTasks = [unknown, "bad", {"class": "IntervalProgrammedTask", "data": {"programmedTaskName": "two\nlines"}}, {"class": "MainClass", "data": {"programmedTaskName": "other"}}]
        JsonFileTool.write_json_file(self.filePath, {"programmedTasks": savedTasks})

        manager = TestedTaskManager(programmedTasksFilePath=self.filePath, readOnly=False)
        assert manager.load_programmed_tasks() == True
        assert [event.targetProgrammedTaskName for event in manager.events] == ["rain", "", "", "other"]
        assert set(manager.get_events_names()) == {"FailedLoadProgrammedTask"}
        assert manager.programmedTasksNames == []

        # they stay in the file, and come back with their mod
        assert manager.add_programmed_task(task) == True
        assert JsonFileTool.read_json_file(self.filePath)["programmedTasks"][1:] == savedTasks

        class TaskOfADisabledMod(IntervalProgrammedTask):
            pass

        assert manager.classRegistry.register_class(TaskOfADisabledMod) == True
        assert manager.load_programmed_tasks() == True
        assert type(manager.get_programmed_task("rain")) is TaskOfADisabledMod

    def test_file_not_readable(self):
        for text in ("{bad json", "[]", '{"programmedTasks": 1}'):
            with open(self.filePath, "w") as file:
                file.write(text)

            manager = TestedTaskManager(programmedTasksFilePath=self.filePath, readOnly=False)
            assert manager.load_programmed_tasks() == False
            assert manager.get_events_names() == ["FailedLoadProgrammedTaskManager"]

            # the file is never replaced: the user can repair it
            assert manager.add_programmed_task(self.create_task()) == True
            assert manager.save_programmed_tasks() == False
            with open(self.filePath) as file:
                assert file.read() == text

    def test_file_not_loaded(self):
        self.manager.add_programmed_task(self.create_task())
        manager = TestedTaskManager(programmedTasksFilePath=self.filePath, readOnly=False)
        assert manager.add_programmed_task(self.create_task("bins")) == True
        assert manager.save_executions() == False
        assert manager.load_programmed_tasks() == True

        # the first save has now the old tasks and the new one
        assert manager.save_executions() == True
        assert len(JsonFileTool.read_json_file(self.filePath)["programmedTasks"]) == 2

    def test_file_not_writable(self):
        self.manager.add_programmed_task(self.create_task())
        self.manager.events.clear()

        with mock.patch.object(JsonFileTool, "write_json_file", return_value=False):
            assert self.manager.save_programmed_tasks() == False
        with mock.patch.object(FolderTool, "create_folder", return_value=False), mock.patch.object(JsonFileTool, "write_json_file", return_value=False):
            assert self.manager.save_programmed_tasks() == False
        # class of a mod which crashes
        with mock.patch.object(IntervalProgrammedTask, "to_dict", side_effect=RuntimeError("valeur-secrete")):
            assert self.manager.save_programmed_tasks() == False
        assert [event.subEvent for event in self.manager.events] == ["file not writable", "file not writable", "RuntimeError"]
        assert self.manager.get_events_names() == ["FailedSaveProgrammedTaskManager"] * 3
        assert len(JsonFileTool.read_json_file(self.filePath)["programmedTasks"]) == 1

    def test_saves_of_the_executions(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        self.launch(task)

        # at most one save by minute
        assert self.manager.save_executions() == False
        self.manager._lastSaveTime -= PROGRAMMED_TASK_MANAGER_SAVE_INTERVAL
        assert self.manager.save_executions() == True
        assert self.manager.save_executions() == False
        assert JsonFileTool.read_json_file(self.filePath)["programmedTasks"][0]["data"]["programmedTaskExecutionsCount"] == 1

    def test_start_and_stop(self):
        self.manager.add_programmed_task(self.create_task())
        manager = TestedTaskManager(programmedTasksFilePath=self.filePath, readOnly=False)
        self.addCleanup(manager.stop)
        assert manager.stop() == False
        assert manager.start() == True
        assert (manager.programmedTaskManagerIsRunning, manager.programmedTasksNames) == (True, ["shutters"])
        assert manager.start() == False
        assert manager.stop("bad") == False
        assert manager.stop(30) == True
        assert manager.programmedTaskManagerIsRunning == False
        assert manager.get_events_names() == ["ProgrammedTaskLoaded", "ProgrammedTaskManagerStarted", "ProgrammedTaskManagerStopped"]

        # started again, and the last execution is saved by the stop
        manager.add_action("write", self.write)
        assert manager.start() == manager.run_programmed_task("shutters") == manager.stop(30) == True
        assert JsonFileTool.read_json_file(self.filePath)["programmedTasks"][0]["data"]["programmedTaskExecutionsCount"] == 1

        # started by another thread during the loading
        with mock.patch.object(TestedTaskManager, "programmedTaskManagerIsRunning", new_callable=mock.PropertyMock, side_effect=[False, True]):
            assert manager.start() == False

    def test_start_refused_by_the_computer(self):
        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("valeur-secrete")):
            assert self.manager.start() == False
        assert self.manager.events[0].subEvent == "RuntimeError"
        assert self.manager.get_events_names() == ["FailedStartProgrammedTaskManager"]

    def test_stop_with_a_long_action(self):
        self.manager.add_programmed_task(self.create_task(action="wait"))
        assert self.manager.start() == self.manager.run_programmed_task("shutters") == True
        self.manager.events.clear()
        assert self.manager.stop(0.2) == False
        assert self.manager.get_events_names() == ["FailedStopProgrammedTaskManager"]
        self.endRequest.set()
        assert self.manager.wait_executions(30) == True

    def test_stop_asked_by_on_event_and_by_an_action(self):
        results = []
        task = self.create_task(action="stop")
        self.manager.add_programmed_task(task)
        self.manager.add_action("stop", lambda: results.append(self.manager.stop(30)))
        assert self.manager.start() == self.manager.run_programmed_task("shutters") == True
        assert self.manager.wait_executions(30) == True
        assert results == [True]
        self.manager._managerThread.join(30)

        # on_event called during a check
        self.manager.on_event = lambda event: results.append(self.manager.stop(30)) if type(event).__name__ == "ProgrammedTaskMissed" else None
        task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc) - timedelta(hours=2)
        assert self.manager.start() == True
        self.manager._managerThread.join(30)
        assert (results, self.manager.programmedTaskManagerIsRunning) == ([True, True], False)

    def test_error_during_a_check(self):
        stopRequest = threading.Event()

        def crash():
            stopRequest.set()
            raise RuntimeError("valeur-secrete")

        self.manager.logFilePath = os.path.join(self.directory, "tasks.log")
        with mock.patch.object(self.manager, "check", side_effect=crash):
            self.manager.run_checks(stopRequest)
        text = LogFileTool.read_file(self.manager.logFilePath)
        assert "check failed: RuntimeError" in text and "valeur-secrete" not in text

    def test_locked_manager(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        self.manager.events.clear()
        self.manager.lock()
        assert self.manager.add_action("new", self.write) == self.manager.remove_action("write") == False
        assert self.manager.remove_programmed_task("shutters") == self.manager.update_programmed_task("shutters", {}) == self.manager.run_programmed_task("shutters") == False
        assert self.manager.load_programmed_tasks() == self.manager.start() == self.manager.stop() == False
        assert self.manager.get_register_error(self.create_task("bins")) == "manager locked"
        assert self.manager.events == []

        # locked after its start: its tasks continue
        assert self.launch(task) == ["shutters"]
        self.manager.unlock()

    def test_event_text_and_log_level(self):
        classes = self.manager.get_event_classes()

        for operation, values, text, level in [("executed", {"targetProgrammedTaskName": "shutters"}, "programmed task executed: shutters", "INFO"),
                                               ("crashed", {"targetProgrammedTaskName": "shutters", "programmedTaskErrorName": "OSError"}, "programmed task crashed: shutters (OSError)", "ERROR"),
                                               ("missed", {"programmedTaskMissedDatetimeIsoFormat": "2026-12-26T21:00:00+00:00"}, "programmed task missed (2026-12-26T21:00:00+00:00)", "WARNING"),
                                               ("failedLoad", {"subEvent": "file not readable"}, "failed load programmed task manager (file not readable)", "ERROR"),
                                               ("started", {}, "programmed task manager started", "INFO")]:
            event = classes[operation](**values)
            assert (self.manager.get_event_text(event), self.manager.get_event_log_level(event)) == (text, level)

    def test_log(self):
        path = os.path.join(self.directory, "logs", "tasks.log")
        manager = ProgrammedTaskManager(logFilePath=path, readOnly=False)
        assert manager.write_log("first") == True
        manager.programmedTaskManagerName = "home"
        assert manager.write_log("second", "ERROR") == True
        with mock.patch.object(LogFileTool, "is_log_rotation_needed", return_value=True), mock.patch.object(LogFileTool, "rotate_log_file") as rotate:
            manager.write_log("third")
            assert rotate.call_count == 1
        text = LogFileTool.read_file(path)
        assert "ProgrammedTaskManager" in text and "home" in text and "second" in text
        assert ProgrammedTaskManager().write_log("nothing") == False

        # an error in on_event is only written
        def on_event(event):
            raise RuntimeError("valeur-secrete")

        manager.on_event = on_event
        assert manager.emit_manager_event("started") == False
        assert "on_event failed: RuntimeError" in LogFileTool.read_file(path)
        assert ProgrammedTaskManager().emit_manager_event("started") == True

        with mock.patch.object(LogFileTool, "append_log_entry", return_value=False), mock.patch.object(FolderTool, "create_folder", return_value=False):
            assert manager.write_log("lost") == False

    def test_update(self):
        assert self.instance.update({"programmedTaskManagerName": "new", "programmedTasksFilePath": "new.json", "logFilePath": "new.log", "unknown": 1, "priority": 3}) == True
        assert (self.instance.programmedTaskManagerName, self.instance.programmedTasksFilePath, self.instance.logFilePath, self.instance.priority) == ("new", "new.json", "new.log", 3)
        assert self.instance.update({"unknown": 1}) == self.instance.update("bad") == False
        self.instance.lock()
        assert self.instance.update({"logFilePath": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["programmedTaskManagerName"], data["programmedTasksFilePath"], data["logFilePath"]) == ("home", "tasks.json", "tasks.log")
        manager = ProgrammedTaskManager(readOnly=False)
        assert manager.from_dict(data) == True
        assert manager.to_dict() == data

        for badData in ("bad", {**data, "logFilePath": 1}, {"programmedTaskManagerName": "new"}):
            assert manager.from_dict(badData) == False
            assert manager.to_dict() == data
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert manager.from_dict(data) == False
        assert ProgrammedTaskManager().from_dict(data) == False

    def test__str__(self):
        text = str(self.manager)
        assert "actionsNames: ['crash', 'wait', 'write']" in text and "programmedTaskManagerIsRunning: False" in text
