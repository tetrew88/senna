"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.invalidEncryptedLogFileEntry import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedLogFileEntry_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedLogFileEntry

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = InvalidEncryptedLogFileEntry
    target = EncryptedLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert EncryptedLogFileTool.append_log_entry(filePath, "démarrage", FILE_SECRET_KEY, level="INFO") == True
            assert EncryptedLogFileTool.append_log_entry(filePath, 123, FILE_SECRET_KEY, level="INFO") == False
            assert EncryptedLogFileTool.append_log_entry(filePath, "démarrage", FILE_SECRET_KEY, level="UNKNOWN") == False
            targetFile = EncryptedLogFile(filePath=filePath, readOnly=False)
            assert targetFile.analyze(FILE_SECRET_KEY) == True

            instance = InvalidEncryptedLogFileEntry(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.fileAction == "write"
            assert instance.targetLogIsValid == True
            assert instance.targetLogEntryCount == 1
