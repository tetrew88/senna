"""extra import"""
import unittest

"""core imports"""
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *

class Test_operatingSystemTool_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTool

            test scenarios:
                serialization_pipeline
                real_computer
    """

    def test_scenario_serialization_pipeline(self):
        source = OperatingSystemTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = OperatingSystemTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum

        target = OperatingSystemTool(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source

        clone = source.clone(readOnly=False)
        assert clone.uuid != source.uuid
        assert clone.toolConfig == source.toolConfig
        assert "toolName: exported tool" in str(clone)

    def test_scenario_real_computer(self):
        assert OperatingSystemTool.get_operating_system_name() != ""
        assert OperatingSystemTool.get_operating_system_full_name() != ""
        # a computer has only one operating system in progress
        assert [OperatingSystemTool.is_windows(), OperatingSystemTool.is_linux(), OperatingSystemTool.is_macos()].count(True) <= 1

        informations = OperatingSystemTool.get_operating_system_informations()
        assert informations["name"] == OperatingSystemTool.get_operating_system_name()
        assert informations == OperatingSystemTool.get_operating_system_informations()
