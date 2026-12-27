"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.missingConfigFileKeys import *
from tests.commons.commonTargetEventTests_f import *

class Test_missingConfigFileKeys_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MissingConfigFileKeys

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = MissingConfigFileKeys
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, '{"nom": "été"}')
            targetFile = ConfigFile(filePath=filePath, configRequiredKeys=["nom", "langue", "niveau"])
            assert targetFile.configIsComplete == False

            instance = MissingConfigFileKeys(missingKeys=targetFile.configMissingKeys, readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
            assert MissingConfigFileKeys.__init_from_json__(instance.to_json()).missingKeys == ["langue", "niveau"]
