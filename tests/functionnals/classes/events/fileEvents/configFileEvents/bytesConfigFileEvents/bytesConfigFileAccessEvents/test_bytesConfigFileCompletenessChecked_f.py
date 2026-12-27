"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileCompletenessChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = BytesConfigFileCompletenessChecked
    target = BytesConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            BytesFileTool.write_bytes_file(filePath, '{"nom": "été"}'.encode(BYTES_ENCODING))
            targetFile = BytesConfigFile(filePath=filePath, configRequiredKeys=["nom"], readOnly=False)

            instance = BytesConfigFileCompletenessChecked(accessorName="FileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "check"
            assert instance.targetConfigIsComplete == True

            targetFile.configRequiredKeys = ["nom", "langue"]
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
