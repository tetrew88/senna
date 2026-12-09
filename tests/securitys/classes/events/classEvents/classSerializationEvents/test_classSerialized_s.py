"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *

class Test_classSerialized_s(unittest.TestCase):
    """
        security testing class of the ClassSerialized

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed format/target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on serialization & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassSerialized = ClassSerialized(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="locked-serialized-uuid-1234",
            targetClassName="LockedSerializedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=209,
            eventType="classSerialized",
            event="Locked class serialized event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassSerialized",
            description="Locked class serialized event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="Class serialized event class",
            tags=["class", "serialized", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassSerialized = ClassSerialized(
            id=2,
            serializationFormat="dict",
            targetId=10,
            targetClassUuid="writable-serialized-uuid",
            targetClassName="WritableSerializedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )


    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("serializationFormat", "bytes"),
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
                setattr(self.lockedClassSerialized, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassSerialized.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassSerialized.targetId == 42
        assert self.lockedClassSerialized.serializationFormat == "json"

        assert self.lockedClassSerialized.treat() == False
        assert self.lockedClassSerialized.untreat() == False

        assert self.lockedClassSerialized.update({
            "serializationFormat": "bytes",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedClassSerialized.serializationFormat == "json"
        assert self.lockedClassSerialized.targetId == 42
        assert self.lockedClassSerialized.readOnly == True

        maliciousDict = self.writableClassSerialized.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassSerialized.from_dict(maliciousDict) == False
        assert self.lockedClassSerialized.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassSerialized.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassSerialized.readOnly == True


    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassSerialized.eventDatetime
        originalUuid = self.writableClassSerialized.uuid
        originalChecksum = self.writableClassSerialized.checksum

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
                setattr(self.writableClassSerialized, attrName, forgedValue)

        assert self.writableClassSerialized.eventDatetime == originalEventDatetime
        assert self.writableClassSerialized.uuid == originalUuid
        assert self.writableClassSerialized.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassSerialized.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassSerialized.from_bytes(badBytes) == False

        originalFormat = self.writableClassSerialized.serializationFormat
        originalTargetId = self.writableClassSerialized.targetId
        pollutionPayload = {
            "_serializationFormat": "malicious_bin",
            "_targetId": 999,
            "_targetClassUuid": "forged-target-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassSerialized",
            "checksum": "forged-checksum"
        }

        assert self.writableClassSerialized.update(pollutionPayload) == False
        assert self.writableClassSerialized.serializationFormat == originalFormat
        assert self.writableClassSerialized.targetId == originalTargetId
        assert self.writableClassSerialized.readOnly == False

        corruptedDateDict = self.writableClassSerialized.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassSerialized.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeFormat = "F" * 100_000
        self.writableClassSerialized.serializationFormat = largeFormat
        assert len(self.writableClassSerialized.serializationFormat) == 100_000
        assert self.writableClassSerialized.isConform == True
        assert isinstance(self.writableClassSerialized.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassSerialized(
            id=10,
            serializationFormat="json",
            targetId=55,
            targetClassUuid="trusted-serialized-uuid",
            targetClassName="TrustedSerializedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=309,
            eventType="classSerialized",
            event="Trusted class serialized event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("serializationFormat", "bytes"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-serialized-uuid"),
            ("targetClassName", "SpoofedSerializedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 310),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassSerialized(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False