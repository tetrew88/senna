"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.missingEncryptedConfigFileKeys import *
from tests.commons.commonTargetEventTests_f import *

class Test_missingEncryptedConfigFileKeys_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MissingEncryptedConfigFileKeys

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = MissingEncryptedConfigFileKeys
    target = EncryptedConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath, configRequiredKeys=["nom", "langue", "niveau"], readOnly=False)
            assert targetFile.write_config({"nom": "été"}, FILE_SECRET_KEY) == True
            assert targetFile.configIsComplete == False

            instance = MissingEncryptedConfigFileKeys(missingKeys=targetFile.configMissingKeys, readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
            assert MissingEncryptedConfigFileKeys.__init_from_json__(instance.to_json()).missingKeys == ["langue", "niveau"]
