"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileValidity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedLogFileValidity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedLogFileValidity

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedCheckEncryptedLogFileValidity
    target = EncryptedLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert EncryptedLogFileTool.read_log_summary(filePath, FILE_SECRET_KEY) == False

            instance = FailedCheckEncryptedLogFileValidity(accessorName="EncryptedLogFileTool", readOnly=False)
            assert instance.set_target_from_file(EncryptedLogFile(filePath=filePath)) == True

            received = FailedCheckEncryptedLogFileValidity.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetLogIsValid == False
            assert received.targetLogEntryCount == -1
            assert received.targetLogDamagedLineCount == -1
