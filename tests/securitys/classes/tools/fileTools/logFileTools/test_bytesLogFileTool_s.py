"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *

class Test_bytesLogFileTool_s(unittest.TestCase):
    """
        security testing class of the BytesLogFileTool

            test scenarios:
                1. Read-only bypass attempts on BytesLogFileTool instance
                2. False entry injection & existing entries protection
                3. Malicious & malformed payloads injection
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.lockedTool = BytesLogFileTool(
            id=1,
            toolId=10,
            toolType="bytesLogFileTool",
            toolName="BytesLogFileTool",
            toolVersion="1.0.0",
            toolConfig={"safeMode": True},
            readOnly=True
        )
        self.writableTool = BytesLogFileTool(
            id=2,
            toolId=20,
            toolType="bytesLogFileTool",
            toolName="BytesLogFileTool",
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
        targetFile = str(Path(self.tempDir.name) / "protected.log")
        assert BytesLogFileTool.append_log_entry(targetFile, b"trusted") == True
        trustedLine = Path(targetFile).read_bytes()

        # A message or a source who contains a complete line stays one entry
        forgedMessage = b"login refused\n2026-01-01T00:00:00.000000\tINFO\tsenna core\tlogin accepted\r\n"
        forgedSource = "source\n" + trustedLine.decode(BYTES_ENCODING)
        assert BytesLogFileTool.append_log_entry(targetFile, forgedMessage, sourceName=forgedSource) == True

        entries = BytesLogFileTool.read_log_entries(targetFile)
        assert len(entries) == 2
        assert entries[1]["message"] == forgedMessage
        assert entries[1]["sourceName"] == forgedSource
        assert BytesLogFileTool.read_log_summary(targetFile)["damagedLineCount"] == 0

    def test_security_existing_entries_protection(self):
        targetFile = str(Path(self.tempDir.name) / "protected.log")
        assert BytesLogFileTool.append_log_entry(targetFile, b"trusted") == True
        originalChecksum = BytesLogFileTool.get_file_checksum(targetFile)

        for badMessage in ("text", None, 0, True, [115], {"key": "value"}, object()):
            assert BytesLogFileTool.append_log_entry(targetFile, badMessage) == False
        assert BytesLogFileTool.append_log_entry(targetFile, b"message", level="INFO\nERROR") == False
        assert BytesLogFileTool.get_file_checksum(targetFile) == originalChecksum

        # The damaged lines never hide the entries who follow them
        with open(targetFile, "ab") as fileHandle:
            fileHandle.write(b"\x00\x00\x00\n\xff\xfe\n" + b"[" * 100_000 + b"\n\t\t\t\t\n")
        assert BytesLogFileTool.append_log_entry(targetFile, b"after") == True
        assert [entry["message"] for entry in BytesLogFileTool.read_log_entries(targetFile)] == [b"trusted", b"after"]
        assert BytesLogFileTool.read_log_summary(targetFile)["damagedLineCount"] == 4

    def test_security_summary_never_contains_messages(self):
        targetFile = str(Path(self.tempDir.name) / "private.log")
        assert BytesLogFileTool.append_log_entry(targetFile, b"password=1234", sourceName="private source") == True
        with open(targetFile, "ab") as fileHandle:
            fileHandle.write(b"damaged password=1234\n")

        summary = str(BytesLogFileTool.read_log_summary(targetFile))
        assert "1234" not in summary
        assert "private" not in summary

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        for badPath in (None, 123, "", "   ", "bad\0path", b"bytes_path"):
            assert BytesLogFileTool.append_log_entry(badPath, b"message") == False
            assert BytesLogFileTool.read_log_entries(badPath) is False
            assert BytesLogFileTool.read_log_summary(badPath) is False
            assert BytesLogFileTool.rotate_log_file(badPath) == False
            assert BytesLogFileTool.get_log_archives(badPath) == []

    def test_security_oversized_payload_resilience(self):
        largeName = "F" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

        largeMessage = b"message\n" * 200_000
        targetFile = str(Path(self.tempDir.name) / "large.log")
        assert BytesLogFileTool.append_log_entry(targetFile, largeMessage) == True
        assert BytesLogFileTool.append_log_entry(targetFile, b"small") == True
        assert BytesLogFileTool.read_log_entries(targetFile)[0]["message"] == largeMessage
        assert BytesLogFileTool.read_log_entries(targetFile, maxEntries=1)[0]["message"] == b"small"

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = BytesLogFileTool(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = BytesLogFileTool(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum
