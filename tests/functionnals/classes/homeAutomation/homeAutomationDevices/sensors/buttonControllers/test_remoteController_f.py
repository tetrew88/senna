"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.remoteController import RemoteController
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceButtonPressed import HomeAutomationDeviceButtonPressed
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import LightBulb
from tests.commons.testHelpers.testDevices import *

class Test_remoteController_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the RemoteController

            heritage:
                DevicesTests

            test scenarios:
                a button of a remote control turns on a light
    """

    def test_scenario(self):
        manager = self.manager = self.create_manager(self.create_file_storage())
        device = RemoteController(buttonsCount=4, homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        bulb = LightBulb(homeAutomationDeviceName="bulb", readOnly=False)
        assert manager.add_device(bulb) == manager.set_device_reachable(bulb.uuid) == True

        def press_remote(event):
            if isinstance(event, HomeAutomationDeviceButtonPressed) and event.homeAutomationDeviceValueKey == "button3":
                manager.request_value(bulb.uuid, "on", event.subEvent == "swipeUp")

        manager.on_event = press_remote
        assert manager.confirm_value(device.uuid, "button1", "shortPress") == True
        assert bulb.has_waiting_order() == False
        assert manager.confirm_value(device.uuid, "button3", "swipeUp") == True
        assert bulb.get_value("on").homeAutomationDeviceValueRequested == True

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is RemoteController
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
