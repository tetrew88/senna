"""extra import"""
import os
import unittest

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import psutil
from tests.commons.commonSystemToolTests_f import *

class Test_systemStockageTool_f(CommonSystemToolTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTool

            heritage:
                CommonSystemToolTests_f

            test scenarios:
                serialization_pipeline
                real_computer
                memory_before_a_copy
    """

    coreClass = SystemStockageTool

    def test_scenario_real_computer(self):
        for stockageInformations in SystemStockageTool.get_stockages_informations():
            assert stockageInformations["path"] != ""
            assert -1.0 <= stockageInformations["usagePercentage"] <= 100.0
            assert stockageInformations["usedMemory"] <= stockageInformations["totalMemory"]

    def test_scenario_memory_before_a_copy(self):
        # the folder of the test is always on a readable stockage
        testPath = os.getcwd()
        totalMemory = SystemStockageTool.get_stockage_total_memory(testPath)

        assert totalMemory > 0
        assert SystemStockageTool.have_enough_memory(testPath, totalMemory + 1) == False
        assert SystemStockageTool.format_memory(totalMemory) != ""
