"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.sensors.measureSensor import MeasureSensor
from tests.commons.testHelpers.testDevices import *

class Test_measureSensor_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the MeasureSensor

            heritage:
                DevicesTests

            test scenarios:
                a temperature is measured, then found again after a restart
    """

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = MeasureSensor(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        assert manager.confirm_value(device.uuid, "measure", 21.5) == True
        assert device.get_measure() == 21.5
        assert "HomeAutomationDeviceValueChanged" in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is MeasureSensor
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
