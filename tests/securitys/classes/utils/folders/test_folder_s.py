"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.folders.folder import *

class Test_folder_s(unittest.TestCase):
    """
        security testing class of the Folder

            test scenarios:
                1. Read-only bypass attempts (setters, refresh, update, deserialization)
                2. Protected folder informations tampering
                3. Malicious & malformed payloads injection
                4. The folder is never modified, and the names & contents of its files never exported
                5. Search failure: the previous informations are kept
                6. Checksum integrity & tampering detection
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FolderTool.get_folder_path(self.tempDir.name)) / "secret")
        FolderTool.create_folder(self.secretPath)
        Path(self.secretPath, "secret file.txt").write_bytes(b"top secret content")

        self.lockedFolder = Folder(self.secretPath, includeContent=True, readOnly=True)
        self.writableFolder = Folder(self.secretPath, includeContent=True, readOnly=False)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFolder.checksum

        for attrName, maliciousValue in [("folderPath", "forged"), ("includeContent", False), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.lockedFolder, attrName, maliciousValue)

        maliciousDict = self.writableFolder.to_dict()
        assert self.lockedFolder.refresh() == False
        assert self.lockedFolder.update({"folderPath": "forged", "readOnly": False}) == False
        assert self.lockedFolder.from_dict(maliciousDict) == False
        assert self.lockedFolder.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFolder.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFolder.checksum == originalChecksum

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("folderSize", 0), ("folderFileCount", 0), ("folderExists", False), ("folderName", "forged"), ("checksum", "0" * 64)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFolder, attrName, forgedValue)

        assert self.writableFolder.update({"folderSize": 0, "_folderSize": 0, "folderFileCount": 0}) == False
        assert self.writableFolder.folderSize == 18

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFolder.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableFolder.from_bytes(badBytes) == False

        validDict = self.writableFolder.to_dict()
        for key, badValue in [("folderPath", None), ("folderSize", "18"), ("folderExists", 1), ("folderAccessDatetimeIsoFormat", "not a date"), ("includeContent", "yes")]:
            assert self.writableFolder.from_dict(validDict | {key: badValue}) == False
        assert self.writableFolder.folderPath == self.secretPath
        assert self.writableFolder.folderSize == 18

    def test_security_folder_never_modified_nor_exported(self):
        self.writableFolder.refresh()
        self.writableFolder.update({"description": "updated"})

        assert FolderTool.get_folder_files(self.secretPath) == [str(Path(self.secretPath) / "secret file.txt")]
        assert Path(self.secretPath, "secret file.txt").read_bytes() == b"top secret content"
        for exported in (str(self.writableFolder), repr(self.writableFolder), self.writableFolder.to_json()):
            assert "top secret content" not in exported
            assert "secret file.txt" not in exported

    def test_security_search_failure(self):
        originalChecksum = self.writableFolder.checksum

        with mock.patch.object(FolderTool, "get_folder_metadata", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFolder.refresh()

        assert self.writableFolder.checksum == originalChecksum

    def test_security_checksum_tampering_detection(self):
        exported = self.writableFolder.to_dict()

        for field, alteredValue in [("folderPath", "forged"), ("folderSize", 1), ("folderFileCount", 5)]:
            rebuiltFolder = Folder(readOnly=False)
            assert rebuiltFolder.from_dict(exported | {field: alteredValue}) == True
            assert rebuiltFolder.checksum != exported["checksum"]