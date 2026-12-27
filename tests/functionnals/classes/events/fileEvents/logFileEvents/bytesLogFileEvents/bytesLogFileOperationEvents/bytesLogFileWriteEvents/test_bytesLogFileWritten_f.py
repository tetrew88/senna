"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWritten import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileWritten_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileWritten

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real file operation
    """

    eventClass = BytesLogFileWritten
    target = BytesLogFileTarget()

    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")

            assert BytesFileTool.write_bytes_file(filePath, b'["contenu"]') == True
            targetFile = BytesLogFile(filePath=filePath)
            evt = BytesLogFileWritten(readOnly=False)
            assert evt.set_target_from_file(targetFile) == True
            assert FileTool.file_exists(evt.targetFilePath) == True

            received = BytesLogFileWritten.__init_from_bytes__(evt.to_bytes())
            assert received == evt
            assert received.targetFilePath == targetFile.filePath
            assert received.fileAction == "write"
            assert received.targetFileSize == targetFile.fileSize
