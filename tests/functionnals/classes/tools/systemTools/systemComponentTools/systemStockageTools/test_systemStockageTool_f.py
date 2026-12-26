"""extra import"""
import os
import unittest

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import psutil

class Test_systemStockageTool_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageTool

            test scenarios:
                serialization_pipeline
                real_computer
                memory_before_a_copy
    """

    def test_scenario_serialization_pipeline(self):
        source = SystemStockageTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = SystemStockageTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum

        target = SystemStockageTool(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source

        clone = source.clone(readOnly=False)
        assert clone.uuid != source.uuid
        assert clone.toolConfig == source.toolConfig
        assert "toolName: exported tool" in str(clone)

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
