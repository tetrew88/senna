"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileNotFound

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FileNotFound
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")

            assert FileTool.file_exists(filePath) == False
            targetFile = File(filePath=filePath)
            err = FileNotFound(readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FileNotFound.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == ""
            assert received.targetFileSize == targetFile.fileSize
