"""extra import"""
import os
import tempfile
import threading
import unittest
from unittest import mock

"""core imports"""
from classes.monitors.systemMonitor import *
from classes.tools.processTools.processTool import ProcessTool
from tests.commons.testHelpers.testSystems import *

class Test_systemMonitor_s(unittest.TestCase):
    """
        security testing class of the SystemMonitor

            test scenarios:
                1. The ip and mac addresses are never in the log, the events or the saved monitor
                2. The text of an error is never in the log or the events
                3. The monitor only warns: no program is stopped
                4. A mod which fails does not stop the monitor and does not repeat the alert
                5. A value which moves around the limit does not fill the log
                6. Alerts started, read and ended by several threads during the checks
    """

    def setUp(self):
        self.computer = SimulatedComputer()
        self.computer.install(self)
        self.events = []

    def export(self, monitor: SystemMonitor):
        """
            method used for get all the texts given by a monitor
        """
        with open(monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
            return [logFile.read(), monitor.to_json(), str(monitor), *[event.to_json() for event in self.events], *[str(event) for event in self.events]]

    def test_security_addresses(self):
        with tempfile.TemporaryDirectory() as directory:
            monitor = SystemMonitor(logFilePath=os.path.join(directory, "system.log"), readOnly=False)
            monitor.on_event = self.events.append
            build = self.computer.build_system

            def build_with_addresses(**attributes):
                system = build(**attributes)
                system._systemIp = "198.51.100.7"
                system._systemMacAddress = "02:00:00:aa:bb:01"
                return system

            with mock.patch("classes.monitors.systemMonitor.MainSystem", side_effect=build_with_addresses):
                self.computer.stockages = {get_test_path("/"): 50.0, get_test_path("/usb"): 99.9}
                self.computer.ramUsage = 99.9
                monitor.check()
                self.computer.stockages = {get_test_path("/"): 50.0}
                monitor.check()

            assert monitor.get_system().systemIp == "198.51.100.7"
            assert len(self.events) == 5
            for text in self.export(monitor):
                assert "198.51.100.7" not in text
                assert "02:00:00:aa:bb:01" not in text

    def test_security_text_of_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            monitor = SystemMonitor(logFilePath=os.path.join(directory, "system.log"), readOnly=False)
            monitor.on_event = self.events.append

            with mock.patch.object(ProcessorTool, "get_processor_temperature", side_effect=ValueError("valeur-secrete")):
                assert monitor.check() == False

            assert len(self.events) == 1
            for text in self.export(monitor):
                assert "valeur-secrete" not in text

    def test_security_only_warns(self):
        self.computer.processorUsage, self.computer.temperature, self.computer.ramUsage, self.computer.stockages = 100.0, 100.0, 100.0, {get_test_path("/"): 100.0}
        monitor = SystemMonitor(processorOverloadDuration=1, readOnly=False)

        with mock.patch.object(ProcessTool, "stop_process") as stopProcess, mock.patch.object(ProcessTool, "kill_process") as killProcess:
            for number in range(5):
                assert monitor.check() == False
                self.computer.clock += 10

        assert monitor.monitorAlertCount == 6
        assert stopProcess.called == False
        assert killProcess.called == False

    def test_security_mod_which_fails(self):
        def fail(event):
            self.events.append(event)
            raise RuntimeError("error of the mod")

        monitor = SystemMonitor(readOnly=False)
        monitor.on_event = fail
        self.computer.ramUsage = 95.0

        for number in range(3):
            assert monitor.check() == False

        self.computer.ramUsage = 20.0
        assert monitor.check() == True
        assert [type(event) for event in self.events] == [RamAlmostFull, RamUsageNormalized]

    def test_security_value_around_the_limit(self):
        monitor = SystemMonitor(readOnly=False)
        monitor.on_event = self.events.append

        for number in range(100):
            self.computer.ramUsage = 89.9 + number % 2 * 0.2
            monitor.check()

        assert len(self.events) == 1

    def test_security_several_threads(self):
        monitor = SystemMonitor(monitorInterval=0.001, readOnly=False)
        monitor.on_event = self.events.append
        errors = []

        def use(number: int):
            try:
                for index in range(20):
                    name = f"{number}-{index}"
                    assert monitor.start_alert(name, Event()) == True
                    assert name in monitor.get_alerts()
                    assert monitor.monitorAlertCount >= 1
                    assert monitor.check_ram() == True
                    assert monitor.end_alert(name, Event()) == True
            except Exception as error:
                errors.append(error)

        assert monitor.start() == True
        threads = [threading.Thread(target=use, args=(number,)) for number in range(5)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert monitor.monitorIsRunning == True
        assert monitor.stop() == True
        assert errors == []
        assert monitor.monitorAlertCount == 0
        assert len(self.events) == 202
