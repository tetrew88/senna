"""extra import"""
import json
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonToolTests_f import *
from tests.commons.testHelpers.testDevices import *

class Test_homeAutomationDeviceTool_f(DevicesTests, CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTool

            heritage:
                DevicesTests
                CommonToolTests_f

            test list:
                devices sent to another computer
    """

    coreClass = HomeAutomationDeviceTool
    baseData = {"id": 1, "readOnly": False}

    def test_scenario_devices_sent_to_another_computer(self):
        # the records only contain simple values: they become a text, then devices again
        text = json.dumps([HomeAutomationDeviceTool.get_device_record(device) for device in [self.create_lamp(), self.create_relay()]])
        devices = HomeAutomationDeviceTool.sort_devices([HomeAutomationDeviceTool.build_device(record) for record in json.loads(text)])
        assert [device.homeAutomationDeviceName for device in devices] == ["Door", "lamp"]

        # the page of the kitchen only shows its lights
        lights = HomeAutomationDeviceTool.find_devices(devices, {"homeAutomationDevicePlaceId": "kitchen", "homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_LIGHTING})
        assert [device.homeAutomationDeviceName for device in lights] == ["lamp"]
        assert [value.homeAutomationDeviceValueKey for value in lights[0].get_writable_values()] == ["brightness"]
