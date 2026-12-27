"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileRotated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileRotated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileRotated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = LogFileRotated
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert LogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            targetFile = LogFile(filePath=filePath, readOnly=False)
            archivePath = LogFileTool.get_log_archive_path(filePath, 1)
            assert LogFileTool.rotate_log_file(filePath) == True

            instance = LogFileRotated(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetLogEntryCount == 1
            assert FileTool.file_exists(instance.destinationPath) == True
            assert LogFile(filePath=archivePath).logEntryCount == 1

            received = LogFileRotated.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.destinationPath == archivePath
