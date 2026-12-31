"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import HomeAutomationDeviceValueRequested
from tests.commons.testHelpers.testDevices import *

class Test_multiDevice_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the MultiDevice

            heritage:
                DevicesTests

            test scenarios:
                the two relays of a device are controlled separately, then found again after a restart
    """

    def answer(self, event):
        """
            method used for replace the protocol: the device does immediately what is asked
        """
        self.receivedEvents.append(event)

        if isinstance(event, HomeAutomationDeviceValueRequested):
            assert self.manager.confirm_value(event.targetHomeAutomationDeviceUuid, event.targetHomeAutomationDeviceValueKey, event.newValue) == True

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = MultiDevice(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        manager.on_event = self.answer
        kitchen = Relay(homeAutomationDeviceName="kitchen", readOnly=False)
        hall = Relay(homeAutomationDeviceName="hall", readOnly=False)
        assert manager.add_part(device.uuid, kitchen) == manager.add_part(device.uuid, hall) == True
        assert manager.request_value(hall.uuid, "on", True) == True
        assert (kitchen.is_on(), hall.is_on()) == (False, True)
        assert "HomeAutomationDeviceTurnedOn" in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is MultiDevice
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
        for part in device.multiDeviceParts:
            savedPart = savedDevice.get_part(part.uuid)
            assert (type(savedPart), savedPart.get_values_contents()) == (type(part), part.get_values_contents())
