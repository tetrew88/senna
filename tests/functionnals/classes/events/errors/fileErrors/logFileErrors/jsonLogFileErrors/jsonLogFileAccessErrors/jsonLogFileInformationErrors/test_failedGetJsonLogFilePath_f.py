"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetJsonLogFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetJsonLogFilePath

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetJsonLogFilePath
    target = JsonLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert JsonLogFile.normalize_path("") == ""

            targetFile = JsonLogFile(filePath=filePath)
            err = FailedGetJsonLogFilePath(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetJsonLogFilePath.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
