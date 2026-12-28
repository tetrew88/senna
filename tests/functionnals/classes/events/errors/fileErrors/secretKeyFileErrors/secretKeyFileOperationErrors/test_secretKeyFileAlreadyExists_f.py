"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileAlreadyExists

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = SecretKeyFileAlreadyExists
    target = SecretKeyFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.write_file(filePath, "autre", overwrite=False) == False
            targetFile = SecretKeyFile(filePath=filePath)
            err = SecretKeyFileAlreadyExists(readOnly=False)
            assert err.set_target_from_file(targetFile) == True
            assert FileTool.read_file(err.targetFilePath) == '["contenu"]'

            received = SecretKeyFileAlreadyExists.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == ""
            assert received.targetFileSize == targetFile.fileSize
