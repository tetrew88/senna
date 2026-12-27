"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.invalidLogFileEntry import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidLogFileEntry_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidLogFileEntry

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = InvalidLogFileEntry
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert LogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, 123, level="INFO") == False
            assert LogFileTool.append_log_entry(filePath, "démarrage", level="UNKNOWN") == False

            instance = InvalidLogFileEntry(readOnly=False)
            assert instance.set_target_from_file(LogFile(filePath=filePath)) == True
            assert instance.fileAction == "write"
            assert instance.targetLogIsValid == True
            assert instance.targetLogEntryCount == 1
