"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.encryptedLogFileInformationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileInformationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileInformationError

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = EncryptedLogFileInformationError
    target = EncryptedLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.get_file_metadata(filePath) == {}

            targetFile = EncryptedLogFile(filePath=filePath)
            err = EncryptedLogFileInformationError(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = EncryptedLogFileInformationError.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
