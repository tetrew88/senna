"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileRenamed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = JsonConfigFileRenamed
    target = JsonConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            destinationPath = str(Path(directory) / "rapport renommé.json")
            FileTool.write_file(filePath, '["contenu"]')

            targetFile = JsonConfigFile(filePath=filePath)
            assert FileTool.rename_file(filePath, Path(destinationPath).name) == True
            evt = JsonConfigFileRenamed(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.destinationPath) == True

            received = JsonConfigFileRenamed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
