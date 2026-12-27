"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileAppended import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileAppended_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileAppended

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = JsonConfigFileAppended
    target = JsonConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.append_file(filePath, " ajouté") == True
            targetFile = JsonConfigFile(filePath=filePath)
            evt = JsonConfigFileAppended(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.read_file(evt.targetFilePath) == '["contenu"] ajouté'

            received = JsonConfigFileAppended.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "append"
            assert received.targetFileSize == targetFile.fileSize
