"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue
from tests.commons.testHelpers.testDevices import *

class Test_controllableDevice_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the ControllableDevice

            heritage:
                DevicesTests

            test scenarios:
                an order asked by the user is cancelled
    """

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = ControllableDevice(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        assert device.add_value(HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="open", homeAutomationDeviceValueIsWritable=True, readOnly=False)) == True
        assert manager.request_value(device.uuid, "open", True) == True
        assert manager.get_waiting_devices() == [device]
        assert device.cancel_orders() == True
        assert manager.get_waiting_devices() == []

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is ControllableDevice
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
