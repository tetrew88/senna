"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileExistence import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckConfigFileExistence_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckConfigFileExistence

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckConfigFileExistence
    target = ConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            assert FileTool.file_exists(filePath) == False

            targetFile = ConfigFile(filePath=filePath)
            err = FailedCheckConfigFileExistence(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckConfigFileExistence.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
