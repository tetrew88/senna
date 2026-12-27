"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedComputeJsonFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedComputeJsonFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedComputeJsonFileChecksum

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedComputeJsonFileChecksum
    target = JsonFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")

            assert FileTool.get_file_checksum(filePath) == ""
            targetFile = JsonFile(filePath=filePath)
            err = FailedComputeJsonFileChecksum(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedComputeJsonFileChecksum.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "checksum"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
            assert received.targetFileChecksum == ""
