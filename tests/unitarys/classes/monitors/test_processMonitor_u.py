"""extra import"""
import os
import tempfile
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedCheckProcesses import FailedCheckProcesses
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStarted import ProcessMonitorStarted
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStopped import ProcessMonitorStopped
from classes.monitors.processMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPrograms import *

# program which ends immediately without error
ENDING_COMMAND = [ProcessTool.get_python_path(), "-c", "pass"]

class Test_processMonitor_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitor

            heritage:
                CommonClassTests_u

            attributes:
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by on_event

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                check_restart_count_conformity
                properties
                readOnly properties
                check methods
                add_process
                add_process refusals
                add_process of a program in progress
                remove_process
                get methods
                first start
                failed first start
                normal end
                crash and restart
                unknown exit code
                restart limit
                old restarts forgotten
                never start again
                failed restart
                program found again
                program found again but already ended
                stop_process
                failed stop_process
                start_process
                restart_process
                failed restart_process
                program started by someone else
                locked process
                error on a program
                program removed during the check
                locked monitor
                start and stop
                event text and log level
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = ProcessMonitor

    def setUp(self):
        self.monitor = ProcessMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        self.events = []
        self.monitor.on_event = self.events.append

        # the name of the test is in the commands: a program of another test is never found
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)

    def create_process(self, command: list = WAITING_COMMAND):
        process = Process(processCommand=[*command, self.id()], processDirectory=self.directory.name, readOnly=False)
        self.addCleanup(process.kill)
        return process

    def take_event_types(self):
        """
            method used for get the types of the events received since the last call
        """
        types = [type(event) for event in self.events]
        self.events.clear()
        return types

    def end_process(self, process: Process):
        """
            method used for wait for the end of a program which ends by itself
        """
        assert ProcessTool.wait_process(process.processPid, process.processIdentity, 30) == True

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor)
        assert self.monitor.classType == "ProcessMonitor"
        assert self.monitor.className == "ProcessMonitor"
        assert self.monitor.isConform == True

    def test_creation(self):
        assert self.monitor.monitorName == "testMonitor"
        assert self.monitor.maxProcessRestarts == MAX_PROCESS_RESTARTS
        assert self.monitor.processRestartPeriod == PROCESS_RESTART_PERIOD
        assert self.monitor.monitorProcessCount == 0
        assert self.monitor.monitorRunningProcessCount == 0
        assert ProcessMonitor().readOnly == True
        assert ProcessMonitor(processRestartPeriod=10).processRestartPeriod == 10.0

    def test_creation_with_bad_values(self):
        for values in ({"maxProcessRestarts": -1}, {"maxProcessRestarts": "5"}, {"processRestartPeriod": 0}, {"monitorInterval": 0}):
            with self.assertRaises(TypeError):
                ProcessMonitor(**values)

    def test_check_restart_count_conformity(self):
        for value, awaited in [(0, True), (5, True), (-1, False), (True, False), (1.5, False), (None, False)]:
            assert ProcessMonitor.check_restart_count_conformity(value) == awaited, value

    def test_properties(self):
        for name, value, badValue in [("maxProcessRestarts", 2, -1), ("processRestartPeriod", 30, "bad")]:
            setattr(self.monitor, name, value)
            assert getattr(self.monitor, name) == value
            with self.assertRaises(TypeError):
                setattr(self.monitor, name, badValue)

        self.monitor.lock()
        for name in ("maxProcessRestarts", "processRestartPeriod"):
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_readOnly_properties(self):
        for name in ("monitorProcessCount", "monitorRunningProcessCount"):
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_check_methods(self):
        for name, badValue in [("maxProcessRestarts", -1), ("processRestartPeriod", 5), ("processRestartPeriod", -1.0), ("monitorName", 1)]:
            monitor = ProcessMonitor()
            assert getattr(monitor, f"check_{name}_conformity")() == True
            setattr(monitor, f"_{name}", badValue)
            assert getattr(monitor, f"check_{name}_conformity")() == False
            assert monitor.check_attributes_conformity() == False

    def test_add_process(self):
        process = self.create_process()
        assert self.monitor.add_process("server", process) == True
        assert self.monitor.get_process("server") is process
        assert self.monitor.get_process_state("server") == PROCESS_WAITING
        assert self.monitor.monitorProcessCount == 1
        assert self.monitor.monitorRunningProcessCount == 0

        # nothing is started before the check
        assert process.processPid == UNKNOWN_PROCESS_PID
        assert self.events[0].subEvent == "server"
        assert self.events[0].storageName == "testMonitor"
        assert self.take_event_types() == [ProcessRegistered]

    def test_add_process_refusals(self):
        assert self.monitor.add_process("server", self.create_process()) == True
        for name, process in [("server", self.create_process()), ("", self.create_process()), ("  ", self.create_process()), (1, self.create_process()),
                              ("locked", Process()), ("bad", "python"), ("bad", None)]:
            assert self.monitor.add_process(name, process) == False, name
        assert self.monitor.get_process_names() == ["server"]

    def test_add_process_in_progress(self):
        # program found by its number: its command is read for start it again
        started = self.create_process()
        assert started.start() == True
        process = Process(processPid=started.processPid, readOnly=False)
        assert self.monitor.add_process("server", process) == True
        assert self.monitor.get_process_state("server") == PROCESS_RUNNING
        assert self.monitor.monitorRunningProcessCount == 1
        assert process.processCommand[1:] == started.processCommand[1:]

        assert started.kill() == True
        assert self.monitor.check() == False
        self.addCleanup(process.kill)
        assert process.processIsRunning == True
        assert process.processPid != started.processPid
        assert self.take_event_types() == [ProcessRegistered, ProcessCrashed, ProcessRestarted]

        # program of another user: its command is not read
        other = Process(processPid=process.processPid, readOnly=False)
        with mock.patch.object(ProcessTool, "get_process_user", side_effect=lambda pid, identity="": f"user of {pid}"):
            assert self.monitor.add_process("other", other) == True
        assert other.processCommand == []

    def test_remove_process(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.check()
        self.take_event_types()

        assert self.monitor.remove_process("server") == True
        assert self.monitor.remove_process("server") == False
        assert self.monitor.monitorProcessCount == 0
        assert self.take_event_types() == [ProcessUnregistered]

        # the program continues
        assert ProcessTool.process_exists(process.processPid, process.processIdentity) == True

    def test_get_methods(self):
        assert self.monitor.get_process_names() == []
        for name in ("unknown", None, []):
            assert self.monitor.get_process(name) is None
            assert self.monitor.get_process_state(name) == ""
            assert self.monitor.check_process(name) == False
            for method in (self.monitor.start_process, self.monitor.stop_process, self.monitor.restart_process, self.monitor.remove_process):
                assert method(name) == False

    def test_first_start(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        assert self.monitor.check() == True
        assert process.processIsRunning == True
        assert self.monitor.get_process_state("server") == PROCESS_RUNNING
        assert self.take_event_types() == [ProcessRegistered, ProcessStarted]

        # the program is in progress: nothing to do
        assert self.monitor.check() == True
        assert self.events == []

    def test_failed_first_start(self):
        self.monitor.maxProcessRestarts = 1
        self.monitor.add_process("server", self.create_process(["programme-absent"]))
        assert self.monitor.check() == False
        assert self.monitor.get_process_state("server") == PROCESS_CRASHED
        assert self.monitor.check() == False
        assert self.monitor.check() == False
        assert self.monitor.get_process_state("server") == PROCESS_ABANDONED
        assert self.take_event_types() == [ProcessRegistered, FailedStartProcess, FailedRestartProcess, ProcessRestartLimitReached]

    def test_normal_end(self):
        process = self.create_process(ENDING_COMMAND)
        self.monitor.add_process("task", process)
        self.monitor.check()
        self.end_process(process)

        assert self.monitor.check() == True
        assert self.monitor.get_process_state("task") == PROCESS_STOPPED
        assert self.take_event_types() == [ProcessRegistered, ProcessStarted, ProcessStopped]

        # not started again, and only one event
        assert self.monitor.check() == True
        assert self.events == []

    def test_crash_and_restart(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.check()
        oldPid = process.processPid
        ProcessTool.kill_process(oldPid, process.processIdentity)

        assert self.monitor.check() == False
        assert process.processIsRunning == True
        assert process.processPid != oldPid
        assert self.monitor.get_process_state("server") == PROCESS_RUNNING

        crashed, restarted = self.events[2:]
        assert crashed.exitCode != 0
        assert crashed.targetProcessPid == oldPid
        assert restarted.oldProcessPid == oldPid
        assert restarted.targetProcessPid == process.processPid
        assert self.take_event_types() == [ProcessRegistered, ProcessStarted, ProcessCrashed, ProcessRestarted]
        assert self.monitor.check() == True

    def test_unknown_exit_code(self):
        process = self.create_process(ENDING_COMMAND)
        self.monitor.add_process("task", process)
        self.monitor.check()
        self.end_process(process)
        self.take_event_types()

        # program started by a previous monitor: its exit code is unknown
        with mock.patch.object(ProcessTool, "get_process_exit_code", return_value=None):
            assert self.monitor.check() == False
        assert self.events[0].exitCode == 0
        assert self.take_event_types() == [ProcessCrashed, ProcessRestarted]

    def test_restart_limit(self):
        self.monitor.maxProcessRestarts = 2
        process = self.create_process(FAILING_COMMAND)
        self.monitor.add_process("server", process)
        self.monitor.check()

        for number in range(3):
            self.end_process(process)
            assert self.monitor.check() == False

        assert self.monitor.get_process_state("server") == PROCESS_ABANDONED
        assert self.events[2].exitCode == 3
        assert (self.events[-1].restartCount, self.events[-1].restartPeriod) == (2, PROCESS_RESTART_PERIOD)
        assert self.take_event_types() == [ProcessRegistered, ProcessStarted, *[ProcessCrashed, ProcessRestarted] * 2, ProcessCrashed, ProcessRestartLimitReached]

        # given up: nothing more is done
        assert self.monitor.check() == False
        assert self.events == []

    def test_old_restarts_forgotten(self):
        self.monitor.add_process("server", self.create_process())
        now = time.monotonic()
        self.monitor._watchedProcesses["server"]["restartTimes"] = [now - 700, now - 601, now - 300, now]
        assert self.monitor.count_recent_restarts("server") == 2
        assert self.monitor.count_recent_restarts("server") == 2

    def test_never_start_again(self):
        self.monitor.maxProcessRestarts = 0
        process = self.create_process(FAILING_COMMAND)
        self.monitor.add_process("server", process)

        # the first start is not a restart
        assert self.monitor.check() == True
        self.end_process(process)
        assert self.monitor.check() == False
        assert self.take_event_types() == [ProcessRegistered, ProcessStarted, ProcessCrashed, ProcessRestartLimitReached]

    def test_failed_restart(self):
        process = self.create_process(FAILING_COMMAND)
        self.monitor.add_process("server", process)
        self.monitor.check()
        self.end_process(process)
        self.take_event_types()

        with mock.patch.object(ProcessTool, "start_process", return_value=UNKNOWN_PROCESS_PID):
            assert self.monitor.check() == False
        assert self.monitor.get_process_state("server") == PROCESS_CRASHED
        assert self.take_event_types() == [ProcessCrashed, FailedRestartProcess]

        # the next check tries again, without another crash
        assert self.monitor.check() == True
        assert self.take_event_types() == [ProcessRestarted]

    def test_process_found_again(self):
        # program started by a previous monitor
        started = self.create_process()
        assert started.start() == True

        process = self.create_process()
        self.monitor.add_process("server", process)
        assert self.monitor.check() == True
        assert process.processPid == started.processPid
        assert process.processIdentity == started.processIdentity
        assert self.events[-1].event == "process found again"
        assert self.take_event_types() == [ProcessRegistered, ProcessRefreshed]

        # another name with the same command: a second copy is wanted
        second = self.create_process()
        self.monitor.add_process("second server", second)
        assert self.monitor.check() == True
        assert second.processPid != started.processPid
        assert self.take_event_types() == [ProcessRegistered, ProcessStarted]

    def test_process_found_again_but_already_ended(self):
        ended = self.create_process(ENDING_COMMAND)
        assert ended.start() == True
        self.end_process(ended)

        process = self.create_process()
        self.monitor.add_process("server", process)
        with mock.patch.object(ProcessTool, "find_processes_by_command", return_value=[ended.processPid]):
            assert self.monitor.check() == True
        assert process.processIsRunning == True
        assert self.take_event_types() == [ProcessRegistered, ProcessStarted]

    def test_stop_process(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.check()
        self.take_event_types()

        assert self.monitor.stop_process("server", forceStop=True) == True
        assert process.processIsRunning == False
        assert self.monitor.check() == True
        assert process.processIsRunning == False
        assert self.monitor.get_process_state("server") == PROCESS_STOPPED
        assert self.take_event_types() == [ProcessStopped]

        # program in progress since the previous monitor, stopped before the first check
        started = self.create_process()
        assert started.start() == True
        self.monitor.add_process("other", self.create_process())
        assert self.monitor.stop_process("other", forceStop=True) == True
        assert started.refresh() == True
        assert started.processIsRunning == False

    def test_failed_stop_process(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.check()
        self.take_event_types()

        with mock.patch.object(ProcessTool, "stop_process", return_value=False):
            assert self.monitor.stop_process("server") == False
        assert self.monitor.get_process_state("server") == PROCESS_RUNNING
        assert self.take_event_types() == [FailedStopProcess]

    def test_start_process(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        assert self.monitor.start_process("server") == True
        assert self.monitor.start_process("server") == False
        assert self.monitor.stop_process("server", forceStop=True) == True

        # given up: the restarts are forgotten
        self.monitor._watchedProcesses["server"]["state"] = PROCESS_ABANDONED
        self.monitor._watchedProcesses["server"]["restartTimes"] = [time.monotonic()] * 5
        assert self.monitor.start_process("server") == True
        assert self.monitor.count_recent_restarts("server") == 0
        assert self.monitor.get_process_state("server") == PROCESS_RUNNING

    def test_restart_process(self):
        # program in progress since the previous monitor
        started = self.create_process()
        assert started.start() == True
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor._watchedProcesses["server"]["restartTimes"] = [time.monotonic()]

        assert self.monitor.restart_process("server", forceStop=True) == True
        assert process.processIsRunning == True
        assert self.events[-1].oldProcessPid == started.processPid
        assert self.monitor.count_recent_restarts("server") == 0
        assert ProcessTool.process_exists(started.processPid, started.processIdentity) == False
        assert self.take_event_types() == [ProcessRegistered, ProcessRefreshed, ProcessRestarted]
        assert self.monitor.check() == True

    def test_failed_restart_process(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.check()
        self.take_event_types()

        # not stopped: it is still in progress
        with mock.patch.object(ProcessTool, "stop_process", return_value=False):
            assert self.monitor.restart_process("server") == False
        assert self.monitor.get_process_state("server") == PROCESS_RUNNING

        # stopped but not started: the next check starts it
        with mock.patch.object(ProcessTool, "start_process", return_value=UNKNOWN_PROCESS_PID):
            assert self.monitor.restart_process("server", forceStop=True) == False
        assert self.monitor.get_process_state("server") == PROCESS_CRASHED
        assert self.monitor.check() == True
        assert self.take_event_types() == [FailedRestartProcess, FailedRestartProcess, ProcessRestarted]

    def test_process_started_by_someone_else(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.stop_process("server")
        assert process.start() == True
        assert self.monitor.check() == True
        assert self.monitor.get_process_state("server") == PROCESS_RUNNING

    def test_locked_process(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.check()
        self.take_event_types()

        process.lock()
        assert self.monitor.check() == False
        assert self.take_event_types() == [FailedRefreshProcess]
        process.unlock()
        assert self.monitor.check() == True

    def test_error_on_a_process(self):
        broken = self.create_process()
        good = self.create_process()
        self.monitor.add_process("broken", broken)
        self.monitor.add_process("good", good)
        self.take_event_types()

        with mock.patch.object(broken, "start", side_effect=ValueError("secret")):
            assert self.monitor.check() == False

        # the other program is checked
        assert good.processIsRunning == True
        assert self.events[0].subEvent == "broken: ValueError"
        assert self.events[0].targetMonitorProcessCount == 2
        assert self.take_event_types() == [FailedCheckProcesses, ProcessStarted]

    def test_process_removed_during_the_check(self):
        def remove_all(event):
            if isinstance(event, (ProcessStarted, ProcessCrashed)):
                for name in self.monitor.get_process_names():
                    self.monitor.remove_process(name)

        self.monitor.on_event = remove_all
        first = self.create_process(FAILING_COMMAND)
        self.monitor.add_process("first", first)
        self.monitor.add_process("second", self.create_process())
        assert self.monitor.check() == True
        assert self.monitor.get_process_names() == []

        # removed when it crashes: it is not started again
        self.end_process(first)
        self.monitor.add_process("first", first)
        self.monitor._watchedProcesses["first"]["state"] = PROCESS_RUNNING
        oldPid = first.processPid
        assert self.monitor.check() == False
        assert first.processPid == oldPid

    def test_locked_monitor(self):
        process = self.create_process()
        self.monitor.add_process("server", process)
        self.monitor.lock()

        assert self.monitor.add_process("other", self.create_process()) == False
        for method in (self.monitor.start_process, self.monitor.stop_process, self.monitor.restart_process, self.monitor.remove_process):
            assert method("server") == False

        # the programs are still watched
        assert self.monitor.check() == True
        assert process.processIsRunning == True

    def test_start_and_stop(self):
        assert self.monitor.start() == True
        assert self.monitor.stop() == True
        assert self.take_event_types() == [ProcessMonitorStarted, ProcessMonitorStopped]

    def test_event_text_and_log_level(self):
        assert self.monitor.get_event_text(ProcessStarted(subEvent="server", targetProcessPid=42)) == "process started: server (pid 42)"
        assert self.monitor.get_event_text(ProcessCrashed(subEvent="server", targetProcessPid=42, exitCode=3)) == "process crashed: server (pid 42) (exit code 3)"
        assert self.monitor.get_event_text(ProcessCrashed(subEvent="server")) == "process crashed: server"
        assert self.monitor.get_event_text(ProcessMonitorStarted()) == "process monitor started"

        for event, level in [(ProcessStarted(), "INFO"), (ProcessCrashed(), "WARNING"), (ProcessRestartLimitReached(), "ERROR")]:
            assert self.monitor.get_event_log_level(event) == level

    def test_update(self):
        assert self.monitor.update({"maxProcessRestarts": 1, "processRestartPeriod": 20, "monitorName": "updated"}) == True
        assert (self.monitor.maxProcessRestarts, self.monitor.processRestartPeriod, self.monitor.monitorName) == (1, 20.0, "updated")
        assert self.monitor.update({"unknown": 1}) == False
        assert self.monitor.update("bad") == False
        self.monitor.lock()
        assert self.monitor.update({"maxProcessRestarts": 2}) == False

    def test_to_dict_and_from_dict(self):
        data = self.monitor.to_dict()
        assert (data["maxProcessRestarts"], data["processRestartPeriod"], data["monitorName"]) == (5, 600.0, "testMonitor")

        monitor = ProcessMonitor(maxProcessRestarts=1, readOnly=False)
        assert monitor.from_dict(data | {"processRestartPeriod": "bad"}) == False
        assert monitor.from_dict({"maxProcessRestarts": 3}) == False
        assert monitor.from_dict("bad") == False
        assert monitor.maxProcessRestarts == 1
        assert monitor.from_dict(data) == True
        assert monitor.maxProcessRestarts == 5

        self.monitor.lock()
        assert self.monitor.from_dict(data) == False
        monitor._maxProcessRestarts = "bad"
        assert monitor.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.monitor.to_dict()

        with mock.patch.object(Monitor, "from_dict", return_value=False):
            assert self.monitor.from_dict(data) == False
        with mock.patch.object(Monitor, "to_dict", return_value=False):
            assert self.monitor.to_dict() == {}

    def test__str__(self):
        text = str(self.monitor)
        for line in ("maxProcessRestarts: 5", "processRestartPeriod: 600.0", "monitorProcessCount: 0", "monitorRunningProcessCount: 0"):
            assert line in text

        self.monitor._maxProcessRestarts = "bad"
        assert str(self.monitor) == NOT_CONFORM_TEXT
