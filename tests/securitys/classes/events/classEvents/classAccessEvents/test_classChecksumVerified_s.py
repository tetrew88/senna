"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classAccessEvents.classChecksumVerified import *

class Test_classChecksumVerified_s(unittest.TestCase):
    """
        security testing class of the ClassChecksumVerified

            test scenarios:
                1. Read-only bypass attempts (setters, verify_instance_checksum, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed isValid/accessorName, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = ClassChecksumVerified(
            id=1,
            isValid=False,
            accessorName="kernel_verifier",
            accessType="verify",
            targetId=42,
            targetClassUuid="locked-checksum-uuid-1234",
            targetClassName="LockedChecksumClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=234,
            eventType="classAccessEvent",
            event="Locked class checksum verified event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassChecksumVerified",
            description="Locked class checksum verified event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="Class checksum verified event class",
            tags=["class", "checksum", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = ClassChecksumVerified(
            id=2,
            isValid=True,
            accessorName="user_verifier",
            accessType="verify",
            targetId=10,
            targetClassUuid="writable-checksum-uuid",
            targetClassName="WritableChecksumClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("isValid", True),
            ("accessorName", "forged_verifier"),
            ("accessType", "read"),
            ("targetId", 999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        inst = MainClass(id=666)
        assert self.lockedEvent.verify_instance_checksum(inst, inst.checksum) == False
        assert self.lockedEvent.isValid == False
        assert self.lockedEvent.targetId == 42

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"isValid": True, "readOnly": False}) == False
        assert self.lockedEvent.readOnly == True

        maliciousDict = self.writableEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEvent.from_dict(maliciousDict) == False
        assert self.lockedEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEvent.uuid
        originalChecksum = self.writableEvent.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEvent, attrName, forgedValue)

        assert self.writableEvent.uuid == originalUuid
        assert self.writableEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEvent.from_bytes(badBytes) == False

        originalIsValid = self.writableEvent.isValid
        pollutionPayload = {
            "_isValid": False,
            "_accessorName": "forged_verifier",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.isValid == originalIsValid
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeAccessor = "V" * 100_000
        self.writableEvent.accessorName = largeAccessor
        assert len(self.writableEvent.accessorName) == 100_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassChecksumVerified(
            id=10,
            isValid=False,
            accessorName="trusted_verifier",
            accessType="verify",
            targetId=55,
            targetClassUuid="trusted-checksum-uuid",
            targetClassName="TrustedChecksumClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=334,
            eventType="classAccessEvent",
            event="Trusted class checksum verified event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("isValid", True),
            ("accessorName", "spoofed_verifier"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassChecksumVerified(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        inst = MainClass(id=666)
        assert secureClone.verify_instance_checksum(inst, inst.checksum) == False