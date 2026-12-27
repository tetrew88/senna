"""extra import"""
import os
import tempfile
import threading
import unittest

"""core imports"""
from classes.monitors.monitor import *

class Test_monitor_f(unittest.TestCase):
    """
        functional testing class of the Monitor

            test scenarios:
                1. A mod writes its own monitor: checks in the background, errors, log
                2. The settings are saved, then loaded in a new monitor
    """

    def test_scenario_monitor_of_a_mod(self):
        class TemperatureMonitor(Monitor):
            """
                example of mod: the third measure fails
            """
            def __init__(self, **attributes):
                Monitor.__init__(self, **attributes)
                self.measureCount = 0
                self.received = []
                self.enoughMeasures = threading.Event()

            def execute_check(self):
                self.measureCount += 1

                if self.measureCount == 3:
                    raise OSError("sensor disconnected")
                if self.measureCount == 5:
                    self.enoughMeasures.set()

                return True

            def on_event(self, event):
                self.received.append(event.event)

        with tempfile.TemporaryDirectory() as directory:
            monitor = TemperatureMonitor(monitorName="temperature", monitorInterval=0.01, logFilePath=os.path.join(directory, "monitor.log"), readOnly=False)
            assert monitor.start() == True

            # the monitor continues after the error
            assert monitor.enoughMeasures.wait(20) == True
            assert monitor.stop() == True
            assert monitor.received == ["monitor started", "failed execute monitor check", "monitor stopped"]

            entries = LogFileTool.read_log_entries(monitor.logFilePath)
            assert [entry["message"] for entry in entries] == ["monitor started", "failed execute monitor check: OSError", "monitor stopped"]
            assert [entry["level"] for entry in entries] == ["INFO", "ERROR", "INFO"]
            assert monitor.get_log_file().logIsValid == True

    def test_scenario_saved_settings(self):
        monitor = Monitor(monitorName="saved", monitorInterval=30, readOnly=False)
        assert monitor.start() == True

        try:
            # a loaded monitor is a new one: it is not started
            loaded = Monitor.__init_from_bytes__(monitor.to_bytes())
            assert loaded == monitor
            assert loaded.monitorIsRunning == False
            assert loaded.start() == True
            assert loaded.stop() == True
            assert monitor.monitorIsRunning == True
        finally:
            assert monitor.stop() == True
