"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileAccessDatetime import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetFileAccessDatetime_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetFileAccessDatetime

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetFileAccessDatetime
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            assert FileTool.get_file_access_datetime(filePath) is None

            targetFile = File(filePath=filePath)
            err = FailedGetFileAccessDatetime(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetFileAccessDatetime.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
