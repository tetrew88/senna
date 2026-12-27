"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileValidity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckLogFileValidity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckLogFileValidity

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedCheckLogFileValidity
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert LogFileTool.read_log_summary(filePath) == False

            instance = FailedCheckLogFileValidity(accessorName="LogFileTool", readOnly=False)
            assert instance.set_target_from_file(LogFile(filePath=filePath)) == True

            received = FailedCheckLogFileValidity.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetLogIsValid == False
            assert received.targetLogEntryCount == -1
            assert received.targetLogDamagedLineCount == -1
