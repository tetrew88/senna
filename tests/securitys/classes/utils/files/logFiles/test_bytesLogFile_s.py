"""extra import"""
import tempfile
import unittest
from pathlib import Path

"""core imports"""
from classes.utils.files.logFiles.bytesLogFile import *
from tests.commons.commonLogFileTests_s import *

class Test_bytesLogFile_s(CommonLogFileTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFile

            heritage:
                CommonLogFileTests_s

            test scenarios:
                1. Read-only bypass attempts (setters, refresh, update, deserialization)
                2. Protected log informations tampering
                3. Malicious & malformed payloads injection
                4. Malicious & malformed logs
                5. The file is never modified, and the content of the entries never exported
                6. Search failure: the previous informations are kept
                7. Checksum integrity & tampering detection
    """

    coreClass = BytesLogFile
    toolClass = BytesLogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "secret.log")
        BytesLogFileTool.append_log_entry(self.secretPath, b"password=top secret value", sourceName="hidden source")

        self.lockedFile = BytesLogFile(self.secretPath, readOnly=True)
        self.writableFile = BytesLogFile(self.secretPath, readOnly=False)

    def tearDown(self):
        self.tempDir.cleanup()
