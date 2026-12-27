"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedAppendEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAppendEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAppendEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedAppendEncryptedConfigFile
    target = EncryptedConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")

            assert FileTool.append_file(filePath, '["contenu"]') == False
            targetFile = EncryptedConfigFile(filePath=filePath)
            err = FailedAppendEncryptedConfigFile(readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(err.targetFilePath) == False

            received = FailedAppendEncryptedConfigFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "append"
            assert received.targetFileSize == targetFile.fileSize
