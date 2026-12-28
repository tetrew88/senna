"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileExistence import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyFileExistence_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyFileExistence

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckSecretKeyFileExistence
    target = SecretKeyFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            assert FileTool.file_exists(filePath) == False

            targetFile = SecretKeyFile(filePath=filePath)
            err = FailedCheckSecretKeyFileExistence(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckSecretKeyFileExistence.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
