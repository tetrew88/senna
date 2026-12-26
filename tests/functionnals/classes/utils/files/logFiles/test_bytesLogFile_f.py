"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.logFiles.bytesLogFile import *

class Test_bytesLogFile_f(unittest.TestCase):
    """
        functional testing class of the BytesLogFile

            test scenarios:
                1. Follow of a log on the disk (creation, new entries, damage, rotation, deletion)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Cloning, comparison (__eq__, __ne__) & diff tracking
                4. Big log followed without analysis, then analyzed
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.logPath = str(Path(self.directory) / "journal été.log")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_log(self):
        bytesLogFile = BytesLogFile(self.logPath, readOnly=False)
        assert bytesLogFile.fileExists == False
        assert bytesLogFile.logIsAnalyzed == False

        for hour, level in [(8, "INFO"), (9, "WARNING"), (10, "ERROR")]:
            assert BytesLogFileTool.append_log_entry(bytesLogFile.filePath, b"message", level=level, entryDatetime=datetime(2026, 1, 1, hour, tzinfo=timezone.utc)) == True
        assert bytesLogFile.refresh() == True
        assert bytesLogFile.logIsValid == True
        assert bytesLogFile.logEntryCount == 3
        assert bytesLogFile.logLevelCounts["ERROR"] == 1
        assert bytesLogFile.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert bytesLogFile.logLastDatetime == datetime(2026, 1, 1, 10, tzinfo=timezone.utc)

        assert FileTool.append_file(bytesLogFile.filePath, "damaged\n") == True
        assert bytesLogFile.refresh() == True
        assert bytesLogFile.logIsAnalyzed == True
        assert bytesLogFile.logIsValid == False
        assert bytesLogFile.logEntryCount == 3
        assert bytesLogFile.logDamagedLineCount == 1

        # the archive keeps all the entries, the log is ready for a new file
        assert BytesLogFileTool.rotate_log_file(bytesLogFile.filePath) == True
        assert bytesLogFile.refresh() == True
        assert bytesLogFile.fileExists == False
        assert BytesLogFile(BytesLogFileTool.get_log_archives(self.logPath)[0]).logEntryCount == 3

        assert BytesLogFileTool.append_log_entry(bytesLogFile.filePath, b"new log") == True
        assert bytesLogFile.refresh() == True
        assert bytesLogFile.logEntryCount == 1
        assert bytesLogFile.logIsValid == True

        assert FileTool.delete_file(bytesLogFile.filePath) == True
        assert bytesLogFile.refresh() == True
        assert bytesLogFile.logIsAnalyzed == False
        assert bytesLogFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        BytesLogFileTool.append_log_entry(self.logPath, b"message", level="ERROR")
        sourceFile = BytesLogFile(self.logPath, readOnly=False, tags=["log"])
        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (BytesLogFile.__init_from_dict__(sourceFile.to_dict()), BytesLogFile.__init_from_json__(sourceFile.to_json()), BytesLogFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, BytesLogFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.logLevelCounts["ERROR"] == 1
            assert reconstructed.logFirstDatetime == sourceFile.logFirstDatetime

        targetFile = BytesLogFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        BytesLogFileTool.append_log_entry(self.logPath, b"message")

        with freeze_time("2026-01-01 09:00:00"):
            original = BytesLogFile(self.logPath, readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, BytesLogFile)
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        BytesLogFileTool.append_log_entry(self.logPath, b"message")
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["logEntryCount"] == {"old": 1, "new": 2}
        assert "logDamagedLineCount" not in differences

    def test_scenario_big_log(self):
        for number in range(500):
            BytesLogFileTool.append_log_entry(self.logPath, b"message", level="DEBUG")

        bytesLogFile = BytesLogFile(self.logPath, includeChecksum=False, readOnly=False)
        assert bytesLogFile.fileSize > 0
        assert bytesLogFile.logIsAnalyzed == False

        bytesLogFile.includeChecksum = True
        assert bytesLogFile.refresh() == True
        assert bytesLogFile.logLevelCounts["DEBUG"] == 500
