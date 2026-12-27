"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileRotated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileRotated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileRotated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = JsonLogFileRotated
    target = JsonLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            archivePath = JsonLogFileTool.get_log_archive_path(filePath, 1)
            assert JsonLogFileTool.rotate_log_file(filePath) == True

            instance = JsonLogFileRotated(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetLogEntryCount == 1
            assert FileTool.file_exists(instance.destinationPath) == True
            assert JsonLogFile(filePath=archivePath).logEntryCount == 1

            received = JsonLogFileRotated.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.destinationPath == archivePath
