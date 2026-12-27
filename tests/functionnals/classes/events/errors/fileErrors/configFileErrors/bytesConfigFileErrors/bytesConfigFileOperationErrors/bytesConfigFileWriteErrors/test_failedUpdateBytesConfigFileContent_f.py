"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedUpdateBytesConfigFileContent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFileContent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFileContent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = FailedUpdateBytesConfigFileContent
    target = BytesConfigFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            updateData = {"niveau": 4}
            BytesFileTool.write_bytes_file(filePath, b'{"nom": ')
            assert JsonFileTool.update_json_file(filePath, updateData) == False

            instance = FailedUpdateBytesConfigFileContent(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(BytesConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetConfigIsValid == False
            assert FailedUpdateBytesConfigFileContent.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau"]
