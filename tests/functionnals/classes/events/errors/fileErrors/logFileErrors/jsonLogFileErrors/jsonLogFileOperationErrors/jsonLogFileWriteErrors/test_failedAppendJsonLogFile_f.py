"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.failedAppendJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAppendJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAppendJsonLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedAppendJsonLogFile
    target = JsonLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")

            assert FileTool.append_file(filePath, '["contenu"]') == False
            targetFile = JsonLogFile(filePath=filePath)
            err = FailedAppendJsonLogFile(readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(err.targetFilePath) == False

            received = FailedAppendJsonLogFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "append"
            assert received.targetFileSize == targetFile.fileSize
