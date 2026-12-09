"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *

class Test_classDisabled_s(unittest.TestCase):
    """
        security testing class of the ClassDisabled

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassDisabled = ClassDisabled(
            id=1,
            targetId=42,
            targetClassUuid="locked-disabled-uuid-1234",
            targetClassName="LockedDisabledClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=205,
            eventType="classDisabled",
            event="Locked class disabled event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassDisabled",
            description="Locked class disabled event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="Class disabled event class",
            tags=["class", "disabled", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassDisabled = ClassDisabled(
            id=2,
            targetId=10,
            targetClassUuid="writable-disabled-uuid",
            targetClassName="WritableDisabledClass",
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
                setattr(self.lockedClassDisabled, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassDisabled.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassDisabled.targetId == 42
        assert self.lockedClassDisabled.targetClassName == "LockedDisabledClass"

        assert self.lockedClassDisabled.treat() == False
        assert self.lockedClassDisabled.untreat() == False

        assert self.lockedClassDisabled.update({
            "targetId": 999,
            "targetClassName": "ForgedClass",
            "readOnly": False
        }) == False
        assert self.lockedClassDisabled.targetId == 42
        assert self.lockedClassDisabled.readOnly == True

        maliciousDict = self.writableClassDisabled.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassDisabled.from_dict(maliciousDict) == False
        assert self.lockedClassDisabled.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassDisabled.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassDisabled.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassDisabled.eventDatetime
        originalUuid = self.writableClassDisabled.uuid
        originalChecksum = self.writableClassDisabled.checksum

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
                setattr(self.writableClassDisabled, attrName, forgedValue)

        assert self.writableClassDisabled.eventDatetime == originalEventDatetime
        assert self.writableClassDisabled.uuid == originalUuid
        assert self.writableClassDisabled.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassDisabled.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassDisabled.from_bytes(badBytes) == False

        originalTargetId = self.writableClassDisabled.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_targetClassUuid": "forged-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassDisabled",
            "checksum": "forged-checksum"
        }

        assert self.writableClassDisabled.update(pollutionPayload) == False
        assert self.writableClassDisabled.targetId == originalTargetId
        assert self.writableClassDisabled.readOnly == False

        corruptedDateDict = self.writableClassDisabled.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassDisabled.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "D" * 100_000
        self.writableClassDisabled.targetClassName = largeName
        assert len(self.writableClassDisabled.targetClassName) == 100_000
        assert self.writableClassDisabled.isConform == True
        assert isinstance(self.writableClassDisabled.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassDisabled(
            id=10,
            targetId=55,
            targetClassUuid="trusted-disabled-uuid",
            targetClassName="TrustedDisabledClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=305,
            eventType="classDisabled",
            event="Trusted class disabled event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-disabled-uuid"),
            ("targetClassName", "SpoofedDisabledClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 306),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassDisabled(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False