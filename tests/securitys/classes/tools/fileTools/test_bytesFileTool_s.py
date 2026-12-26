"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.bytesFileTool import *

class Test_bytesFileTool_s(unittest.TestCase):
    """
        security testing class of the BytesFileTool

            test scenarios:
                1. Read-only bypass attempts on BytesFileTool instance
                2. Existing file & directory protection when the writing fails
                3. Malicious & malformed payloads injection
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.lockedTool = BytesFileTool(
            id=1,
            toolId=10,
            toolType="bytesFileTool",
            toolName="BytesFileTool",
            toolVersion="1.0.0",
            toolConfig={"safeMode": True},
            readOnly=True
        )
        self.writableTool = BytesFileTool(
            id=2,
            toolId=20,
            toolType="bytesFileTool",
            toolName="BytesFileTool",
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

    def test_security_existing_file_protection(self):
        targetFile = str(Path(self.tempDir.name) / "protected.bin")
        assert BytesFileTool.write_bytes_file(targetFile, b"secret") == True
        originalChecksum = BytesFileTool.get_file_checksum(targetFile)

        for badContent in ("secret", None, 0, True, [115], {"key": b"value"}, object()):
            assert BytesFileTool.write_bytes_file(targetFile, badContent) == False
            assert BytesFileTool.append_bytes_file(targetFile, badContent) == False
        assert BytesFileTool.write_bytes_file(targetFile, b"", overwrite=False) == False

        assert BytesFileTool.get_file_checksum(targetFile) == originalChecksum
        assert [path.name for path in Path(self.tempDir.name).iterdir()] == ["protected.bin"]

        # A directory is never replaced
        assert BytesFileTool.write_bytes_file(self.tempDir.name, b"") == False
        assert BytesFileTool.append_bytes_file(self.tempDir.name, b"") == False
        assert BytesFileTool.read_bytes_file(self.tempDir.name) is False
        assert BytesFileTool.file_exists(targetFile) == True

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        for badPath in (None, 123, "", "   ", "bad\0path", b"bytes_path"):
            assert BytesFileTool.read_bytes_file(badPath) is False
            assert BytesFileTool.write_bytes_file(badPath, b"content") == False
            assert BytesFileTool.append_bytes_file(badPath, b"content") == False

    def test_security_oversized_payload_resilience(self):
        largeName = "F" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

        largeContent = bytes(range(256)) * 20_000
        targetFile = str(Path(self.tempDir.name) / "large.bin")
        assert BytesFileTool.write_bytes_file(targetFile, largeContent) == True
        assert BytesFileTool.append_bytes_file(targetFile, largeContent) == True
        assert BytesFileTool.read_bytes_file(targetFile) == largeContent + largeContent

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = BytesFileTool(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = BytesFileTool(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum
