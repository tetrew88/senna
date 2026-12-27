"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedCopyBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCopyBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCopyBytesLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCopyBytesLogFile
    target = BytesLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            destinationPath = str(Path(directory) / "rapport renommé.log")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')
            BytesFileTool.write_bytes_file(destinationPath, b'["ancien"]')

            assert FileTool.copy_file(filePath, destinationPath) == False
            targetFile = BytesLogFile(filePath=filePath)
            err = FailedCopyBytesLogFile(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.read_file(err.destinationPath) == '["ancien"]'

            received = FailedCopyBytesLogFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
