"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_deviceScenarioTrigger_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the DeviceScenarioTrigger

            test list:
                1. the scenario is launched when the content becomes the awaited one, not at each value
                2. all the comparisons
                3. only the devices of the target and their awaited value are watched
                4. each press of a button launches the scenario, one time
    """

    def test_functional_threshold(self):
        trigger = DeviceScenarioTool.create_device_trigger("power", 25, "device", self.lamp.uuid, comparison="higher")
        assert self.get_answers(trigger, self.lamp, "power", [20, 26, 27, 25, 30]) == [False, True, False, False, True]

    def test_functional_comparisons(self):
        for comparison, answers in [("any", [True, True, False]), ("equal", [False, True, False]), ("different", [True, False, False]), ("lower", [True, False, False])]:
            self.deviceManager = self.create_domicile()
            self.programManagers = {HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager}
            trigger = DeviceScenarioTool.create_device_trigger("power", 20, "device", self.lamp.uuid, comparison=comparison)
            assert self.get_answers(trigger, self.lamp, "power", [10, 20, 20]) == answers, comparison

    def test_functional_target(self):
        # the content changes each time
        power = 0

        for target, answer in [(("device", self.lamp.uuid), True), (("device", self.relay.uuid), False), (("place", "kitchen"), True), (("place", "kitchen", "lighting"), True),
                               (("place", "kitchen", "alarm"), False), (("place", "entrance"), False), (("domicile",), True), (("domicile", "other"), False)]:
            trigger = DeviceScenarioTool.create_device_trigger("power", 0, *target, comparison="any")
            power = power + 1
            assert self.get_answers(trigger, self.lamp, "power", [power]) == [answer], target

        trigger = DeviceScenarioTool.create_device_trigger("brightness", 0, "device", self.lamp.uuid, comparison="any")
        assert self.get_answers(trigger, self.lamp, "power", [50]) == [False]

    def test_functional_button(self):
        remote = RemoteController(homeAutomationDeviceName="remote", readOnly=False)
        assert self.deviceManager.add_device(remote) == True
        trigger = DeviceScenarioTool.create_button_trigger(remote.uuid, "button1", BUTTON_SHORT_PRESS)

        for gesture, count in [(BUTTON_SHORT_PRESS, 1), (BUTTON_SHORT_PRESS, 1), (BUTTON_LONG_PRESS, 0)]:
            self.receivedEvents.clear()
            assert self.deviceManager.confirm_value(remote.uuid, "button1", gesture) == True
            assert [trigger.is_triggered(event, self.programManagers) for event in self.receivedEvents].count(True) == count