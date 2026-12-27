"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileContentUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileContentUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = ConfigFileContentUpdated
    target = ConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            updateData = {"niveau": 4, "langue": "fr"}
            JsonFileTool.write_json_file(filePath, {"nom": "été", "niveau": 3})
            assert JsonFileTool.update_json_file(filePath, updateData) == True

            instance = ConfigFileContentUpdated(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(ConfigFile(filePath=filePath, configRequiredKeys=["langue"])) == True
            assert instance.fileAction == "update"
            assert instance.targetConfigIsComplete == True
            assert ConfigFileContentUpdated.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau", "langue"]
