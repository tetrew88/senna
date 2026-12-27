"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedConfigFileRequiredKeys_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = FailedUpdateEncryptedConfigFileRequiredKeys
    target = EncryptedConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)
            assert targetFile.write_config({"nom": "été"}, FILE_SECRET_KEY) == True
            with self.assertRaises(TypeError):
                targetFile.configRequiredKeys = "langue"

            instance = FailedUpdateEncryptedConfigFileRequiredKeys(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.metadataField == "configRequiredKeys"
            assert instance.modifiedKeys == ["configRequiredKeys"]
            assert instance.targetConfigIsComplete == True
