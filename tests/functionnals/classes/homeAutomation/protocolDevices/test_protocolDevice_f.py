"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.protocolDevices.protocolDevice import ProtocolDevice
from tests.commons.testHelpers.testDevices import *

class Test_protocolDevice_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the ProtocolDevice

            heritage:
                DevicesTests

            test scenarios:
                a protocol gives its informations about a lamp, they change, then come back after a restart
    """

    def test_scenario(self):
        manager = self.create_manager(self.create_file_storage())
        self.receivedEvents.clear()
        lamp = HomeAutomationDevice(homeAutomationDeviceName="lamp", homeAutomationDeviceAddress="12", readOnly=False)
        assert manager.add_device(lamp) == True
        assert manager.set_protocol_device(lamp.uuid, ProtocolDevice(protocolDeviceProtocolName="wifi", readOnly=False)) == True
        assert lamp.homeAutomationDeviceProtocolName == "wifi"

        # an update of the device
        assert manager.update_protocol_device(lamp.uuid, {"protocolDeviceFirmwareVersion": "2.3"}) == True
        assert (self.receivedEvents[-1].protocolDeviceOldValue, self.receivedEvents[-1].protocolDeviceNewValue) == ("", "2.3")
        assert self.get_events_names() == ["HomeAutomationDeviceRegistered", "ProtocolDeviceLinked", "ProtocolDeviceInformationChanged"]

        # another start of the program
        savedLamp = self.create_manager(self.create_file_storage()).get_device(lamp.uuid)
        assert type(savedLamp.homeAutomationDeviceProtocolDevice) is ProtocolDevice
        assert savedLamp.homeAutomationDeviceProtocolDevice.protocolDeviceFirmwareVersion == "2.3"
