"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone

from freezegun import freeze_time

"""core imports"""
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonToolTests_s import *
from tests.commons.testHelpers.testDiscoveries import *

class Test_networkDiscoveryTool_s(DiscoveryTests, CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the NetworkDiscoveryTool

            heritage:
                DiscoveryTests
                CommonToolTests_s

            test scenarios (in addition to the inherited tests):
                1. The names, the address and the port can not be read in an announcement
                2. A stranger without the secret key can not pretend to be a program of senna
                3. A copied announcement is refused from another computer, and when it is old
                4. A modified announcement is refused
                5. Many bad announcements do not block the search
                6. Bad values never raise an exception
    """

    coreClass = NetworkDiscoveryTool

    def setUp(self):
        self.lockedTool = NetworkDiscoveryTool(id=1, toolId=10, toolConfig={"safeMode": True})
        self.isolate_discovery()
        self.packet = NetworkDiscoveryTool.create_announcement("homeServer", "server", 25050, self.secretKey, "127.0.0.1")

    def test_security_hidden_announcement(self):
        for text in (b"homeServer", b"server", b"25050", b"127.0.0.1", socket.gethostname().encode(), self.secretKey.encode()):
            assert text not in self.packet

    def test_security_stranger(self):
        forgedPacket = NetworkDiscoveryTool.create_announcement("homeServer", "server", 25050, "stranger" * 8, "127.0.0.1")
        assert forgedPacket != b""
        assert NetworkDiscoveryTool.read_announcement(forgedPacket, "127.0.0.1", self.secretKey) is None

    def test_security_copied_announcement(self):
        assert NetworkDiscoveryTool.read_announcement(self.packet, "127.0.0.1", self.secretKey) is not None
        assert NetworkDiscoveryTool.read_announcement(self.packet, "198.51.100.7", self.secretKey) is None

        with freeze_time(datetime.now(timezone.utc) + timedelta(minutes=6)):
            assert NetworkDiscoveryTool.read_announcement(self.packet, "127.0.0.1", self.secretKey) is None

    def test_security_modified_announcement(self):
        for position in range(len(self.packet)):
            modifiedPacket = bytearray(self.packet)
            modifiedPacket[position] ^= 1
            assert NetworkDiscoveryTool.read_announcement(bytes(modifiedPacket), "127.0.0.1", self.secretKey) is None, position

    def test_security_many_bad_announcements(self):
        listener = NetworkDiscoveryTool.start_listening_announcements()
        self.addCleanup(NetworkDiscoveryTool.close_connection, listener)

        for number in range(50):
            self.send_packet(b"SEN1" + bytes([number]) * 100)
        self.send_packet(self.packet)
        assert NetworkDiscoveryTool.receive_announcement(listener, self.secretKey, 10).hostName == "homeServer"

    def test_security_bad_values(self):
        for value in (None, 1, "", "bad", b"bad", [], {}, float("nan")):
            assert NetworkDiscoveryTool.find_senna_hosts(value, value) == []
            assert NetworkDiscoveryTool.find_senna_host(value, value, value) is None
            assert NetworkDiscoveryTool.send_announcement(value, value, value, value) == False
            assert NetworkDiscoveryTool.receive_announcement(value, value, value) is None
            assert NetworkDiscoveryTool.read_announcement(value, value, value) is None
            assert NetworkDiscoveryTool.is_local_address(value) == False
            assert NetworkDiscoveryTool.is_computer_mac_address(value) == False
