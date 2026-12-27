"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileBinary import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesFileBinary_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesFileBinary

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = FailedCheckBytesFileBinary
    target = BytesFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            targetFile = BytesFile(filePath=filePath)
            instance = FailedCheckBytesFileBinary(accessorName="BytesFile", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckBytesFileBinary.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetBytesIsAnalyzed == False
            assert received.targetBytesFormat == ""
            assert received.targetBytesIsBinary == False
