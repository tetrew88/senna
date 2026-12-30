"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from tests.commons.testHelpers.testDevices import *

class Test_binarySensor_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the BinarySensor

            heritage:
                DevicesTests

            test scenarios:
                a door is opened then closed, and the sensor is found again after a restart
    """

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = BinarySensor(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        assert manager.confirm_value(device.uuid, "detected", True) == True
        assert device.is_detected() == True
        assert "HomeAutomationDeviceDetectionStarted" in self.get_events_names()
        assert manager.confirm_value(device.uuid, "detected", False) == True
        assert device.is_detected() == False
        assert "HomeAutomationDeviceDetectionEnded" in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is BinarySensor
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
