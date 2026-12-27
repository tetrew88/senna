"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileCopied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileCopied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileCopied

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = JsonLogFileCopied
    target = JsonLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            destinationPath = str(Path(directory) / "rapport renommé.log")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.copy_file(filePath, destinationPath) == True
            targetFile = JsonLogFile(filePath=filePath)
            evt = JsonLogFileCopied(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.get_file_checksum(evt.destinationPath) == FileTool.get_file_checksum(evt.targetFilePath)

            received = JsonLogFileCopied.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "copy"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
