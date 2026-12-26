"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.jsonFile import *

class Test_jsonFile_s(unittest.TestCase):
    """
        security testing class of the JsonFile

            test scenarios:
                1. Read-only bypass attempts (setters, refresh, update, deserialization)
                2. Protected json informations tampering
                3. Malicious & malformed payloads injection
                4. Malicious & malformed json files
                5. The file is never modified, and the values of the json never exported
                6. Search failure: the previous informations are kept
                7. Checksum integrity & tampering detection
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.secretPath = str(Path(FileTool.get_file_path(self.tempDir.name)) / "secret.json")
        self.secretContent = '{"password": "top secret value", "nested": {"hiddenKey": 1}}'
        FileTool.write_file(self.secretPath, self.secretContent)

        self.lockedFile = JsonFile(self.secretPath, readOnly=True)
        self.writableFile = JsonFile(self.secretPath, readOnly=False)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum
        maliciousDict = self.writableFile.to_dict()

        with self.assertRaises(PermissionError):
            self.lockedFile.filePath = "forged.json"
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.update({"filePath": "forged.json", "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFile.checksum == originalChecksum

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("jsonIsValid", False), ("jsonRootType", "array"), ("jsonKeys", []), ("jsonLength", 0)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)
            assert self.writableFile.update({attrName: forgedValue, f"_{attrName}": forgedValue}) == False

        # the list given by the class and the list received are copies
        self.writableFile.jsonKeys.append("forged")
        self.writableFile.to_dict()["jsonKeys"].append("forged")
        informations = JsonFile.search_file_informations(self.secretPath)
        self.writableFile.restore_file_informations(informations)
        informations["jsonKeys"].append("forged")
        assert self.writableFile.jsonKeys == ["password", "nested"]

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False

        validDict = self.writableFile.to_dict()
        for key, badValue in [("jsonIsValid", 1), ("jsonRootType", None), ("jsonKeys", {"password": 1}), ("jsonKeys", [["password"]]), ("jsonLength", "2")]:
            assert self.writableFile.from_dict(validDict | {key: badValue}) == False
        assert self.writableFile.jsonKeys == ["password", "nested"]

    def test_security_malicious_json_files(self):
        for badContent in [b"\xff\xfe\xfd", b"\x00", b"{", b'{"a": Infinity}', b'{"a": 1} {"b": 2}', b"[" * 200_000, b"9" * 10_000]:
            Path(self.secretPath).write_bytes(badContent)
            assert self.writableFile.refresh() == True
            assert self.writableFile.isConform == True
            assert self.writableFile.fileExists == True
            assert self.writableFile.jsonIsValid == False
            assert self.writableFile.jsonKeys == []

        # special keys stay exportable
        FileTool.write_file(self.secretPath, '{"\\ud800": 1, "": 2, "line\\nbreak": 3, "a": 4, "a": 5}')
        assert self.writableFile.refresh() == True
        assert self.writableFile.jsonKeys == ["\ud800", "", "line\nbreak", "a"]
        assert JsonFile.__init_from_bytes__(self.writableFile.to_bytes()) == self.writableFile

    def test_security_file_never_modified_nor_values_exported(self):
        self.writableFile.refresh()
        self.writableFile.update({"description": "updated"})

        assert FileTool.read_file(self.secretPath) == self.secretContent
        for exported in (str(self.writableFile), repr(self.writableFile), self.writableFile.to_json(), str(self.writableFile.__dict__)):
            assert "top secret value" not in exported
            assert "hiddenKey" not in exported

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum
        FileTool.write_file(self.secretPath, "[]")

        with mock.patch.object(JsonFileTool, "read_json_file", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.refresh()

        assert self.writableFile.checksum == originalChecksum

    def test_security_checksum_tampering_detection(self):
        exported = self.writableFile.to_dict()

        for field, alteredValue in [("jsonIsValid", False), ("jsonRootType", "array"), ("jsonKeys", ["forged"]), ("jsonLength", 1)]:
            rebuiltFile = JsonFile(readOnly=False)
            assert rebuiltFile.from_dict(exported | {field: alteredValue}) == True
            assert rebuiltFile.checksum != exported["checksum"]