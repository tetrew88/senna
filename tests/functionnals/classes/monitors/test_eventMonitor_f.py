"""extra import"""
import os
import tempfile
import time
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorDetected import RepeatedErrorDetected
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorDetected import UntreatedErrorDetected
from classes.monitors.eventMonitor import *
from classes.monitors.processMonitor import ProcessMonitor
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.process import Process

class Test_eventMonitor_f(unittest.TestCase):
    """
        functional testing class of the EventMonitor

            test scenarios:
                1. In the background: a program crashes again and again, its ProcessMonitor gives the events, the alert is written in the log
                2. An error is never treated, then the user treats it
                3. A source stops to give its events, then comes back
    """

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.logFilePath = os.path.join(self.folder.name, "logs", "events.log")

    def wait_until(self, condition, timeout: float = 30):
        """
            method used for wait until a condition is true
        """
        startTime = time.monotonic()

        while condition() == False and time.monotonic() - startTime < timeout:
            time.sleep(0.02)

        return condition()

    def create_monitor(self, **values):
        """
            method used for create a started monitor, stopped at the end of the test
        """
        monitor = EventMonitor(monitorName="events", monitorInterval=0.05, logFilePath=self.logFilePath, readOnly=False, **values)
        self.addCleanup(monitor.stop)
        assert monitor.start() == True

        return monitor

    def get_log_messages(self, monitor):
        """
            method used for read the messages of the log
        """
        return [entry["message"] for entry in LogFileTool.read_log_entries(monitor.logFilePath)]

    def test_scenario_program_which_crashes(self):
        eventMonitor = self.create_monitor(maxRepeatedErrors=3)

        class HomeProcessMonitor(ProcessMonitor):
            """
                example of program: the events of the programs are followed
            """
            def on_event(self, event):
                eventMonitor.receive_event(event)

        processMonitor = HomeProcessMonitor(monitorName="programs", monitorInterval=0.05, sourceName="programs", readOnly=False)
        self.addCleanup(processMonitor.stop)
        assert processMonitor.add_process("broken", Process(processCommand=[ProcessTool.get_python_path(), "-c", "raise SystemExit(1)"], readOnly=False)) == True
        assert processMonitor.start() == True
        assert self.wait_until(lambda: "repeatedError: ProcessCrashed: programs" in eventMonitor.get_alerts()) == True
        assert processMonitor.stop() == True
        assert eventMonitor.stop() == True

        event = eventMonitor.get_alerts()["repeatedError: ProcessCrashed: programs"]
        assert isinstance(event, RepeatedErrorDetected)
        assert event.alertEventCount >= 3
        assert eventMonitor.get_event_counts()["ProcessCrashed"] >= 3
        messages = self.get_log_messages(eventMonitor)
        assert messages[0] == "event monitor started" and messages[-1] == "event monitor stopped"
        assert len([message for message in messages if message.startswith("repeated error detected: ProcessCrashed, source: programs, events: ")]) == 1

    def test_scenario_untreated_error(self):
        monitor = self.create_monitor(untreatedErrorDelay=0.1)
        assert monitor.receive_event(Error(sourceName="garage", readOnly=False)) == True
        assert self.wait_until(lambda: monitor.monitorAlertCount == 1) == True
        assert isinstance(monitor.get_alerts()["untreatedError"], UntreatedErrorDetected)

        for error in monitor.get_untreated_errors():
            assert error.treat() == True

        assert self.wait_until(lambda: monitor.monitorAlertCount == 0) == True
        assert monitor.stop() == True
        assert self.get_log_messages(monitor) == [
            "event monitor started", "untreated error detected: Error, source: garage, events: 1", "untreated error ended", "event monitor stopped"
        ]

    def test_scenario_silent_source(self):
        monitor = self.create_monitor()
        assert monitor.watch_source("garage", 0.2) == True
        assert self.wait_until(lambda: monitor.monitorAlertCount == 1) == True
        # a long silence: the computer which executes the tests can be slow
        assert monitor.watch_source("garage", 60) == True
        assert monitor.receive_event(Event(sourceName="garage")) == True
        assert self.wait_until(lambda: monitor.monitorAlertCount == 0) == True
        assert monitor.stop() == True
        assert self.get_log_messages(monitor) == [
            "event monitor started", "silent source detected: source: garage", "silent source ended: source: garage", "event monitor stopped"
        ]
