"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileSymlink import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckLogFileSymlink_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckLogFileSymlink

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckLogFileSymlink
    target = LogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.is_file_symlink(filePath) == False

            targetFile = LogFile(filePath=filePath)
            err = FailedCheckLogFileSymlink(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckLogFileSymlink.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
