"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.invalidLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = InvalidLogFile
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert LogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            targetFile = LogFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.logIsValid == False

            instance = InvalidLogFile(accessorName="LogFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetLogIsValid == False
            assert instance.targetLogDamagedLineCount == 1
