"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.secretKeyFile import *

class Test_secretKeyFile_s(unittest.TestCase):
    """
        security testing class of the SecretKeyFile

            test scenarios:
                1. Read-only bypass attempts
                2. Protected informations tampering
                3. The secret key is never kept nor exported
                4. A secret key is never restored
                5. Malicious & malformed payloads
                6. Malicious files
                7. Search failure: the previous informations are kept
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "secret.key")
        self.writableFile = SecretKeyFile(self.secretPath, readOnly=False)
        assert self.writableFile.create_secret_key() == True
        self.value = self.writableFile.read_secret_key().secretKeyValue
        self.lockedFile = self.writableFile.clone(readOnly=True)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum
        maliciousDict = self.writableFile.to_dict()

        with self.assertRaises(PermissionError):
            self.lockedFile.filePath = "forged.key"
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.create_secret_key(overwrite=True) == False
        assert self.lockedFile.write_secret_key(SecretKey(secretKeyValue="a" * 64), overwrite=True) == False
        assert self.lockedFile.protect() == False
        assert self.lockedFile.update({"filePath": "forged.key", "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.checksum == originalChecksum
        assert Path(self.secretPath).read_text() == self.value

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("secretKeyIsValid", False), ("secretKeyFingerprint", "forged"), ("secretKeyFileIsProtected", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)
            assert self.writableFile.update({attrName: forgedValue, f"_{attrName}": forgedValue}) == False

            # the checksum shows that an information was changed
            rebuiltFile = SecretKeyFile(readOnly=False)
            assert rebuiltFile.from_dict(self.writableFile.to_dict() | {attrName: forgedValue}) == True
            assert rebuiltFile.checksum != self.writableFile.checksum

    def test_security_secret_key_never_kept_nor_exported(self):
        oldFile = self.writableFile.clone()
        assert self.writableFile.create_secret_key(overwrite=True) == True
        newValue = self.writableFile.read_secret_key().secretKeyValue

        exportedTexts = [str(self.writableFile), repr(self.writableFile), self.writableFile.to_json(), str(self.writableFile.to_bytes()), str(self.writableFile.__dict__), str(oldFile.diff(self.writableFile))]
        for exported in exportedTexts:
            for value in (self.value, newValue, FileTool.get_file_checksum(self.secretPath)):
                assert value not in exported

    def test_security_secret_key_never_restored(self):
        rebuiltFile = SecretKeyFile.__init_from_dict__(self.writableFile.to_dict() | {"secretKeyValue": "a" * 64, "_secretKeyValue": "a" * 64})
        assert "a" * 64 not in str(rebuiltFile.__dict__)

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False
        for badBytes in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False
        for key, badValue in [("secretKeyIsValid", 1), ("secretKeyFingerprint", b"forged"), ("secretKeyFileIsProtected", None)]:
            assert self.writableFile.from_dict(self.writableFile.to_dict() | {key: badValue}) == False
        assert self.writableFile.secretKeyIsValid == True

    def test_security_malicious_files(self):
        for badContent in [b"\xff\xfe\xfd" * 30, b"\x00", b"", b"a" * 31, b"a" * 5_000_000, b" " * 100]:
            Path(self.secretPath).write_bytes(badContent)
            assert self.writableFile.refresh() == True
            assert self.writableFile.isConform == True
            assert (self.writableFile.secretKeyIsValid, self.writableFile.secretKeyFingerprint) == (False, "")
            assert self.writableFile.read_secret_key() is False

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum

        # the previous informations are kept
        with mock.patch.object(SecretKeyFile, "search_secret_key_informations", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.refresh()
        assert self.writableFile.checksum == originalChecksum
