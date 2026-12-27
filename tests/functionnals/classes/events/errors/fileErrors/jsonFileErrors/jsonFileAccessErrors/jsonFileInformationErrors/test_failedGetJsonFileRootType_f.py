"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileRootType import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetJsonFileRootType_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetJsonFileRootType

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real json operation
    """

    eventClass = FailedGetJsonFileRootType
    target = JsonFileTarget()

    def test_scenario_real_json_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.json")
            targetFile = JsonFile(filePath=filePath)
            instance = FailedGetJsonFileRootType(accessorName="JsonFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True

            received = FailedGetJsonFileRootType.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.targetFileSize == -1
            assert received.targetJsonIsValid == False
            assert received.targetJsonLength == -1
