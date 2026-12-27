"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.failedUpdateJsonFileContent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFileContent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFileContent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = FailedUpdateJsonFileContent
    target = JsonFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            updateData = {"niveau": 4}
            FileTool.write_file(filePath, '{"nom": ')
            assert JsonFileTool.update_json_file(filePath, updateData) == False

            instance = FailedUpdateJsonFileContent(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(JsonFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetJsonIsValid == False
            assert FailedUpdateJsonFileContent.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau"]
