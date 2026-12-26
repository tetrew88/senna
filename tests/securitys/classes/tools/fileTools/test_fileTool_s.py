"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.fileTool import *

class Test_fileTool_s(unittest.TestCase):
    """
        security testing class of the FileTool

            test scenarios:
                1. Read-only bypass attempts on FileTool instance
                2. Cross-platform path traversal & directory target protection in file operations
                3. Malicious & malformed payloads injection
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.lockedTool = FileTool(
            id=1,
            toolId=10,
            toolType="fileTool",
            toolName="FileTool",
            toolVersion="1.0.0",
            toolConfig={"safeMode": True},
            readOnly=True
        )
        self.writableTool = FileTool(
            id=2,
            toolId=20,
            toolType="fileTool",
            toolName="FileTool",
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

    def test_security_path_traversal_and_directory_protection(self):
        assert FileTool.file_exists(self.tempDir.name) == False
        assert FileTool.delete_file(self.tempDir.name) == False
        assert FileTool.read_file(self.tempDir.name) == False
        assert FileTool.get_file_metadata(self.tempDir.name) == {}

        targetFile = str(Path(self.tempDir.name) / "protected.txt")
        assert FileTool.write_file(targetFile, "secret") == True

        for traversalName in ["../evil.txt", "..\\evil.txt", "/etc/passwd", "C:\\evil.txt", "D:evil.txt", "evil.txt:hidden", "sub/evil.txt", "sub\\evil.txt", ".", "..", ""]:
            assert FileTool.rename_file(targetFile, traversalName) == False

        assert FileTool.file_exists(targetFile) == True

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        assert FileTool.write_file(123, "content") == False
        assert FileTool.write_file("valid.txt", 123) == False
        assert FileTool.read_file(None) == False
        assert FileTool.copy_file(None, None) == False
        assert FileTool.move_file(None, None) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "F" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = FileTool(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = FileTool(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum