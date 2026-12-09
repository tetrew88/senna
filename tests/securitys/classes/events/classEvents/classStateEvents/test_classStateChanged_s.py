"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *

class Test_classStateChanged_s(unittest.TestCase):
    """
        security testing class of the ClassStateChanged

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed stateName/oldState/newState, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on state & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassStateChanged = ClassStateChanged(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="locked-state-changed-uuid-1234",
            targetClassName="LockedStateChangedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=215,
            eventType="classStateChanged",
            event="Locked class state changed event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassStateChanged",
            description="Locked class state changed event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="Class state changed event class",
            tags=["class", "state", "changed", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassStateChanged = ClassStateChanged(
            id=2,
            stateName="classLevel",
            oldState="1",
            newState="2",
            targetId=10,
            targetClassUuid="writable-state-changed-uuid",
            targetClassName="WritableStateChangedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("stateName", "readOnly"),
            ("oldState", "True"),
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
                setattr(self.lockedClassStateChanged, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassStateChanged.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassStateChanged.targetId == 42
        assert self.lockedClassStateChanged.stateName == "isActive"
        assert self.lockedClassStateChanged.oldState == "False"
        assert self.lockedClassStateChanged.newState == "True"

        assert self.lockedClassStateChanged.treat() == False
        assert self.lockedClassStateChanged.untreat() == False

        assert self.lockedClassStateChanged.update({
            "stateName": "readOnly",
            "oldState": "True",
            "newState": "False",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedClassStateChanged.stateName == "isActive"
        assert self.lockedClassStateChanged.newState == "True"
        assert self.lockedClassStateChanged.readOnly == True

        maliciousDict = self.writableClassStateChanged.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassStateChanged.from_dict(maliciousDict) == False
        assert self.lockedClassStateChanged.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassStateChanged.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassStateChanged.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassStateChanged.eventDatetime
        originalUuid = self.writableClassStateChanged.uuid
        originalChecksum = self.writableClassStateChanged.checksum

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
                setattr(self.writableClassStateChanged, attrName, forgedValue)

        assert self.writableClassStateChanged.eventDatetime == originalEventDatetime
        assert self.writableClassStateChanged.uuid == originalUuid
        assert self.writableClassStateChanged.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassStateChanged.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassStateChanged.from_bytes(badBytes) == False

        originalStateName = self.writableClassStateChanged.stateName
        originalNewState = self.writableClassStateChanged.newState
        pollutionPayload = {
            "_stateName": "forged_state",
            "_oldState": "0",
            "_newState": "999",
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassStateChanged",
            "checksum": "forged-checksum"
        }

        assert self.writableClassStateChanged.update(pollutionPayload) == False
        assert self.writableClassStateChanged.stateName == originalStateName
        assert self.writableClassStateChanged.newState == originalNewState
        assert self.writableClassStateChanged.readOnly == False

        corruptedDateDict = self.writableClassStateChanged.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassStateChanged.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeState = "S" * 100_000
        self.writableClassStateChanged.newState = largeState
        assert len(self.writableClassStateChanged.newState) == 100_000
        assert self.writableClassStateChanged.isConform == True
        assert isinstance(self.writableClassStateChanged.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassStateChanged(
            id=10,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=55,
            targetClassUuid="trusted-state-changed-uuid",
            targetClassName="TrustedStateChangedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=315,
            eventType="classStateChanged",
            event="Trusted class state changed event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("stateName", "readOnly"),
            ("oldState", "True"),
            ("newState", "False"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-state-changed-uuid"),
            ("targetClassName", "SpoofedStateChangedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 316),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassStateChanged(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False