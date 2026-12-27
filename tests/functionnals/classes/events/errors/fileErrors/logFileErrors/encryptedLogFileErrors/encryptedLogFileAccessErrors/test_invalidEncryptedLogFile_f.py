"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.invalidEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = InvalidEncryptedLogFile
    target = EncryptedLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert EncryptedLogFileTool.append_log_entry(filePath, "démarrage", FILE_SECRET_KEY, level="INFO") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            targetFile = EncryptedLogFile(filePath=filePath, readOnly=False)
            assert targetFile.analyze(FILE_SECRET_KEY) == True
            assert targetFile.fileExists == True
            assert targetFile.logIsValid == False

            instance = InvalidEncryptedLogFile(accessorName="EncryptedLogFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetLogIsValid == False
            assert instance.targetLogDamagedLineCount == 1
