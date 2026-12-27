"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileRootType import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetJsonConfigFileRootType_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetJsonConfigFileRootType

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = FailedGetJsonConfigFileRootType
    target = JsonConfigFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            targetFile = JsonConfigFile(filePath=filePath)
            instance = FailedGetJsonConfigFileRootType(accessorName="JsonFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedGetJsonConfigFileRootType.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetJsonIsValid == False
            assert received.targetJsonLength == -1
