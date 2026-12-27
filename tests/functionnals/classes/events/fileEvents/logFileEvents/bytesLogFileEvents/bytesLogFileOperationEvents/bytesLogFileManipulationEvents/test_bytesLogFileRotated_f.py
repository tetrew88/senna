"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileRotated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileRotated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileRotated

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                real log operation
    """

    eventClass = BytesLogFileRotated
    target = BytesLogFileTarget()

    def test_scenario_real_log_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal.log")
            assert BytesLogFileTool.append_log_entry(filePath, "démarrage".encode(BYTES_ENCODING), level="INFO") == True
            targetFile = BytesLogFile(filePath=filePath, readOnly=False)
            archivePath = BytesLogFileTool.get_log_archive_path(filePath, 1)
            assert BytesLogFileTool.rotate_log_file(filePath) == True

            instance = BytesLogFileRotated(destinationPath=archivePath, readOnly=False)
            assert instance.set_target_from_file(targetFile) == True
            assert instance.targetLogEntryCount == 1
            assert FileTool.file_exists(instance.destinationPath) == True
            assert BytesLogFile(filePath=archivePath).logEntryCount == 1

            received = BytesLogFileRotated.__init_from_bytes__(instance.to_bytes())
            assert received == instance
            assert received.fileAction == "rotate"
            assert received.destinationPath == archivePath
