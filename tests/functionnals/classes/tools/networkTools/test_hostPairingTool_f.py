"""extra import"""
import unittest

"""core imports"""
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonToolTests_f import *

class Test_hostPairingTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTool

            heritage:
                CommonToolTests_f

            test scenarios (in addition to the inherited tests):
                1. Two computers create the same key from the code, and send data with it
    """

    coreClass = HostPairingTool

    def setUp(self):
        self.baseData = {"id": 1, "toolId": 10, "readOnly": False, "toolConfig": {"room": "kitchen"}}

    def test_scenario_two_computers(self):
        code = HostPairingTool.create_pairing_code()
        newHost, central = HostPairingTool.create_private_key(), HostPairingTool.create_private_key()

        # each computer only receives the hello of the other one
        newHostPublic = HostPairingTool.read_hello(HostPairingTool.create_hello(HostPairingTool.get_public_key(newHost)))
        centralPublic = HostPairingTool.read_hello(HostPairingTool.create_hello(HostPairingTool.get_public_key(central)))
        newHostKey = HostPairingTool.create_pairing_key(newHost, newHostPublic, centralPublic, code)
        centralKey = HostPairingTool.create_pairing_key(central, newHostPublic, centralPublic, code.lower().replace("-", " "))

        data = HostPairingTool.create_step("test", centralKey, {"value": 20.5})
        assert HostPairingTool.read_step(data, "test", newHostKey) == {"value": 20.5}
