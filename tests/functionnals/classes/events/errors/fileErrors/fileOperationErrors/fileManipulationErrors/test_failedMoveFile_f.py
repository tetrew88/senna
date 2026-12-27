"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedMoveFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedMoveFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedMoveFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedMoveFile
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            destinationPath = str(Path(directory) / "rapport renommé.txt")
            FileTool.write_file(filePath, "contenu")
            FileTool.write_file(destinationPath, "ancien")

            assert FileTool.move_file(filePath, destinationPath) == False
            targetFile = File(filePath=filePath)
            err = FailedMoveFile(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(err.targetFilePath) == True

            received = FailedMoveFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "move"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
