"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileContentUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = BytesConfigFileContentUpdated
    target = BytesConfigFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            updateData = {"niveau": 4, "langue": "fr"}
            JsonFileTool.write_json_file(filePath, {"nom": "été", "niveau": 3})
            assert JsonFileTool.update_json_file(filePath, updateData) == True

            instance = BytesConfigFileContentUpdated(modifiedKeys=list(updateData.keys()), readOnly=False)
            assert instance.set_target_from_file(BytesConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "update"
            assert instance.targetConfigIsValid == True
            assert BytesConfigFileContentUpdated.__init_from_json__(instance.to_json()).modifiedKeys == ["niveau", "langue"]
