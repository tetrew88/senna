"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidConfigFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = InvalidConfigFile
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, '{"nom": ')
            targetFile = ConfigFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.configIsValid == False

            instance = InvalidConfigFile(accessorName="FileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetConfigFormat == "json"
            assert instance.targetConfigIsValid == False
