"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.invalidEncryptedConfigFileData import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedConfigFileData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedConfigFileData

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = InvalidEncryptedConfigFileData
    target = EncryptedConfigFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = EncryptedConfigFile(filePath=filePath, readOnly=False)
            assert targetFile.write_config({"nom": "été"}, FILE_SECRET_KEY) == True
            assert targetFile.write_config(["nom"], FILE_SECRET_KEY) == False
            assert targetFile.write_config({"nom": {"été"}}, FILE_SECRET_KEY) == False

            instance = InvalidEncryptedConfigFileData(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.fileAction == "write"
            assert instance.targetEncryptedIsAnalyzed == True
            assert instance.targetEncryptedIsValid == True
            assert instance.targetConfigIsValid == True
