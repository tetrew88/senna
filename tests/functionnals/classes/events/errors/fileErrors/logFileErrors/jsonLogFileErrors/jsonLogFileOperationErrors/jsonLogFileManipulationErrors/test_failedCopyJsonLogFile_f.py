"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedCopyJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCopyJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCopyJsonLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCopyJsonLogFile
    target = JsonLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            destinationPath = str(Path(directory) / "rapport renommé.log")
            FileTool.write_file(filePath, '["contenu"]')
            FileTool.write_file(destinationPath, '["ancien"]')

            assert FileTool.copy_file(filePath, destinationPath) == False
            targetFile = JsonLogFile(filePath=filePath)
            err = FailedCopyJsonLogFile(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.read_file(err.destinationPath) == '["ancien"]'

            received = FailedCopyJsonLogFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
