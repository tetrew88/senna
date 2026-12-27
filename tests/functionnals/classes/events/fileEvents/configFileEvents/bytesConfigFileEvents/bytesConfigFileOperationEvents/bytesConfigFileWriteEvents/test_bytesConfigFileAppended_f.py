"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileAppended import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileAppended_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileAppended

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = BytesConfigFileAppended
    target = BytesConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            BytesFileTool.write_bytes_file(filePath, b'["contenu"]')

            assert FileTool.append_file(filePath, " ajouté") == True
            targetFile = BytesConfigFile(filePath=filePath)
            evt = BytesConfigFileAppended(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.read_file(evt.targetFilePath) == '["contenu"] ajouté'

            received = BytesConfigFileAppended.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "append"
            assert received.targetFileSize == targetFile.fileSize
