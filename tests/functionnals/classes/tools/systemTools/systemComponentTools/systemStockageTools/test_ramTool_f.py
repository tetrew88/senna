"""extra import"""
import unittest

"""core imports"""
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import psutil

class Test_ramTool_f(unittest.TestCase):
    """
        functional testing class of the RamTool

            test scenarios:
                serialization_pipeline
                real_computer
    """

    def test_scenario_serialization_pipeline(self):
        source = RamTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = RamTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum

        target = RamTool(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source

        clone = source.clone(readOnly=False)
        assert clone.uuid != source.uuid
        assert clone.toolConfig == source.toolConfig
        assert "toolName: exported tool" in str(clone)

    def test_scenario_real_computer(self):
        informations = RamTool.get_ram_informations()
        assert informations["totalMemory"] > 0
        assert 0 <= informations["availableMemory"] <= informations["totalMemory"]
        assert 0.0 <= informations["usagePercentage"] <= 100.0

        # the total memory does not change when the computer works
        assert RamTool.get_ram_total_memory() == informations["totalMemory"]
        assert RamTool.get_swap_memory()["total"] >= -1
