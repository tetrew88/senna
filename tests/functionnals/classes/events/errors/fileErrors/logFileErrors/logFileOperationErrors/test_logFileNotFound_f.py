"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileNotFound

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = LogFileNotFound
    target = LogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")

            assert FileTool.file_exists(filePath) == False
            targetFile = LogFile(filePath=filePath)
            err = LogFileNotFound(readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = LogFileNotFound.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == ""
            assert received.targetFileSize == targetFile.fileSize
