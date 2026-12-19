"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessDenied import *

class Test_classAccessDenied_s(unittest.TestCase):
    """
        security testing class of the ClassAccessDenied

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed accessorName/accessType, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = ClassAccessDenied(
            id=1,
            accessorName="blocked_actor",
            accessType="read",
            targetId=42,
            targetClassUuid="locked-access-denied-uuid-1234",
            targetClassName="LockedAccessDeniedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=306,
            eventType="classAccessError",
            event="Locked class access denied error",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassAccessDenied",
            description="Locked class access denied error",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="Class access denied error class",
            tags=["class", "access", "denied", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = ClassAccessDenied(
            id=2,
            accessorName="writable_actor",
            accessType="read",
            targetId=10,
            targetClassUuid="writable-access-denied-uuid",
            targetClassName="WritableAccessDeniedClass",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=307,
            eventType="classAccessError",
            event="Writable class access denied error",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("accessorName", "attacker"),
            ("accessType", "write"),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedError, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedError.set_target_from_instance(attackerInstance) == False
        assert self.lockedError.targetId == 42
        assert self.lockedError.accessorName == "blocked_actor"

        assert self.lockedError.treat() == False
        assert self.lockedError.untreat() == False
        assert self.lockedError.update({"accessorName": "forged", "readOnly": False}) == False
        assert self.lockedError.readOnly == True

        maliciousDict = self.writableError.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedError.from_dict(maliciousDict) == False
        assert self.lockedError.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedError.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedError.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableError.uuid
        originalChecksum = self.writableError.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableError, attrName, forgedValue)

        assert self.writableError.uuid == originalUuid
        assert self.writableError.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableError.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableError.from_bytes(badBytes) == False

        originalAccessor = self.writableError.accessorName
        pollutionPayload = {
            "_accessorName": "forged_accessor",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.accessorName == originalAccessor
        assert self.writableError.readOnly == False

        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeAccessor = "D" * 100_000
        self.writableError.accessorName = largeAccessor
        assert len(self.writableError.accessorName) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = ClassAccessDenied(
            id=10,
            accessorName="blocked_actor",
            accessType="read",
            targetId=55,
            targetClassUuid="trusted-access-denied-uuid",
            targetClassName="TrustedAccessDeniedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=406,
            eventType="classAccessError",
            event="Trusted class access denied error",
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]
        assert err.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("accessorName", "spoofed_actor"),
            ("accessType", "spoofed_type"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = ClassAccessDenied(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666)) == False