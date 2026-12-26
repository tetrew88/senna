"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.file import *

class Test_file_s(unittest.TestCase):
    """
        security testing class of the File

            test scenarios:
                1. Read-only bypass attempts (setters, refresh, update, deserialization)
                2. Protected file informations tampering
                3. Malicious & malformed payloads injection
                4. The file is never modified, and its content never exported
                5. Search failure: the previous informations are kept
                6. Checksum integrity & tampering detection
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "secret.txt")
        FileTool.write_file(self.secretPath, "top secret content")

        self.lockedFile = File(self.secretPath, readOnly=True)
        self.writableFile = File(self.secretPath, readOnly=False)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum

        for attrName, maliciousValue in [("filePath", "forged.txt"), ("includeChecksum", False), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.lockedFile, attrName, maliciousValue)

        maliciousDict = self.writableFile.to_dict()
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.update({"filePath": "forged.txt", "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFile.checksum == originalChecksum

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("fileSize", 0), ("fileChecksum", "0" * 64), ("fileExists", False), ("fileName", "forged.txt"), ("checksum", "0" * 64)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)

        assert self.writableFile.update({"fileSize": 0, "_fileSize": 0, "fileChecksum": "forged"}) == False
        assert self.writableFile.fileSize == 18

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False

        validDict = self.writableFile.to_dict()
        for key, badValue in [("filePath", None), ("fileSize", "18"), ("fileExists", 1), ("fileAccessDatetimeIsoFormat", "not a date"), ("includeChecksum", "yes")]:
            assert self.writableFile.from_dict(validDict | {key: badValue}) == False
        assert self.writableFile.filePath == self.secretPath
        assert self.writableFile.fileSize == 18

    def test_security_file_never_modified_nor_exported(self):
        self.writableFile.refresh()
        self.writableFile.update({"description": "updated"})

        assert FileTool.read_file(self.secretPath) == "top secret content"
        for exported in (str(self.writableFile), repr(self.writableFile), self.writableFile.to_json()):
            assert "top secret content" not in exported

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum

        with mock.patch.object(FileTool, "get_file_metadata", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.refresh()

        assert self.writableFile.checksum == originalChecksum

    def test_security_checksum_tampering_detection(self):
        exported = self.writableFile.to_dict()

        for field, alteredValue in [("filePath", "forged.txt"), ("fileSize", 1), ("fileChecksum", "0" * 64)]:
            rebuiltFile = File(readOnly=False)
            assert rebuiltFile.from_dict(exported | {field: alteredValue}) == True
            assert rebuiltFile.checksum != exported["checksum"]