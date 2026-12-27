"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.invalidBytesFileFormat import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesFileFormat_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesFileFormat

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = InvalidBytesFileFormat
    target = BytesFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            # a program hidden behind the extension of an image
            filePath = str(Path(directory) / "photo.png")
            assert BytesFileTool.write_bytes_file(filePath, b"MZ\x90\x00\x03") == True

            instance = InvalidBytesFileFormat(expectedFormat="png", readOnly=False)
            assert instance.set_target_from_file(BytesFile(filePath=filePath)) == True
            assert instance.targetBytesIsAnalyzed == True
            assert instance.targetBytesFormat == "exe"
            assert instance.targetBytesFormat != instance.expectedFormat
