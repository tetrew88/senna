"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedRotateJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRotateJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRotateJsonLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedRotateJsonLogFile
    target = JsonLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            archivePath = JsonLogFileTool.get_log_archive_path(filePath, 1)
            assert JsonLogFileTool.rotate_log_file(filePath) == False

            instance = FailedRotateJsonLogFile(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(JsonLogFile(filePath=filePath)) == True
            assert FileTool.file_exists(instance.destinationPath) == False

            received = FailedRotateJsonLogFile.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.targetFileSize == -1
