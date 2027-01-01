"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import *

class Test_thermostatController_s(unittest.TestCase):
    """
        security testing class of the ThermostatController

            test list:
                a bad order is never kept
                a locked device does nothing
                a falsified data changes nothing
                the address is not in the text of the class
    """

    def setUp(self):
        self.device = ThermostatController(homeAutomationDeviceAddress="adresse-secrete", readOnly=False)

    def test_security_bad_order(self):
        for key, content in [("wantedTemperature", 99), ("wantedTemperature", "20"), ("wantedTemperature", float("inf")), ("thermostatMode", "party"), ("temperature", 20), ("heating", True), ("unknown", True)]:
            assert self.device.request_value(key, content) == False
        assert self.device.get_waiting_values() == []

    def test_security_locked_device(self):
        self.device.lock()
        for value in self.device.homeAutomationDeviceValues:
            assert self.device.request_value(value.homeAutomationDeviceValueKey, True) == False
            assert self.device.remove_value(value.homeAutomationDeviceValueKey) == False
        assert self.device.get_waiting_values() == []

    def test_security_falsified_data(self):
        data = self.device.to_dict()

        for badData in [{"homeAutomationDeviceValues": "bad"}, {"homeAutomationDeviceValues": [{}]}, {"homeAutomationDeviceName": "a\nb"}]:
            assert self.device.from_dict(data | badData) == False
            assert self.device.to_dict() == data
            with self.assertRaises((TypeError, KeyError)):
                ThermostatController.__init_from_dict__(data | badData)

    def test_security_address(self):
        assert "adresse-secrete" not in str(self.device)
