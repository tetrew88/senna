"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classCreated import *

class Test_classCreated_s(unittest.TestCase):
    """
        security testing class of the ClassCreated

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassCreated = ClassCreated(
            id=1,
            targetId=42,
            targetClassUuid="locked-created-uuid-1234",
            targetClassName="LockedCreatedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=201,
            eventType="classCreated",
            event="Locked class created event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=201,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassCreated",
            description="Locked class created event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="Class created event class",
            tags=["class", "created", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassCreated = ClassCreated(
            id=2,
            targetId=10,
            targetClassUuid="writable-created-uuid",
            targetClassName="WritableCreatedClass",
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
                setattr(self.lockedClassCreated, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassCreated.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassCreated.targetId == 42
        assert self.lockedClassCreated.targetClassName == "LockedCreatedClass"

        assert self.lockedClassCreated.treat() == False
        assert self.lockedClassCreated.untreat() == False

        assert self.lockedClassCreated.update({
            "targetId": 999,
            "targetClassName": "ForgedClass",
            "readOnly": False
        }) == False
        assert self.lockedClassCreated.targetId == 42
        assert self.lockedClassCreated.readOnly == True

        maliciousDict = self.writableClassCreated.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassCreated.from_dict(maliciousDict) == False
        assert self.lockedClassCreated.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassCreated.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassCreated.readOnly == True


    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassCreated.eventDatetime
        originalUuid = self.writableClassCreated.uuid
        originalChecksum = self.writableClassCreated.checksum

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
                setattr(self.writableClassCreated, attrName, forgedValue)

        assert self.writableClassCreated.eventDatetime == originalEventDatetime
        assert self.writableClassCreated.uuid == originalUuid
        assert self.writableClassCreated.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassCreated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassCreated.from_bytes(badBytes) == False

        originalTargetId = self.writableClassCreated.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_targetClassUuid": "forged-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassCreated",
            "checksum": "forged-checksum"
        }

        assert self.writableClassCreated.update(pollutionPayload) == False
        assert self.writableClassCreated.targetId == originalTargetId
        assert self.writableClassCreated.readOnly == False

        corruptedDateDict = self.writableClassCreated.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassCreated.from_dict(corruptedDateDict) == False


    def test_security_oversized_payload_resilience(self):
        largeName = "C" * 100_000
        self.writableClassCreated.targetClassName = largeName
        assert len(self.writableClassCreated.targetClassName) == 100_000
        assert self.writableClassCreated.isConform == True
        assert isinstance(self.writableClassCreated.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassCreated(
            id=10,
            targetId=55,
            targetClassUuid="trusted-created-uuid",
            targetClassName="TrustedCreatedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=301,
            eventType="classCreated",
            event="Trusted class created event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-created-uuid"),
            ("targetClassName", "SpoofedCreatedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 302),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassCreated(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False