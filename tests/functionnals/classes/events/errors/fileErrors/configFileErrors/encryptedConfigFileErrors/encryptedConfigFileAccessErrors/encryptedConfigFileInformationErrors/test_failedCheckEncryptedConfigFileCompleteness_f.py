"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedConfigFileCompleteness_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedConfigFileCompleteness

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = FailedCheckEncryptedConfigFileCompleteness
    target = EncryptedConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath, configRequiredKeys=["nom"])
            instance = FailedCheckEncryptedConfigFileCompleteness(accessorName="FileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckEncryptedConfigFileCompleteness.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetConfigIsValid == False
            assert received.targetConfigIsComplete == False
