"""extra import"""
import hashlib
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileChecksumComputed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = BytesConfigFileChecksumComputed
    target = BytesConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            assert FileTool.get_file_checksum(filePath) == hashlib.sha256(b'["contenu"]').hexdigest()
            targetFile = BytesConfigFile(filePath=filePath)
            evt = BytesConfigFileChecksumComputed(accessorName="FileTool", readOnly=False)
            assert evt.set_target_from_file(targetFile) == True

            received = BytesConfigFileChecksumComputed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "checksum"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
            assert received.targetFileChecksum == FileTool.get_file_checksum(filePath)
