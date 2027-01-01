"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import ThermostatController
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import HomeAutomationDeviceValueRequested
from tests.commons.testHelpers.testDevices import *

class Test_thermostatController_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the ThermostatController

            heritage:
                DevicesTests

            test scenarios:
                temperature and mode asked, heating started and ended, then found again after a restart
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
        device = ThermostatController(homeAutomationDeviceName="testDevice", readOnly=False)
        assert manager.add_device(device) == manager.set_device_reachable(device.uuid) == True
        self.receivedEvents.clear()

        manager.on_event = self.answer
        assert manager.request_value(device.uuid, "wantedTemperature", 19.5) == True
        assert device.get_wanted_temperature() == 19.5
        assert "HomeAutomationDeviceValueConfirmed" in self.get_events_names()
        assert manager.request_value(device.uuid, "thermostatMode", "heat") == True
        assert device.get_mode() == "heat"
        assert "HomeAutomationDeviceValueConfirmed" in self.get_events_names()

        for isHeating, eventName in [(True, "HomeAutomationDeviceHeatingStarted"), (False, "HomeAutomationDeviceHeatingEnded")]:
            manager.confirm_value(device.uuid, "heating", isHeating)
            assert eventName in self.get_events_names()

        # another start of the program: the class and the last contents of the device come back
        assert manager.save_devices() == True
        savedDevice = self.create_manager(self.create_file_storage()).get_device(device.uuid)
        assert type(savedDevice) is ThermostatController
        assert [value.homeAutomationDeviceValueConfirmed for value in savedDevice.homeAutomationDeviceValues] == [value.homeAutomationDeviceValueConfirmed for value in device.homeAutomationDeviceValues]
