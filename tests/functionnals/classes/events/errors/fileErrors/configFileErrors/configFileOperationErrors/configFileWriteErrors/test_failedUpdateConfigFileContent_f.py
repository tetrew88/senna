"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedUpdateConfigFileContent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFileContent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileContent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = FailedUpdateConfigFileContent
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            updateData = {"niveau": 4}
            FileTool.write_file(filePath, '{"nom": ')
            assert JsonFileTool.update_json_file(filePath, updateData) == False

            instance = FailedUpdateConfigFileContent(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(ConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetConfigIsValid == False
            assert FailedUpdateConfigFileContent.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau"]
