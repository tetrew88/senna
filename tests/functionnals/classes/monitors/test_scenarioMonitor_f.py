"""extra import"""
import threading
import unittest

"""core imports"""
from classes.monitors.scenarioMonitor import *
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioMonitor_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitor

            heritage:
                ScenariosTests

            test scenarios:
                1. A lamp does not answer anymore: the monitor started in the background signals the scenario, then its return
    """

    def test_functional_lamp_without_answer(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == True
        problemRequest = threading.Event()
        recoveredRequest = threading.Event()

        class AlertMonitor(ScenarioMonitor):
            """
                monitor which warns the test
            """
            def on_event(self, event):
                if isinstance(event, ScenarioFailedRepeatedly):
                    problemRequest.set()
                elif isinstance(event, ScenarioRecovered):
                    recoveredRequest.set()

        monitor = AlertMonitor(monitorName="scenarios", monitorInterval=0.01, logFilePath=os.path.join(self.directory, "monitor.log"), readOnly=False)
        assert monitor.set_scenario_manager(manager) == monitor.start() == True
        self.addCleanup(monitor.stop)

        self.deviceManager.set_device_unreachable(self.lamp.uuid)
        for number in range(SCENARIO_MAXIMUM_FAILURES):
            assert manager.run_scenario(scenario.uuid) == manager.wait_scenarios(30) == True
        assert problemRequest.wait(30) == True

        self.deviceManager.set_device_reachable(self.lamp.uuid)
        assert manager.run_scenario(scenario.uuid) == manager.wait_scenarios(30) == True
        assert recoveredRequest.wait(30) == monitor.stop(30) == True

        with open(monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
            text = logFile.read()
        assert ("scenario failed repeatedly: good night" in text, "scenario recovered: good night (failed)" in text) == (True, True)
