"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.bytesFile import *

class Test_bytesFile_s(unittest.TestCase):
    """
        security testing class of the BytesFile

            test scenarios:
                1. Read-only bypass attempts (setters, refresh, update, deserialization)
                2. Protected bytes informations tampering
                3. Malicious & malformed payloads injection
                4. Malicious & malformed files
                5. The file is never modified, and the bytes of the file never exported
                6. Search failure: the previous informations are kept
                7. Checksum integrity & tampering detection
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "secret.bin")
        self.secretContent = b"PK\x03\x04top secret value\x00hiddenKey"
        BytesFileTool.write_bytes_file(self.secretPath, self.secretContent)

        self.lockedFile = BytesFile(self.secretPath, readOnly=True)
        self.writableFile = BytesFile(self.secretPath, readOnly=False)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum
        maliciousDict = self.writableFile.to_dict()

        with self.assertRaises(PermissionError):
            self.lockedFile.filePath = "forged.bin"
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.update({"filePath": "forged.bin", "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFile.checksum == originalChecksum

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("bytesIsAnalyzed", False), ("bytesFormat", "png"), ("bytesIsBinary", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)
            assert self.writableFile.update({attrName: forgedValue, f"_{attrName}": forgedValue}) == False
        assert self.writableFile.bytesFormat == "zip"

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False

        validDict = self.writableFile.to_dict()
        for key, badValue in [("bytesIsAnalyzed", 1), ("bytesFormat", None), ("bytesFormat", b"zip"), ("bytesIsBinary", "True")]:
            assert self.writableFile.from_dict(validDict | {key: badValue}) == False
        assert self.writableFile.bytesFormat == "zip"

    def test_security_malicious_files(self):
        for badContent, awaitedFormat, isBinary in [
            (b"\x89PNG", "", False),
            (b"PK\x03", "", True),
            (b"RIFF\x00", "", True),
            (b"\x00" * 100_000, "", True),
            (b"\xff" * 100_000, "", False),
            (bytes(range(256)) * 100, "", True),
            (b"text" + b"\x89PNG\r\n\x1a\n", "", True),
            (b"MZ\x00" + b"%PDF-", "exe", True)
        ]:
            Path(self.secretPath).write_bytes(badContent)
            assert self.writableFile.refresh() == True
            assert self.writableFile.isConform == True
            assert self.writableFile.bytesIsAnalyzed == True
            assert self.writableFile.bytesFormat == awaitedFormat, badContent[:10]
            assert self.writableFile.bytesIsBinary == isBinary, badContent[:10]
            assert BytesFile.__init_from_bytes__(self.writableFile.to_bytes()) == self.writableFile

    def test_security_file_never_modified_nor_bytes_exported(self):
        self.writableFile.refresh()
        self.writableFile.update({"description": "updated"})

        assert BytesFileTool.read_bytes_file(self.secretPath) == self.secretContent
        for exported in (str(self.writableFile), repr(self.writableFile), self.writableFile.to_json(), str(self.writableFile.__dict__)):
            assert "top secret value" not in exported
            assert "hiddenKey" not in exported
            assert b"hiddenKey".hex() not in exported

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum
        FileTool.write_file(self.secretPath, "text")

        with mock.patch.object(FileTool, "get_file_metadata", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.refresh()

        assert self.writableFile.checksum == originalChecksum

    def test_security_checksum_tampering_detection(self):
        exported = self.writableFile.to_dict()

        for field, alteredValue in [("bytesIsAnalyzed", False), ("bytesFormat", "png"), ("bytesIsBinary", False)]:
            rebuiltFile = BytesFile(readOnly=False)
            assert rebuiltFile.from_dict(exported | {field: alteredValue}) == True
            assert rebuiltFile.checksum != exported["checksum"]