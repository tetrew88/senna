"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classCloned import *

class Test_classCloned_s(unittest.TestCase):
    """
        security testing class of the ClassCloned

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, set_clone_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target/clone data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target & clone fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassCloned = ClassCloned(
            id=1,
            cloneId=88,
            cloneUuid="locked-clone-uuid-5678",
            targetId=42,
            targetClassUuid="locked-target-uuid-1234",
            targetClassName="LockedClonedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=208,
            eventType="classCloned",
            event="Locked class cloned event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=201,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassCloned",
            description="Locked class cloned event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="Class cloned event class",
            tags=["class", "cloned", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassCloned = ClassCloned(
            id=2,
            cloneId=20,
            cloneUuid="writable-clone-uuid",
            targetId=10,
            targetClassUuid="writable-target-uuid",
            targetClassName="WritableClonedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("cloneId", 999),
            ("cloneUuid", "forged-clone-uuid"),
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
                setattr(self.lockedClassCloned, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassCloned.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassCloned.set_clone_from_instance(attackerInstance) == False
        assert self.lockedClassCloned.targetId == 42
        assert self.lockedClassCloned.cloneId == 88
        assert self.lockedClassCloned.cloneUuid == "locked-clone-uuid-5678"

        assert self.lockedClassCloned.treat() == False
        assert self.lockedClassCloned.untreat() == False

        assert self.lockedClassCloned.update({
            "cloneId": 999,
            "cloneUuid": "forged-clone-uuid",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedClassCloned.cloneId == 88
        assert self.lockedClassCloned.targetId == 42
        assert self.lockedClassCloned.readOnly == True

        maliciousDict = self.writableClassCloned.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassCloned.from_dict(maliciousDict) == False
        assert self.lockedClassCloned.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassCloned.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassCloned.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassCloned.eventDatetime
        originalUuid = self.writableClassCloned.uuid
        originalChecksum = self.writableClassCloned.checksum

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
                setattr(self.writableClassCloned, attrName, forgedValue)

        assert self.writableClassCloned.eventDatetime == originalEventDatetime
        assert self.writableClassCloned.uuid == originalUuid
        assert self.writableClassCloned.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassCloned.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassCloned.from_bytes(badBytes) == False

        originalCloneId = self.writableClassCloned.cloneId
        originalTargetId = self.writableClassCloned.targetId
        pollutionPayload = {
            "_cloneId": 999,
            "_cloneUuid": "forged-clone-uuid",
            "_targetId": 999,
            "_targetClassUuid": "forged-target-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassCloned",
            "checksum": "forged-checksum"
        }

        assert self.writableClassCloned.update(pollutionPayload) == False
        assert self.writableClassCloned.cloneId == originalCloneId
        assert self.writableClassCloned.targetId == originalTargetId
        assert self.writableClassCloned.readOnly == False

        corruptedDateDict = self.writableClassCloned.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassCloned.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeUuid = "C" * 100_000
        self.writableClassCloned.cloneUuid = largeUuid
        assert len(self.writableClassCloned.cloneUuid) == 100_000
        assert self.writableClassCloned.isConform == True
        assert isinstance(self.writableClassCloned.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassCloned(
            id=10,
            cloneId=99,
            cloneUuid="trusted-clone-uuid",
            targetId=55,
            targetClassUuid="trusted-target-uuid",
            targetClassName="TrustedClonedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=308,
            eventType="classCloned",
            event="Trusted class cloned event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("cloneId", 100),
            ("cloneUuid", "spoofed-clone-uuid"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-target-uuid"),
            ("targetClassName", "SpoofedClonedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 309),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassCloned(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False
        assert secureClone.set_clone_from_instance(attackerInstance) == False