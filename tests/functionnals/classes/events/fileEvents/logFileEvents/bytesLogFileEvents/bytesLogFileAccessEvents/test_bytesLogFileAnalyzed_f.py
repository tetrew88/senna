"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = BytesLogFileAnalyzed
    target = BytesLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert BytesLogFileTool.append_log_entry(filePath, "démarrage".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "démarrage".encode(BYTES_ENCODING), level="ERROR") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            summary = BytesLogFileTool.read_log_summary(filePath)

            instance = BytesLogFileAnalyzed(accessorName="BytesLogFileTool", readOnly=False)
            assert instance.set_target_from_file(BytesLogFile(filePath=filePath)) == True
            assert instance.accessType == "analyze"
            assert instance.targetLogEntryCount == summary["entryCount"] == 2
            assert instance.targetLogDamagedLineCount == summary["damagedLineCount"] == 1
