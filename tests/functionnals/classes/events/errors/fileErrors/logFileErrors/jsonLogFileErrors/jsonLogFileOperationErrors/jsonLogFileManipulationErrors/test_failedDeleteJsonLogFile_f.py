"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedDeleteJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeleteJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeleteJsonLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedDeleteJsonLogFile
    target = JsonLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")

            assert FileTool.delete_file(filePath) == False
            targetFile = JsonLogFile(filePath=filePath)
            err = FailedDeleteJsonLogFile(readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedDeleteJsonLogFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "delete"
            assert received.targetFileSize == targetFile.fileSize
