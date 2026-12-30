"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *

class Test_homeAutomationDevice_s(unittest.TestCase):
    """
        security testing class of the HomeAutomationDevice

            test list:
                a name can not write a false line in a log
                a very long name is refused
                the address is never in a text of the class
                a locked class does not change
                a falsified data does not change the class
                a falsified data does not create a device
                a number is not taken for True or False
                a secret value is never in the text of the device
                a falsified data can not create an other class than a value
    """

    def setUp(self):
        self.device = HomeAutomationDevice(homeAutomationDeviceName="ceiling", homeAutomationDevicePlaceId="kitchen", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress="192.0.2.7", readOnly=False)

    def test_security_name_on_several_lines(self):
        for attribute in ("homeAutomationDeviceName", "homeAutomationDeviceRole", "homeAutomationDeviceDomicileId", "homeAutomationDevicePlaceId", "homeAutomationDeviceProtocolName", "homeAutomationDeviceAddress", "homeAutomationDeviceEngineName", "homeAutomationDeviceManufacturer", "homeAutomationDeviceModel"):
            value = getattr(self.device, attribute)

            for name in ("lamp\nERROR false line", "lamp\r", "lamp\x1b[31m", "lamp\x00", "lamp\u2028false line"):
                with self.assertRaises(TypeError):
                    setattr(self.device, attribute, name)
            assert getattr(self.device, attribute) == value

    def test_security_very_long_name(self):
        with self.assertRaises(TypeError):
            self.device.homeAutomationDeviceName = "a" * 1000000
        assert self.device.homeAutomationDeviceName == "ceiling"

    def test_security_address(self):
        for text in (str(self.device), repr(self.device)):
            assert "192.0.2.7" not in text

    def test_security_locked_class(self):
        self.device.lock()
        data = self.device.to_dict()

        assert self.device.set_reachable() == False
        assert self.device.update({"homeAutomationDeviceName": "garage"}) == False
        assert self.device.from_dict(data | {"homeAutomationDeviceName": "garage"}) == False
        with self.assertRaises(PermissionError):
            self.device.homeAutomationDeviceProtocolName = "gpio"
        assert self.device.to_dict() == data

    def test_security_falsified_data(self):
        data = self.device.to_dict()

        for badData in ({"homeAutomationDevicePlaceId": "a\nb"}, {"homeAutomationDeviceProtocolName": ["zwave"]}, {"homeAutomationDeviceIsReachable": "True"}):
            assert self.device.from_dict(data | {"homeAutomationDeviceName": "garage"} | badData) == False
            assert self.device.to_dict() == data

    def test_security_creation_from_a_falsified_data(self):
        data = self.device.to_dict()

        for badData in ({"homeAutomationDeviceName": "a\nb"}, {"homeAutomationDevicePlaceId": 1}, {"homeAutomationDeviceIsReachable": None}):
            with self.assertRaises(TypeError):
                HomeAutomationDevice.__init_from_dict__(data | badData)

    def test_security_secret_value(self):
        self.device.add_value(HomeAutomationDeviceValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="4821", homeAutomationDeviceValueIsSecret=True))
        assert "4821" not in str(self.device)
        assert "4821" not in repr(self.device)

    def test_security_class_of_a_value(self):
        data = self.device.to_dict()

        for name in ("HomeAutomationDevice", "MainClass", "os.system", "Exception"):
            values = [{"valueClassesNames": [name], "valueData": data}]
            with self.assertRaises(ValueError):
                HomeAutomationDevice.__init_from_dict__(data | {"homeAutomationDeviceValues": values})
            assert self.device.from_dict(data | {"homeAutomationDeviceValues": values}) == False
        assert self.device.to_dict() == data

    def test_security_number_instead_of_bool(self):
        for value in (0, 1, "True", None):
            with self.assertRaises(TypeError):
                self.device.homeAutomationDeviceIsReachable = value
        assert self.device.homeAutomationDeviceIsReachable == False
