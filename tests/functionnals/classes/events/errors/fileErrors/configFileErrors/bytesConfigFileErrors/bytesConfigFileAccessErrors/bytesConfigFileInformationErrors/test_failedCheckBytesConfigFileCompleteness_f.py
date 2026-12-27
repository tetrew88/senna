"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesConfigFileCompleteness_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesConfigFileCompleteness

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = FailedCheckBytesConfigFileCompleteness
    target = BytesConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            targetFile = BytesConfigFile(filePath=filePath, configRequiredKeys=["nom"])
            instance = FailedCheckBytesConfigFileCompleteness(accessorName="FileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckBytesConfigFileCompleteness.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetConfigIsValid == False
            assert received.targetConfigIsComplete == False
