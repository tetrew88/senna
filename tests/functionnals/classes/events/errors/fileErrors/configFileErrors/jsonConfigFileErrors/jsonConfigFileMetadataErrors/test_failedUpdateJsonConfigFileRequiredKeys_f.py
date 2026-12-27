"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFileRequiredKeys_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = FailedUpdateJsonConfigFileRequiredKeys
    target = JsonConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, '{"nom": "été"}')
            targetFile = JsonConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)
            with self.assertRaises(TypeError):
                targetFile.configRequiredKeys = "langue"

            instance = FailedUpdateJsonConfigFileRequiredKeys(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.metadataField == "configRequiredKeys"
            assert instance.modifiedKeys == ["configRequiredKeys"]
            assert instance.targetConfigIsComplete == True
