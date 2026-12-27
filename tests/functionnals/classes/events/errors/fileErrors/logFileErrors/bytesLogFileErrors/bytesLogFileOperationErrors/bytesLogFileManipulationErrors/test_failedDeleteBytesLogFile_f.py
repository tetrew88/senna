"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedDeleteBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeleteBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeleteBytesLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedDeleteBytesLogFile
    target = BytesLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")

            assert FileTool.delete_file(filePath) == False
            targetFile = BytesLogFile(filePath=filePath)
            err = FailedDeleteBytesLogFile(readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedDeleteBytesLogFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "delete"
            assert received.targetFileSize == targetFile.fileSize
