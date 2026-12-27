"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetBytesLogFileModificationDatetime_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetBytesLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetBytesLogFileModificationDatetime
    target = BytesLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.get_file_modification_datetime(filePath) is None

            targetFile = BytesLogFile(filePath=filePath)
            err = FailedGetBytesLogFileModificationDatetime(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetBytesLogFileModificationDatetime.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
