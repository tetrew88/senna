"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classUpdated import *

class Test_classUpdated_s(unittest.TestCase):
    """
        security testing class of the ClassUpdated

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassUpdated = ClassUpdated(
            id=1,
            targetId=42,
            targetClassUuid="locked-updated-uuid-1234",
            targetClassName="LockedUpdatedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=202,
            eventType="classUpdated",
            event="Locked class updated event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassUpdated",
            description="Locked class updated event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="Class updated event class",
            tags=["class", "updated", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassUpdated = ClassUpdated(
            id=2,
            targetId=10,
            targetClassUuid="writable-updated-uuid",
            targetClassName="WritableUpdatedClass",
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
                setattr(self.lockedClassUpdated, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassUpdated.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassUpdated.targetId == 42
        assert self.lockedClassUpdated.targetClassName == "LockedUpdatedClass"

        assert self.lockedClassUpdated.treat() == False
        assert self.lockedClassUpdated.untreat() == False

        assert self.lockedClassUpdated.update({
            "targetId": 999,
            "targetClassName": "ForgedClass",
            "readOnly": False
        }) == False
        assert self.lockedClassUpdated.targetId == 42
        assert self.lockedClassUpdated.readOnly == True

        maliciousDict = self.writableClassUpdated.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassUpdated.from_dict(maliciousDict) == False
        assert self.lockedClassUpdated.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassUpdated.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassUpdated.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassUpdated.eventDatetime
        originalUuid = self.writableClassUpdated.uuid
        originalChecksum = self.writableClassUpdated.checksum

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
                setattr(self.writableClassUpdated, attrName, forgedValue)

        assert self.writableClassUpdated.eventDatetime == originalEventDatetime
        assert self.writableClassUpdated.uuid == originalUuid
        assert self.writableClassUpdated.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassUpdated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassUpdated.from_bytes(badBytes) == False

        originalTargetId = self.writableClassUpdated.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_targetClassUuid": "forged-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassUpdated",
            "checksum": "forged-checksum"
        }

        assert self.writableClassUpdated.update(pollutionPayload) == False
        assert self.writableClassUpdated.targetId == originalTargetId
        assert self.writableClassUpdated.readOnly == False

        corruptedDateDict = self.writableClassUpdated.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassUpdated.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "U" * 100_000
        self.writableClassUpdated.targetClassName = largeName
        assert len(self.writableClassUpdated.targetClassName) == 100_000
        assert self.writableClassUpdated.isConform == True
        assert isinstance(self.writableClassUpdated.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassUpdated(
            id=10,
            targetId=55,
            targetClassUuid="trusted-updated-uuid",
            targetClassName="TrustedUpdatedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=302,
            eventType="classUpdated",
            event="Trusted class updated event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-updated-uuid"),
            ("targetClassName", "SpoofedUpdatedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 303),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassUpdated(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False