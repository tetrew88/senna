"""extra import"""
import json
import marshal
import pickle
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.configFiles.bytesConfigFile import *

class Test_bytesConfigFile_s(unittest.TestCase):
    """
        security testing class of the BytesConfigFile

            test scenarios:
                1. Read-only bypass attempts (setters, refresh, update, deserialization)
                2. Protected bytes and config informations tampering
                3. Malicious & malformed payloads injection
                4. Malicious & malformed bytes config files
                5. The file is never modified, and the values of the config never exported
                6. Search failure: the previous informations are kept
                7. Checksum integrity & tampering detection
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "secret.bin")
        self.secretContent = b'{"password": "top secret value", "nested": {"hiddenKey": 1}}'
        BytesFileTool.write_bytes_file(self.secretPath, self.secretContent)

        self.lockedFile = BytesConfigFile(self.secretPath, configRequiredKeys=["password"], readOnly=True)
        self.writableFile = BytesConfigFile(self.secretPath, configRequiredKeys=["password"], readOnly=False)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum
        maliciousDict = self.writableFile.to_dict()

        with self.assertRaises(PermissionError):
            self.lockedFile.filePath = "forged.bin"
        with self.assertRaises(PermissionError):
            self.lockedFile.configRequiredKeys = []
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.update({"filePath": "forged.bin", "configRequiredKeys": [], "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFile.checksum == originalChecksum

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("bytesIsAnalyzed", False), ("bytesFormat", "png"), ("bytesIsBinary", True), ("configFormat", "ini"), ("configIsValid", False), ("configKeys", []), ("configMissingKeys", ["forged"]), ("configIsComplete", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)
            assert self.writableFile.update({attrName: forgedValue, f"_{attrName}": forgedValue}) == False

        # the list given by the class and the list received are copies
        self.writableFile.configKeys.append("forged")
        self.writableFile.configRequiredKeys.append("forged")
        self.writableFile.to_dict()["configKeys"].append("forged")
        informations = BytesConfigFile.search_file_informations(self.secretPath)
        self.writableFile.restore_file_informations(informations)
        informations["configKeys"].append("forged")
        assert self.writableFile.configKeys == ["password", "nested"]
        assert self.writableFile.configRequiredKeys == ["password"]

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False

        validDict = self.writableFile.to_dict()
        for key, badValue in [("bytesIsAnalyzed", 1), ("bytesFormat", b"zip"), ("bytesIsBinary", "True"), ("configKeys", {"password": 1}), ("configFormat", None), ("configIsValid", 1), ("configKeys", [["password"]]), ("configRequiredKeys", None)]:
            assert self.writableFile.from_dict(validDict | {key: badValue}) == False
        assert self.writableFile.configKeys == ["password", "nested"]

    def test_security_malicious_bytes_config_files(self):
        for badContent in [b"\xff\xfe\xfd", b"\x00", b"{", b"{\xff}", b'{"a": Infinity}', b'{"a": 1} {"b": 2}', b"[" * 200_000, b'{"a":' * 200_000, b"9" * 10_000, b'{"a": ' + b"9" * 10_000 + b"}"]:
            Path(self.secretPath).write_bytes(badContent)
            assert self.writableFile.refresh() == True
            assert self.writableFile.isConform == True
            assert self.writableFile.fileExists == True
            assert self.writableFile.configIsValid == False
            assert self.writableFile.configKeys == []
            assert self.writableFile.configIsComplete == False

        # a serialized object is never loaded: its code would be executed
        for badContent in [pickle.dumps({"password": 1}), pickle.dumps({"password": 1}, protocol=0), marshal.dumps({"password": 1})]:
            Path(self.secretPath).write_bytes(badContent)
            with mock.patch.object(pickle, "loads", side_effect=AssertionError("pickle used")), mock.patch.object(marshal, "loads", side_effect=AssertionError("marshal used")):
                assert self.writableFile.refresh() == True
            assert self.writableFile.configIsValid == False
            assert self.writableFile.configKeys == []

        # special keys stay exportable
        BytesFileTool.write_bytes_file(self.secretPath, b'{"\\ud800": 1, "": 2, "line\\nbreak": 3, "a": 4, "a": 5}')
        assert self.writableFile.refresh() == True
        assert self.writableFile.configKeys == ["\ud800", "", "line\nbreak", "a"]
        assert BytesConfigFile.__init_from_bytes__(self.writableFile.to_bytes()) == self.writableFile

    def test_security_file_never_modified_nor_values_exported(self):
        self.writableFile.refresh()
        self.writableFile.update({"description": "updated"})

        assert BytesFileTool.read_bytes_file(self.secretPath) == self.secretContent
        for exported in (str(self.writableFile), repr(self.writableFile), self.writableFile.to_json(), str(self.writableFile.__dict__)):
            assert "top secret value" not in exported
            assert "hiddenKey" not in exported
            assert b"hiddenKey".hex() not in exported

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum
        BytesFileTool.write_bytes_file(self.secretPath, b"{}")

        with mock.patch.object(BytesFileTool, "read_bytes_file", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.refresh()

        assert self.writableFile.checksum == originalChecksum

    def test_security_checksum_tampering_detection(self):
        exported = self.writableFile.to_dict()

        for field, alteredValue in [("bytesIsAnalyzed", False), ("bytesFormat", "png"), ("bytesIsBinary", True), ("configFormat", "ini"), ("configIsValid", False), ("configKeys", ["forged"]), ("configRequiredKeys", ["forged"])]:
            rebuiltFile = BytesConfigFile(readOnly=False)
            assert rebuiltFile.from_dict(exported | {field: alteredValue}) == True
            assert rebuiltFile.checksum != exported["checksum"]