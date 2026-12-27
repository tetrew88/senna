"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedWriteBytesConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedWriteBytesConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedWriteBytesConfigFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedWriteBytesConfigFile
    target = BytesConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            assert BytesFileTool.write_bytes_file(filePath, "texte sans encodage") == False
            targetFile = BytesConfigFile(filePath=filePath)
            err = FailedWriteBytesConfigFile(readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.read_file(err.targetFilePath) == '["contenu"]'

            received = FailedWriteBytesConfigFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "write"
            assert received.targetFileSize == targetFile.fileSize
