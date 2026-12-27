"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileAppended import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileAppended_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileAppended

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = JsonLogFileAppended
    target = JsonLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.append_file(filePath, " ajouté") == True
            targetFile = JsonLogFile(filePath=filePath)
            evt = JsonLogFileAppended(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.read_file(evt.targetFilePath) == '["contenu"] ajouté'

            received = JsonLogFileAppended.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "append"
            assert received.targetFileSize == targetFile.fileSize
