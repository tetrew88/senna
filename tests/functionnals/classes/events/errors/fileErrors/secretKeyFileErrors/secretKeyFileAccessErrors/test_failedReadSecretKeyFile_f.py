"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedReadSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedReadSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedReadSecretKeyFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedReadSecretKeyFile
    target = SecretKeyFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")

            assert FileTool.read_file(filePath) == False
            targetFile = SecretKeyFile(filePath=filePath)
            err = FailedReadSecretKeyFile(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedReadSecretKeyFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "read"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
            assert received.targetFileSize == -1
