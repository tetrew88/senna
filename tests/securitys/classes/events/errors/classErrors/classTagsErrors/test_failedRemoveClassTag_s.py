"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedRemoveClassTag import *

class Test_failedRemoveClassTag_s(unittest.TestCase):
    """
        security testing class of the FailedRemoveClassTag

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed tagAction/targetTag, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = FailedRemoveClassTag(
            id=1,
            tagAction="remove",
            targetTag="production",
            targetId=42,
            targetClassUuid="locked-failed-remove-tag-uuid-1234",
            targetClassName="LockedFailedRemoveTagClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=370,
            eventType="classTagsError",
            event="Locked failed remove class tag error",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="FailedRemoveClassTag",
            description="Locked failed remove class tag error",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="FailedRemoveClassTag",
            isActive=True,
            instanceVersion=1,
            classDescription="Failed remove class tag error class",
            tags=["class", "tag", "remove", "failed", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = FailedRemoveClassTag(
            id=2,
            tagAction="remove",
            targetTag="temp",
            targetId=10,
            targetClassUuid="writable-failed-remove-tag-uuid",
            targetClassName="WritableFailedRemoveTagClass",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=371,
            eventType="classTagsError",
            event="Writable failed remove class tag error",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("tagAction", "forged_action"),
            ("targetTag", "forged_tag"),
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
        assert self.lockedError.targetTag == "production"

        assert self.lockedError.treat() == False
        assert self.lockedError.untreat() == False
        assert self.lockedError.update({"targetTag": "forged", "readOnly": False}) == False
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

        originalTargetTag = self.writableError.targetTag
        pollutionPayload = {
            "_targetTag": "forged_tag",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.targetTag == originalTargetTag
        assert self.writableError.readOnly == False

        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTargetTag = "R" * 100_000
        self.writableError.targetTag = largeTargetTag
        assert len(self.writableError.targetTag) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = FailedRemoveClassTag(
            id=10,
            tagAction="remove",
            targetTag="production",
            targetId=55,
            targetClassUuid="trusted-failed-remove-tag-uuid",
            targetClassName="TrustedFailedRemoveTagClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=470,
            eventType="classTagsError",
            event="Trusted failed remove class tag error",
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]
        assert err.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("tagAction", "spoofed_action"),
            ("targetTag", "spoofed_tag"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = FailedRemoveClassTag(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666)) == False
