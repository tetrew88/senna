"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.jsonFileTool import *

class Test_jsonFileTool_s(unittest.TestCase):
    """
        security testing class of the JsonFileTool

            test scenarios:
                1. Read-only bypass attempts on JsonFileTool instance
                2. Existing file & directory protection when the writing fails
                3. Malicious & malformed payloads injection
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.lockedTool = JsonFileTool(
            id=1,
            toolId=10,
            toolType="jsonFileTool",
            toolName="JsonFileTool",
            toolVersion="1.0.0",
            toolConfig={"safeMode": True},
            readOnly=True
        )
        self.writableTool = JsonFileTool(
            id=2,
            toolId=20,
            toolType="jsonFileTool",
            toolName="JsonFileTool",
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
        targetFile = str(Path(self.tempDir.name) / "protected.json")
        assert JsonFileTool.write_json_file(targetFile, {"secret": 1}) == True
        originalChecksum = JsonFileTool.get_file_checksum(targetFile)

        cyclicData = {}
        cyclicData["self"] = cyclicData
        for badData in (cyclicData, {"key": object()}, {"key": float("nan")}, {("tuple", "key"): 1}, "\ud800"):
            assert JsonFileTool.write_json_file(targetFile, badData) == False
        assert JsonFileTool.update_json_file(targetFile, cyclicData) == False
        assert JsonFileTool.write_json_file(targetFile, {}, overwrite=False) == False

        assert JsonFileTool.get_file_checksum(targetFile) == originalChecksum
        assert [path.name for path in Path(self.tempDir.name).iterdir()] == ["protected.json"]

        # A directory is never replaced
        assert JsonFileTool.write_json_file(self.tempDir.name, {}) == False
        assert JsonFileTool.read_json_file(self.tempDir.name) == False
        assert JsonFileTool.file_exists(targetFile) == True

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        targetFile = str(Path(self.tempDir.name) / "payload.json")
        for payload in [b"", b"\xff\xfe\xfd", b"{incomplete", b"{'key': 1}", b"[NaN]", b'{"key": 1} {"key": 2}', b"[" * 200_000]:
            Path(targetFile).write_bytes(payload)
            assert JsonFileTool.is_json_file(targetFile) == False
            assert JsonFileTool.read_json_file(targetFile, defaultValue="failure") == "failure"
            assert JsonFileTool.update_json_file(targetFile, {"key": 1}) == False
            assert Path(targetFile).read_bytes() == payload

        assert JsonFileTool.read_json_file(None) == False
        assert JsonFileTool.write_json_file(None, {}) == False
        assert JsonFileTool.update_json_file(None, {}) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "F" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

        targetFile = str(Path(self.tempDir.name) / "large.json")
        assert JsonFileTool.write_json_file(targetFile, {"name": largeName}) == True
        assert JsonFileTool.read_json_file(targetFile) == {"name": largeName}

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = JsonFileTool(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = JsonFileTool(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum
