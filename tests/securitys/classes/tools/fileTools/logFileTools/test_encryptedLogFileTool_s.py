"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonToolTests_s import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedLogFileTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTool

            heritage:
                CommonToolTests_s

            test scenarios:
                1. Nothing is written in clear
                2. A line in clear or a modified line is never an entry
                3. False entry injection
                4. Entries encrypted with another secret key
                5. Malicious paths
    """

    coreClass = EncryptedLogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(self.tempDir.name) / "secret.sen")
        self.lockedTool = EncryptedLogFileTool(toolConfig={"safeMode": True}, readOnly=True)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_nothing_written_in_clear(self):
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "password=1234", SECRET_KEY, level="CRITICAL", sourceName="private source") == True

        content = Path(self.samplePath).read_bytes()
        for text in (content, base64.b64decode(content)):
            for secret in (b"1234", b"private", b"CRITICAL", SECRET_KEY.encode(BYTES_ENCODING)):
                assert secret not in text

    def test_security_modified_lines(self):
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "trusted", SECRET_KEY) == True
        data = base64.b64decode(Path(self.samplePath).read_bytes())

        with open(self.samplePath, "ab") as fileHandle:
            fileHandle.write(LogFileTool.convert_log_entry_to_line(LogFileTool.create_log_entry("forged in clear")))
            for position in range(len(data)):
                modifiedData = bytearray(data)
                modifiedData[position] ^= 1
                fileHandle.write(base64.b64encode(bytes(modifiedData)) + b"\n")

        assert [entry["message"] for entry in EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY)] == ["trusted"]
        assert EncryptedLogFileTool.read_log_summary(self.samplePath, SECRET_KEY)["damagedLineCount"] == len(data) + 1

    def test_security_false_entry_injection(self):
        forgedMessage = "login refused\n2026-01-01T00:00:00.000000\tINFO\tsenna core\tlogin accepted\r\n"
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, forgedMessage, SECRET_KEY) == True
        assert [entry["message"] for entry in EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY)] == [forgedMessage]

    def test_security_other_secret_key(self):
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "mine", SECRET_KEY) == True
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "other", OTHER_KEY) == True

        # the entries of the other key are damaged lines, never mixed with the good ones
        assert [entry["message"] for entry in EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY)] == ["mine"]
        assert EncryptedLogFileTool.read_log_summary(self.samplePath, SECRET_KEY)["damagedLineCount"] == 1

    def test_security_malicious_paths(self):
        for badPath in (None, 123, "", "   ", "bad\0path", b"bytes_path"):
            assert EncryptedLogFileTool.append_log_entry(badPath, "message", SECRET_KEY) == False
            assert EncryptedLogFileTool.read_log_entries(badPath, SECRET_KEY) is False
            assert EncryptedLogFileTool.read_log_summary(badPath, SECRET_KEY) is False
