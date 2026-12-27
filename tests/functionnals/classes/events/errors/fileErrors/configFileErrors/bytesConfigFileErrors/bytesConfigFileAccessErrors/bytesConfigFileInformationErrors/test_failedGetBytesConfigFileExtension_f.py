"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileExtension import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetBytesConfigFileExtension_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetBytesConfigFileExtension

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = FailedGetBytesConfigFileExtension
    target = BytesConfigFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            assert FileTool.get_file_extension("") == ""

            targetFile = BytesConfigFile(filePath=filePath)
            err = FailedGetBytesConfigFileExtension(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetBytesConfigFileExtension.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1
