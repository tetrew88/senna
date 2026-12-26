"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolEvent import *

class Test_toolEvent_s(unittest.TestCase):
    """
        security testing class of the ToolEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_tool, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed targetToolId/targetClassUuid, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = ToolEvent(
            id=1,
            targetToolId=100,
            targetToolType="sensorTool",
            targetToolName="class sensor",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="locked-target-tool-uuid-1234",
            targetClassName="SensorTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=500,
            eventType="toolEvent",
            event="Locked tool event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=100,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ToolEvent",
            description="Locked tool event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Tool event class",
            tags=["tool", "meta", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = ToolEvent(
            id=2,
            targetToolId=10,
            targetToolType="tool",
            targetToolName="base tool",
            targetToolVersion="1.0.0",
            targetId=10,
            targetClassUuid="writable-target-tool-uuid",
            targetClassName="Tool",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=501,
            eventType="toolEvent",
            event="Writable tool event",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("targetToolId", 999),
            ("targetToolType", "forgedType"),
            ("targetToolName", "forgedName"),
            ("targetToolVersion", "9.9.9"),
            ("targetId", 999),
            ("targetClassUuid", "forged-uuid"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerTool = Tool(id=666, toolId=666, toolType="evilEvent", toolName="evil", toolVersion="6.6.6")
        assert self.lockedEvent.set_target_from_tool(attackerTool) == False
        assert self.lockedEvent.targetToolId == 100
        assert self.lockedEvent.targetId == 42

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"targetToolId": 999, "readOnly": False}) == False
        assert self.lockedEvent.readOnly == True

        maliciousDict = self.writableEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEvent.from_dict(maliciousDict) == False
        assert self.lockedEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEvent.uuid
        originalChecksum = self.writableEvent.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEvent, attrName, forgedValue)

        assert self.writableEvent.uuid == originalUuid
        assert self.writableEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEvent.from_bytes(badBytes) == False

        originalTargetName = self.writableEvent.targetToolName
        pollutionPayload = {
            "_targetToolName": "forged_name",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.targetToolName == originalTargetName
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "E" * 100_000
        self.writableEvent.targetToolName = largeName
        assert len(self.writableEvent.targetToolName) == 100_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ToolEvent(
            id=10,
            targetToolId=55,
            targetToolType="sensorTool",
            targetToolName="class storage",
            targetToolVersion="2.0.0",
            targetId=55,
            targetClassUuid="trusted-target-tool-uuid",
            targetClassName="StorageTool",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=600,
            eventType="toolEvent",
            event="Trusted tool event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("targetToolId", 56),
            ("targetToolName", "spoofed_tool"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ToolEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_tool(Tool(toolId=666)) == False