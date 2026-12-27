"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileEncryption import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedConfigFileEncryption_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedConfigFileEncryption

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = FailedCheckEncryptedConfigFileEncryption
    target = EncryptedConfigFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath)
            instance = FailedCheckEncryptedConfigFileEncryption(accessorName="EncryptedFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckEncryptedConfigFileEncryption.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetEncryptedIsAnalyzed == False
            assert received.targetEncryptedIsValid == False
