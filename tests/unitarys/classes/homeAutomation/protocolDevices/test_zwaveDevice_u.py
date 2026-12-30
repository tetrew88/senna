"""extra import"""
import unittest

"""core imports"""
from globalValues import ZWAVE_SECURITY_S2_AUTHENTICATED
from classes.homeAutomation.protocolDevices.zwaveDevice import *
from tests.commons.commonProtocolDeviceTests_u import *

class Test_zwaveDevice_u(CommonProtocolDeviceTests_u, unittest.TestCase):
    """
        testing class of the ZwaveDevice

            heritage:
                CommonProtocolDeviceTests_u

            test list (in addition to the inherited tests):
                addresses
                security
    """

    coreClass = ZwaveDevice
    attributes = {
        "protocolDeviceProtocolName": ("zwave", ["wifi", "", 1, None]),
        "protocolDeviceFirmwareVersion": ("1.4", [1, None, "a\nb", " a"]),
        "protocolDeviceIsListening": (False, [0, "True", None]),
        "protocolDeviceWakeUpInterval": (3600.0, [-1, True, "1", None, float("nan"), float("inf")]),
        "zwaveManufacturerId": (134, [-1, 65536, True, 1.5, "1", None]),
        "zwaveProductType": (2, [-1, 65536, True, 1.5, "1", None]),
        "zwaveProductId": (130, [-1, 65536, True, 1.5, "1", None]),
        "zwaveEndpointsCount": (4, [-1, 128, True, 1.5, "1", None]),
        "zwaveSecurityClass": (ZWAVE_SECURITY_S2_AUTHENTICATED, ["s3", 1, None])
    }
    defaultValues = {"protocolDeviceProtocolName": "zwave", "protocolDeviceFirmwareVersion": "", "protocolDeviceIsListening": True, "protocolDeviceWakeUpInterval": 0, "zwaveManufacturerId": 0, "zwaveProductType": 0, "zwaveProductId": 0, "zwaveEndpointsCount": 0, "zwaveSecurityClass": ""}

    def test_addresses(self):
        for address, nodeId, isLongRange in [("1", 1, False), ("232", 232, False), ("256", 256, True), ("4000", 4000, True)]:
            assert (ZwaveDevice.get_node_id(address), ZwaveDevice.is_long_range_address(address), ZwaveDevice.check_device_address_conformity(address)) == (nodeId, isLongRange, True)

        for address in ("", "0", "012", "233", "255", "4001", "99999", "-1", "1.5", "1/2", "\u0661", "zwave", 12, None):
            assert (ZwaveDevice.get_node_id(address), ZwaveDevice.is_long_range_address(address), ZwaveDevice.check_device_address_conformity(address)) == (None, False, False), address

    def test_security(self):
        for securityClass in ["", *ZWAVE_SECURITY_CLASSES]:
            assert ZwaveDevice(zwaveSecurityClass=securityClass).is_secure() == (securityClass not in ["", ZWAVE_SECURITY_NONE])
