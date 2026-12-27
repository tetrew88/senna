"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileRenamed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = EncryptedFileRenamed
    target = EncryptedFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            destinationPath = str(Path(directory) / "rapport renommé.bin")
            FileTool.write_file(filePath, '["contenu"]')

            targetFile = EncryptedFile(filePath=filePath)
            assert FileTool.rename_file(filePath, Path(destinationPath).name) == True
            evt = EncryptedFileRenamed(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.destinationPath) == True

            received = EncryptedFileRenamed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
