"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiSensor import MultiSensor
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from classes.homeAutomation.homeAutomationDevices.sensors.measureSensor import MeasureSensor
from tests.commons.testHelpers.testDevices import *

class Test_multiSensor_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the MultiSensor

            heritage:
                DevicesTests

            test scenarios:
                a motion and a temperature, then found again after a restart
    """

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = MultiSensor(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        motion = BinarySensor(binarySensorType="motion", readOnly=False)
        temperature = MeasureSensor(measureSensorType="temperature", readOnly=False)
        assert manager.add_part(device.uuid, motion) == manager.add_part(device.uuid, temperature) == True
        assert manager.confirm_value(motion.uuid, "detected", True) == manager.confirm_value(temperature.uuid, "measure", 21.5) == True
        assert (device.is_detected("motion"), device.get_measure("temperature")) == (True, 21.5)
        assert "HomeAutomationDeviceDetectionStarted" in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is MultiSensor
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
        for part in device.multiDeviceParts:
            savedPart = savedDevice.get_part(part.uuid)
            assert (type(savedPart), savedPart.get_values_contents()) == (type(part), part.get_values_contents())
