"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileRead import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileRead_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileRead

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = BytesFileRead
    target = BytesFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.bin")
            FileTool.write_file(filePath, '["contenu"]')

            assert FileTool.read_file(filePath) == '["contenu"]'
            targetFile = BytesFile(filePath=filePath)
            evt = BytesFileRead(accessorName="FileTool", readOnly=False)
            assert evt.set_target_from_file(targetFile) == True

            received = BytesFileRead.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.accessType == "read"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == targetFile.fileSize
