"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassDescription import *

class Test_failedUpdateClassDescription_s(unittest.TestCase):
    """
        security testing class of the FailedUpdateClassDescription

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed metadataField/modifiedKeys, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = FailedUpdateClassDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetId=42,
            targetClassUuid="locked-failed-description-uuid-1234",
            targetClassName="LockedFailedDescriptionClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=338,
            eventType="classMetadataError",
            event="Locked failed update class description error",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="FailedUpdateClassDescription",
            description="Locked failed update class description error",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="FailedUpdateClassDescription",
            isActive=True,
            instanceVersion=1,
            classDescription="Failed update class description error class",
            tags=["class", "description", "update", "failed", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = FailedUpdateClassDescription(
            id=2,
            metadataField="description",
            modifiedKeys=["description"],
            targetId=10,
            targetClassUuid="writable-failed-description-uuid",
            targetClassName="WritableFailedDescriptionClass",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=339,
            eventType="classMetadataError",
            event="Writable failed update class description error",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("metadataField", "forgedField"),
            ("modifiedKeys", ["forgedKey"]),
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
        assert self.lockedError.metadataField == "description"

        assert self.lockedError.treat() == False
        assert self.lockedError.untreat() == False
        assert self.lockedError.update({"metadataField": "forged", "readOnly": False}) == False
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

        originalField = self.writableError.metadataField
        pollutionPayload = {
            "_metadataField": "forged_field",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.metadataField == originalField
        assert self.writableError.readOnly == False

        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeField = "D" * 100_000
        self.writableError.metadataField = largeField
        assert len(self.writableError.metadataField) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = FailedUpdateClassDescription(
            id=10,
            metadataField="description",
            modifiedKeys=["description"],
            targetId=55,
            targetClassUuid="trusted-failed-description-uuid",
            targetClassName="TrustedFailedDescriptionClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=438,
            eventType="classMetadataError",
            event="Trusted failed update class description error",
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]
        assert err.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("metadataField", "spoofed_field"),
            ("modifiedKeys", ["spoofedKey"]),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = FailedUpdateClassDescription(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666)) == False
