"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileCopied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileCopied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileCopied

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = JsonConfigFileCopied
    target = JsonConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            destinationPath = str(Path(directory) / "rapport renommé.json")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.copy_file(filePath, destinationPath) == True
            targetFile = JsonConfigFile(filePath=filePath)
            evt = JsonConfigFileCopied(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.get_file_checksum(evt.destinationPath) == FileTool.get_file_checksum(evt.targetFilePath)

            received = JsonConfigFileCopied.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
