"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileRotated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileRotated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileRotated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = EncryptedLogFileRotated
    target = EncryptedLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert EncryptedLogFileTool.append_log_entry(filePath, "démarrage", FILE_SECRET_KEY, level="INFO") == True
            targetFile = EncryptedLogFile(filePath=filePath, readOnly=False)
            assert targetFile.analyze(FILE_SECRET_KEY) == True
            archivePath = EncryptedLogFileTool.get_log_archive_path(filePath, 1)
            assert EncryptedLogFileTool.rotate_log_file(filePath) == True

            instance = EncryptedLogFileRotated(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetLogEntryCount == 1
            assert FileTool.file_exists(instance.destinationPath) == True
            assert len(EncryptedLogFile(filePath=archivePath).read_log_entries(FILE_SECRET_KEY)) == 1

            received = EncryptedLogFileRotated.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.destinationPath == archivePath
