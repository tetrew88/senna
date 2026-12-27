"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileWritten import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileWritten_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileWritten

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FileWritten
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")

            assert FileTool.write_file(filePath, "contenu") == True
            targetFile = File(filePath=filePath)
            evt = FileWritten(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.targetFilePath) == True

            received = FileWritten.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "write"
            assert received.targetFileSize == targetFile.fileSize
