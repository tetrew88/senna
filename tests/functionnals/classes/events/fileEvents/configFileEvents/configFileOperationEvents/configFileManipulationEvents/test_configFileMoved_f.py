"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileMoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileMoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileMoved

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = ConfigFileMoved
    target = ConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            destinationPath = str(Path(directory) / "rapport renommé.json")
            FileTool.write_file(filePath, '["contenu"]')

            targetFile = ConfigFile(filePath=filePath)
            assert FileTool.move_file(filePath, destinationPath) == True
            evt = ConfigFileMoved(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.destinationPath) == True

            received = ConfigFileMoved.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "move"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
