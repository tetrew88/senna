"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileMoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileMoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileMoved

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = SecretKeyFileMoved
    target = SecretKeyFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            destinationPath = str(Path(directory) / "rapport renommé.bin")
            FileTool.write_file(filePath, '["contenu"]')

            targetFile = SecretKeyFile(filePath=filePath)
            assert FileTool.move_file(filePath, destinationPath) == True
            evt = SecretKeyFileMoved(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.destinationPath) == True

            received = SecretKeyFileMoved.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "move"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
