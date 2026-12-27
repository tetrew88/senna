"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileRequiredKeysUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = EncryptedConfigFileRequiredKeysUpdated
    target = EncryptedConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath, readOnly=False)
            assert targetFile.write_config({"nom": "été"}, FILE_SECRET_KEY) == True
            assert targetFile.update({"configRequiredKeys": ["langue"]}) == True

            instance = EncryptedConfigFileRequiredKeysUpdated(modifiedKeys=["configRequiredKeys"], readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.metadataField == "configRequiredKeys"
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
