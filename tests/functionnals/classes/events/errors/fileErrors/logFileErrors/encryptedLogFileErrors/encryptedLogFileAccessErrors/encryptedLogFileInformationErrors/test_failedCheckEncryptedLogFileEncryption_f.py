"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileEncryption import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedLogFileEncryption_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedLogFileEncryption

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = FailedCheckEncryptedLogFileEncryption
    target = EncryptedLogFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.log")
            targetFile = EncryptedLogFile(filePath=filePath)
            instance = FailedCheckEncryptedLogFileEncryption(accessorName="EncryptedFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckEncryptedLogFileEncryption.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetEncryptedIsAnalyzed == False
            assert received.targetEncryptedIsValid == False
