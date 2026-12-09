"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classUnlocked import *

class Test_classUnlocked_s(unittest.TestCase):
    """
        security testing class of the ClassUnlocked

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassUnlocked = ClassUnlocked(
            id=1,
            targetId=42,
            targetClassUuid="locked-unlocked-uuid-1234",
            targetClassName="LockedUnlockedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=207,
            eventType="classUnlocked",
            event="Locked class unlocked event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassUnlocked",
            description="Locked class unlocked event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="Class unlocked event class",
            tags=["class", "unlocked", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassUnlocked = ClassUnlocked(
            id=2,
            targetId=10,
            targetClassUuid="writable-unlocked-uuid",
            targetClassName="WritableUnlockedClass",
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
                setattr(self.lockedClassUnlocked, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassUnlocked.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassUnlocked.targetId == 42
        assert self.lockedClassUnlocked.targetClassName == "LockedUnlockedClass"

        assert self.lockedClassUnlocked.treat() == False
        assert self.lockedClassUnlocked.untreat() == False

        assert self.lockedClassUnlocked.update({
            "targetId": 999,
            "targetClassName": "ForgedClass",
            "readOnly": False
        }) == False
        assert self.lockedClassUnlocked.targetId == 42
        assert self.lockedClassUnlocked.readOnly == True

        maliciousDict = self.writableClassUnlocked.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassUnlocked.from_dict(maliciousDict) == False
        assert self.lockedClassUnlocked.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassUnlocked.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassUnlocked.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassUnlocked.eventDatetime
        originalUuid = self.writableClassUnlocked.uuid
        originalChecksum = self.writableClassUnlocked.checksum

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
                setattr(self.writableClassUnlocked, attrName, forgedValue)

        assert self.writableClassUnlocked.eventDatetime == originalEventDatetime
        assert self.writableClassUnlocked.uuid == originalUuid
        assert self.writableClassUnlocked.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassUnlocked.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassUnlocked.from_bytes(badBytes) == False

        originalTargetId = self.writableClassUnlocked.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_targetClassUuid": "forged-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassUnlocked",
            "checksum": "forged-checksum"
        }

        assert self.writableClassUnlocked.update(pollutionPayload) == False
        assert self.writableClassUnlocked.targetId == originalTargetId
        assert self.writableClassUnlocked.readOnly == False

        corruptedDateDict = self.writableClassUnlocked.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassUnlocked.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "U" * 100_000
        self.writableClassUnlocked.targetClassName = largeName
        assert len(self.writableClassUnlocked.targetClassName) == 100_000
        assert self.writableClassUnlocked.isConform == True
        assert isinstance(self.writableClassUnlocked.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassUnlocked(
            id=10,
            targetId=55,
            targetClassUuid="trusted-unlocked-uuid",
            targetClassName="TrustedUnlockedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=307,
            eventType="classUnlocked",
            event="Trusted class unlocked event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-unlocked-uuid"),
            ("targetClassName", "SpoofedUnlockedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 308),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassUnlocked(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False