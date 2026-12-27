"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileWritability import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonFileWritability_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonFileWritability

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckJsonFileWritability
    target = JsonFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")
            assert FileTool.is_file_writable(filePath) == False

            targetFile = JsonFile(filePath=filePath)
            err = FailedCheckJsonFileWritability(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckJsonFileWritability.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
