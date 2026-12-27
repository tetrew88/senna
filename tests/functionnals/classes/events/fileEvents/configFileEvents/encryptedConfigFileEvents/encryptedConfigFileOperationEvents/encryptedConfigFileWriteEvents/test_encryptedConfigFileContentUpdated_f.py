"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileContentUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = EncryptedConfigFileContentUpdated
    target = EncryptedConfigFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            updateData = {"niveau": 4, "langue": "fr"}
            targetFile = EncryptedConfigFile(filePath=filePath, readOnly=False)
            assert targetFile.write_config({"nom": "été", "niveau": 3}, FILE_SECRET_KEY) == True
            assert targetFile.write_config(targetFile.read_config(FILE_SECRET_KEY) | updateData, FILE_SECRET_KEY) == True

            instance = EncryptedConfigFileContentUpdated(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.fileAction == "update"
            assert instance.targetConfigIsValid == True
            assert EncryptedConfigFileContentUpdated.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau", "langue"]
