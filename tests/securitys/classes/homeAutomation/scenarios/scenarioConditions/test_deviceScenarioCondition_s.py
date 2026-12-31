"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_deviceScenarioCondition_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the DeviceScenarioCondition

            test list:
                1. the old content of a device which does not answer, or which is disabled, is not trusted
                2. a private content is never in an event of the manager
    """

    def test_security_unreachable(self):
        condition = DeviceScenarioTool.create_device_condition("power", 20, "device", self.lamp.uuid)
        assert self.deviceManager.confirm_value(self.lamp.uuid, "power", 20) == True
        assert condition.is_fulfilled(None, self.programManagers) == True

        assert self.deviceManager.set_device_unreachable(self.lamp.uuid) == True
        assert condition.is_fulfilled(None, self.programManagers) == False
        assert self.deviceManager.set_device_reachable(self.lamp.uuid) == True
        self.lamp.isActive = False
        assert condition.is_fulfilled(None, self.programManagers) == False

    def test_security_event(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        condition = DeviceScenarioTool.create_device_condition("code", RELAY_CODE, "device", self.relay.uuid, conditionName="door")
        assert manager.add_scenario(scenario) == manager.add_condition(scenario.uuid, condition) == manager.update_condition(scenario.uuid, condition.uuid, {"deviceScenarioConditionValueContent": RELAY_CODE + "1"}) == True
        assert self.scenariosEvents != []

        for event in self.scenariosEvents:
            assert RELAY_CODE not in str(event) and RELAY_CODE not in manager.get_event_text(event)