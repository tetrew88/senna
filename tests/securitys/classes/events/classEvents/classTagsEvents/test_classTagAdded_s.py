"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagAdded import *

class Test_classTagAdded_s(unittest.TestCase):
    """
        security testing class of the ClassTagAdded

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed targetTag/tagAction, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on tag & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassTagAdded = ClassTagAdded(
            id=1,
            targetTag="security_verified",
            tagAction="added",
            targetId=42,
            targetClassUuid="locked-tag-added-uuid-1234",
            targetClassName="LockedTagAddedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=213,
            eventType="classTagAdded",
            event="Locked class tag added event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassTagAdded",
            description="Locked class tag added event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="Class tag added event class",
            tags=["class", "tag", "added", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassTagAdded = ClassTagAdded(
            id=2,
            targetTag="temp_tag",
            tagAction="added",
            targetId=10,
            targetClassUuid="writable-tag-added-uuid",
            targetClassName="WritableTagAddedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("targetTag", "forged_tag"),
            ("tagAction", "removed"),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("targetClassName", "ForgedClass"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedClassTagAdded, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassTagAdded.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassTagAdded.targetId == 42
        assert self.lockedClassTagAdded.targetTag == "security_verified"
        assert self.lockedClassTagAdded.tagAction == "added"

        assert self.lockedClassTagAdded.treat() == False
        assert self.lockedClassTagAdded.untreat() == False

        assert self.lockedClassTagAdded.update({
            "targetTag": "forged_tag",
            "tagAction": "removed",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedClassTagAdded.targetTag == "security_verified"
        assert self.lockedClassTagAdded.tagAction == "added"
        assert self.lockedClassTagAdded.readOnly == True

        maliciousDict = self.writableClassTagAdded.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassTagAdded.from_dict(maliciousDict) == False
        assert self.lockedClassTagAdded.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassTagAdded.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassTagAdded.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassTagAdded.eventDatetime
        originalUuid = self.writableClassTagAdded.uuid
        originalChecksum = self.writableClassTagAdded.checksum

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
                setattr(self.writableClassTagAdded, attrName, forgedValue)

        assert self.writableClassTagAdded.eventDatetime == originalEventDatetime
        assert self.writableClassTagAdded.uuid == originalUuid
        assert self.writableClassTagAdded.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassTagAdded.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassTagAdded.from_bytes(badBytes) == False

        originalTargetTag = self.writableClassTagAdded.targetTag
        originalTagAction = self.writableClassTagAdded.tagAction
        pollutionPayload = {
            "_targetTag": "forged_tag",
            "_tagAction": "forged_action",
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassTagAdded",
            "checksum": "forged-checksum"
        }

        assert self.writableClassTagAdded.update(pollutionPayload) == False
        assert self.writableClassTagAdded.targetTag == originalTargetTag
        assert self.writableClassTagAdded.tagAction == originalTagAction
        assert self.writableClassTagAdded.readOnly == False

        corruptedDateDict = self.writableClassTagAdded.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassTagAdded.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTag = "A" * 100_000
        self.writableClassTagAdded.targetTag = largeTag
        assert len(self.writableClassTagAdded.targetTag) == 100_000
        assert self.writableClassTagAdded.isConform == True
        assert isinstance(self.writableClassTagAdded.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassTagAdded(
            id=10,
            targetTag="trusted_added_tag",
            tagAction="added",
            targetId=55,
            targetClassUuid="trusted-tag-added-uuid",
            targetClassName="TrustedTagAddedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=313,
            eventType="classTagAdded",
            event="Trusted class tag added event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetTag", "spoofed_added_tag"),
            ("tagAction", "removed"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-tag-added-uuid"),
            ("targetClassName", "SpoofedTagAddedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 314),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassTagAdded(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False