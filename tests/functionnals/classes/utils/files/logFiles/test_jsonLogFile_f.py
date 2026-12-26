"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.logFiles.jsonLogFile import *

class Test_jsonLogFile_f(unittest.TestCase):
    """
        functional testing class of the JsonLogFile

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
        jsonLogFile = JsonLogFile(self.logPath, readOnly=False)
        assert jsonLogFile.fileExists == False
        assert jsonLogFile.logIsAnalyzed == False

        for hour, level in [(8, "INFO"), (9, "WARNING"), (10, "ERROR")]:
            assert JsonLogFileTool.append_log_entry(jsonLogFile.filePath, "message", level=level, entryDatetime=datetime(2026, 1, 1, hour, tzinfo=timezone.utc)) == True
        assert jsonLogFile.refresh() == True
        assert jsonLogFile.logIsValid == True
        assert jsonLogFile.logEntryCount == 3
        assert jsonLogFile.logLevelCounts["ERROR"] == 1
        assert jsonLogFile.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert jsonLogFile.logLastDatetime == datetime(2026, 1, 1, 10, tzinfo=timezone.utc)

        assert FileTool.append_file(jsonLogFile.filePath, "damaged\n") == True
        assert jsonLogFile.refresh() == True
        assert jsonLogFile.logIsAnalyzed == True
        assert jsonLogFile.logIsValid == False
        assert jsonLogFile.logEntryCount == 3
        assert jsonLogFile.logDamagedLineCount == 1

        # the archive keeps all the entries, the log is ready for a new file
        assert JsonLogFileTool.rotate_log_file(jsonLogFile.filePath) == True
        assert jsonLogFile.refresh() == True
        assert jsonLogFile.fileExists == False
        assert JsonLogFile(JsonLogFileTool.get_log_archives(self.logPath)[0]).logEntryCount == 3

        assert JsonLogFileTool.append_log_entry(jsonLogFile.filePath, "new log") == True
        assert jsonLogFile.refresh() == True
        assert jsonLogFile.logEntryCount == 1
        assert jsonLogFile.logIsValid == True

        assert FileTool.delete_file(jsonLogFile.filePath) == True
        assert jsonLogFile.refresh() == True
        assert jsonLogFile.logIsAnalyzed == False
        assert jsonLogFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        JsonLogFileTool.append_log_entry(self.logPath, "message", level="ERROR")
        sourceFile = JsonLogFile(self.logPath, readOnly=False, tags=["log"])
        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (JsonLogFile.__init_from_dict__(sourceFile.to_dict()), JsonLogFile.__init_from_json__(sourceFile.to_json()), JsonLogFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, JsonLogFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.logLevelCounts["ERROR"] == 1
            assert reconstructed.logFirstDatetime == sourceFile.logFirstDatetime

        targetFile = JsonLogFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        JsonLogFileTool.append_log_entry(self.logPath, "message")

        with freeze_time("2026-01-01 09:00:00"):
            original = JsonLogFile(self.logPath, readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, JsonLogFile)
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        JsonLogFileTool.append_log_entry(self.logPath, "message")
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["logEntryCount"] == {"old": 1, "new": 2}
        assert "logDamagedLineCount" not in differences

    def test_scenario_big_log(self):
        for number in range(500):
            JsonLogFileTool.append_log_entry(self.logPath, "message", level="DEBUG")

        jsonLogFile = JsonLogFile(self.logPath, includeChecksum=False, readOnly=False)
        assert jsonLogFile.fileSize > 0
        assert jsonLogFile.logIsAnalyzed == False

        jsonLogFile.includeChecksum = True
        assert jsonLogFile.refresh() == True
        assert jsonLogFile.logLevelCounts["DEBUG"] == 500
