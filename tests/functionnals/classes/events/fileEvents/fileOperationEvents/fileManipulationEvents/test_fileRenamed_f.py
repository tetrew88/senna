"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileRenamed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FileRenamed
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            destinationPath = str(Path(directory) / "rapport renommé.txt")
            FileTool.write_file(filePath, "contenu")

            targetFile = File(filePath=filePath)
            assert FileTool.rename_file(filePath, Path(destinationPath).name) == True
            evt = FileRenamed(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.destinationPath) == True

            received = FileRenamed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
