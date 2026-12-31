"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.scenarioManager import *
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioManager_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the ScenarioManager

            heritage:
                ScenariosTests

            test scenarios:
                1. The user creates a scenario, launches it, and finds it after a restart
                2. The event of a device launches a scenario
                3. Two scenarios in progress together, one is stopped
                4. A device which does not answer does not stop the scenario
    """

    def test_functional_restart(self):
        manager = self.create_scenario_manager(self.create_scenarios_storage())
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == manager.add_action(scenario.uuid, ScenarioTool.create_wait_action(0.01, "pause")) == True
        assert manager.run_scenario(scenario.uuid) == manager.wait_scenarios(30) == manager.save_scenarios() == True

        newManager = self.create_scenario_manager(self.create_scenarios_storage())
        found = newManager.get_scenarios_by_name("good night")[0]
        assert (found.uuid, found.scenarioState, found.scenarioExecutionsCount) == (scenario.uuid, "succeeded", 1)
        assert [action.scenarioActionName for action in found.scenarioActions] == ["lamp", "pause"]
        assert newManager.run_scenario(found.uuid) == newManager.wait_scenarios(30) == True
        assert found.scenarioExecutionsCount == 2

    def test_functional_event_of_a_device(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert manager.add_scenario(scenario) == True

        def on_event(event):
            if type(event).__name__ == "HomeAutomationDeviceValueChanged" and event.targetHomeAutomationDeviceValueKey == "open":
                manager.run_scenario(scenario.uuid)

        # the door opens: the lamp is asked to turn on
        self.deviceManager.on_event = on_event
        assert self.deviceManager.confirm_value(self.relay.uuid, "open", True) == True
        assert manager.wait_scenario(scenario.uuid, 30) == True
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested == 20

    def test_functional_two_scenarios(self):
        manager = self.create_scenario_manager()
        first = self.create_scenario("first", [ScenarioTool.create_wait_action(1000.0)])
        second = self.create_scenario("second", [ScenarioTool.create_wait_action(0.05)])

        for scenario in (first, second):
            assert manager.add_scenario(scenario) == manager.run_scenario(scenario.uuid) == True
        assert manager.stop_scenario(first.uuid) == True
        assert manager.wait_scenarios(30) == True
        assert (first.scenarioState, second.scenarioState) == ("stopped", "succeeded")

    def test_functional_device_which_does_not_answer(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario(actions=[ScenarioTool.create_device_action("open", True, SCENARIO_TARGET_DEVICE, self.relay.uuid),
                                                 ScenarioTool.create_device_action("brightness", 20, SCENARIO_TARGET_DEVICE, self.lamp.uuid)])
        assert self.deviceManager.set_device_unreachable(self.relay.uuid) == manager.add_scenario(scenario) == True
        assert manager.run_scenario(scenario.uuid) == manager.wait_scenario(scenario.uuid, 30) == True
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested == 20

        failures = self.scenariosEvents[-1].extraData["failures"]
        assert [(failure["deviceUuid"], failure["reason"]) for failure in failures] == [(self.relay.uuid, "deviceNotReachable")]
