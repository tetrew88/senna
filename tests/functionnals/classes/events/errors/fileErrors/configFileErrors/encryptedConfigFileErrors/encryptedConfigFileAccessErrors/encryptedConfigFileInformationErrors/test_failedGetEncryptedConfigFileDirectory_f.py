"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileDirectory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetEncryptedConfigFileDirectory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetEncryptedConfigFileDirectory

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetEncryptedConfigFileDirectory
    target = EncryptedConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            assert FileTool.get_file_directory("") == ""

            targetFile = EncryptedConfigFile(filePath=filePath)
            err = FailedGetEncryptedConfigFileDirectory(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetEncryptedConfigFileDirectory.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
