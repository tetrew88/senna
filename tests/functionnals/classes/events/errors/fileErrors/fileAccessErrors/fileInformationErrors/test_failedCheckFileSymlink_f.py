"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileSymlink import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFileSymlink_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFileSymlink

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedCheckFileSymlink
    target = FileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.txt")
            assert FileTool.is_file_symlink(filePath) == False

            targetFile = File(filePath=filePath)
            err = FailedCheckFileSymlink(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedCheckFileSymlink.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "check"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
