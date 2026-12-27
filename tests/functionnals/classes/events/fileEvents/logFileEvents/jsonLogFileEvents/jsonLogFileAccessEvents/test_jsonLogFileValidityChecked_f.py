"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileValidityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileValidityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileValidityChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = JsonLogFileValidityChecked
    target = JsonLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            targetFile = JsonLogFile(filePath=filePath)

            instance = JsonLogFileValidityChecked(accessorName="JsonLogFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetLogIsValid == targetFile.logIsValid == True
