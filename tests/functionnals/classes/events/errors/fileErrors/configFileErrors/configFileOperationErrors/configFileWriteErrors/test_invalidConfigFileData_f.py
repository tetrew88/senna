"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.invalidConfigFileData import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidConfigFileData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidConfigFileData

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = InvalidConfigFileData
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            JsonFileTool.write_json_file(filePath, {"nom": "été"})
            assert JsonFileTool.write_json_file(filePath, {"nom": object()}) == False

            instance = InvalidConfigFileData(readOnly=False)
            assert instance.set_target_from_file(ConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "write"
            assert instance.targetConfigIsValid == True
