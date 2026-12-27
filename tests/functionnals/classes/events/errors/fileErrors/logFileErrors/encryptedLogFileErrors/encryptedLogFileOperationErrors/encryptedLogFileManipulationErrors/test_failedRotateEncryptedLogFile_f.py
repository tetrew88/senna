"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.failedRotateEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRotateEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRotateEncryptedLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = FailedRotateEncryptedLogFile
    target = EncryptedLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            archivePath = EncryptedLogFileTool.get_log_archive_path(filePath, 1)
            assert EncryptedLogFileTool.rotate_log_file(filePath) == False

            instance = FailedRotateEncryptedLogFile(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(EncryptedLogFile(filePath=filePath)) == True
            assert FileTool.file_exists(instance.destinationPath) == False

            received = FailedRotateEncryptedLogFile.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.targetFileSize == -1
