"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileRequiredKeysUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real config operation
    """

    eventClass = BytesConfigFileRequiredKeysUpdated
    target = BytesConfigFileTarget()

    def test_scenario_real_config_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            BytesFileTool.write_bytes_file(filePath, '{"nom": "été"}'.encode(BYTES_ENCODING))
            targetFile = BytesConfigFile(filePath=filePath, readOnly=False)
            assert targetFile.update({"configRequiredKeys": ["langue"]}) == True

            instance = BytesConfigFileRequiredKeysUpdated(modifiedKeys=["configRequiredKeys"], readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.metadataField == "configRequiredKeys"
            assert instance.targetConfigIsValid == True
            assert instance.targetConfigIsComplete == False
