"""extra import"""
import json
from unittest import mock
from pathlib import Path

"""core imports"""
from classes.utils.files.logFiles.logFile import *

class CommonLogFileTests_s:
    """
        security tests shared by the log files

            each test class inherit of this class and give:
                coreClass: class to test
                toolClass: tool used by the class to test

            a test class can write again a test: its own version is then used

            test list:
                readonly_bypass_attempts
                protected_informations_tampering
                malicious_and_corrupted_payloads
                malicious_logs
                file_never_modified_nor_content_exported
                search_failure
                checksum_tampering_detection
    """

    coreClass = None
    toolClass = None

    def test_security_readonly_bypass_attempts(self):
        originalChecksum = self.lockedFile.checksum
        maliciousDict = self.writableFile.to_dict()

        with self.assertRaises(PermissionError):
            self.lockedFile.filePath = "forged.log"
        assert self.lockedFile.refresh() == False
        assert self.lockedFile.update({"filePath": "forged.log", "readOnly": False}) == False
        assert self.lockedFile.from_dict(maliciousDict) == False
        assert self.lockedFile.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedFile.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedFile.checksum == originalChecksum

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("logIsAnalyzed", False), ("logIsValid", False), ("logEntryCount", 0), ("logDamagedLineCount", 9), ("logLevelCounts", {}), ("logFirstDatetime", None), ("logLastDatetimeIsoFormat", "")]:
            with self.assertRaises(PermissionError):
                setattr(self.writableFile, attrName, forgedValue)
            assert self.writableFile.update({attrName: forgedValue, f"_{attrName}": forgedValue}) == False

        # the dict given by the class and the dict received are copies
        self.writableFile.logLevelCounts["INFO"] = 99
        self.writableFile.to_dict()["logLevelCounts"]["INFO"] = 99
        informations = self.coreClass.search_file_informations(self.secretPath)
        self.writableFile.restore_file_informations(informations)
        informations["logLevelCounts"]["INFO"] = 99
        assert self.writableFile.logLevelCounts["INFO"] == 1

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableFile.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableFile.from_bytes(badBytes) == False

        validDict = self.writableFile.to_dict()
        for key, badValue in [("logIsAnalyzed", 1), ("logEntryCount", "2"), ("logDamagedLineCount", None), ("logLevelCounts", []), ("logLevelCounts", {"INFO": "1"}), ("logFirstDatetimeIsoFormat", "yesterday"), ("logLastDatetimeIsoFormat", 1)]:
            assert self.writableFile.from_dict(validDict | {key: badValue}) == False
        assert self.writableFile.logEntryCount == 1

    def test_security_malicious_logs(self):
        for badContent, damagedLineCount in [(b"\xff\xfe\xfd", 1), (b"\x00", 1), (b"{", 1), (b"[" * 200_000, 1), (b"9" * 10_000 + b"\n\t\t\t", 2), (b"yesterday\tINFO\tsource\tmessage", 1)]:
            Path(self.secretPath).write_bytes(badContent)
            assert self.writableFile.refresh() == True
            assert self.writableFile.isConform == True
            assert self.writableFile.logIsAnalyzed == True
            assert self.writableFile.logIsValid == False
            assert self.writableFile.logEntryCount == 0
            assert self.writableFile.logDamagedLineCount == damagedLineCount
            assert self.coreClass.__init_from_bytes__(self.writableFile.to_bytes()) == self.writableFile

    def test_security_file_never_modified_nor_content_exported(self):
        FileTool.append_file(self.secretPath, "damaged top secret value\n")
        secretContent = Path(self.secretPath).read_bytes()
        self.writableFile.refresh()
        self.writableFile.update({"description": "updated"})

        assert Path(self.secretPath).read_bytes() == secretContent
        for exported in (str(self.writableFile), repr(self.writableFile), self.writableFile.to_json(), str(self.writableFile.__dict__)):
            assert "top secret value" not in exported
            assert "hidden source" not in exported

    def test_security_search_failure(self):
        originalChecksum = self.writableFile.checksum
        FileTool.write_file(self.secretPath, "")

        with mock.patch.object(self.toolClass, "read_log_summary", side_effect=OSError("disk failure")):
            with self.assertRaises(OSError):
                self.writableFile.refresh()

        assert self.writableFile.checksum == originalChecksum

    def test_security_checksum_tampering_detection(self):
        exported = self.writableFile.to_dict()

        for field, alteredValue in [("logIsAnalyzed", False), ("logEntryCount", 0), ("logDamagedLineCount", 1), ("logLevelCounts", {"INFO": 0}), ("logFirstDatetimeIsoFormat", "")]:
            rebuiltFile = self.coreClass(readOnly=False)
            assert rebuiltFile.from_dict(exported | {field: alteredValue}) == True
            assert rebuiltFile.checksum != exported["checksum"]
