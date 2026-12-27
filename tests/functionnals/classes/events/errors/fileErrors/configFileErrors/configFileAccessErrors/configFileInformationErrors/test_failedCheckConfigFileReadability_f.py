"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileReadability import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckConfigFileReadability_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckConfigFileReadability

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckConfigFileReadability
    target = ConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            assert FileTool.is_file_readable(filePath) == False

            targetFile = ConfigFile(filePath=filePath)
            err = FailedCheckConfigFileReadability(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckConfigFileReadability.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
