"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *

class Test_classDeserialized_s(unittest.TestCase):
    """
        security testing class of the ClassDeserialized

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed format/target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on deserialization & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassDeserialized = ClassDeserialized(
            id=1,
            deserializationFormat="json",
            targetId=42,
            targetClassUuid="locked-deserialized-uuid-1234",
            targetClassName="LockedDeserializedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=210,
            eventType="classDeserialized",
            event="Locked class deserialized event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassDeserialized",
            description="Locked class deserialized event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="Class deserialized event class",
            tags=["class", "deserialized", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassDeserialized = ClassDeserialized(
            id=2,
            deserializationFormat="dict",
            targetId=10,
            targetClassUuid="writable-deserialized-uuid",
            targetClassName="WritableDeserializedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("deserializationFormat", "bytes"),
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
                setattr(self.lockedClassDeserialized, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassDeserialized.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassDeserialized.targetId == 42
        assert self.lockedClassDeserialized.deserializationFormat == "json"

        assert self.lockedClassDeserialized.treat() == False
        assert self.lockedClassDeserialized.untreat() == False

        assert self.lockedClassDeserialized.update({
            "deserializationFormat": "bytes",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedClassDeserialized.deserializationFormat == "json"
        assert self.lockedClassDeserialized.targetId == 42
        assert self.lockedClassDeserialized.readOnly == True

        maliciousDict = self.writableClassDeserialized.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassDeserialized.from_dict(maliciousDict) == False
        assert self.lockedClassDeserialized.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassDeserialized.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassDeserialized.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassDeserialized.eventDatetime
        originalUuid = self.writableClassDeserialized.uuid
        originalChecksum = self.writableClassDeserialized.checksum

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
                setattr(self.writableClassDeserialized, attrName, forgedValue)

        assert self.writableClassDeserialized.eventDatetime == originalEventDatetime
        assert self.writableClassDeserialized.uuid == originalUuid
        assert self.writableClassDeserialized.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassDeserialized.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassDeserialized.from_bytes(badBytes) == False

        originalFormat = self.writableClassDeserialized.deserializationFormat
        originalTargetId = self.writableClassDeserialized.targetId
        pollutionPayload = {
            "_deserializationFormat": "malicious_bin",
            "_targetId": 999,
            "_targetClassUuid": "forged-target-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassDeserialized",
            "checksum": "forged-checksum"
        }

        assert self.writableClassDeserialized.update(pollutionPayload) == False
        assert self.writableClassDeserialized.deserializationFormat == originalFormat
        assert self.writableClassDeserialized.targetId == originalTargetId
        assert self.writableClassDeserialized.readOnly == False

        corruptedDateDict = self.writableClassDeserialized.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassDeserialized.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeFormat = "D" * 100_000
        self.writableClassDeserialized.deserializationFormat = largeFormat
        assert len(self.writableClassDeserialized.deserializationFormat) == 100_000
        assert self.writableClassDeserialized.isConform == True
        assert isinstance(self.writableClassDeserialized.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassDeserialized(
            id=10,
            deserializationFormat="json",
            targetId=55,
            targetClassUuid="trusted-deserialized-uuid",
            targetClassName="TrustedDeserializedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=310,
            eventType="classDeserialized",
            event="Trusted class deserialized event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("deserializationFormat", "bytes"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-deserialized-uuid"),
            ("targetClassName", "SpoofedDeserializedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 311),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassDeserialized(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False