"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.invalidBytesLogFileEntry import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesLogFileEntry_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesLogFileEntry

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = InvalidBytesLogFileEntry
    target = BytesLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert BytesLogFileTool.append_log_entry(filePath, "démarrage".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, 123, level="INFO") == False
            assert BytesLogFileTool.append_log_entry(filePath, "démarrage".encode(BYTES_ENCODING), level="UNKNOWN") == False

            instance = InvalidBytesLogFileEntry(readOnly=False)
            assert instance.set_target_from_file(BytesLogFile(filePath=filePath)) == True
            assert instance.fileAction == "write"
            assert instance.targetLogIsValid == True
            assert instance.targetLogEntryCount == 1
