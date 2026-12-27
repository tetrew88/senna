"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileCopied import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileCopied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileCopied

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FileCopied
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            destinationPath = str(Path(directory) / "rapport renommé.txt")
            FileTool.write_file(filePath, "contenu")

            assert FileTool.copy_file(filePath, destinationPath) == True
            targetFile = File(filePath=filePath)
            evt = FileCopied(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.get_file_checksum(evt.destinationPath) == FileTool.get_file_checksum(evt.targetFilePath)

            received = FileCopied.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
