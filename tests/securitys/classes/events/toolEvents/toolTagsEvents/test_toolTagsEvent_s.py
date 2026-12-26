"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsEvent import *

class Test_toolTagsEvent_s(unittest.TestCase):
    """
        security testing class of the ToolTagsEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed tagAction/targetTag, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on tag & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventTagsEvent = ToolTagsEvent(
            id=1,
            tagAction="added",
            targetTag="security_verified",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="locked-tags-uuid-1234",
            targetClassName="LockedTagsTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=212,
            eventType="toolTagsEvent",
            event="Locked tool tags event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ToolTagsEvent",
            description="Locked tool tags event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ToolTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Tool tags event class",
            tags=["tool", "tags", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventTagsEvent = ToolTagsEvent(
            id=2,
            tagAction="removed",
            targetTag="temp_tag",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=10,
            targetClassUuid="writable-tags-uuid",
            targetClassName="WritableTagsTool",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("tagAction", "removed"),
            ("targetTag", "forged_tag"),
            ("targetToolId", 999),
            ("targetToolType", "forgedType"),
            ("targetToolName", "forgedName"),
            ("targetToolVersion", "9.9.9"),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("targetClassName", "ForgedTool"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEventTagsEvent, attrName, maliciousValue)

        attackerInstance = Tool(id=666, className="AttackerTool", classId=99, classCode=0x666)
        assert self.lockedEventTagsEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventTagsEvent.set_target_from_tool(attackerInstance) == False
        assert self.lockedEventTagsEvent.targetToolId == 100
        assert self.lockedEventTagsEvent.targetId == 42
        assert self.lockedEventTagsEvent.tagAction == "added"
        assert self.lockedEventTagsEvent.targetTag == "security_verified"

        assert self.lockedEventTagsEvent.treat() == False
        assert self.lockedEventTagsEvent.untreat() == False

        assert self.lockedEventTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "forged_tag",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedEventTagsEvent.tagAction == "added"
        assert self.lockedEventTagsEvent.targetTag == "security_verified"
        assert self.lockedEventTagsEvent.readOnly == True

        maliciousDict = self.writableEventTagsEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventTagsEvent.from_dict(maliciousDict) == False
        assert self.lockedEventTagsEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventTagsEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventTagsEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableEventTagsEvent.eventDatetime
        originalUuid = self.writableEventTagsEvent.uuid
        originalChecksum = self.writableEventTagsEvent.checksum

        protectedAttributes = [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("strEventDatetime", "tampered date"),
            ("eventDatetimeIsoFormat", "1999-01-01T00:00:00"),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]

        for attrName, forgedValue in protectedAttributes:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventTagsEvent, attrName, forgedValue)

        assert self.writableEventTagsEvent.eventDatetime == originalEventDatetime
        assert self.writableEventTagsEvent.uuid == originalUuid
        assert self.writableEventTagsEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventTagsEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventTagsEvent.from_bytes(badBytes) == False

        originalTagAction = self.writableEventTagsEvent.tagAction
        originalTargetTag = self.writableEventTagsEvent.targetTag
        pollutionPayload = {
            "_tagAction": "forged_action",
            "_targetTag": "forged_tag",
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedEventTagsTool",
            "checksum": "forged-checksum"
        }

        assert self.writableEventTagsEvent.update(pollutionPayload) == False
        assert self.writableEventTagsEvent.tagAction == originalTagAction
        assert self.writableEventTagsEvent.targetTag == originalTargetTag
        assert self.writableEventTagsEvent.readOnly == False

        corruptedDateDict = self.writableEventTagsEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventTagsEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTag = "T" * 100_000
        self.writableEventTagsEvent.targetTag = largeTag
        assert len(self.writableEventTagsEvent.targetTag) == 100_000
        assert self.writableEventTagsEvent.isConform == True
        assert isinstance(self.writableEventTagsEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ToolTagsEvent(
            id=10,
            tagAction="added",
            targetTag="trusted_tag",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=55,
            targetClassUuid="trusted-tags-uuid",
            targetClassName="TrustedTagsTool",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=312,
            eventType="toolTagsEvent",
            event="Trusted tool tags event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("tagAction", "removed"),
            ("targetTag", "spoofed_tag"),
            ("targetToolId", 101),
            ("targetToolName", "spoofed_tool"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-tags-uuid"),
            ("targetClassName", "SpoofedTagsTool"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 313),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ToolTagsEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = Tool(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="toolTagsEvent_identity",
            event="tool tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolTagsEvent_identity",
            description="instance of tool tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool tags event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_security_readonly_containers_cannot_be_mutated(self):
        instance = self.build_identity_instance(readOnly=True)
        checksum = instance.checksum

        instance.extraData["intrus"] = True
        instance.tags.append("intrus")
        instance.to_dict()["tags"].append("intrus")
        instance.to_dict()["extraData"]["intrus"] = True

        assert instance.checksum == checksum


    def test_security_readonly_nested_extraData_cannot_be_mutated(self):
        instance = self.build_identity_instance()
        instance.extraData = {"audit": {"history": [1]}}
        instance.lock()
        checksum = instance.checksum

        instance.extraData["audit"]["history"].append(2)

        assert instance.checksum == checksum


    def test_security_from_dict_missing_key_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        requiredKeys = [
            "tagAction",
            "targetTag",
            "targetToolId",
            "targetToolType",
            "targetToolName",
            "targetToolVersion",
            "targetId",
            "targetClassUuid",
            "targetClassName",
            "targetClassId",
            "targetClassCode",
            "eventId",
            "eventType",
            "event",
            "subEvent",
            "eventCode",
            "eventLevel",
            "processed",
            "eventDatetimeIsoFormat",
            "id",
            "readOnly",
            "classId",
            "classType",
            "classCode",
            "classLevel",
            "className",
            "classDescription",
            "description",
            "extraData",
            "tags",
            "sourceName",
            "timeToLive",
            "priority",
            "isActive",
            "uuid",
            "instantiationDatetimeIsoFormat",
            "lastModificationDatetimeIsoFormat",
            "instanceVersion",
        ]

        for key in requiredKeys:
            target = ToolTagsEvent(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "tagAction",
            "targetTag",
            "targetToolId",
            "targetToolType",
            "targetToolName",
            "targetToolVersion",
            "targetId",
            "targetClassUuid",
            "targetClassName",
            "targetClassId",
            "targetClassCode",
            "eventId",
            "eventType",
            "event",
            "subEvent",
            "eventCode",
            "eventLevel",
            "processed",
            "eventDatetimeIsoFormat",
            "id",
            "readOnly",
            "classId",
            "classType",
            "classCode",
            "classLevel",
            "className",
            "classDescription",
            "description",
            "extraData",
            "tags",
            "sourceName",
            "timeToLive",
            "priority",
            "isActive",
            "uuid",
            "instantiationDatetimeIsoFormat",
            "lastModificationDatetimeIsoFormat",
            "instanceVersion",
        ]

        for key in corruptedKeys:
            target = ToolTagsEvent(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            ToolTagsEvent.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = ToolTagsEvent.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
