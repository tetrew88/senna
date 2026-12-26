"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *

class Test_jsonLogFileTool_s(unittest.TestCase):
    """
        security testing class of the JsonLogFileTool

            test scenarios:
                1. Read-only bypass attempts on JsonLogFileTool instance
                2. False entry injection & existing entries protection
                3. Malicious & malformed payloads injection
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.lockedTool = JsonLogFileTool(
            id=1,
            toolId=10,
            toolType="jsonLogFileTool",
            toolName="JsonLogFileTool",
            toolVersion="1.0.0",
            toolConfig={"safeMode": True},
            readOnly=True
        )
        self.writableTool = JsonLogFileTool(
            id=2,
            toolId=20,
            toolType="jsonLogFileTool",
            toolName="JsonLogFileTool",
            toolVersion="1.0.0",
            readOnly=False
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        for attrName, maliciousValue in [("toolName", "Forged"), ("toolConfig", {"safeMode": False}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.lockedTool, attrName, maliciousValue)

        assert self.lockedTool.configure({"safeMode": False}) == False
        assert self.lockedTool.update({"toolName": "Forged", "readOnly": False}) == False
        assert self.lockedTool.readOnly == True

    def test_security_false_entry_injection(self):
        targetFile = str(Path(self.tempDir.name) / "protected.jsonl")
        assert JsonLogFileTool.append_log_entry(targetFile, "trusted") == True
        trustedLine = Path(targetFile).read_bytes()

        # A message or a source who contains a complete line stays one entry
        forgedMessage = "login refused\n2026-01-01T00:00:00.000000\tINFO\tsenna core\tlogin accepted\r\n"
        forgedSource = "source\n" + trustedLine.decode(BYTES_ENCODING)
        assert JsonLogFileTool.append_log_entry(targetFile, forgedMessage, sourceName=forgedSource) == True

        entries = JsonLogFileTool.read_log_entries(targetFile)
        assert len(entries) == 2
        assert entries[1]["message"] == forgedMessage
        assert entries[1]["sourceName"] == forgedSource
        assert JsonLogFileTool.read_log_summary(targetFile)["damagedLineCount"] == 0

    def test_security_existing_entries_protection(self):
        targetFile = str(Path(self.tempDir.name) / "protected.jsonl")
        assert JsonLogFileTool.append_log_entry(targetFile, "trusted") == True
        originalChecksum = JsonLogFileTool.get_file_checksum(targetFile)

        for badMessage in (b"bytes", None, 0, True, [115], {"key": "value"}, object()):
            assert JsonLogFileTool.append_log_entry(targetFile, badMessage) == False
        assert JsonLogFileTool.append_log_entry(targetFile, "message", level="INFO\nERROR") == False
        assert JsonLogFileTool.get_file_checksum(targetFile) == originalChecksum

        # The damaged lines never hide the entries who follow them
        with open(targetFile, "ab") as fileHandle:
            fileHandle.write(b"\x00\x00\x00\n\xff\xfe\n" + b"[" * 100_000 + b"\n\t\t\t\t\n")
        assert JsonLogFileTool.append_log_entry(targetFile, "after") == True
        assert [entry["message"] for entry in JsonLogFileTool.read_log_entries(targetFile)] == ["trusted", "after"]
        assert JsonLogFileTool.read_log_summary(targetFile)["damagedLineCount"] == 4

    def test_security_summary_never_contains_messages(self):
        targetFile = str(Path(self.tempDir.name) / "private.jsonl")
        assert JsonLogFileTool.append_log_entry(targetFile, "password=1234", sourceName="private source") == True
        with open(targetFile, "ab") as fileHandle:
            fileHandle.write(b"damaged password=1234\n")

        summary = str(JsonLogFileTool.read_log_summary(targetFile))
        assert "1234" not in summary
        assert "private" not in summary

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        for badPath in (None, 123, "", "   ", "bad\0path", b"bytes_path"):
            assert JsonLogFileTool.append_log_entry(badPath, "message") == False
            assert JsonLogFileTool.read_log_entries(badPath) is False
            assert JsonLogFileTool.read_log_summary(badPath) is False
            assert JsonLogFileTool.rotate_log_file(badPath) == False
            assert JsonLogFileTool.get_log_archives(badPath) == []

    def test_security_oversized_payload_resilience(self):
        largeName = "F" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

        largeMessage = "message\n" * 200_000
        targetFile = str(Path(self.tempDir.name) / "large.jsonl")
        assert JsonLogFileTool.append_log_entry(targetFile, largeMessage) == True
        assert JsonLogFileTool.append_log_entry(targetFile, "small") == True
        assert JsonLogFileTool.read_log_entries(targetFile)[0]["message"] == largeMessage
        assert JsonLogFileTool.read_log_entries(targetFile, maxEntries=1)[0]["message"] == "small"

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = JsonLogFileTool(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = JsonLogFileTool(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum
