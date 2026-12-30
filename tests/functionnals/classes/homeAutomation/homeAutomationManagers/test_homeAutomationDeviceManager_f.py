"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import *
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import HomeAutomationDeviceValueRequested
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from tests.commons.testHelpers.testDevices import *

class ProtocolManager(HomeAutomationDeviceManager):
    """
        example of program: it sends each content asked to a lamp which answers immediately
    """
    def on_event(self, event):
        if isinstance(event, HomeAutomationDeviceValueRequested):
            assert self.confirm_value(event.targetHomeAutomationDeviceUuid, event.targetHomeAutomationDeviceValueKey, event.newValue) == True

class Test_homeAutomationDeviceManager_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceManager

            heritage:
                DevicesTests

            test scenarios:
                1. A lamp is turned on, the program stops, then starts again and finds the lamp
                2. The protocol reads the waiting devices
    """

    def test_scenario_lamp_after_a_restart(self):
        manager = ProtocolManager(managerName="devices", logFilePath=os.path.join(self.directory, "logs", "devices.log"), readOnly=False)
        assert manager.open(self.create_file_storage()) == True
        lamp = self.create_lamp()
        assert manager.add_device(lamp) == True

        # the lamp does not answer yet: nothing is asked
        assert manager.request_value(lamp.uuid, "brightness", 50) == False
        assert manager.set_device_reachable(lamp.uuid) == True
        assert manager.request_value(lamp.uuid, "brightness", 50) == True
        assert (lamp.get_value("brightness").homeAutomationDeviceValueConfirmed, lamp.get_waiting_values()) == (50, [])
        assert manager.save_devices() == True

        # another start of the program
        newManager = self.create_manager(self.create_file_storage())
        savedLamp = newManager.get_device(lamp.uuid)
        assert (savedLamp.homeAutomationDeviceName, savedLamp.homeAutomationDeviceAddress, savedLamp.homeAutomationDeviceIsReachable) == ("lamp", LAMP_ADDRESS, False)
        assert savedLamp.get_value("brightness").homeAutomationDeviceValueConfirmed == 50

        text = LogFileTool.read_file(manager.logFilePath)
        for line in ["home automation device registered: lamp", "home automation device not reachable: lamp, brightness", "home automation device value confirmed: lamp, brightness"]:
            assert line in text, line

    def test_scenario_protocol_reads_the_waiting_devices(self):
        manager = self.create_domicile()
        assert manager.request_value(self.lamp.uuid, "brightness", 10) == True
        assert manager.request_value(self.relay.uuid, "open", True) == True

        for device in manager.get_waiting_devices("gpio"):
            for value in device.get_waiting_values():
                assert manager.confirm_value(device.uuid, value.homeAutomationDeviceValueKey, value.homeAutomationDeviceValueRequested) == True
        assert self.relay.get_value("open").homeAutomationDeviceValueConfirmed == True
        assert manager.get_waiting_devices() == [self.lamp]
