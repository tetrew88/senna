"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileDeleted import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileDeleted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileDeleted

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FileDeleted
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            FileTool.write_file(filePath, "contenu")

            targetFile = File(filePath=filePath)
            assert FileTool.delete_file(filePath) == True
            evt = FileDeleted(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.targetFilePath) == False

            received = FileDeleted.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "delete"
            assert received.targetFileSize == targetFile.fileSize
