"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = JsonLogFileAnalyzed
    target = JsonLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", level="ERROR") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            summary = JsonLogFileTool.read_log_summary(filePath)

            instance = JsonLogFileAnalyzed(accessorName="JsonLogFileTool", readOnly=False)
            assert instance.set_target_from_file(JsonLogFile(filePath=filePath)) == True
            assert instance.accessType == "analyze"
            assert instance.targetLogEntryCount == summary["entryCount"] == 2
            assert instance.targetLogDamagedLineCount == summary["damagedLineCount"] == 1
