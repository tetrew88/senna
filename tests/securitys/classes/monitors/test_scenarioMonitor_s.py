"""extra import"""
import unittest

"""core imports"""
from classes.monitors.scenarioMonitor import *
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioMonitor_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the ScenarioMonitor

            heritage:
                ScenariosTests

            test scenarios:
                1. The monitor never changes, launches or stops a scenario
                2. The content of an order and the text of an error are never in the log or the events
                3. Scenarios added and removed by another thread during the checks
    """

    def setUp(self):
        ScenariosTests.setUp(self)
        self.events = []
        self.manager = self.create_scenario_manager()
        self.monitor = ScenarioMonitor(monitorInterval=0.01, logFilePath=os.path.join(self.directory, "monitor.log"), readOnly=False)
        self.monitor.on_event = self.events.append
        assert self.monitor.set_scenario_manager(self.manager) == True
        self.addCleanup(self.monitor.stop)

    def test_security_read_only(self):
        scenario = self.create_scenario(actions=[BlockedAction(readOnly=False)])
        assert self.manager.add_scenario(scenario) == self.manager.run_scenario(scenario.uuid) == True
        scenario._executionStart -= 10000
        before = scenario.to_dict()

        for number in range(5):
            assert self.monitor.check() == False
        assert (scenario.to_dict(), scenario.scenarioIsRunning, scenario.is_stop_asked(), self.manager.get_scenarios()) == (before, True, False, [scenario])

    def test_security_private_informations(self):
        scenario = self.create_scenario(actions=[DeviceScenarioTool.create_device_action("code", RELAY_CODE, SCENARIO_TARGET_DEVICE, self.relay.uuid), CrashedAction(readOnly=False)])
        assert self.manager.add_scenario(scenario) == True

        for number in range(3):
            assert self.manager.run_scenario(scenario.uuid) == self.manager.wait_scenarios(30) == True
        assert self.monitor.check() == False

        with open(self.monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
            texts = [logFile.read(), str(self.monitor), self.monitor.to_json(), *[event.to_json() for event in self.events]]
        assert len(self.events) == 1
        for text in texts:
            assert RELAY_CODE not in text

    def test_security_several_threads(self):
        assert self.monitor.start() == True

        for number in range(30):
            scenario = self.create_scenario(f"scenario {number}")
            assert self.manager.add_scenario(scenario) == self.manager.run_scenario(scenario.uuid) == self.manager.wait_scenario(scenario.uuid, 30) == self.manager.remove_scenario(scenario.uuid) == True
        assert self.monitor.stop(30) == True
        assert [type(event).__name__ for event in self.events] == ["ScenarioMonitorStarted", "ScenarioMonitorStopped"]
