"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetEncryptedConfigFileModificationDatetime_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetEncryptedConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetEncryptedConfigFileModificationDatetime
    target = EncryptedConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            assert FileTool.get_file_modification_datetime(filePath) is None

            targetFile = EncryptedConfigFile(filePath=filePath)
            err = FailedGetEncryptedConfigFileModificationDatetime(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetEncryptedConfigFileModificationDatetime.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
