"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileBaseName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetSecretKeyFileBaseName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetSecretKeyFileBaseName

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetSecretKeyFileBaseName
    target = SecretKeyFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            assert FileTool.get_file_name("", withExtension=False) == ""

            targetFile = SecretKeyFile(filePath=filePath)
            err = FailedGetSecretKeyFileBaseName(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetSecretKeyFileBaseName.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
