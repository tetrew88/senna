"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetFilePath

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetFilePath
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            assert File.normalize_path("") == ""

            targetFile = File(filePath=filePath)
            err = FailedGetFilePath(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetFilePath.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
