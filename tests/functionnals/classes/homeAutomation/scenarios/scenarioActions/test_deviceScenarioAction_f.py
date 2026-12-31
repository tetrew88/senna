"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import LightBulb
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import MultiDevice
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_deviceScenarioAction_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the DeviceScenarioAction

            test list:
                1. a lamp added in the kitchen follows the scenario without change
                2. a part of a MultiDevice receives the order of its place
    """

    def test_functional_new_lamp(self):
        manager = self.create_domicile()
        action = DeviceScenarioTool.create_brightness_action(30, "place", "kitchen")
        scenario = Scenario(scenarioActions=[action], readOnly=False)
        assert scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == True

        lamp = self.create_lamp()
        lamp.homeAutomationDeviceAddress = "other"
        assert manager.add_device(lamp) == True
        assert manager.set_device_reachable(lamp.uuid) == True
        assert scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == True
        assert lamp.get_value("brightness").homeAutomationDeviceValueRequested == 30

    def test_functional_part(self):
        manager = self.create_manager()
        part = LightBulb(homeAutomationDeviceName="ceiling", homeAutomationDevicePlaceId="kitchen", readOnly=False)
        device = MultiDevice(multiDeviceParts=[part], homeAutomationDevicePlaceId="garage", readOnly=False)
        assert manager.add_device(device) == True
        assert manager.set_device_reachable(device.uuid) == True

        assert Scenario(scenarioActions=[DeviceScenarioTool.create_turn_on_action("place", "kitchen")], readOnly=False).run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == True
        assert part.get_value("on").homeAutomationDeviceValueRequested == True