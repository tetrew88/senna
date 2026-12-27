"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileWritten import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileWritten_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileWritten

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = EncryptedFileWritten
    target = EncryptedFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")

            assert FileTool.write_file(filePath, '["contenu"]') == True
            targetFile = EncryptedFile(filePath=filePath)
            evt = EncryptedFileWritten(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.targetFilePath) == True

            received = EncryptedFileWritten.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "write"
            assert received.targetFileSize == targetFile.fileSize
