"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = EncryptedConfigFileAnalyzed
    target = EncryptedConfigFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"nom": ')
            targetFile = EncryptedConfigFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.configIsValid == False

            instance = EncryptedConfigFileAnalyzed(accessorName="EncryptedFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "analyze"
            assert instance.targetConfigIsValid == False
