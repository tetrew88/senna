"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = EncryptedLogFileAnalyzed
    target = EncryptedLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert EncryptedLogFileTool.append_log_entry(filePath, "démarrage", FILE_SECRET_KEY, level="INFO") == True
            assert EncryptedLogFileTool.append_log_entry(filePath, "démarrage", FILE_SECRET_KEY, level="ERROR") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            summary = EncryptedLogFileTool.read_log_summary(filePath, FILE_SECRET_KEY)
            targetFile = EncryptedLogFile(filePath=filePath, readOnly=False)
            assert targetFile.analyze(FILE_SECRET_KEY) == True

            instance = EncryptedLogFileAnalyzed(accessorName="EncryptedLogFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "analyze"
            assert instance.targetLogEntryCount == summary["entryCount"] == 2
            assert instance.targetLogDamagedLineCount == summary["damagedLineCount"] == 1
