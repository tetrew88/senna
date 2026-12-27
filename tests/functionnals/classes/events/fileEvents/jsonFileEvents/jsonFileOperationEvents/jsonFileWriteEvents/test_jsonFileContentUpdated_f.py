"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileContentUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileContentUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileContentUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = JsonFileContentUpdated
    target = JsonFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            updateData = {"niveau": 4, "langue": "fr"}
            JsonFileTool.write_json_file(filePath, {"nom": "été", "niveau": 3})
            assert JsonFileTool.update_json_file(filePath, updateData) == True

            instance = JsonFileContentUpdated(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(JsonFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetJsonLength == 3
            assert JsonFileContentUpdated.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau", "langue"]
