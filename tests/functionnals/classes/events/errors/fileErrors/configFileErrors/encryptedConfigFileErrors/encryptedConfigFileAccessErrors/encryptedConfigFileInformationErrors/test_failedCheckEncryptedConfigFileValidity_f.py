"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileValidity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedConfigFileValidity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedConfigFileValidity

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = FailedCheckEncryptedConfigFileValidity
    target = EncryptedConfigFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath)
            instance = FailedCheckEncryptedConfigFileValidity(accessorName="EncryptedFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckEncryptedConfigFileValidity.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetEncryptedIsAnalyzed == False
            assert received.targetEncryptedIsValid == False
