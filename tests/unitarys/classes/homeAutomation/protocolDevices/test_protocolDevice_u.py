"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.protocolDevices.protocolDevice import *
from tests.commons.commonProtocolDeviceTests_u import *

class Test_protocolDevice_u(CommonProtocolDeviceTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDevice

            heritage:
                CommonProtocolDeviceTests_u

            test list (in addition to the inherited tests):
                information unknown by the mother
    """

    coreClass = ProtocolDevice
    attributes = {
        "protocolDeviceProtocolName": ("wifi", [1, None, "a\nb", " a"]),
        "protocolDeviceFirmwareVersion": ("1.4", [1, None, "a\nb", " a"]),
        "protocolDeviceIsListening": (False, [0, "True", None]),
        "protocolDeviceWakeUpInterval": (3600.0, [-1, True, "1", None, float("nan"), float("inf")])
    }
    defaultValues = {"protocolDeviceProtocolName": "", "protocolDeviceFirmwareVersion": "", "protocolDeviceIsListening": True, "protocolDeviceWakeUpInterval": 0}

    def test_information_unknown_by_the_mother(self):
        # only a daughter knows its addresses and its security
        assert (self.instance.is_secure(), self.instance.check_device_address_conformity("192.0.2.1"), self.instance.check_device_address_conformity(12)) == (False, True, False)
