"""extra import"""
import hashlib
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileChecksumComputed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = JsonConfigFileChecksumComputed
    target = JsonConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.get_file_checksum(filePath) == hashlib.sha256(b'["contenu"]').hexdigest()
            targetFile = JsonConfigFile(filePath=filePath)
            evt = JsonConfigFileChecksumComputed(accessorName="FileTool", readOnly=False)
            assert evt.set_target_from_file(targetFile) == True

            received = JsonConfigFileChecksumComputed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "checksum"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
            assert received.targetFileChecksum == FileTool.get_file_checksum(filePath)
