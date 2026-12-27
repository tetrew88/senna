"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedUpdateJsonConfigFileContent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFileContent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFileContent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = FailedUpdateJsonConfigFileContent
    target = JsonConfigFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            updateData = {"niveau": 4}
            FileTool.write_file(filePath, '{"nom": ')
            assert JsonFileTool.update_json_file(filePath, updateData) == False

            instance = FailedUpdateJsonConfigFileContent(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(JsonConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetJsonIsValid == False
            assert FailedUpdateJsonConfigFileContent.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau"]
