"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lockControllers.lockController import LockController
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import HomeAutomationDeviceValueRequested
from tests.commons.testHelpers.testDevices import *

class Test_lockController_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the LockController

            heritage:
                DevicesTests

            test scenarios:
                locked, unlocked, then found again after a restart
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
        device = LockController(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        manager.on_event = self.answer
        assert manager.request_value(device.uuid, "doorLocked", True) == True
        assert device.is_door_locked()
        assert "HomeAutomationDeviceDoorLocked" in self.get_events_names()
        assert manager.request_value(device.uuid, "doorLocked", False) == True
        assert device.is_door_locked() == False
        assert "HomeAutomationDeviceDoorUnlocked" in self.get_events_names()

        manager.confirm_value(device.uuid, "jammed", True)
        assert "HomeAutomationDeviceLockJammed" in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is LockController
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
