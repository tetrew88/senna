"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_deviceScenarioCondition_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the DeviceScenarioCondition

            test list:
                1. the condition reads the content which is confirmed now
                2. one device of the place is enough
    """

    def test_functional_content(self):
        condition = DeviceScenarioTool.create_device_condition("power", 25, "device", self.lamp.uuid, comparison="lower")
        # not known yet
        assert condition.is_fulfilled(None, self.programManagers) == False

        for power, answer in [(20, True), (25, False)]:
            assert self.deviceManager.confirm_value(self.lamp.uuid, "power", power) == True
            assert condition.is_fulfilled(None, self.programManagers) == answer

    def test_functional_place(self):
        assert self.deviceManager.confirm_value(self.lamp.uuid, "power", 20) == True

        for target, answer in [(("place", "kitchen"), True), (("place", "entrance"), False), (("domicile",), True), (("domicile", "", "alarm"), False)]:
            assert DeviceScenarioTool.create_device_condition("power", 20, *target).is_fulfilled(None, self.programManagers) == answer, target