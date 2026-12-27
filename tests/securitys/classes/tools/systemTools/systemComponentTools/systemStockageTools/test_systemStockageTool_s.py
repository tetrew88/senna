"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import psutil
from tests.commons.commonSystemToolTests_s import *

class Test_systemStockageTool_s(CommonSystemToolTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTool

            heritage:
                CommonSystemToolTests_s

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                forged_paths
                very_big_memory
    """

    coreClass = SystemStockageTool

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
