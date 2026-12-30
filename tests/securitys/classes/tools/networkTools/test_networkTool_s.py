"""extra import"""
import json
import socket
import time
import unittest
from unittest import mock

"""core imports"""
from classes.tools.networkTools import networkTool as networkToolModule
from classes.tools.networkTools.networkTool import *
from tests.commons.commonToolTests_s import *
from tests.commons.testHelpers.testConnections import *

class Test_networkTool_s(ConnectionTests, CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the NetworkTool

            heritage:
                ConnectionTests
                CommonToolTests_s

            test scenarios:
                1. Malformed payloads injection on NetworkTool instance
                2. Enormous size announced: nothing is received and the connection is closed
                3. Data sent very slowly: the program is not blocked
                4. Program which does not speak the language of senna
                5. Port never visible from the other computers without asking it
                6. Port already used never shared with another program
                7. Bad values never raise an exception
    """

    coreClass = NetworkTool

    def setUp(self):
        self.lockedTool = NetworkTool(id=1, toolId=10, toolConfig={"safeMode": True})

    def test_security_corrupted_payloads(self):
        tool = NetworkTool(readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False
        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False
        assert self.lockedTool.from_json(json.dumps(tool.to_dict())) == False

        assert tool.checksum == checksum

    def test_security_enormous_size(self):
        client, server = self.open_connections()
        client.sendall(b"\xff\xff\xff\xff" + b"0" * 1000)

        with mock.patch.object(NetworkTool, "receive_bytes", side_effect=NetworkTool.receive_bytes) as receiveBytes:
            assert NetworkTool.receive_data(server) is None

        # only the size is read: 1 byte, then 3 bytes
        assert [call.args[1] for call in receiveBytes.call_args_list] == [1, 3]
        assert NetworkTool.check_connection_conformity(server) == False

    def test_security_slow_data(self):
        client, server = self.open_connections()
        # 100 bytes are announced, only one is sent
        client.sendall(b"\x00\x00\x00\x64a")
        startTime = time.monotonic()

        with mock.patch.object(networkToolModule, "NETWORK_TRANSFER_TIMEOUT", 0.2):
            assert NetworkTool.receive_data(server, 30) is None

        assert time.monotonic() - startTime < 10
        assert NetworkTool.check_connection_conformity(server) == False

    def test_security_unknown_language(self):
        for content in [b"GET / HTTP/1.1\r\n\r\n", b"SSH-2.0-OpenSSH_9.2\r\n", b"\x16\x03\x01\x02\x00\x01"]:
            client, server = self.open_connections()
            client.sendall(content)
            assert NetworkTool.receive_data(server) is None, content
            assert NetworkTool.check_connection_conformity(server) == False, content

    def test_security_port_not_visible(self):
        listener, port = self.open_listener()
        assert NetworkTool.get_local_address(listener) == "127.0.0.1"

        # an empty address would open the port to all the computers: it is refused
        assert NetworkTool.start_listening(0, "") is None

    def test_security_port_not_shared(self):
        listener, port = self.open_listener()
        assert NetworkTool.start_listening(port) is None

        # another program, with the option which allows to share a port
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as otherSocket:
            otherSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            with self.assertRaises(OSError):
                otherSocket.bind(("127.0.0.1", port))
                otherSocket.listen()

    def test_security_bad_values_never_raise(self):
        client, server = self.open_connections()

        for badValue in [None, True, -1, 10 ** 30, float("nan"), "", "\x00", "été\ud800", b"\xff", [], {}]:
            assert NetworkTool.open_connection(badValue, 5050, 0.1) is None
            assert NetworkTool.open_connection("127.0.0.1", badValue) is None
            assert NetworkTool.start_listening(badValue) is None
            assert NetworkTool.start_listening(0, badValue) is None
            assert NetworkTool.accept_connection(badValue) is None
            assert NetworkTool.send_data(badValue, b"data") == False
            assert NetworkTool.send_data(client, b"data", badValue) == False
            assert NetworkTool.receive_data(badValue) is None
            assert NetworkTool.receive_data(client, 0.01, badValue) is None
            assert NetworkTool.get_remote_port(badValue) == -1
            assert NetworkTool.is_connection_alive(badValue) == False
            assert NetworkTool.close_connection(badValue) == False
