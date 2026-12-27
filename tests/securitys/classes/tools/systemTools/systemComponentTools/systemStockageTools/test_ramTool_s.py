"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import psutil
from tests.commons.commonSystemToolTests_s import *

class Test_ramTool_s(CommonSystemToolTests_s, unittest.TestCase):
    """
        security testing class of the RamTool

            heritage:
                CommonSystemToolTests_s

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                values_can_not_be_shared
    """

    coreClass = RamTool

    def test_security_no_exception_when_the_system_refuses_all(self):
        with mock.patch.object(psutil, "virtual_memory", side_effect=PermissionError), mock.patch.object(psutil, "swap_memory", side_effect=PermissionError):
            assert RamTool.get_ram_informations() == {"totalMemory": -1, "usedMemory": -1, "availableMemory": -1, "usagePercentage": -1.0}
            assert RamTool.get_swap_memory()["total"] == -1

    def test_security_values_can_not_be_shared(self):
        with mock.patch.object(psutil, "virtual_memory", side_effect=PermissionError):
            RamTool.get_ram_memory()["total"] = 12
            assert RamTool.get_ram_memory()["total"] == -1
