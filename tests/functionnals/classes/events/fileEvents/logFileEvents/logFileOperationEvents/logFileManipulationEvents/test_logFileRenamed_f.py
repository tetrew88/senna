"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileRenamed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = LogFileRenamed
    target = LogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            destinationPath = str(Path(directory) / "rapport renommé.log")
            FileTool.write_file(filePath, '["contenu"]')

            targetFile = LogFile(filePath=filePath)
            assert FileTool.rename_file(filePath, Path(destinationPath).name) == True
            evt = LogFileRenamed(destinationPath=destinationPath, readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.destinationPath) == True

            received = LogFileRenamed.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "rename"
            assert received.destinationPath == destinationPath
            assert received.targetFileSize == targetFile.fileSize
