"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileNotFound

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = JsonConfigFileNotFound
    target = JsonConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")

            assert FileTool.file_exists(filePath) == False
            targetFile = JsonConfigFile(filePath=filePath)
            err = JsonConfigFileNotFound(readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = JsonConfigFileNotFound.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == ""
            assert received.targetFileSize == targetFile.fileSize
