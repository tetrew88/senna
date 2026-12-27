"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.failedComputeConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedComputeConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedComputeConfigFileChecksum

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedComputeConfigFileChecksum
    target = ConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.json")

            assert FileTool.get_file_checksum(filePath) == ""
            targetFile = ConfigFile(filePath=filePath)
            err = FailedComputeConfigFileChecksum(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedComputeConfigFileChecksum.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "checksum"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
            assert received.targetFileChecksum == ""
