"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedCheckProgrammedTasks import FailedCheckProgrammedTasks
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStarted import ProgrammedTaskMonitorStarted
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStopped import ProgrammedTaskMonitorStopped
from classes.monitors.programmedTaskMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testProgrammedTasks import *

class Test_programmedTaskMonitor_u(ProgrammedTasksTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitor

            heritage:
                ProgrammedTasksTests
                CommonClassTests_u

            attributes:
                manager: manager of the watched task shutters
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by the on_event of the monitor

            test list (in addition to the inherited tests):
                class conformity
                creation
                properties
                set_programmed_task_manager
                monitor without manager
                blocked task
                maximum duration written again
                late task
                task launched in time
                tasks which are not awaited
                repeated crashes
                changed problem
                removed task
                error during a check
                start and stop
                event text and log level
                __str__
    """

    coreClass = ProgrammedTaskMonitor

    def setUp(self):
        ProgrammedTasksTests.setUp(self)
        self.manager = self.create_manager()
        self.task = self.create_task()
        self.manager.add_programmed_task(self.task)
        self.monitor = ProgrammedTaskMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        assert self.monitor.set_programmed_task_manager(self.manager) == True
        self.events = []
        self.monitor.on_event = self.events.append

    def check(self):
        """
            method used for do a check and get its new events

                return:
                    list of tuple (class of the event, name of the task)
        """
        self.events.clear()
        self.monitor.check()

        return [(type(event), event.targetProgrammedTaskName) for event in self.events]

    def make_late(self, delay: float = 90):
        """
            method used for exceed the hour of the task, as if the monitor saw it since some seconds
        """
        self.task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc) - timedelta(seconds=delay)
        assert self.check() == []
        planned, startTime = self.monitor._lateExecutions["shutters"]
        self.monitor._lateExecutions["shutters"] = (planned, startTime - delay)

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor) == True

    def test_creation(self):
        monitor = ProgrammedTaskMonitor()
        assert monitor.programmedTaskManager is None
        assert (monitor.monitorInterval, monitor.monitorProgrammedTaskCount, monitor.monitorProblemCount, monitor.get_problems()) == (MONITOR_INTERVAL, 0, 0, {})

        with self.assertRaises(TypeError):
            ProgrammedTaskMonitor(monitorName=1)

    def test_properties(self):
        assert self.monitor.programmedTaskManager is self.manager

        for name in ["programmedTaskManager", "monitorProgrammedTaskCount", "monitorProblemCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_set_programmed_task_manager(self):
        assert self.monitor.check() == True
        assert self.monitor.monitorProgrammedTaskCount == 1
        assert self.monitor.set_programmed_task_manager(None) == False
        assert self.monitor.monitorProgrammedTaskCount == 1

        # the tasks of the previous manager are forgotten
        assert self.monitor.set_programmed_task_manager(ProgrammedTaskManager()) == True
        assert self.monitor.monitorProgrammedTaskCount == 0
        assert ProgrammedTaskMonitor().set_programmed_task_manager(self.manager) == False

    def test_monitor_without_manager(self):
        assert ProgrammedTaskMonitor(readOnly=False).check() == False

    def test_blocked_task(self):
        self.manager.update_programmed_task("shutters", {"programmedTaskAction": "wait"})
        assert self.manager.run_programmed_task("shutters") == True
        assert self.check() == []
        self.manager._executions["shutters"] -= PROGRAMMED_TASK_BLOCKED_DURATION
        assert self.check() == [(ProgrammedTaskBlocked, "shutters")]
        assert self.events[0].programmedTaskDuration >= PROGRAMMED_TASK_BLOCKED_DURATION
        assert (self.monitor.get_problems(), self.monitor.monitorProblemCount) == ({"shutters": PROGRAMMED_TASK_BLOCKED_PROBLEM}, 1)

        # signaled only one time, but the check is still bad
        assert self.check() == []
        assert self.monitor.check() == False

        self.endRequest.set()
        assert self.manager.wait_executions(30) == True
        assert self.check() == [(ProgrammedTaskRecovered, "shutters")]
        assert self.events[0].programmedTaskProblem == PROGRAMMED_TASK_BLOCKED_PROBLEM
        assert self.monitor.check() == True

    def test_maximum_duration_written_again(self):
        class ShortMonitor(ProgrammedTaskMonitor):
            def get_maximum_duration(self, programmedTask):
                return 0.001

        monitor = ShortMonitor(readOnly=False)
        monitor.set_programmed_task_manager(self.manager)
        self.manager.update_programmed_task("shutters", {"programmedTaskAction": "wait"})
        self.manager.run_programmed_task("shutters")
        time.sleep(0.05)
        assert monitor.check() == False
        assert monitor.get_problems() == {"shutters": PROGRAMMED_TASK_BLOCKED_PROBLEM}

    def test_late_task(self):
        self.make_late()
        assert self.check() == [(ProgrammedTaskLate, "shutters")]
        assert (self.events[0].subEvent, self.monitor.get_problems()) == ("manager stopped", {"shutters": PROGRAMMED_TASK_LATE_PROBLEM})
        assert self.events[0].programmedTaskDelay >= 90

        # the manager works again: it plans the next execution
        self.manager.check()
        assert self.check() == [(ProgrammedTaskRecovered, "shutters")]

        # the manager works but the task is locked
        self.make_late()
        with mock.patch.object(TestedTaskManager, "programmedTaskManagerIsRunning", new_callable=mock.PropertyMock, return_value=True):
            assert self.check() == [(ProgrammedTaskLate, "shutters")]
        assert self.events[0].subEvent == ""

    def test_task_launched_in_time(self):
        # hour just exceeded: the manager has the time to launch the task
        self.task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc) - timedelta(hours=8)
        assert self.check() == self.check() == []

        # another execution: the duration starts again
        self.make_late()
        self.task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc)
        assert self.check() == []

    def test_tasks_which_are_not_awaited(self):
        self.make_late()
        self.task.isActive = False
        self.task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc) - timedelta(hours=8)
        assert self.check() == []
        self.task._isActive = True
        self.task._programmedTaskNextExecutionDatetime = None
        assert self.check() == []
        assert self.monitor._lateExecutions == {}

    def test_repeated_crashes(self):
        self.manager.update_programmed_task("shutters", {"programmedTaskAction": "crash"})

        for number in range(PROGRAMMED_TASK_MAXIMUM_CRASHES):
            assert self.check() == []
            self.manager.run_programmed_task("shutters")
            assert self.manager.wait_executions(30) == True

        assert self.check() == [(ProgrammedTaskCrashedRepeatedly, "shutters")]
        assert (self.events[0].programmedTaskCrashesCount, self.events[0].subEvent) == (3, "ZeroDivisionError")
        assert self.check() == []
        self.manager.update_programmed_task("shutters", {"programmedTaskAction": "write"})
        self.manager.run_programmed_task("shutters")
        assert self.manager.wait_executions(30) == True
        assert self.check() == [(ProgrammedTaskRecovered, "shutters")]
        assert self.events[0].programmedTaskProblem == PROGRAMMED_TASK_CRASHED_PROBLEM

    def test_changed_problem(self):
        self.manager._crashesCounts["shutters"] = 5
        assert self.check() == [(ProgrammedTaskCrashedRepeatedly, "shutters")]
        self.task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc) - timedelta(seconds=90)
        self.check()
        planned, startTime = self.monitor._lateExecutions["shutters"]
        self.monitor._lateExecutions["shutters"] = (planned, startTime - 90)
        assert self.check() == [(ProgrammedTaskRecovered, "shutters"), (ProgrammedTaskLate, "shutters")]

    def test_removed_task(self):
        self.make_late()
        self.check()
        self.manager.remove_programmed_task("shutters")
        assert self.check() == []
        assert (self.monitor.get_problems(), self.monitor._lateExecutions) == ({}, {})

        # removed by another thread during the check
        with mock.patch.object(TestedTaskManager, "programmedTasksNames", new_callable=mock.PropertyMock, return_value=["shutters"]):
            assert self.monitor.check() == True

    def test_error_during_a_check(self):
        with mock.patch.object(self.monitor, "get_problem", side_effect=RuntimeError("valeur-secrete")):
            assert self.monitor.check() == False
        assert [(type(event), event.subEvent) for event in self.events] == [(FailedCheckProgrammedTasks, "RuntimeError")]
        assert self.monitor.check() == True

    def test_start_and_stop(self):
        assert self.monitor.start() == self.monitor.stop(30) == True
        assert [type(event) for event in self.events] == [ProgrammedTaskMonitorStarted, ProgrammedTaskMonitorStopped]
        assert self.events[0].targetMonitorName == "testMonitor"

    def test_event_text_and_log_level(self):
        for event, text, level in [(ProgrammedTaskLate(targetProgrammedTaskName="shutters", subEvent="manager stopped"), "programmed task late: shutters (manager stopped)", "WARNING"),
                                   (ProgrammedTaskRecovered(targetProgrammedTaskName="shutters", programmedTaskProblem="late"), "programmed task recovered: shutters (late)", "INFO"),
                                   (ProgrammedTaskMonitorStarted(), "programmed task monitor started", "INFO"),
                                   (FailedCheckProgrammedTasks(subEvent="OSError"), "failed check programmed tasks: OSError", "ERROR")]:
            assert (self.monitor.get_event_text(event), self.monitor.get_event_log_level(event)) == (text, level)

    def test__str__(self):
        self.monitor.check()
        assert "monitorProgrammedTaskCount: 1" in str(self.monitor)
        self.monitor._monitorName = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT
