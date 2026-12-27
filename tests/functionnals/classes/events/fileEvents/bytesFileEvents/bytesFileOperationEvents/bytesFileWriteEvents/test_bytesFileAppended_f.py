"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileAppended import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileAppended_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileAppended

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = BytesFileAppended
    target = BytesFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.append_file(filePath, " ajouté") == True
            targetFile = BytesFile(filePath=filePath)
            evt = BytesFileAppended(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.read_file(evt.targetFilePath) == '["contenu"] ajouté'

            received = BytesFileAppended.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "append"
            assert received.targetFileSize == targetFile.fileSize
