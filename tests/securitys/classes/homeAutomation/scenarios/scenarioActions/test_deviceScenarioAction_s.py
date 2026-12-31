"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_deviceScenarioAction_s(DevicesTests, unittest.TestCase):
    """
        security testing class of the DeviceScenarioAction

            test list:
                by default an order for all the domicile never touches the doors
                a device refused by the manager stays refused
    """

    def test_security_doors(self):
        manager = self.create_domicile()
        scenario = Scenario(scenarioActions=[DeviceScenarioTool.create_device_action("open", True, "domicile")], readOnly=False)
        assert scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == False
        assert scenario.scenarioLastFailures[0]["reason"] == "deviceNotFound"
        assert self.relay.get_value("open").homeAutomationDeviceValueRequested is None

    def test_security_disabled_device(self):
        manager = self.create_domicile()
        self.relay.disable()
        scenario = Scenario(scenarioActions=[DeviceScenarioTool.create_device_action("open", True, "device", self.relay.uuid)], readOnly=False)
        assert scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == False
        assert scenario.scenarioLastFailures[0]["reason"] == "orderRefused"