"""extra import"""
import os
import tempfile
import threading
import unittest
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedExecuteMonitorCheck import FailedExecuteMonitorCheck
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStartMonitor import FailedStartMonitor
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStopMonitor import FailedStopMonitor
from classes.events.monitorEvents.monitorOperationEvents.monitorStarted import MonitorStarted
from classes.events.monitorEvents.monitorOperationEvents.monitorStopped import MonitorStopped
from classes.monitors.monitor import *
from tests.commons.commonClassTests_u import *

class Test_monitor_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Monitor

            heritage:
                CommonClassTests_u

            attributes:
                monitor: class to test
                events: events received by on_event

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                check_duration_conformity
                properties
                readOnly properties
                check methods
                start and stop
                start and stop refusals
                failed start
                failed stop
                stop during a check
                wait
                check
                failed check
                event text and log level
                emit_event
                write_log
                get_log_file
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Monitor

    def setUp(self):
        self.monitor = Monitor(monitorName="testMonitor", monitorInterval=60, logFilePath="", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)
        self.instance = self.monitor
        self.events = []
        self.monitor.on_event = self.events.append
        self.addCleanup(self.monitor.stop)

    def get_event_types(self):
        return [type(event) for event in self.events]

    def test_class_conformity(self):
        assert isinstance(self.monitor, MainClass)
        assert self.monitor.classType == "Monitor"
        assert self.monitor.className == "Monitor"
        assert self.monitor.isConform == True

    def test_creation(self):
        assert self.monitor.id == 1
        assert self.monitor.monitorName == "testMonitor"
        assert self.monitor.monitorInterval == 60.0
        assert isinstance(self.monitor.monitorInterval, float)
        assert self.monitor.monitorIsRunning == False
        assert self.monitor.monitorCheckCount == 0
        assert self.monitor.monitorLastCheckDatetime is None

        monitor = Monitor()
        assert monitor.readOnly == True
        assert monitor.monitorName == ""
        assert monitor.monitorInterval == MONITOR_INTERVAL
        assert monitor.logFilePath == ""

    def test_creation_with_bad_values(self):
        for values in ({"monitorName": 1}, {"monitorInterval": 0}, {"monitorInterval": "5"}, {"logFilePath": None}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                Monitor(**values)

    def test_check_duration_conformity(self):
        for duration in (1, 0.01, threading.TIMEOUT_MAX):
            assert Monitor.check_duration_conformity(duration) == True, duration
        for duration in (0, -1, float("nan"), float("inf"), True, "5", None):
            assert Monitor.check_duration_conformity(duration) == False, duration

    def test_properties(self):
        for name, value, awaitedValue, badValue in [("monitorName", "other", "other", 1), ("monitorInterval", 2, 2.0, 0), ("logFilePath", "other.log", "other.log", 1)]:
            setattr(self.monitor, name, value)
            assert getattr(self.monitor, name) == awaitedValue

            with self.assertRaises(TypeError):
                setattr(self.monitor, name, badValue)
            assert getattr(self.monitor, name) == awaitedValue

        assert self.monitor.instanceVersion == 4
        self.monitor.lock()
        for name, value in [("monitorName", "locked"), ("monitorInterval", 3), ("logFilePath", "locked")]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, value)

    def test_readOnly_properties(self):
        for name in ("monitorIsRunning", "monitorCheckCount", "monitorLastCheckDatetime"):
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_check_methods(self):
        for name, badValue in [("monitorName", 1), ("monitorInterval", 5), ("monitorInterval", -1.0), ("logFilePath", None)]:
            monitor = Monitor()
            assert getattr(monitor, f"check_{name}_conformity")() == True
            setattr(monitor, f"_{name}", badValue)
            assert getattr(monitor, f"check_{name}_conformity")() == False
            assert monitor.check_attributes_conformity() == False

        monitor = Monitor()
        monitor._id = "bad"
        assert monitor.check_attributes_conformity() == False

    def test_start_and_stop(self):
        firstCheck = threading.Event()
        self.monitor.execute_check = firstCheck.set

        assert self.monitor.start() == True
        assert self.monitor.monitorIsRunning == True
        assert firstCheck.wait(10) == True

        # stopped immediately, without waiting for the interval of 60 seconds
        assert self.monitor.stop() == True
        assert self.monitor.monitorIsRunning == False
        assert self.monitor.monitorCheckCount == 1
        assert self.get_event_types() == [MonitorStarted, MonitorStopped]
        assert [event.targetMonitorIsRunning for event in self.events] == [True, False]
        assert self.events[0].targetMonitorName == "testMonitor"

        assert self.monitor.start() == True
        assert self.monitor.stop() == True

    def test_start_and_stop_refusals(self):
        assert self.monitor.stop() == False
        assert self.monitor.start() == True
        assert self.monitor.start() == False
        assert self.monitor.stop(timeout=0) == False
        assert self.monitor.monitorIsRunning == True

        self.monitor.lock()
        assert self.monitor.stop() == False
        self.monitor.unlock()
        assert self.monitor.stop() == True

        self.monitor.lock()
        assert self.monitor.start() == False
        self.monitor.unlock()

    def test_failed_start(self):
        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("secret")):
            assert self.monitor.start() == False

        assert self.monitor.monitorIsRunning == False
        assert self.get_event_types() == [FailedStartMonitor]
        assert self.events[0].subEvent == "RuntimeError"
        assert self.monitor.start() == True

    def test_failed_stop(self):
        checkStarted = threading.Event()
        checkCanEnd = threading.Event()

        def long_check():
            checkStarted.set()
            return checkCanEnd.wait(30)

        self.monitor.execute_check = long_check
        assert self.monitor.start() == True
        assert checkStarted.wait(10) == True

        assert self.monitor.stop(timeout=0.05) == False
        assert self.monitor.monitorIsRunning == True
        assert self.get_event_types() == [MonitorStarted, FailedStopMonitor]

        # the request stays: the monitor ends after its check
        checkCanEnd.set()
        assert self.monitor.wait(timeout=10) == True
        assert self.monitor.monitorCheckCount == 1

    def test_stop_during_a_check(self):
        results = []

        def check_which_stops():
            # the thread can not wait for its own end
            results.append(self.monitor.wait(timeout=30))
            results.append(self.monitor.stop())

        self.monitor.execute_check = check_which_stops
        assert self.monitor.start() == True
        assert self.monitor.wait(timeout=10) == True
        assert results == [False, True]
        assert self.monitor.monitorCheckCount == 1

    def test_wait(self):
        assert self.monitor.wait() == True
        assert self.monitor.start() == True
        assert self.monitor.wait(timeout=0.05) == False
        assert self.monitor.wait(timeout="bad") == False

        threading.Timer(0.05, self.monitor.stop).start()
        assert self.monitor.wait() == True

    def test_check(self):
        before = datetime.now(timezone.utc)
        checksum = self.monitor.checksum
        assert self.monitor.check() == True
        assert self.monitor.monitorCheckCount == 1
        assert before <= self.monitor.monitorLastCheckDatetime <= datetime.now(timezone.utc)

        # a check is not a modification, and a locked monitor continues its work
        assert self.monitor.checksum == checksum
        self.monitor.lock()
        assert self.monitor.check() == True
        assert self.monitor.monitorCheckCount == 2
        assert self.events == []

    def test_failed_check(self):
        with mock.patch.object(self.monitor, "execute_check", side_effect=ValueError("secret")):
            assert self.monitor.check() == False

        assert self.get_event_types() == [FailedExecuteMonitorCheck]
        assert self.events[0].subEvent == "ValueError"
        assert "secret" not in str(self.events[0])

        with mock.patch.object(self.monitor, "execute_check", return_value=False):
            assert self.monitor.check() == False
        assert len(self.events) == 1

    def test_event_text_and_log_level(self):
        assert self.monitor.get_event_text(Event(event="test event")) == "test event"
        assert self.monitor.get_event_text(Event(event="test event", subEvent="detail")) == "test event: detail"
        assert self.monitor.get_event_log_level(Event()) == "INFO"
        assert self.monitor.get_event_log_level(Error()) == "ERROR"

    def test_emit_event(self):
        event = Event(event="test event")
        assert Monitor().emit_event(event) == True

        with mock.patch.object(self.monitor, "write_log") as writeLog:
            assert self.monitor.emit_event(event) == True
            assert self.events == [event]
            writeLog.assert_called_once_with("test event", "INFO")

            # the error of a mod is only written in the log
            with mock.patch.object(self.monitor, "on_event", side_effect=KeyError("secret")):
                assert self.monitor.emit_event(event) == False
            writeLog.assert_called_with("on_event failed: KeyError", "ERROR")

    def test_write_log(self):
        assert self.monitor.write_log("without log") == False

        with tempfile.TemporaryDirectory() as directory:
            # the folder does not exist
            logPath = os.path.join(directory, "logs", "senna", "monitor.log")
            self.monitor.logFilePath = logPath
            assert self.monitor.write_log("first") == True
            self.monitor.monitorName = ""
            assert self.monitor.write_log("second", "ERROR") == True

            entries = LogFileTool.read_log_entries(logPath)
            assert [(entry["message"], entry["level"], entry["sourceName"]) for entry in entries] == [("first", "INFO", "testMonitor"), ("second", "ERROR", "Monitor")]

            # log too big: it becomes an archive
            with mock.patch("classes.monitors.monitor.MAX_LOG_SIZE", 1):
                assert self.monitor.write_log("third") == True
            assert [entry["message"] for entry in LogFileTool.read_log_entries(logPath)] == ["third"]
            assert len(LogFileTool.get_log_archives(logPath)) == 1

            # a folder can not be a log
            self.monitor.logFilePath = directory
            assert self.monitor.write_log("refused") == False

    def test_get_log_file(self):
        assert self.monitor.get_log_file() is None

        with tempfile.TemporaryDirectory() as directory:
            self.monitor.logFilePath = os.path.join(directory, "monitor.log")
            self.monitor.write_log("first")
            logFile = self.monitor.get_log_file()
            assert isinstance(logFile, LogFile)
            assert logFile.logEntryCount == 1

    def test_update(self):
        assert self.monitor.update({"monitorName": "updated", "monitorInterval": 3, "logFilePath": "updated.log", "description": "updated", "unknown": 1}) == True
        assert (self.monitor.monitorName, self.monitor.monitorInterval, self.monitor.logFilePath, self.monitor.description) == ("updated", 3.0, "updated.log", "updated")

        assert self.monitor.update({"unknown": 1}) == False
        assert self.monitor.update("bad") == False
        with self.assertRaises(TypeError):
            self.monitor.update({"monitorInterval": -1})

        self.monitor.lock()
        assert self.monitor.update({"monitorName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.monitor.to_dict()
        assert (data["monitorName"], data["monitorInterval"], data["logFilePath"]) == ("testMonitor", 60.0, "")
        assert "monitorIsRunning" not in data

        monitor = Monitor(readOnly=False)
        assert monitor.from_dict(data) == True
        assert monitor.monitorName == "testMonitor"

        for badData in (data | {"monitorInterval": "bad", "monitorName": "refused"}, {"monitorName": "refused"}, "bad"):
            assert monitor.from_dict(badData) == False
            assert monitor.monitorName == "testMonitor"

        self.monitor.lock()
        assert self.monitor.from_dict(data) == False
        monitor._monitorName = 1
        assert monitor.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.monitor.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.monitor.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.monitor.to_dict() == {}

    def test__str__(self):
        text = str(self.monitor)
        for line in ("monitorName: testMonitor", "monitorInterval: 60.0", "logFilePath: ", "monitorIsRunning: False", "monitorCheckCount: 0"):
            assert line in text

        self.monitor._monitorName = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT
