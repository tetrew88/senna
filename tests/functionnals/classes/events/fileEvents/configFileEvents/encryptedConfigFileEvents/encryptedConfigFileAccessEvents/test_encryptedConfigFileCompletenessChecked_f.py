"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileCompletenessChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = EncryptedConfigFileCompletenessChecked
    target = EncryptedConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)
            assert targetFile.write_config({"nom": "été"}, FILE_SECRET_KEY) == True

            instance = EncryptedConfigFileCompletenessChecked(accessorName="FileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetConfigIsComplete == True

            targetFile.configRequiredKeys = ["nom", "langue"]
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
