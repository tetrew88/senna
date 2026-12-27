"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.invalidBytesConfigFileData import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesConfigFileData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesConfigFileData

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = InvalidBytesConfigFileData
    target = BytesConfigFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages.bin")
            BytesFileTool.write_bytes_file(filePath, '{"nom": "été"}'.encode(BYTES_ENCODING))
            assert BytesFileTool.write_bytes_file(filePath, {"nom": "été"}) == False

            instance = InvalidBytesConfigFileData(readOnly=False)
            assert instance.set_target_from_file(BytesConfigFile(filePath=filePath)) == True
            assert instance.fileAction == "write"
            assert instance.targetBytesIsAnalyzed == True
            assert instance.targetBytesIsBinary == False
