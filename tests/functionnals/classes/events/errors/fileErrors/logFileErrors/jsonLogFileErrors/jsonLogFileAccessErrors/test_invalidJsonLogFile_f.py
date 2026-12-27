"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonLogFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = InvalidJsonLogFile
    target = JsonLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            assert FileTool.append_file(filePath, "ligne abîmée\n") == True
            targetFile = JsonLogFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.logIsValid == False

            instance = InvalidJsonLogFile(accessorName="JsonLogFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetLogIsValid == False
            assert instance.targetLogDamagedLineCount == 1
