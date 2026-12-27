"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonConfigFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = InvalidJsonConfigFile
    target = JsonConfigFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, '{"nom": ')
            targetFile = JsonConfigFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.jsonIsValid == False

            instance = InvalidJsonConfigFile(accessorName="JsonFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetJsonIsValid == JsonFileTool.is_json_file(filePath)
