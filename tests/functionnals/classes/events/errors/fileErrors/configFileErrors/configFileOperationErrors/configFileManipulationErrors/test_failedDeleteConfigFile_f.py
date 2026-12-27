"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedDeleteConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeleteConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeleteConfigFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedDeleteConfigFile
    target = ConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")

            assert FileTool.delete_file(filePath) == False
            targetFile = ConfigFile(filePath=filePath)
            err = FailedDeleteConfigFile(readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedDeleteConfigFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "delete"
            assert received.targetFileSize == targetFile.fileSize
