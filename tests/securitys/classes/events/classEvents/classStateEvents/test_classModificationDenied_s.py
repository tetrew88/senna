"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classModificationDenied import *

class Test_classModificationDenied_s(unittest.TestCase):
    """
        security testing class of the ClassModificationDenied

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed stateName/oldState/newState, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = ClassModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="True",
            targetId=42,
            targetClassUuid="locked-denied-uuid-1234",
            targetClassName="LockedDeniedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=242,
            eventType="classStateEvent",
            event="Locked class modification denied event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassModificationDenied",
            description="Locked class modification denied event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="Class modification denied event class",
            tags=["class", "denied", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = ClassModificationDenied(
            id=2,
            stateName="readOnly",
            oldState="True",
            newState="True",
            targetId=10,
            targetClassUuid="writable-denied-uuid",
            targetClassName="WritableDeniedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("stateName", "isActive"),
            ("oldState", "False"),
            ("newState", "False"),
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
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedEvent.targetId == 42
        assert self.lockedEvent.stateName == "readOnly"

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"newState": "False", "readOnly": False}) == False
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

        originalNewState = self.writableEvent.newState
        pollutionPayload = {
            "_stateName": "forged_state",
            "_newState": "False",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.newState == originalNewState
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeSubEvent = "D" * 100_000
        self.writableEvent.subEvent = largeSubEvent
        assert len(self.writableEvent.subEvent) == 100_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassModificationDenied(
            id=10,
            stateName="readOnly",
            oldState="True",
            newState="True",
            targetId=55,
            targetClassUuid="trusted-denied-uuid",
            targetClassName="TrustedDeniedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=342,
            eventType="classStateEvent",
            event="Trusted class modification denied event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("stateName", "isActive"),
            ("oldState", "False"),
            ("newState", "False"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassModificationDenied(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666)) == False