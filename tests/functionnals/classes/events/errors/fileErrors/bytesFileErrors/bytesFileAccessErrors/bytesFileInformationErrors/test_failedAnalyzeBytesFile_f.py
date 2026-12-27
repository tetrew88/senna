"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedAnalyzeBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAnalyzeBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAnalyzeBytesFile

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = FailedAnalyzeBytesFile
    target = BytesFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            targetFile = BytesFile(filePath=filePath)
            instance = FailedAnalyzeBytesFile(accessorName="BytesFile", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedAnalyzeBytesFile.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetBytesIsAnalyzed == False
            assert received.targetBytesFormat == ""
            assert received.targetBytesIsBinary == False
