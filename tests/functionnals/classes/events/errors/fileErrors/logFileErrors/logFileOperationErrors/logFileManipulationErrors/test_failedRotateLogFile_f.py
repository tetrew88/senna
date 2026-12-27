"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedRotateLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRotateLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRotateLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedRotateLogFile
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            archivePath = LogFileTool.get_log_archive_path(filePath, 1)
            assert LogFileTool.rotate_log_file(filePath) == False

            instance = FailedRotateLogFile(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(LogFile(filePath=filePath)) == True
            assert FileTool.file_exists(instance.destinationPath) == False

            received = FailedRotateLogFile.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.targetFileSize == -1
