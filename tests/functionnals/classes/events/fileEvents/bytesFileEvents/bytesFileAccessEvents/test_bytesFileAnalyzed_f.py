"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAnalyzed import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileAnalyzed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileAnalyzed

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real bytes operation
    """

    eventClass = BytesFileAnalyzed
    target = BytesFileTarget()

    def test_scenario_real_bytes_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données.bin")
            assert BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") == True
            targetFile = BytesFile(filePath=filePath)

            instance = BytesFileAnalyzed(accessorName="BytesFile", readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.accessType == "analyze"
            assert instance.targetBytesIsAnalyzed == True
            assert instance.targetBytesFormat == "png"
            assert instance.targetBytesIsBinary == True
