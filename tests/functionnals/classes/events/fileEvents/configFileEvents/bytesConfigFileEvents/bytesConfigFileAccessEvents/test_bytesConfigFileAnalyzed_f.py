"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = BytesConfigFileAnalyzed
    target = BytesConfigFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"nom": ')
            targetFile = BytesConfigFile(filePath=filePath)
            assert targetFile.fileExists == True
            assert targetFile.configIsValid == False

            instance = BytesConfigFileAnalyzed(accessorName="BytesFileTool", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "analyze"
            assert instance.targetConfigIsValid == False
