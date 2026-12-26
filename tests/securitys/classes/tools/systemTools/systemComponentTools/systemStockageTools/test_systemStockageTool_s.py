"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import psutil

class Test_systemStockageTool_s(unittest.TestCase):
    """
        security testing class of the SystemStockageTool

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                forged_paths
                very_big_memory
    """

    def test_security_locked_tool_can_not_be_changed(self):
        lockedTool = SystemStockageTool(id=1, toolName="locked tool", readOnly=True)
        checksum = lockedTool.checksum

        for attributeName, forgedValue in [("toolName", "forged"), ("toolConfig", {"forged": True}), ("description", "forged"), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, attributeName, forgedValue)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(SystemStockageTool(id=2, readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_corrupted_payloads(self):
        tool = SystemStockageTool(id=1, readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False

        assert tool.checksum == checksum

    def test_security_no_exception_when_the_system_refuses_all(self):
        with mock.patch.object(psutil, "disk_partitions", side_effect=PermissionError), mock.patch.object(psutil, "disk_usage", side_effect=PermissionError):
            assert SystemStockageTool.get_stockage_paths() == []
            assert SystemStockageTool.get_stockages_informations() == []
            assert SystemStockageTool.get_stockage_informations("first/disk")["totalMemory"] == -1

    def test_security_forged_paths(self):
        for forgedPath in ["disk\x00forged", "folder which does not exist/" * 3, "A" * 100_000, [], {}, True]:
            assert SystemStockageTool.get_stockage_total_memory(forgedPath) == -1
            assert SystemStockageTool.have_enough_memory(forgedPath, 0) == False
            assert SystemStockageTool.get_stockage_name(forgedPath) == ""

    def test_security_very_big_memory(self):
        assert SystemStockageTool.format_memory(10 ** 100).endswith(" PB")
