"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedMoveJsonConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedMoveJsonConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedMoveJsonConfigFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedMoveJsonConfigFile
    target = JsonConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            destinationPath = str(Path(directory) / "rapport renommé.json")
            FileTool.write_file(filePath, '["contenu"]')
            FileTool.write_file(destinationPath, '["ancien"]')

            assert FileTool.move_file(filePath, destinationPath) == False
            targetFile = JsonConfigFile(filePath=filePath)
            err = FailedMoveJsonConfigFile(destinationPath=destinationPath, readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(err.targetFilePath) == True

            received = FailedMoveJsonConfigFile.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "move"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
