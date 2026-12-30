"""extra import"""
import os
import tempfile
import time
import unittest

"""core imports"""
from classes.monitors.systemMonitor import *
from tests.commons.testHelpers.testSystems import *

class Test_systemMonitor_f(unittest.TestCase):
    """
        functional testing class of the SystemMonitor

            test scenarios:
                1. The real computer is read, all the values are known or ignored
                2. In the background: the disk of a Raspberry becomes full then it is cleaned, all is in the log
                3. A mod reacts to the alerts and ignores a disk
                4. The settings are saved, then used by a new monitor
    """

    def wait_for(self, condition):
        """
            method used for wait until a condition is true, 30 seconds at most
        """
        limit = time.monotonic() + 30

        while condition() == False and time.monotonic() < limit:
            time.sleep(0.02)

        assert condition() == True

    def test_scenario_real_computer(self):
        events = []

        # limits never reached: the result does not depend on the computer which executes the tests
        monitor = SystemMonitor(processorUsageLimit=100, processorTemperatureLimit=1000, ramUsageLimit=100, ramFullLimit=100, stockageUsageLimit=100, stockageFullLimit=100, readOnly=False)
        monitor.on_event = events.append
        assert monitor.check() == True
        assert events == []
        assert isinstance(monitor.get_system(), MainSystem)
        assert 0 < monitor.get_component("ram").stockageUsagePercentage <= 100

        # limit always reached
        monitor.update({"ramUsageLimit": 0})
        assert monitor.check() == False
        assert [type(event) for event in events] == [RamAlmostFull]
        assert events[0].targetStockageTotalMemory > 0

    def test_scenario_full_disk_in_the_background(self):
        computer = SimulatedComputer()
        computer.install(self)

        with tempfile.TemporaryDirectory() as directory:
            monitor = SystemMonitor(monitorName="raspberry", monitorInterval=0.02, logFilePath=os.path.join(directory, "logs", "system.log"), readOnly=False)
            self.addCleanup(monitor.stop)
            assert monitor.start() == True

            for usage, awaitedCount in [(92.5, 1), (99.5, 2), (40.0, 0)]:
                computer.stockages = {get_test_path("/"): usage}
                self.wait_for(lambda: monitor.monitorAlertCount == awaitedCount)

            assert monitor.stop() == True
            entries = LogFileTool.read_log_entries(monitor.logFilePath)
            assert [(entry["level"], entry["message"]) for entry in entries] == [
                ("INFO", "system monitor started"),
                ("WARNING", f"system stockage almost full: {get_test_path('/')} (92.5 %)"),
                ("ERROR", f"system stockage full error: {get_test_path('/')} (99.5 %)"),
                ("INFO", f"system stockage usage normalized: {get_test_path('/')} (40.0 %)"),
                ("INFO", "system monitor stopped")
            ]

    def test_scenario_reaction_of_a_mod(self):
        class MessageMonitor(SystemMonitor):
            """
                example of mod: a message is prepared at each alert, the disk of the backups is not watched
            """
            def __init__(self, **attributes):
                SystemMonitor.__init__(self, **attributes)
                self.messages = []

            def get_watched_stockages(self):
                return [stockage for stockage in SystemMonitor.get_watched_stockages(self) if stockage.folderPath != get_test_path("/backups")]

            def on_event(self, event):
                if isinstance(event, ProcessorOverheated):
                    self.messages.append(f"too hot: {event.newState}")
                elif isinstance(event, ProcessorTemperatureNormalized):
                    self.messages.append("the temperature is good")

        computer = SimulatedComputer()
        computer.install(self)
        computer.stockages = {get_test_path("/"): 50.0, get_test_path("/backups"): 98.0}
        monitor = MessageMonitor(readOnly=False)

        for temperature in (60.0, 78.0, 79.0, 65.0):
            computer.temperature = temperature
            monitor.check()

        assert monitor.messages == ["too hot: 78.0", "the temperature is good"]
        assert monitor.get_alerts() == {}

    def test_scenario_saved_settings(self):
        computer = SimulatedComputer()
        computer.install(self)
        computer.stockages = {get_test_path("/"): 93.0}
        saved = SystemMonitor(monitorName="nas", stockageUsageLimit=95).to_json()

        monitor = SystemMonitor.__init_from_json__(saved)
        assert monitor.monitorName == "nas"
        assert monitor.check() == True
        assert SystemMonitor().check() == False
