"""extra import"""
import unittest

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import psutil
from tests.commons.commonSystemToolTests_f import *

class Test_ramTool_f(CommonSystemToolTests_f, unittest.TestCase):
    """
        functional testing class of the RamTool

            heritage:
                CommonSystemToolTests_f

            test scenarios:
                serialization_pipeline
                real_computer
    """

    coreClass = RamTool

    def test_scenario_real_computer(self):
        informations = RamTool.get_ram_informations()
        assert informations["totalMemory"] > 0
        assert 0 <= informations["availableMemory"] <= informations["totalMemory"]
        assert 0.0 <= informations["usagePercentage"] <= 100.0

        # the total memory does not change when the computer works
        assert RamTool.get_ram_total_memory() == informations["totalMemory"]
        assert RamTool.get_swap_memory()["total"] >= -1
