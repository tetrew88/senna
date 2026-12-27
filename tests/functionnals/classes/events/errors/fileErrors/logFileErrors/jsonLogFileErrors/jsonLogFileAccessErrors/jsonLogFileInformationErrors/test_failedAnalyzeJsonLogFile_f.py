"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedAnalyzeJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAnalyzeJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAnalyzeJsonLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedAnalyzeJsonLogFile
    target = JsonLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert JsonLogFileTool.read_log_summary(filePath) == False

            instance = FailedAnalyzeJsonLogFile(accessorName="JsonLogFileTool", readOnly=False)
            assert instance.set_target_from_file(JsonLogFile(filePath=filePath)) == True

            received = FailedAnalyzeJsonLogFile.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetLogIsValid == False
            assert received.targetLogEntryCount == -1
            assert received.targetLogDamagedLineCount == -1
