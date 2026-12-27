"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileRead import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileRead_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileRead

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = EncryptedConfigFileRead
    target = EncryptedConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            assert FileTool.read_file(filePath) == '["contenu"]'
            targetFile = EncryptedConfigFile(filePath=filePath)
            evt = EncryptedConfigFileRead(accessorName="FileTool", readOnly=False)
            assert evt.set_target_from_file(targetFile) == True

            received = EncryptedConfigFileRead.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "read"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
