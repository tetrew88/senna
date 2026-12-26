"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.configFiles.configFile import *

class Test_configFile_s(unittest.TestCase):
    """
        security testing class of the ConfigFile

            test scenarios:
                1. Read-only bypass attempts (setters, refresh, update, deserialization)
                2. Protected config informations tampering
                3. Malicious & malformed payloads injection
                4. Malicious & malformed config files
                5. The file is never modified, and the values of the config never exported
                6. A piece of a value is never taken for a key
                7. Search failure: the previous informations are kept
                8. Checksum integrity & tampering detection
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = Path(FileTool.get_file_path(self.tempDir.name))
        self.secretPath = str(self.directory / ".env")
        self.secretContent = 'PASSWORD="top secret value"\nAPI_KEY=hidden-key-value\n'
        FileTool.write_file(self.secretPath, self.secretContent)

        self.lockedFile = ConfigFile(self.secretPath, configRequiredKeys=["PASSWORD"], readOnly=True)
        self.writableFile = ConfigFile(self.secretPath, configRequiredKeys=["PASSWORD"], readOnly=False)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum
        maliciousDict = self.writableFile.to_dict()

        with self.assertRaises(PermissionError):
            self.lockedFile.filePath = "forged.env"
        with self.assertRaises(PermissionError):
            self.lockedFile.configRequiredKeys = []
        self.lockedFile.configRequiredKeys.append("forged")
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.update({"filePath": "forged.env", "configRequiredKeys": [], "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFile.checksum == originalChecksum

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("configFormat", "ini"), ("configIsValid", False), ("configKeys", []), ("configMissingKeys", ["forged"]), ("configIsComplete", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)
            assert self.writableFile.update({attrName: forgedValue, f"_{attrName}": forgedValue}) == False

        # the lists given by the class and the lists received are copies
        self.writableFile.configKeys.append("forged")
        self.writableFile.configRequiredKeys.append("forged")
        self.writableFile.configMissingKeys.append("forged")
        self.writableFile.to_dict()["configKeys"].append("forged")
        requiredKeys = ["API_KEY"]
        self.writableFile.configRequiredKeys = requiredKeys
        requiredKeys.append("forged")
        informations = ConfigFile.search_file_informations(self.secretPath)
        self.writableFile.restore_file_informations(informations)
        informations["configKeys"].append("forged")
        assert self.writableFile.configKeys == ["PASSWORD", "API_KEY"]
        assert self.writableFile.configRequiredKeys == ["API_KEY"]
        assert self.writableFile.configMissingKeys == []

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False

        validDict = self.writableFile.to_dict()
        for key, badValue in [("configFormat", None), ("configIsValid", 1), ("configKeys", {"PASSWORD": 1}), ("configKeys", [["PASSWORD"]]), ("configRequiredKeys", None), ("configRequiredKeys", [1])]:
            assert self.writableFile.from_dict(validDict | {key: badValue}) == False
        assert self.writableFile.configKeys == ["PASSWORD", "API_KEY"]
        assert self.writableFile.configRequiredKeys == ["PASSWORD"]

    def test_security_malicious_config_files(self):
        for fileName in [".env", "forged.json", "forged.ini", "forged.toml"]:
            for badContent in [b"\xff\xfe\xfd", b"\x00", b"{", b"[" * 200_000, b"'" * 9_999, b"9" * 10_000]:
                filePath = str(self.directory / fileName)
                Path(filePath).write_bytes(badContent)
                self.writableFile.filePath = filePath
                assert self.writableFile.isConform == True
                assert self.writableFile.fileExists == True
                assert self.writableFile.configIsValid == False
                assert self.writableFile.configKeys == []
                assert self.writableFile.configIsComplete == False

    def test_security_file_never_modified_nor_values_exported(self):
        for fileName, content in [
            (".env", self.secretContent),
            ("secret.json", '{"PASSWORD": "top secret value", "API_KEY": {"hidden-key-value": 1}}'),
            ("secret.ini", "[PASSWORD]\nvalue = top secret value\n[API_KEY]\nhidden-key-value\n"),
            ("secret.toml", 'PASSWORD = "top secret value"\n[API_KEY]\nhidden-key-value = 1\n')
        ]:
            filePath = str(self.directory / fileName)
            FileTool.write_file(filePath, content)
            self.writableFile.filePath = filePath
            assert self.writableFile.configKeys == ["PASSWORD", "API_KEY"]

            assert FileTool.read_file(filePath) == content
            for exported in (str(self.writableFile), repr(self.writableFile), self.writableFile.to_json(), str(self.writableFile.__dict__)):
                assert "top secret value" not in exported
                assert "hidden-key-value" not in exported

    def test_security_piece_of_value_never_taken_for_key(self):
        for content, awaitedKeys in [
            ('KEY="-----BEGIN-----\nsecretPiece==\nother=1\n-----END-----"\n', ["KEY"]),
            ("KEY='-----BEGIN-----\nsecretPiece==\n-----END-----'\n", ["KEY"]),
            ('KEY="text with \\" quote\nsecretPiece=="\n', ["KEY"]),
            ("KEY=-----BEGIN-----\nMIIE/secret+\nsecretPiece==\n", []),
            ('KEY="never closed\nsecretPiece==\n', [])
        ]:
            FileTool.write_file(self.secretPath, content)
            assert self.writableFile.refresh() == True
            assert self.writableFile.configKeys == awaitedKeys, content
            assert "secretPiece" not in self.writableFile.to_json()

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum
        FileTool.write_file(self.secretPath, "FORGED=1")

        with mock.patch.object(FileTool, "read_file", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.refresh()

        assert self.writableFile.checksum == originalChecksum

    def test_security_checksum_tampering_detection(self):
        exported = self.writableFile.to_dict()

        for field, alteredValue in [("configFormat", "ini"), ("configIsValid", False), ("configKeys", ["forged"]), ("configRequiredKeys", ["forged"])]:
            rebuiltFile = ConfigFile(readOnly=False)
            assert rebuiltFile.from_dict(exported | {field: alteredValue}) == True
            assert rebuiltFile.checksum != exported["checksum"]

        # the computed informations of the dict are never trusted
        rebuiltFile = ConfigFile(readOnly=False)
        assert rebuiltFile.from_dict(exported | {"configMissingKeys": ["forged"], "configIsComplete": False}) == True
        assert rebuiltFile.configMissingKeys == []
        assert rebuiltFile.configIsComplete == True