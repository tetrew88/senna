"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFileRequiredKeys_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = FailedUpdateBytesConfigFileRequiredKeys
    target = BytesConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            BytesFileTool.write_bytes_file(filePath, '{"nom": "été"}'.encode(BYTES_ENCODING))
            targetFile = BytesConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)
            with self.assertRaises(TypeError):
                targetFile.configRequiredKeys = "langue"

            instance = FailedUpdateBytesConfigFileRequiredKeys(readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.metadataField == "configRequiredKeys"
            assert instance.modifiedKeys == ["configRequiredKeys"]
            assert instance.targetConfigIsComplete == True
