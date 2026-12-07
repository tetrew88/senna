"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classDeleted import *

class Test_classDeleted_s(unittest.TestCase):
    """
        security testing class of the ClassDeleted

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassDeleted = ClassDeleted(
            id=1,
            targetId=42,
            targetClassUuid="locked-deleted-uuid-1234",
            targetClassName="LockedDeletedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=203,
            eventType="classDeleted",
            event="Locked class deleted event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassDeleted",
            description="Locked class deleted event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="Class deleted event class",
            tags=["class", "deleted", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassDeleted = ClassDeleted(
            id=2,
            targetId=10,
            targetClassUuid="writable-deleted-uuid",
            targetClassName="WritableDeletedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )
        
    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("targetId", 999),
            ("targetClassUuid", "forged-uuid"),
            ("targetClassName", "ForgedClass"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedClassDeleted, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassDeleted.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassDeleted.targetId == 42
        assert self.lockedClassDeleted.targetClassName == "LockedDeletedClass"

        assert self.lockedClassDeleted.treat() == False
        assert self.lockedClassDeleted.untreat() == False

        assert self.lockedClassDeleted.update({
            "targetId": 999,
            "targetClassName": "ForgedClass",
            "readOnly": False
        }) == False
        assert self.lockedClassDeleted.targetId == 42
        assert self.lockedClassDeleted.readOnly == True

        maliciousDict = self.writableClassDeleted.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassDeleted.from_dict(maliciousDict) == False
        assert self.lockedClassDeleted.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassDeleted.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassDeleted.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassDeleted.eventDatetime
        originalUuid = self.writableClassDeleted.uuid
        originalChecksum = self.writableClassDeleted.checksum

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
                setattr(self.writableClassDeleted, attrName, forgedValue)

        assert self.writableClassDeleted.eventDatetime == originalEventDatetime
        assert self.writableClassDeleted.uuid == originalUuid
        assert self.writableClassDeleted.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassDeleted.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassDeleted.from_bytes(badBytes) == False

        originalTargetId = self.writableClassDeleted.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_targetClassUuid": "forged-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassDeleted",
            "checksum": "forged-checksum"
        }

        assert self.writableClassDeleted.update(pollutionPayload) == False
        assert self.writableClassDeleted.targetId == originalTargetId
        assert self.writableClassDeleted.readOnly == False

        corruptedDateDict = self.writableClassDeleted.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassDeleted.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "D" * 100_000
        self.writableClassDeleted.targetClassName = largeName
        assert len(self.writableClassDeleted.targetClassName) == 100_000
        assert self.writableClassDeleted.isConform == True
        assert isinstance(self.writableClassDeleted.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassDeleted(
            id=10,
            targetId=55,
            targetClassUuid="trusted-deleted-uuid",
            targetClassName="TrustedDeletedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=303,
            eventType="classDeleted",
            event="Trusted class deleted event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-deleted-uuid"),
            ("targetClassName", "SpoofedDeletedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 304),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassDeleted(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False