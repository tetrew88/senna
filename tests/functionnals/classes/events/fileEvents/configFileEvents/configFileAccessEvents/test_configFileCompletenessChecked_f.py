"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileCompletenessChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = ConfigFileCompletenessChecked
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            FileTool.write_file(filePath, '{"nom": "été"}')
            targetFile = ConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)

            instance = ConfigFileCompletenessChecked(accessorName="FileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetConfigIsComplete == True

            targetFile.configRequiredKeys = ["nom", "langue"]
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
