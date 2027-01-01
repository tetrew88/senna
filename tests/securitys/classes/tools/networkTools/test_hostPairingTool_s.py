"""extra import"""
import unittest

"""core imports"""
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonToolTests_s import *

class Test_hostPairingTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTool

            heritage:
                CommonToolTests_s

            test scenarios (in addition to the inherited tests):
                1. The codes are always different, and they use all the characters
                2. The code alone is not sufficient: somebody who listens does not find the key
                3. A false public key, which would give a key known by everybody, is refused
                4. Each pairing has its own key, even with the same code
                5. A modified data is refused
                6. Bad values never raise an exception
    """

    coreClass = HostPairingTool
    code = "K7QF-M2XA-9TRW"

    def setUp(self):
        self.lockedTool = HostPairingTool(id=1, toolId=10, toolConfig={"safeMode": True})
        self.newHost, self.central = HostPairingTool.create_private_key(), HostPairingTool.create_private_key()
        self.newHostPublic, self.centralPublic = HostPairingTool.get_public_key(self.newHost), HostPairingTool.get_public_key(self.central)

    def test_security_codes(self):
        codes = [HostPairingTool.create_pairing_code() for number in range(1000)]
        assert len(set(codes)) == 1000
        assert set("".join(codes)) == set(PAIRING_CODE_CHARACTERS + "-")
        assert len(PAIRING_CODE_CHARACTERS) ** PAIRING_CODE_LENGTH > 5 * 10 ** 17

    def test_security_code_known_by_a_listener(self):
        pairingKey = HostPairingTool.create_pairing_key(self.central, self.newHostPublic, self.centralPublic, self.code)
        listener = HostPairingTool.create_private_key()
        listenerPublic = HostPairingTool.get_public_key(listener)
        assert HostPairingTool.create_pairing_key(listener, self.newHostPublic, self.centralPublic, self.code) == ""
        assert HostPairingTool.create_pairing_key(listener, self.newHostPublic, listenerPublic, self.code) != pairingKey
        assert HostPairingTool.create_pairing_key(listener, listenerPublic, self.centralPublic, self.code) != pairingKey

    def test_security_false_public_key(self):
        for falseKey in (bytes(32), b"\x01" + bytes(31), b"", bytes(31)):
            assert HostPairingTool.create_pairing_key(self.central, falseKey, self.centralPublic, self.code) == ""

    def test_security_key_of_each_pairing(self):
        pairingKey = HostPairingTool.create_pairing_key(self.central, self.newHostPublic, self.centralPublic, self.code)
        otherPublic = HostPairingTool.get_public_key(HostPairingTool.create_private_key())
        assert HostPairingTool.create_pairing_key(self.central, otherPublic, self.centralPublic, self.code) not in ("", pairingKey)

    def test_security_modified_data(self):
        data = HostPairingTool.create_step("test", self.code * 3, {"value": 1})
        for position in range(len(data)):
            modifiedData = bytearray(data)
            modifiedData[position] ^= 1
            assert HostPairingTool.read_step(bytes(modifiedData), "test", self.code * 3) is None, position

    def test_security_bad_values(self):
        for value in (None, 1, "", "bad", b"bad", [], {}, float("nan")):
            assert HostPairingTool.check_pairing_code_conformity(value) == False
            assert HostPairingTool.get_public_key(value) == b""
            assert HostPairingTool.create_pairing_key(value, value, value, value) == ""
            assert HostPairingTool.create_pairing_key(value, value, value, self.code) == ""
            assert HostPairingTool.create_hello(value) == b""
            assert HostPairingTool.read_hello(value) == b""
            assert HostPairingTool.create_step(value, value, value) == b""
            assert HostPairingTool.read_step(value, value, value) is None
            assert HostPairingTool.create_waiting_announcement(value, value) == b""
            assert HostPairingTool.read_waiting_announcement(value, value) is None
            assert HostPairingTool.send_waiting_announcement(value, value, value) == False
            assert HostPairingTool.find_waiting_hosts(value if value != 1 else 0) == []
