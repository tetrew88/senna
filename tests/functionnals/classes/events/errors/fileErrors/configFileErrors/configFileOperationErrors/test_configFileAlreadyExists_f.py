"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = ConfigFileAlreadyExists
    target = ConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.write_file(filePath, "autre", overwrite=False) == False
            targetFile = ConfigFile(filePath=filePath)
            err = ConfigFileAlreadyExists(readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.read_file(err.targetFilePath) == '["contenu"]'

            received = ConfigFileAlreadyExists.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == ""
            assert received.targetFileSize == targetFile.fileSize
