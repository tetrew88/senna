"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileWritability import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedLogFileWritability_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedLogFileWritability

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckEncryptedLogFileWritability
    target = EncryptedLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.is_file_writable(filePath) == False

            targetFile = EncryptedLogFile(filePath=filePath)
            err = FailedCheckEncryptedLogFileWritability(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckEncryptedLogFileWritability.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
