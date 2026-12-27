"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileContentUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = JsonConfigFileContentUpdated
    target = JsonConfigFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            updateData = {"niveau": 4, "langue": "fr"}
            JsonFileTool.write_json_file(filePath, {"nom": "été", "niveau": 3})
            assert JsonFileTool.update_json_file(filePath, updateData) == True

            instance = JsonConfigFileContentUpdated(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(JsonConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetJsonLength == 3
            assert JsonConfigFileContentUpdated.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau", "langue"]
