"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_deviceScenarioTrigger_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the DeviceScenarioTrigger

            test list:
                1. a secret content never launches a scenario
                2. the awaited content is never in an event of the manager
                3. an event about an unknown device, or damaged, is ignored
    """

    def test_security_secret(self):
        trigger = DeviceScenarioTool.create_device_trigger("code", RELAY_CODE, "device", self.relay.uuid)
        assert self.get_answers(trigger, self.relay, "code", [RELAY_CODE]) == [False]

    def test_security_event(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        trigger = DeviceScenarioTool.create_device_trigger("open", RELAY_CODE, "device", self.relay.uuid, triggerName="door")
        assert manager.add_scenario(scenario) == manager.add_trigger(scenario.uuid, trigger) == manager.update_trigger(scenario.uuid, trigger.uuid, {"deviceScenarioTriggerValueContent": RELAY_CODE + "1"}) == True
        assert manager.remove_trigger(scenario.uuid, trigger.uuid) == True
        assert self.scenariosEvents != []

        for event in self.scenariosEvents:
            assert RELAY_CODE not in str(event) and RELAY_CODE not in manager.get_event_text(event)

    def test_security_unknown_device(self):
        trigger = DeviceScenarioTool.create_device_trigger("on", True, "domicile")

        for event in (None, 5, Event(), HomeAutomationDeviceValueChanged(targetHomeAutomationDeviceUuid="unknown", targetHomeAutomationDeviceValueKey="on", newValue=True), HomeAutomationDeviceButtonPressed(homeAutomationDeviceValueKey="on")):
            assert trigger.is_triggered(event, self.programManagers) == False