"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classActivated import *

class Test_classActivated_s(unittest.TestCase):
    """
        security testing class of the ClassActivated

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassActivated = ClassActivated(
            id=1,
            targetId=42,
            targetClassUuid="locked-activated-uuid-1234",
            targetClassName="LockedActivatedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=204,
            eventType="classActivated",
            event="Locked class activated event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassActivated",
            description="Locked class activated event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="Class activated event class",
            tags=["class", "activated", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassActivated = ClassActivated(
            id=2,
            targetId=10,
            targetClassUuid="writable-activated-uuid",
            targetClassName="WritableActivatedClass",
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
                setattr(self.lockedClassActivated, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassActivated.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassActivated.targetId == 42
        assert self.lockedClassActivated.targetClassName == "LockedActivatedClass"

        assert self.lockedClassActivated.treat() == False
        assert self.lockedClassActivated.untreat() == False

        assert self.lockedClassActivated.update({
            "targetId": 999,
            "targetClassName": "ForgedClass",
            "readOnly": False
        }) == False
        assert self.lockedClassActivated.targetId == 42
        assert self.lockedClassActivated.readOnly == True

        maliciousDict = self.writableClassActivated.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassActivated.from_dict(maliciousDict) == False
        assert self.lockedClassActivated.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassActivated.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassActivated.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassActivated.eventDatetime
        originalUuid = self.writableClassActivated.uuid
        originalChecksum = self.writableClassActivated.checksum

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
                setattr(self.writableClassActivated, attrName, forgedValue)

        assert self.writableClassActivated.eventDatetime == originalEventDatetime
        assert self.writableClassActivated.uuid == originalUuid
        assert self.writableClassActivated.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassActivated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassActivated.from_bytes(badBytes) == False

        originalTargetId = self.writableClassActivated.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_targetClassUuid": "forged-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassActivated",
            "checksum": "forged-checksum"
        }

        assert self.writableClassActivated.update(pollutionPayload) == False
        assert self.writableClassActivated.targetId == originalTargetId
        assert self.writableClassActivated.readOnly == False

        corruptedDateDict = self.writableClassActivated.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassActivated.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "A" * 100_000
        self.writableClassActivated.targetClassName = largeName
        assert len(self.writableClassActivated.targetClassName) == 100_000
        assert self.writableClassActivated.isConform == True
        assert isinstance(self.writableClassActivated.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassActivated(
            id=10,
            targetId=55,
            targetClassUuid="trusted-activated-uuid",
            targetClassName="TrustedActivatedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=304,
            eventType="classActivated",
            event="Trusted class activated event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-activated-uuid"),
            ("targetClassName", "SpoofedActivatedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 305),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassActivated(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False