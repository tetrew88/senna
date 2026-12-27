"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonToolTests_f import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedLogFileTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTool

            heritage:
                CommonToolTests_f

            test scenarios:
                1. Computer stopped during a writing: the next entries are kept
                2. Rotation of an encrypted log: the archives stay encrypted and readable
                3. Log saved by a Windows editor
    """

    coreClass = EncryptedLogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(self.tempDir.name) / "données été.sen")
        self.baseData = {"id": 3101, "toolId": 103, "toolVersion": "1.0.0", "readOnly": False, "tags": ["tool", "encrypted"], "timeToLive": 300}

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_computer_stopped_during_a_writing(self):
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "first", SECRET_KEY) == True
        with open(self.samplePath, "ab") as fileHandle:
            fileHandle.write(b"U0VOMcut")

        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "second", SECRET_KEY) == True
        assert [entry["message"] for entry in EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY)] == ["first", "second"]
        assert EncryptedLogFileTool.read_log_summary(self.samplePath, SECRET_KEY)["damagedLineCount"] == 1

    def test_scenario_rotation(self):
        for number in range(3):
            assert EncryptedLogFileTool.append_log_entry(self.samplePath, f"log {number}", SECRET_KEY) == True
            assert EncryptedLogFileTool.is_log_rotation_needed(self.samplePath, 10) == True
            assert EncryptedLogFileTool.rotate_log_file(self.samplePath, maxArchives=2) == True

        archives = EncryptedLogFileTool.get_log_archives(self.samplePath)
        assert [EncryptedLogFileTool.read_log_entries(archive, SECRET_KEY)[0]["message"] for archive in archives] == ["log 2", "log 1"]

    def test_scenario_log_saved_by_a_windows_editor(self):
        for message in ("first", "second"):
            assert EncryptedLogFileTool.append_log_entry(self.samplePath, message, SECRET_KEY) == True
        content = Path(self.samplePath).read_bytes()
        Path(self.samplePath).write_bytes(b"\xef\xbb\xbf" + content.replace(b"\n", b"\r\n"))

        assert [entry["message"] for entry in EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY)] == ["first", "second"]
        assert EncryptedLogFileTool.read_log_summary(self.samplePath, SECRET_KEY)["damagedLineCount"] == 0
