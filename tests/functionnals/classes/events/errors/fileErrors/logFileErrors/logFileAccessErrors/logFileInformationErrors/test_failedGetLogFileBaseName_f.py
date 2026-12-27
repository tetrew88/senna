"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileBaseName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetLogFileBaseName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetLogFileBaseName

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetLogFileBaseName
    target = LogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.get_file_name("", withExtension=False) == ""

            targetFile = LogFile(filePath=filePath)
            err = FailedGetLogFileBaseName(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetLogFileBaseName.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
