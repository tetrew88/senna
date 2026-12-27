"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileCopied import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileCopied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileCopied

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = EncryptedConfigFileCopied
    target = EncryptedConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            destinationPath = str(Path(directory) / "rapport renommé.bin")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            assert FileTool.copy_file(filePath, destinationPath) == True
            targetFile = EncryptedConfigFile(filePath=filePath)
            evt = EncryptedConfigFileCopied(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.get_file_checksum(evt.destinationPath) == FileTool.get_file_checksum(evt.targetFilePath)

            received = EncryptedConfigFileCopied.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
