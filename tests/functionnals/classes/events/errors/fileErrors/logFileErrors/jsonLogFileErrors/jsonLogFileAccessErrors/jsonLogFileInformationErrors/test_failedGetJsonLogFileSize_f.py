"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileSize import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetJsonLogFileSize_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetJsonLogFileSize

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetJsonLogFileSize
    target = JsonLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.get_file_size(filePath) == -1

            targetFile = JsonLogFile(filePath=filePath)
            err = FailedGetJsonLogFileSize(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetJsonLogFileSize.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
