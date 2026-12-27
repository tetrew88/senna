"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = LogFileAnalyzed
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert LogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "démarrage", level="ERROR") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            summary = LogFileTool.read_log_summary(filePath)

            instance = LogFileAnalyzed(accessorName="LogFileTool", readOnly=False)
            assert instance.set_target_from_file(LogFile(filePath=filePath)) == True
            assert instance.accessType == "analyze"
            assert instance.targetLogEntryCount == summary["entryCount"] == 2
            assert instance.targetLogDamagedLineCount == summary["damagedLineCount"] == 1
