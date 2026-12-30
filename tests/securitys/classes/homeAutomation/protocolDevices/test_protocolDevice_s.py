"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.protocolDevices.protocolDevice import *

class Test_protocolDevice_s(unittest.TestCase):
    """
        security testing class of the ProtocolDevice

            test list:
                a falsified data changes nothing
                a device refuses the informations of another protocol
                a locked device only gives a copy
    """

    def setUp(self):
        self.protocolDevice = ProtocolDevice(protocolDeviceProtocolName="wifi", readOnly=False)

    def test_security_falsified_data(self):
        data = self.protocolDevice.to_dict()

        for badData in [{"protocolDeviceProtocolName": "a\nb"}, {"protocolDeviceIsListening": "False"}, {"protocolDeviceWakeUpInterval": float("inf")}]:
            assert self.protocolDevice.from_dict(data | badData) == False
            assert self.protocolDevice.to_dict() == data
            with self.assertRaises(TypeError):
                ProtocolDevice.__init_from_dict__(data | badData)

    def test_security_other_protocol(self):
        device = HomeAutomationDevice(homeAutomationDeviceProtocolName="gpio", readOnly=False)
        with self.assertRaises(TypeError):
            device.homeAutomationDeviceProtocolDevice = self.protocolDevice
        assert device.homeAutomationDeviceProtocolDevice is None

    def test_security_locked_device(self):
        device = HomeAutomationDevice(homeAutomationDeviceProtocolDevice=self.protocolDevice)
        device.homeAutomationDeviceProtocolDevice.protocolDeviceFirmwareVersion = "falsified"
        assert self.protocolDevice.protocolDeviceFirmwareVersion == ""
