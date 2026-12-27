"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = InvalidJsonFile
    target = JsonFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, '{"nom": ')
            targetFile = JsonFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.jsonIsValid == False

            instance = InvalidJsonFile(accessorName="JsonFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetJsonIsValid == JsonFileTool.is_json_file(filePath)
