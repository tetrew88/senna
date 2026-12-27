"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileBinary import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesLogFileBinary_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesLogFileBinary

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = FailedCheckBytesLogFileBinary
    target = BytesLogFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.log")
            targetFile = BytesLogFile(filePath=filePath)
            instance = FailedCheckBytesLogFileBinary(accessorName="BytesFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckBytesLogFileBinary.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetBytesIsAnalyzed == False
            assert received.targetBytesIsBinary == False
