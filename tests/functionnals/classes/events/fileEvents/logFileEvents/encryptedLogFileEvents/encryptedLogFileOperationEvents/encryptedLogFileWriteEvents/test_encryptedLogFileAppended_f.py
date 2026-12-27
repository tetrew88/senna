"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileAppended import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileAppended_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileAppended

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = EncryptedLogFileAppended
    target = EncryptedLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            assert FileTool.append_file(filePath, " ajouté") == True
            targetFile = EncryptedLogFile(filePath=filePath)
            evt = EncryptedLogFileAppended(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.read_file(evt.targetFilePath) == '["contenu"] ajouté'

            received = EncryptedLogFileAppended.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "append"
            assert received.targetFileSize == targetFile.fileSize
