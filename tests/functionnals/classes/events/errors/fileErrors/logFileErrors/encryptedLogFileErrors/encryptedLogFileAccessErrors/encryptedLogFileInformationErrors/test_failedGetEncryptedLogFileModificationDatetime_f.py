"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetEncryptedLogFileModificationDatetime_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetEncryptedLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetEncryptedLogFileModificationDatetime
    target = EncryptedLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.get_file_modification_datetime(filePath) is None

            targetFile = EncryptedLogFile(filePath=filePath)
            err = FailedGetEncryptedLogFileModificationDatetime(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetEncryptedLogFileModificationDatetime.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
