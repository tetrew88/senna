"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *

class Test_operatingSystemTool_s(unittest.TestCase):
    """
        security testing class of the OperatingSystemTool

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                description_file_without_name
    """

    def test_security_locked_tool_can_not_be_changed(self):
        lockedTool = OperatingSystemTool(id=1, toolName="locked tool", readOnly=True)
        checksum = lockedTool.checksum

        for attributeName, forgedValue in [("toolName", "forged"), ("toolConfig", {"forged": True}), ("description", "forged"), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, attributeName, forgedValue)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(OperatingSystemTool(id=2, readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_corrupted_payloads(self):
        tool = OperatingSystemTool(id=1, readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False

        assert tool.checksum == checksum

    def test_security_no_exception_when_the_system_refuses_all(self):
        with mock.patch("platform.system", side_effect=PermissionError), mock.patch("platform.release", side_effect=PermissionError), mock.patch("platform.version", side_effect=PermissionError):
            assert OperatingSystemTool.get_operating_system_informations() == {"name": "", "release": "", "version": ""}
            assert OperatingSystemTool.get_operating_system_full_name() == ""
            assert OperatingSystemTool.is_windows() == False
            assert OperatingSystemTool.is_linux() == False
            assert OperatingSystemTool.is_macos() == False

    def test_security_description_file_without_name(self):
        with mock.patch("platform.system", return_value="Linux"), mock.patch("platform.release", return_value="6.8"):
            with mock.patch("platform.freedesktop_os_release", return_value={}):
                assert OperatingSystemTool.get_operating_system_full_name() == "Linux 6.8"
