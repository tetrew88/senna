"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.missingBytesConfigFileKeys import *
from tests.commons.commonTargetEventTests_f import *

class Test_missingBytesConfigFileKeys_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MissingBytesConfigFileKeys

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = MissingBytesConfigFileKeys
    target = BytesConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            BytesFileTool.write_bytes_file(filePath, '{"nom": "été"}'.encode(BYTES_ENCODING))
            targetFile = BytesConfigFile(filePath=filePath, configRequiredKeys=["nom", "langue", "niveau"])
            assert targetFile.configIsComplete == False

            instance = MissingBytesConfigFileKeys(missingKeys=targetFile.configMissingKeys, readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
            assert MissingBytesConfigFileKeys.__init_from_json__(instance.to_json()).missingKeys == ["langue", "niveau"]
