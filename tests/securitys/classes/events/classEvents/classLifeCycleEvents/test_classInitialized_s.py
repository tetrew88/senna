"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classInitialized import *


class Test_classInitialized_s(unittest.TestCase):
    """
        security testing class of the ClassInitialized

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassInitialized = ClassInitialized(
            id=1,
            targetId=42,
            targetClassUuid="locked-initialized-uuid-1234",
            targetClassName="LockedInitializedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=211,
            eventType="classLifeCycleEvent",
            event="Locked class initialized event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassInitialized",
            description="Locked class initialized event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="Class initialized event class",
            tags=["class", "initialized", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassInitialized = ClassInitialized(
            id=2,
            targetId=10,
            targetClassUuid="writable-initialized-uuid",
            targetClassName="WritableInitializedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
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
                setattr(self.lockedClassInitialized, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassInitialized.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassInitialized.targetId == 42

        assert self.lockedClassInitialized.treat() == False
        assert self.lockedClassInitialized.untreat() == False
        assert self.lockedClassInitialized.update({"targetId": 999, "readOnly": False}) == False
        assert self.lockedClassInitialized.readOnly == True

        maliciousDict = self.writableClassInitialized.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassInitialized.from_dict(maliciousDict) == False
        assert self.lockedClassInitialized.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassInitialized.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassInitialized.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableClassInitialized.uuid
        originalChecksum = self.writableClassInitialized.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableClassInitialized, attrName, forgedValue)

        assert self.writableClassInitialized.uuid == originalUuid
        assert self.writableClassInitialized.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassInitialized.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassInitialized.from_bytes(badBytes) == False

        originalTargetId = self.writableClassInitialized.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableClassInitialized.update(pollutionPayload) == False
        assert self.writableClassInitialized.targetId == originalTargetId
        assert self.writableClassInitialized.readOnly == False

        corruptedDateDict = self.writableClassInitialized.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassInitialized.from_dict(corruptedDateDict) == False


    def test_security_oversized_payload_resilience(self):
        largeName = "I" * 100_000
        self.writableClassInitialized.targetClassName = largeName
        assert len(self.writableClassInitialized.targetClassName) == 100_000
        assert self.writableClassInitialized.isConform == True
        assert isinstance(self.writableClassInitialized.to_bytes(), bytes)


    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassInitialized(
            id=10,
            targetId=55,
            targetClassUuid="trusted-initialized-uuid",
            targetClassName="TrustedInitializedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=311,
            eventType="classLifeCycleEvent",
            event="Trusted class initialized event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-initialized-uuid"),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassInitialized(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666)) == False