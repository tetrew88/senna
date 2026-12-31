"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionDiffChecked import ScenarioActionDiffChecked
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioDiffChecked import ScenarioDiffChecked
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_scenario_s(DevicesTests, unittest.TestCase):
    """
        security testing class of the Scenario

            test list:
                two scenarios which launch each other
                private informations
                differences between two scenarios
                locked scenario
                record which was changed
    """

    def test_security_loop(self):
        first, second = Scenario(readOnly=False), Scenario(readOnly=False)
        assert first.add_action(ScenarioTool.create_launch_action(second.uuid)) == True
        assert second.add_action(ScenarioTool.create_launch_action(first.uuid)) == True

        assert first.run(knownScenarios=[first, second]) == False
        assert (first.scenarioExecutionsCount, second.scenarioExecutionsCount) == (1, 1)
        assert second.scenarioLastFailures[0]["reason"] == "scenarioNotLaunched"

    def test_security_private_informations(self):
        class SecretCrash(ScenarioAction):
            def execute(self, scenario, programManagers):
                raise ValueError(RELAY_CODE)

        manager = self.create_domicile()
        scenario = Scenario(scenarioActions=[DeviceScenarioTool.create_device_action("code", RELAY_CODE, "device", self.relay.uuid), DeviceScenarioTool.create_device_action("open", RELAY_CODE, "device", self.relay.uuid), SecretCrash()], readOnly=False)
        assert scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == False
        assert [failure["reason"] for failure in scenario.scenarioLastFailures] == ["orderRefused", "ValueError"]

        for text in (str(scenario), str(scenario.scenarioLastFailures), str(scenario.scenarioActions[0])):
            assert RELAY_CODE not in text

    def test_security_differences(self):
        private = DeviceScenarioTool.create_device_action("code", RELAY_CODE, "device")
        other = DeviceScenarioTool.create_device_action("code", "0000", "device")

        # the second comparison: two actions of different classes
        for first, second, eventClass, name in [(private, other, ScenarioActionDiffChecked, "deviceScenarioActionValueContent"), (ScenarioAction(), private, ScenarioActionDiffChecked, ""),
                                                (Scenario(scenarioActions=[private]), Scenario(scenarioActions=[other]), ScenarioDiffChecked, "scenarioActions")]:
            event = eventClass(readOnly=False)
            assert event.compare_instances(first, second) == True
            assert RELAY_CODE not in event.to_json()

            if name != "":
                assert event.differences[name] == {"old": "hidden", "new": "hidden"}

    def test_security_locked_scenario(self):
        manager = self.create_domicile()
        scenario = Scenario(scenarioActions=[DeviceScenarioTool.create_brightness_action(10, "domicile")])
        assert (scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}), scenario.from_dict(Scenario().to_dict()), scenario.scenarioState) == (False, False, "waiting")

        # the actions given by a locked scenario are locked copies
        with self.assertRaises(PermissionError):
            scenario.scenarioActions[0].deviceScenarioActionValueContent = 90

    def test_security_changed_record(self):
        record = ScenarioTool.get_scenario_record(Scenario(scenarioActions=[ScenarioTool.create_wait_action(1)]))
        action = record["scenarioData"]["scenarioActions"][0]

        # only the classes of actions can be built, never another class of the program
        action["actionClassesNames"] = ["HomeAutomationDeviceManager", "Popen"]
        assert ScenarioTool.build_scenario(record) is None