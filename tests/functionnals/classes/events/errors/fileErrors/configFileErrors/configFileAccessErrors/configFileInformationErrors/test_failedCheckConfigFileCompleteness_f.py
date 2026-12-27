"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckConfigFileCompleteness_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckConfigFileCompleteness

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = FailedCheckConfigFileCompleteness
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            targetFile = ConfigFile(filePath=filePath, configRequiredKeys=["nom"])
            instance = FailedCheckConfigFileCompleteness(accessorName="FileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedCheckConfigFileCompleteness.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetConfigIsValid == False
            assert received.targetConfigIsComplete == False
