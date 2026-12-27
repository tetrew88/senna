"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileAlreadyExists

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = BytesLogFileAlreadyExists
    target = BytesLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            assert BytesFileTool.write_bytes_file(filePath, b"autre", overwrite=False) == False
            targetFile = BytesLogFile(filePath=filePath)
            err = BytesLogFileAlreadyExists(readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.read_file(err.targetFilePath) == '["contenu"]'

            received = BytesLogFileAlreadyExists.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == ""
            assert received.targetFileSize == targetFile.fileSize
