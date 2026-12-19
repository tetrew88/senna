"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.invalidClassChecksum import *

class Test_invalidClassChecksum_s(unittest.TestCase):
    """
        security testing class of the InvalidClassChecksum

            test scenarios:
                1. Read-only bypass attempts (setters, verify_instance_checksum, update, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed checksums, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = InvalidClassChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="trusted_verifier",
            accessType="verify",
            targetId=42,
            targetClassUuid="locked-invalid-checksum-uuid-1234",
            targetClassName="LockedInvalidChecksumClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=302,
            eventType="classAccessError",
            event="Locked invalid class checksum error",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="InvalidClassChecksum",
            description="Locked invalid class checksum error",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="InvalidClassChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="Invalid class checksum error class",
            tags=["class", "checksum", "invalid", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = InvalidClassChecksum(
            id=2,
            expectedChecksum="1" * 64,
            actualChecksum="2" * 64,
            accessorName="writable_verifier",
            targetId=10,
            targetClassUuid="writable-invalid-checksum-uuid",
            targetClassName="WritableInvalidChecksumClass",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=303,
            eventType="classAccessError",
            event="Writable invalid class checksum error",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("expectedChecksum", "f" * 64),
            ("actualChecksum", "f" * 64),
            ("accessorName", "attacker"),
            ("targetId", 999),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedError, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedError.verify_instance_checksum(attackerInstance, "0" * 64) == False
        assert self.lockedError.expectedChecksum == "a" * 64

        assert self.lockedError.update({"expectedChecksum": "f" * 64, "readOnly": False}) == False
        assert self.lockedError.readOnly == True

        maliciousDict = self.writableError.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedError.from_dict(maliciousDict) == False
        assert self.lockedError.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedError.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False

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

        originalExpected = self.writableError.expectedChecksum
        pollutionPayload = {
            "_expectedChecksum": "f" * 64,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.expectedChecksum == originalExpected
        assert self.writableError.readOnly == False

        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeChecksum = "H" * 100_000
        self.writableError.expectedChecksum = largeChecksum
        assert len(self.writableError.expectedChecksum) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = InvalidClassChecksum(
            id=10,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="trusted_verifier",
            targetId=55,
            targetClassUuid="trusted-invalid-checksum-uuid",
            targetClassName="TrustedInvalidChecksumClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=402,
            eventType="classAccessError",
            event="Trusted invalid class checksum error",
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]
        assert err.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("expectedChecksum", "f" * 64),
            ("actualChecksum", "e" * 64),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = InvalidClassChecksum(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.verify_instance_checksum(MainClass(id=666), "0" * 64) == False
