"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileRequiredKeysUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = ConfigFileRequiredKeysUpdated
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, '{"nom": "été"}')
            targetFile = ConfigFile(filePath=filePath, readOnly=False)
            assert targetFile.update({"configRequiredKeys": ["langue"]}) == True

            instance = ConfigFileRequiredKeysUpdated(modifiedKeys=["configRequiredKeys"], readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.metadataField == "configRequiredKeys"
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
