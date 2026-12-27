"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.unsupportedConfigFileFormat import *
from tests.commons.commonTargetEventTests_f import *

class Test_unsupportedConfigFileFormat_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UnsupportedConfigFileFormat

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = UnsupportedConfigFileFormat
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            yamlPath = str(Path(directory) / "réglages.yaml")
            FileTool.write_file(yamlPath, "nom: été\n")

            instance = UnsupportedConfigFileFormat(accessorName="FileTool", readOnly=False)
            for unsupportedPath, configFormat in [(yamlPath, "yaml"), (str(Path(directory) / "réglages.conf"), "")]:
                assert instance.set_target_from_file(ConfigFile(filePath=unsupportedPath)) == True
                assert instance.targetConfigFormat == configFormat
                assert instance.targetConfigIsValid == False
            assert instance.eventCode == 415
