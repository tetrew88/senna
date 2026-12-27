"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.configFiles.encryptedConfigFile import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedConfigFile_s(unittest.TestCase):
    """
        security testing class of the EncryptedConfigFile

            test scenarios:
                1. Read-only bypass attempts
                2. Protected informations tampering
                3. The content and the secret key are never kept nor exported
                4. A secret key is never restored
                5. Malicious & malformed payloads
                6. Malicious files
                7. Search failure: the previous informations are kept
                8. Malicious configs, well encrypted
                9. The lists given by the class are copies
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "secret.sen")
        self.writableFile = EncryptedConfigFile(self.secretPath, readOnly=False, configRequiredKeys=["password"])
        assert self.writableFile.write_config({"password": "top secret value", "nested": {"hiddenKey": 1}}, SECRET_KEY) == True
        self.lockedFile = self.writableFile.clone(readOnly=True)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum
        originalContent = Path(self.secretPath).read_bytes()
        maliciousDict = self.writableFile.to_dict()

        with self.assertRaises(PermissionError):
            self.lockedFile.filePath = "forged.sen"
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.analyze(SECRET_KEY) == False
        assert self.lockedFile.write_config({}, SECRET_KEY) == False
        assert self.lockedFile.write_content(b"forged", SECRET_KEY) == False
        assert self.lockedFile.update({"filePath": "forged.sen", "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFile.checksum == originalChecksum
        assert Path(self.secretPath).read_bytes() == originalContent

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("encryptedIsAnalyzed", False), ("encryptedFormat", "forged"), ("encryptedIsValid", False), ("configFormat", "ini"), ("configIsValid", False), ("configKeys", ["forged"])]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)
            assert self.writableFile.update({attrName: forgedValue, f"_{attrName}": forgedValue}) == False

            # the checksum shows that an information was changed
            rebuiltFile = EncryptedConfigFile(readOnly=False)
            assert rebuiltFile.from_dict(self.writableFile.to_dict() | {attrName: forgedValue}) == True
            assert rebuiltFile.checksum != self.writableFile.checksum

    def test_security_secrets_never_kept_nor_exported(self):
        assert self.writableFile.read_content(SECRET_KEY) is not False
        assert self.writableFile.analyze(SECRET_KEY) == True
        assert Path(self.secretPath).read_bytes() != b""

        exportedTexts = [str(self.writableFile), repr(self.writableFile), self.writableFile.to_json(), str(self.writableFile.__dict__), str(Path(self.secretPath).read_bytes())]
        for exported in exportedTexts:
            for secret in ("top secret value", "hiddenKey", SECRET_KEY):
                assert secret not in exported

    def test_security_secret_key_never_restored(self):
        # a saved class can not bring a secret key
        rebuiltFile = EncryptedConfigFile.__init_from_dict__(self.writableFile.to_dict() | {"secretKey": SECRET_KEY, "_secretKey": SECRET_KEY})
        assert SECRET_KEY not in str(rebuiltFile.__dict__)

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False
        for badBytes in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False
        for key, badValue in [("encryptedIsAnalyzed", 1), ("encryptedFormat", b"SEN1"), ("encryptedIsValid", None)]:
            assert self.writableFile.from_dict(self.writableFile.to_dict() | {key: badValue}) == False
        assert self.writableFile.encryptedIsAnalyzed == True

    def test_security_malicious_files(self):
        for badContent in [b"\xff\xfe\xfd", b"\x00", b"SEN1" * 100_000, b"U0VOMQ" * 100_000, b"[" * 200_000, b"SEN1", b"U0VOMQ=="]:
            Path(self.secretPath).write_bytes(badContent)
            assert self.writableFile.analyze(SECRET_KEY) == False
            assert self.writableFile.isConform == True
            assert self.writableFile.encryptedIsAnalyzed == False
            assert self.writableFile.read_content(SECRET_KEY) is False

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum

        # the previous informations are kept
        with mock.patch.object(EncryptedConfigFile, "search_content_informations", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.analyze(SECRET_KEY)
        assert self.writableFile.checksum == originalChecksum

    def test_security_malicious_configs(self):
        for badContent in [b"[" * 200_000, b'{"a":' * 200_000, b'{"a": Infinity}', b'{"a": 1} {"b": 2}', b"{\xff}", b'{"a": ' + b"9" * 10_000 + b"}"]:
            assert self.writableFile.write_content(badContent, SECRET_KEY) == True
            assert self.writableFile.encryptedIsAnalyzed == True
            assert self.writableFile.configIsValid == False
            assert self.writableFile.configKeys == []
            assert self.writableFile.read_config(SECRET_KEY) is False

    def test_security_lists_are_copies(self):
        self.writableFile.configKeys.append("forged")
        self.writableFile.to_dict()["configKeys"].append("forged")
        assert self.writableFile.configKeys == ["password", "nested"]
