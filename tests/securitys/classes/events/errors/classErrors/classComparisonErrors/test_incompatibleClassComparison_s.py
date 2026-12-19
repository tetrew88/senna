"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.incompatibleClassComparison import *

class Test_incompatibleClassComparison_s(unittest.TestCase):
    """
        security testing class of the IncompatibleClassComparison

            test scenarios:
                1. Read-only bypass attempts (setters, set_compared_from_instance, update, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed comparedId/comparedClassUuid, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = IncompatibleClassComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="locked-compared-uuid-5678",
            comparedClassName="LockedComparedClass",
            comparedClassId=20,
            comparedClassCode=0x200,
            targetId=42,
            targetClassUuid="locked-incompatible-comparison-uuid-1234",
            targetClassName="LockedIncompatibleComparisonClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=316,
            eventType="classComparisonError",
            event="Locked incompatible class comparison error",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="IncompatibleClassComparison",
            description="Locked incompatible class comparison error",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="IncompatibleClassComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="Incompatible class comparison error class",
            tags=["class", "comparison", "incompatible", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = IncompatibleClassComparison(
            id=2,
            comparedId=50,
            comparedClassUuid="writable-compared-uuid",
            comparedClassName="WritableComparedClass",
            comparedClassId=8,
            comparedClassCode=0x80,
            targetId=10,
            targetClassUuid="writable-incompatible-comparison-uuid",
            targetClassName="WritableIncompatibleComparisonClass",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=317,
            eventType="classComparisonError",
            event="Writable incompatible class comparison error",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("comparedId", 999),
            ("comparedClassUuid", "forged-compared-uuid"),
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
        assert self.lockedError.set_compared_from_instance(attackerInstance) == False
        assert self.lockedError.comparedId == 99

        assert self.lockedError.treat() == False
        assert self.lockedError.untreat() == False
        assert self.lockedError.update({"comparedId": 999, "readOnly": False}) == False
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

        originalComparedName = self.writableError.comparedClassName
        pollutionPayload = {
            "_comparedClassName": "forged_compared",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.comparedClassName == originalComparedName
        assert self.writableError.readOnly == False

        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeComparedName = "I" * 100_000
        self.writableError.comparedClassName = largeComparedName
        assert len(self.writableError.comparedClassName) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = IncompatibleClassComparison(
            id=10,
            comparedId=77,
            comparedClassUuid="trusted-compared-uuid",
            comparedClassName="TrustedComparedClass",
            comparedClassId=14,
            comparedClassCode=0x140,
            targetId=55,
            targetClassUuid="trusted-incompatible-comparison-uuid",
            targetClassName="TrustedIncompatibleComparisonClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=416,
            eventType="classComparisonError",
            event="Trusted incompatible class comparison error",
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]
        assert err.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("comparedId", 78),
            ("comparedClassName", "spoofed_compared"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = IncompatibleClassComparison(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_compared_from_instance(MainClass(id=666)) == False