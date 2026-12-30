"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from tests.commons.testHelpers.testDevices import *

class Test_sensor_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the Sensor

            heritage:
                DevicesTests

            test scenarios:
                a sensor gives a sign, then is found again after a restart
    """

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = Sensor(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        assert device.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="battery", readOnly=False)) == True
        assert manager.confirm_value(device.uuid, "battery", 80) == True
        assert device.is_recent(60) == True
        assert "HomeAutomationDeviceValueChanged" in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is Sensor
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
