"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.failedUpdateEncryptedConfigFileContent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedConfigFileContent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedConfigFileContent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real encrypted operation
    """

    eventClass = FailedUpdateEncryptedConfigFileContent
    target = EncryptedConfigFileTarget()

    def test_scenario_real_encrypted_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            updateData = {"niveau": 4}
            BytesFileTool.write_bytes_file(filePath, b'{"nom": ')
            assert JsonFileTool.update_json_file(filePath, updateData) == False

            instance = FailedUpdateEncryptedConfigFileContent(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(EncryptedConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetConfigIsValid == False
            assert FailedUpdateEncryptedConfigFileContent.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau"]
