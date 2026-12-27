"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedAnalyzeLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAnalyzeLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAnalyzeLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedAnalyzeLogFile
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert LogFileTool.read_log_summary(filePath) == False

            instance = FailedAnalyzeLogFile(accessorName="LogFileTool", readOnly=False)
            assert instance.set_target_from_file(LogFile(filePath=filePath)) == True

            received = FailedAnalyzeLogFile.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetLogIsValid == False
            assert received.targetLogEntryCount == -1
            assert received.targetLogDamagedLineCount == -1
