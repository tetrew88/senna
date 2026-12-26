"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.tools.tool import *

class Test_tool_s(unittest.TestCase):
    """
        security testing class of the Tool

            test scenarios:
                1. Read-only bypass attempts (setters, configure, update, deserialization, toolConfig deepcopy)
                2. Protected system attributes tampering
                3. Malicious & malformed payloads injection (non-str toolConfig keys, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
                6. Locked toolConfig tampering from the source dict (creation, setter, configure)
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedTool = Tool(
            id=1,
            toolId=10,
            toolType="security",
            toolName="LockedSecurityTool",
            toolVersion="1.0.0",
            toolConfig={"strictMode": True},
            readOnly=True,
            classType="Tool",
            description="Locked tool",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="Tool",
            isActive=True,
            instanceVersion=1,
            classDescription="Tool class",
            tags=["tool", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableTool = Tool(
            id=2,
            toolId=20,
            toolType="processTool",
            toolName="WritableProcessTool",
            toolVersion="1.0.0",
            toolConfig={"timeout": 30},
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("toolId", 999),
            ("toolType", "forged"),
            ("toolName", "forged"),
            ("toolVersion", "9.9.9"),
            ("toolConfig", {"hacked": True}),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedTool, attrName, maliciousValue)

        leakedConfig = self.lockedTool.toolConfig
        leakedConfig["strictMode"] = False
        assert self.lockedTool.toolConfig["strictMode"] == True

        assert self.lockedTool.configure({"strictMode": False}) == False
        assert self.lockedTool.update({"toolName": "forged", "readOnly": False}) == False
        assert self.lockedTool.readOnly == True

        maliciousDict = self.writableTool.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedTool.from_dict(maliciousDict) == False
        assert self.lockedTool.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedTool.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedTool.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableTool.uuid
        originalChecksum = self.writableTool.checksum

        for attrName, forgedValue in [
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableTool, attrName, forgedValue)

        assert self.writableTool.uuid == originalUuid
        assert self.writableTool.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        originalToolName = self.writableTool.toolName
        pollutionPayload = {
            "_toolName": "forged_tool",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableTool.update(pollutionPayload) == False
        assert self.writableTool.toolName == originalToolName
        assert self.writableTool.readOnly == False

        badConfigDict = self.writableTool.to_dict()
        badConfigDict["toolConfig"] = "not_a_dict"
        assert self.writableTool.from_dict(badConfigDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "T" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = Tool(
            id=10,
            toolId=55,
            toolType="fileTool",
            toolName="TrustedFileTool",
            toolVersion="1.0.0",
            toolConfig={"safe": True},
            readOnly=False
        )
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("toolId", 56),
            ("toolName", "SpoofedTool"),
            ("toolConfig", {"safe": False}),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltTool = Tool(readOnly=False)
            assert rebuiltTool.from_dict(tamperedData) == True
            assert rebuiltTool.checksum != trustedChecksum

        secureClone = tool.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.configure({"safe": False}) == False

    def test_security_locked_toolConfig_source_tampering(self):
        creationConfig = {"access": {"strictMode": True}}
        createdTool = Tool(toolConfig=creationConfig, readOnly=True)

        setterConfig = {"access": {"strictMode": True}}
        setterTool = Tool(readOnly=False)
        setterTool.toolConfig = setterConfig
        setterTool.lock()

        configureConfig = {"access": {"strictMode": True}}
        configuredTool = Tool(readOnly=False)
        assert configuredTool.configure(configureConfig) == True
        configuredTool.lock()

        for tool, sourceConfig in [
            (createdTool, creationConfig),
            (setterTool, setterConfig),
            (configuredTool, configureConfig),
        ]:
            originalChecksum = tool.checksum

            sourceConfig["access"]["strictMode"] = False
            sourceConfig["injected"] = True

            assert tool.toolConfig == {"access": {"strictMode": True}}
            assert tool.checksum == originalChecksum