"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileValidityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileValidityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileValidityChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = LogFileValidityChecked
    target = LogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert LogFileTool.append_log_entry(filePath, "démarrage", level="INFO") == True
            targetFile = LogFile(filePath=filePath)

            instance = LogFileValidityChecked(accessorName="LogFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetLogIsValid == targetFile.logIsValid == True
