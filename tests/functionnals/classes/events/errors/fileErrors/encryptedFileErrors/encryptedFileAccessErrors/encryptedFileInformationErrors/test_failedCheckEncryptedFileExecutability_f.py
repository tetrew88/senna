"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileExecutability import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedFileExecutability_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedFileExecutability

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckEncryptedFileExecutability
    target = EncryptedFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            assert FileTool.is_file_executable(filePath) == False

            targetFile = EncryptedFile(filePath=filePath)
            err = FailedCheckEncryptedFileExecutability(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckEncryptedFileExecutability.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
