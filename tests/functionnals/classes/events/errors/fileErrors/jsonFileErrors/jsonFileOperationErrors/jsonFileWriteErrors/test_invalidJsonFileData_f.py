"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.invalidJsonFileData import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonFileData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonFileData

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = InvalidJsonFileData
    target = JsonFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            JsonFileTool.write_json_file(filePath, {"nom": "été"})
            assert JsonFileTool.write_json_file(filePath, {"nom": object()}) == False

            instance = InvalidJsonFileData(readOnly=False)
            assert instance.set_target_from_file(JsonFile(filePath=filePath)) == True
            assert instance.fileAction == "write"
            assert instance.targetJsonIsValid == True
            assert instance.targetJsonLength == 1
