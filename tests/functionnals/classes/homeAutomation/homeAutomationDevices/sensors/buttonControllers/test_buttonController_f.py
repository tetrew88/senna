"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.buttonController import ButtonController
from tests.commons.testHelpers.testDevices import *

class Test_buttonController_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the ButtonController

            heritage:
                DevicesTests

            test scenarios:
                a button is pressed twice, then found again after a restart
    """

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = ButtonController(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        assert manager.confirm_value(device.uuid, "button1", "shortPress") == True
        assert device.get_last_gesture() == "shortPress"
        assert "HomeAutomationDeviceButtonPressed" in self.get_events_names()
        assert manager.confirm_value(device.uuid, "button1", "shortPress") == True
        assert device.get_last_gesture() == "shortPress"
        assert "HomeAutomationDeviceButtonPressed" in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is ButtonController
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
