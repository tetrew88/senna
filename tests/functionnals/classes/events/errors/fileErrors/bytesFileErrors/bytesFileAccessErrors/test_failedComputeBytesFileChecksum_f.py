"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedComputeBytesFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedComputeBytesFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedComputeBytesFileChecksum

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedComputeBytesFileChecksum
    target = BytesFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")

            assert FileTool.get_file_checksum(filePath) == ""
            targetFile = BytesFile(filePath=filePath)
            err = FailedComputeBytesFileChecksum(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedComputeBytesFileChecksum.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "checksum"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
            assert received.targetFileChecksum == ""
