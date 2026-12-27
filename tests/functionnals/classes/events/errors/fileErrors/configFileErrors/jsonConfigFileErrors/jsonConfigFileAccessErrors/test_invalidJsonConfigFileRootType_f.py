"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFileRootType import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonConfigFileRootType_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonConfigFileRootType

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = InvalidJsonConfigFileRootType
    target = JsonConfigFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, "[1, 2]")
            assert JsonFileTool.update_json_file(filePath, {"niveau": 4}) == False

            instance = InvalidJsonConfigFileRootType(expectedRootType="object", readOnly=False)
            assert instance.set_target_from_file(JsonConfigFile(filePath=filePath)) == True
            assert instance.targetJsonIsValid == True
            assert instance.targetJsonRootType == "array"
            assert instance.targetJsonRootType != instance.expectedRootType
