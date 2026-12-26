"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.logFiles.logFile import *

class Test_logFile_f(unittest.TestCase):
    """
        functional testing class of the LogFile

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
        logFile = LogFile(self.logPath, readOnly=False)
        assert logFile.fileExists == False
        assert logFile.logIsAnalyzed == False

        for hour, level in [(8, "INFO"), (9, "WARNING"), (10, "ERROR")]:
            assert LogFileTool.append_log_entry(logFile.filePath, "message", level=level, entryDatetime=datetime(2026, 1, 1, hour, tzinfo=timezone.utc)) == True
        assert logFile.refresh() == True
        assert logFile.logIsValid == True
        assert logFile.logEntryCount == 3
        assert logFile.logLevelCounts["ERROR"] == 1
        assert logFile.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert logFile.logLastDatetime == datetime(2026, 1, 1, 10, tzinfo=timezone.utc)

        assert FileTool.append_file(logFile.filePath, "damaged\n") == True
        assert logFile.refresh() == True
        assert logFile.logIsAnalyzed == True
        assert logFile.logIsValid == False
        assert logFile.logEntryCount == 3
        assert logFile.logDamagedLineCount == 1

        # the archive keeps all the entries, the log is ready for a new file
        assert LogFileTool.rotate_log_file(logFile.filePath) == True
        assert logFile.refresh() == True
        assert logFile.fileExists == False
        assert LogFile(LogFileTool.get_log_archives(self.logPath)[0]).logEntryCount == 3

        assert LogFileTool.append_log_entry(logFile.filePath, "new log") == True
        assert logFile.refresh() == True
        assert logFile.logEntryCount == 1
        assert logFile.logIsValid == True

        assert FileTool.delete_file(logFile.filePath) == True
        assert logFile.refresh() == True
        assert logFile.logIsAnalyzed == False
        assert logFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        LogFileTool.append_log_entry(self.logPath, "message", level="ERROR")
        sourceFile = LogFile(self.logPath, readOnly=False, tags=["log"])
        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (LogFile.__init_from_dict__(sourceFile.to_dict()), LogFile.__init_from_json__(sourceFile.to_json()), LogFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, LogFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.logLevelCounts["ERROR"] == 1
            assert reconstructed.logFirstDatetime == sourceFile.logFirstDatetime

        targetFile = LogFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        LogFileTool.append_log_entry(self.logPath, "message")

        with freeze_time("2026-01-01 09:00:00"):
            original = LogFile(self.logPath, readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, LogFile)
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        LogFileTool.append_log_entry(self.logPath, "message")
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["logEntryCount"] == {"old": 1, "new": 2}
        assert "logDamagedLineCount" not in differences

    def test_scenario_big_log(self):
        for number in range(500):
            LogFileTool.append_log_entry(self.logPath, "message", level="DEBUG")

        logFile = LogFile(self.logPath, includeChecksum=False, readOnly=False)
        assert logFile.fileSize > 0
        assert logFile.logIsAnalyzed == False

        logFile.includeChecksum = True
        assert logFile.refresh() == True
        assert logFile.logLevelCounts["DEBUG"] == 500
