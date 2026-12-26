"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import psutil

class Test_ramTool_s(unittest.TestCase):
    """
        security testing class of the RamTool

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                values_can_not_be_shared
    """

    def test_security_locked_tool_can_not_be_changed(self):
        lockedTool = RamTool(id=1, toolName="locked tool", readOnly=True)
        checksum = lockedTool.checksum

        for attributeName, forgedValue in [("toolName", "forged"), ("toolConfig", {"forged": True}), ("description", "forged"), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, attributeName, forgedValue)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(RamTool(id=2, readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_corrupted_payloads(self):
        tool = RamTool(id=1, readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False

        assert tool.checksum == checksum

    def test_security_no_exception_when_the_system_refuses_all(self):
        with mock.patch.object(psutil, "virtual_memory", side_effect=PermissionError), mock.patch.object(psutil, "swap_memory", side_effect=PermissionError):
            assert RamTool.get_ram_informations() == {"totalMemory": -1, "usedMemory": -1, "availableMemory": -1, "usagePercentage": -1.0}
            assert RamTool.get_swap_memory()["total"] == -1

    def test_security_values_can_not_be_shared(self):
        with mock.patch.object(psutil, "virtual_memory", side_effect=PermissionError):
            RamTool.get_ram_memory()["total"] = 12
            assert RamTool.get_ram_memory()["total"] == -1
