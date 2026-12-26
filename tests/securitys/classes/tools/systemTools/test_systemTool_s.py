"""extra import"""
import socket
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemTool import *
from classes.tools.systemTools.systemTool import psutil

class Test_systemTool_s(unittest.TestCase):
    """
        security testing class of the SystemTool

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                nothing_is_sent_on_the_network
                malicious_mac_addresses
    """

    def test_security_locked_tool_can_not_be_changed(self):
        lockedTool = SystemTool(id=1, toolName="locked tool", readOnly=True)
        checksum = lockedTool.checksum

        for attributeName, forgedValue in [("toolName", "forged"), ("toolConfig", {"forged": True}), ("description", "forged"), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, attributeName, forgedValue)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(SystemTool(id=2, readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_corrupted_payloads(self):
        tool = SystemTool(id=1, readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False

        assert tool.checksum == checksum

    def test_security_no_exception_when_the_system_refuses_all(self):
        with mock.patch("platform.node", side_effect=PermissionError), mock.patch("platform.machine", side_effect=PermissionError):
            with mock.patch("socket.socket", side_effect=PermissionError), mock.patch("socket.gethostbyname", side_effect=PermissionError):
                with mock.patch.object(psutil, "net_if_addrs", side_effect=PermissionError), mock.patch.object(psutil, "boot_time", side_effect=PermissionError):
                    with mock.patch("uuid.getnode", side_effect=PermissionError):
                        informations = SystemTool.get_system_informations()

        assert informations["name"] == ""
        assert informations["machine"] == ""
        assert informations["macAddress"] == ""
        assert informations["ip"] == ""
        assert informations["bootDatetime"] == None

    def test_security_nothing_is_sent_on_the_network(self):
        networkSocket = mock.MagicMock()

        with mock.patch("socket.socket", return_value=networkSocket) as socketClass:
            SystemTool.get_system_ip()

        # SOCK_DGRAM: connect only chooses the network card, nothing leaves the computer
        socketClass.assert_called_once_with(socket.AF_INET, socket.SOCK_DGRAM)
        networkSocket.__enter__.return_value.send.assert_not_called()
        networkSocket.__enter__.return_value.sendto.assert_not_called()

    def test_security_malicious_mac_addresses(self):
        for forgedAddress in ["02:00:00:aa:bb:01\n", "02:00:00:aa:bb:01; DROP TABLE systems;", "A" * 100_000, "٠٢:00:00:aa:bb:01", ["02"], {}]:
            assert SystemTool.normalize_mac_address(forgedAddress) == ""
