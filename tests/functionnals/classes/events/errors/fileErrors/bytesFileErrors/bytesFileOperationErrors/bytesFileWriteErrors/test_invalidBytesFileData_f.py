"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.invalidBytesFileData import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesFileData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesFileData

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = InvalidBytesFileData
    target = BytesFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            assert BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") == True
            assert BytesFileTool.write_bytes_file(filePath, "text") == False

            instance = InvalidBytesFileData(readOnly=False)
            assert instance.set_target_from_file(BytesFile(filePath=filePath)) == True
            assert instance.fileAction == "write"
            assert instance.targetBytesIsAnalyzed == True
            assert instance.targetBytesFormat == "png"
