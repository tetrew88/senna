"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveResetted import *

class Test_classTimeToLiveResetted_s(unittest.TestCase):
    """
        security testing class of the ClassTimeToLiveResetted

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed oldTimeToLive/newTimeToLive, corrupted JSON/bytes)
                4. Boundary & integer extremes resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = ClassTimeToLiveResetted(
            id=1,
            oldTimeToLive=300,
            newTimeToLive=300,
            targetId=42,
            targetClassUuid="locked-ttl-resetted-uuid-1234",
            targetClassName="LockedTtlResettedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=241,
            eventType="classLifeCycleEvent",
            event="Locked class time to live resetted event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassTimeToLiveResetted",
            description="Locked class time to live resetted event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="Class time to live resetted event class",
            tags=["class", "ttl", "resetted", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = ClassTimeToLiveResetted(
            id=2,
            oldTimeToLive=60,
            newTimeToLive=60,
            targetId=10,
            targetClassUuid="writable-ttl-resetted-uuid",
            targetClassName="WritableTtlResettedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("oldTimeToLive", 0),
            ("newTimeToLive", 99999),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666, timeToLive=9999)
        assert self.lockedEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedEvent.targetId == 42
        assert self.lockedEvent.newTimeToLive == 300

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"newTimeToLive": 0, "readOnly": False}) == False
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

        originalNewTtl = self.writableEvent.newTimeToLive
        pollutionPayload = {
            "_oldTimeToLive": 999999,
            "_newTimeToLive": 999999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.newTimeToLive == originalNewTtl
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_integer_boundaries_resilience(self):
        for extremeVal in [0, 1, 2**31 - 1, 2**63 - 1]:
            self.writableEvent.newTimeToLive = extremeVal
            assert self.writableEvent.newTimeToLive == extremeVal
            assert self.writableEvent.isConform == True
            assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassTimeToLiveResetted(
            id=10,
            oldTimeToLive=60,
            newTimeToLive=60,
            targetId=55,
            targetClassUuid="trusted-ttl-resetted-uuid",
            targetClassName="TrustedTtlResettedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=341,
            eventType="classLifeCycleEvent",
            event="Trusted class time to live resetted event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("oldTimeToLive", 0),
            ("newTimeToLive", 9999),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassTimeToLiveResetted(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666, timeToLive=120)) == False