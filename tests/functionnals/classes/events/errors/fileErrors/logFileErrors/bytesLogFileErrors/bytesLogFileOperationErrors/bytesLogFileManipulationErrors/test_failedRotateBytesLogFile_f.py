"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedRotateBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRotateBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRotateBytesLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedRotateBytesLogFile
    target = BytesLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            archivePath = BytesLogFileTool.get_log_archive_path(filePath, 1)
            assert BytesLogFileTool.rotate_log_file(filePath) == False

            instance = FailedRotateBytesLogFile(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(BytesLogFile(filePath=filePath)) == True
            assert FileTool.file_exists(instance.destinationPath) == False

            received = FailedRotateBytesLogFile.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.targetFileSize == -1
