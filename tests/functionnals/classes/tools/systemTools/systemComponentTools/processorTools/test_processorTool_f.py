"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import psutil

class Test_processorTool_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTool

            test scenarios:
                serialization_pipeline
                raspberry_pi
                real_computer
                one_usage_for_each_thread
    """

    def test_scenario_serialization_pipeline(self):
        source = ProcessorTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = ProcessorTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum

        target = ProcessorTool(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source

        clone = source.clone(readOnly=False)
        assert clone.uuid != source.uuid
        assert clone.toolConfig == source.toolConfig
        assert "toolName: exported tool" in str(clone)

    def test_scenario_raspberry_pi(self):
        # false Raspberry Pi 5 with a 64 bits system
        raspberryFiles = {
            PROCESSOR_FILE_PATH: "processor : 0\nBogoMIPS : 108.00\n\nModel : Raspberry Pi 5 Model B Rev 1.0",
            COMPATIBLE_FILE_PATH: "raspberrypi,5-model-b\x00brcm,bcm2712"
        }

        with mock.patch("platform.system", return_value="Linux"):
            with mock.patch.object(OperatingSystemTool, "read_system_file", side_effect=lambda filePath: raspberryFiles.get(filePath, "")):
                assert ProcessorTool.get_processor_name() == "BCM2712"

            # 32 bits system
            raspberryFiles[PROCESSOR_FILE_PATH] = "processor : 0\nmodel name : ARMv7 Processor rev 3 (v7l)"
            with mock.patch.object(OperatingSystemTool, "read_system_file", side_effect=lambda filePath: raspberryFiles.get(filePath, "")):
                assert ProcessorTool.get_processor_name() == "ARMv7 Processor rev 3 (v7l)"

    def test_scenario_real_computer(self):
        informations = ProcessorTool.get_processor_informations()
        assert isinstance(informations["name"], str)
        assert informations["coreCount"] == -1 or informations["coreCount"] >= 1
        assert informations["threadCount"] == -1 or informations["threadCount"] >= 1
        assert -1.0 <= informations["usagePercentage"] <= 100.0
        assert informations["currentFrequency"] == -1.0 or informations["currentFrequency"] > 0
        assert ProcessorTool.get_processor_temperature() >= -1.0

    def test_scenario_one_usage_for_each_thread(self):
        usageByThread = ProcessorTool.get_processor_usage_by_thread()

        for usage in usageByThread:
            assert 0.0 <= usage <= 100.0
