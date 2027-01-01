"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPairings import *

class Test_hostPairingTool_u(PairingTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTool

            heritage:
                PairingTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation with bad values
                code methods
                private and public keys
                create_pairing_key
                hello
                steps
                announcement
                send_waiting_announcement with a cut network
                find_waiting_hosts
                find_waiting_hosts without port, and with errors of the port
                too many new computers
    """

    coreClass = HostPairingTool

    def setUp(self):
        self.prepare_pairing()
        self.instance = HostPairingTool(id=1, readOnly=False, toolConfig={"room": "kitchen"}, description="testDescription", tags=["testTag"])

    def test_class_conformity(self):
        assert isinstance(self.instance, NetworkTool)
        assert (self.instance.toolName, self.instance.toolType, self.instance.classType, self.instance.className) == ("HostPairingTool", "hostPairingTool", "HostPairingTool", "HostPairingTool")
        assert self.instance.isConform == True

    def test_creation_with_bad_values(self):
        with self.assertRaises(TypeError):
            HostPairingTool(toolId="bad")

    def test_codes(self):
        code = HostPairingTool.create_pairing_code()
        assert [len(group) for group in code.split("-")] == [4, 4, 4]
        assert HostPairingTool.check_pairing_code_conformity(code) == True
        assert HostPairingTool.clean_pairing_code(" k7qf m2xa-9trw\n") == "K7QFM2XA9TRW"
        assert HostPairingTool.clean_pairing_code(None) == ""

        # 0, O, 1, I and L look alike: they are never in a code
        for badCode in ("", "K7QF-M2XA", "K7QF-M2XA-9TRW2", "K7QF-M2XA-9TR0", "K7QF-M2XA-9TRI", None, 12):
            assert HostPairingTool.check_pairing_code_conformity(badCode) == False

    def test_private_and_public_keys(self):
        privateKey = HostPairingTool.create_private_key()
        assert len(HostPairingTool.get_public_key(privateKey)) == 32
        assert HostPairingTool.get_public_key(HostPairingTool.create_private_key()) != HostPairingTool.get_public_key(privateKey)
        assert HostPairingTool.get_public_key(None) == b""

        with mock.patch.object(hostPairingToolModule, "X25519PrivateKey") as library:
            library.generate.side_effect = RuntimeError
            assert HostPairingTool.create_private_key() is None

    def test_create_pairing_key(self):
        newHost, central, stranger = [HostPairingTool.create_private_key() for number in range(3)]
        newHostPublic, centralPublic = HostPairingTool.get_public_key(newHost), HostPairingTool.get_public_key(central)
        pairingKey = HostPairingTool.create_pairing_key(newHost, newHostPublic, centralPublic, "K7QF-M2XA-9TRW")
        assert EncryptionTool.check_secret_key_conformity(pairingKey) == True
        assert HostPairingTool.create_pairing_key(central, newHostPublic, centralPublic, "k7qf m2xa 9trw") == pairingKey

        # other code, private key which is not one of the two, bad code
        assert HostPairingTool.create_pairing_key(central, newHostPublic, centralPublic, "K7QF-M2XA-9TRX") not in ("", pairingKey)
        assert HostPairingTool.create_pairing_key(stranger, newHostPublic, centralPublic, "K7QF-M2XA-9TRW") == ""
        assert HostPairingTool.create_pairing_key(central, newHostPublic, centralPublic, "bad") == ""

    def test_hello(self):
        publicKey = bytes(range(32))
        assert HostPairingTool.read_hello(HostPairingTool.create_hello(publicKey)) == publicKey
        assert HostPairingTool.create_hello(b"short") == b""
        assert HostPairingTool.create_hello("bad") == b""

        for data in (None, b"", b"\xff", b"[]", b'{"type": "other", "publicKey": ""}', HostPairingTool.create_hello(publicKey).replace(b"1f", b""), HostPairingTool.create_hello(publicKey).replace(b"1f", b"zz")):
            assert HostPairingTool.read_hello(data) == b""

    def test_steps(self):
        data = HostPairingTool.create_step("first", self.secretKey, {"name": "kitchen"})
        assert HostPairingTool.read_step(data, "first", self.secretKey) == {"name": "kitchen"}
        assert HostPairingTool.read_step(HostPairingTool.create_step("first", self.secretKey), "first", self.secretKey) == {}

        assert HostPairingTool.read_step(data, "second", self.secretKey) is None
        assert HostPairingTool.read_step(data, "first", "other" * 10) is None
        assert HostPairingTool.read_step(None, "first", self.secretKey) is None
        assert HostPairingTool.read_step(EncryptionTool.encrypt_data(b"bad", self.secretKey), "first", self.secretKey) is None
        assert HostPairingTool.create_step("first", "", {}) == b""
        assert HostPairingTool.create_step("first", self.secretKey, {"bad": b"bytes"}) == b""

    def test_announcement(self):
        announcement = HostPairingTool.create_waiting_announcement("homeAutomationEngine", 25052)
        host = HostPairingTool.read_waiting_announcement(announcement, "192.0.2.7")
        assert (host.hostName, host.hostAddress, host.hostPort, host.sennaHostRole) == ("homeAutomationEngine", "192.0.2.7", 25052, SENNA_HOST_WAITING)

        for name, port in (("", 25052), ("bad\nname", 25052), (None, 25052), ("kitchen", 0), ("kitchen", "bad"), ("é" * 100, 70000)):
            assert HostPairingTool.create_waiting_announcement(name, port) == b""

        with mock.patch.object(hostPairingToolModule, "MAX_NETWORK_ANNOUNCEMENT_SIZE", 10):
            assert HostPairingTool.create_waiting_announcement("kitchen", 25052) == b""
            assert HostPairingTool.read_waiting_announcement(announcement, "192.0.2.7") is None

        for data in (None, b"bad", announcement.replace(b"sennaPairing", b"other"), announcement.replace(b"homeAutomationEngine", b""), announcement.replace(b"25052", b"-1")):
            assert HostPairingTool.read_waiting_announcement(data, "192.0.2.7") is None

    def test_send_waiting_announcement(self):
        assert HostPairingTool.send_waiting_announcement("kitchen", 25052) == True
        assert HostPairingTool.send_waiting_announcement("kitchen", 25052, "127.0.0.1") == True
        assert HostPairingTool.send_waiting_announcement("kitchen", 25052, "192.0.2.1") == False
        assert HostPairingTool.send_waiting_announcement("", 25052) == False

        # the first network is cut: the second one is used
        self.networks.insert(0, {"address": "192.0.2.250", "network": ipaddress.IPv4Network("192.0.2.0/24")})
        assert HostPairingTool.send_waiting_announcement("kitchen", 25052) == True
        self.networks.pop()
        assert HostPairingTool.send_waiting_announcement("kitchen", 25052) == False

    def test_find_waiting_hosts(self):
        stopRequest = threading.Event()
        work = threading.Thread(target=HostPairingTool.repeat_waiting_announcements, args=("kitchen", 25052, "0.0.0.0", stopRequest))
        work.start()

        try:
            hosts = HostPairingTool.find_waiting_hosts(0.5)
        finally:
            stopRequest.set()
            work.join()

        # the announcements of the other programs are ignored
        listener = mock.Mock()
        listener.recvfrom.return_value = (NetworkDiscoveryTool.create_announcement("homeServer", "server", 25050, self.secretKey, "192.0.2.1"), ("192.0.2.1", 1))
        with mock.patch.object(NetworkDiscoveryTool, "start_listening_announcements", return_value=listener):
            assert HostPairingTool.find_waiting_hosts(0.05) == []

        # announced several times, it is only one time in the list
        assert [(host.hostName, host.hostAddress, host.hostPort) for host in hosts] == [("kitchen", "127.0.0.1", 25052)]
        assert HostPairingTool.find_waiting_hosts(0.05) == []
        assert HostPairingTool.find_waiting_hosts("bad") == []

    def test_find_waiting_hosts_with_errors(self):
        with mock.patch.object(NetworkDiscoveryTool, "start_listening_announcements", return_value=None):
            assert HostPairingTool.find_waiting_hosts(0.05) == []

        listener = mock.Mock()
        listener.recvfrom.side_effect = OSError
        with mock.patch.object(NetworkDiscoveryTool, "start_listening_announcements", return_value=listener):
            assert HostPairingTool.find_waiting_hosts(0.05) == []
        assert listener.recvfrom.call_count < 20

    def test_too_many_waiting_hosts(self):
        listener = mock.Mock()
        addresses = iter(range(1, 255))
        listener.recvfrom.side_effect = lambda size: (HostPairingTool.create_waiting_announcement("kitchen", 25052), (f"192.0.2.{next(addresses)}", 1))
        with mock.patch.object(NetworkDiscoveryTool, "start_listening_announcements", return_value=listener):
            assert len(HostPairingTool.find_waiting_hosts(10)) == MAX_WAITING_HOSTS
