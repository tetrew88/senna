"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileDeleted import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileDeleted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileDeleted

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = EncryptedConfigFileDeleted
    target = EncryptedConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            targetFile = EncryptedConfigFile(filePath=filePath)
            assert FileTool.delete_file(filePath) == True
            evt = EncryptedConfigFileDeleted(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.targetFilePath) == False

            received = EncryptedConfigFileDeleted.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "delete"
            assert received.targetFileSize == targetFile.fileSize
